"""Tests for the Tektronix MSO46 driver."""

from __future__ import annotations

from base64 import b64decode
from pathlib import Path

import numpy as np
import pytest
from hpat.cli import app
from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.registry import create_instrument
from hpat.drivers.scope_mso46 import Mso46Waveform, ScopeMso46Driver
from hpat.drivers.sim.instruments import SimScopeMso46
from typer.testing import CliRunner


class FakeResource:
    def __init__(
        self,
        responses: dict[str, str] | None = None,
        raw_response: bytes = b"",
    ) -> None:
        self.responses = responses or {}
        self.raw_response = raw_response
        self.writes: list[str] = []
        self.queries: list[str] = []
        self.read_termination = "\n"

    def write(self, command: str) -> None:
        self.writes.append(command)

    def query(self, command: str) -> str:
        self.queries.append(command)
        return self.responses.get(command, "0")

    def read_raw(self) -> bytes:
        assert self.read_termination is None
        assert self.writes[-1].startswith("FILESYSTEM:READFILE ")
        return self.raw_response

    def close(self) -> None:
        pass


def make_config(**options: object) -> InstrumentConfig:
    return InstrumentConfig(
        driver="scope_mso46",
        resource="TCPIP0::scope::INSTR",
        options=options,
    )


def test_scope_control_commands_emit_documented_scpi() -> None:
    scope = ScopeMso46Driver(
        "scope",
        make_config(channels=[1, 2]),
        resource_obj=FakeResource(),
    )

    scope.set_acquisition_mode("average")
    scope.set_record_length(10000)
    scope.set_sample_rate(1_250_000_000)
    scope.set_horizontal_scale(0.001)
    scope.set_horizontal_position(-20)
    scope.set_vertical_scale(1, 0.25)
    scope.set_vertical_offset(1, -0.1)
    scope.set_channel_coupling(1, "DC")
    scope.set_channel_bandwidth(1, "FULL")
    scope.set_channel_termination(1, 50)
    scope.set_channel_deskew(1, 1e-9)
    scope.set_channel_invert(1, True)
    scope.configure_edge_trigger(1, level_v=0.4, slope="fall", coupling="HFREJ")
    scope.set_trigger_mode("normal")
    scope.set_trigger_holdoff(2e-6)
    scope.force_trigger()

    assert scope.resource.writes == [
        "ACQUIRE:MODE AVERAGE",
        "HORIZONTAL:MODE MANUAL",
        "HORIZONTAL:MODE:MANUAL:CONFIGURE RECORDLENGTH",
        "HORIZONTAL:RECORDLENGTH 10000",
        "HORIZONTAL:MODE MANUAL",
        "HORIZONTAL:SAMPLERATE 1250000000",
        "HORIZONTAL:SCALE 0.001",
        "HORIZONTAL:POSITION -20",
        "CH1:SCALE 0.25",
        "CH1:OFFSET -0.1",
        "CH1:COUPLING DC",
        "CH1:BANDWIDTH FULL",
        "CH1:TERMINATION 50",
        "CH1:DESKEW 1e-09",
        "CH1:INVERT ON",
        "TRIGGER:A:TYPE EDGE",
        "TRIGGER:A:EDGE:SOURCE CH1",
        "TRIGGER:A:EDGE:SLOPE FALL",
        "TRIGGER:A:EDGE:COUPLING HFREJ",
        "TRIGGER:A:LEVEL:CH1 0.4",
        "TRIGGER:A:MODE NORMAL",
        "TRIGGER:A:HOLDOFF:BY TIME",
        "TRIGGER:A:HOLDOFF:TIME 2e-06",
        "TRIGGER FORCE",
    ]


def test_scope_reads_and_scales_ascii_waveform_with_response_headers() -> None:
    resource = FakeResource(
        {
            "WFMOUTPRE:NR_PT?": "WFMOUTPRE:NR_PT 3",
            "WFMOUTPRE:PT_FMT?": 'WFMOUTPRE:PT_FMT "Y"',
            "WFMOUTPRE:XINCR?": "WFMOUTPRE:XINCR 0.5",
            "WFMOUTPRE:XZERO?": "WFMOUTPRE:XZERO 1",
            "WFMOUTPRE:YMULT?": "WFMOUTPRE:YMULT 0.25",
            "WFMOUTPRE:YOFF?": "WFMOUTPRE:YOFF 2",
            "WFMOUTPRE:YZERO?": "WFMOUTPRE:YZERO -1",
            "WFMOUTPRE:XUNIT?": 'WFMOUTPRE:XUNIT "s"',
            "WFMOUTPRE:YUNIT?": 'WFMOUTPRE:YUNIT "V"',
            "CURVE?": "CURVE 2,4,6",
        }
    )
    scope = ScopeMso46Driver("scope", make_config(), resource_obj=resource)

    waveform = scope.read_waveform(1)

    assert isinstance(waveform, Mso46Waveform)
    np.testing.assert_allclose(waveform.time_s, [1.0, 1.5, 2.0])
    np.testing.assert_allclose(waveform.values, [-1.0, -0.5, 0.0])
    assert waveform.channel == 1
    assert (waveform.x_unit, waveform.y_unit) == ("s", "V")
    assert resource.writes[:6] == [
        "SELECT:CH1 ON",
        "DATA:SOURCE CH1",
        "DATA:MODE VECTOR",
        "DATA:ENCDG ASCII",
        "DATA:START 1",
        "DATA:STOP 3",
    ]


def test_scope_configures_and_reads_measurements() -> None:
    resource = FakeResource(
        {
            "MEASUREMENT:MEAS2:RESULTS:CURRENTACQ:MEAN?": (
                "MEASUREMENT:MEAS2:RESULTS:CURRENTACQ:MEAN 1.25"
            )
        }
    )
    scope = ScopeMso46Driver("scope", make_config(), resource_obj=resource)

    assert scope.measure_channel(3, "VPP", slot=2) == pytest.approx(1.25)
    assert resource.writes == [
        "MEASUREMENT:MEAS2:SOURCE CH3",
        "MEASUREMENT:MEAS2:TYPE PK2PK",
    ]


def test_scope_saves_and_downloads_csv(tmp_path: Path) -> None:
    csv_data = b"Time,CH2\n0.0,1.0\n0.001,2.0\n"
    resource = FakeResource({"*OPC?": "1"}, raw_response=csv_data)
    scope = ScopeMso46Driver("scope", make_config(), resource_obj=resource)
    destination = tmp_path / "waveform.csv"

    assert scope.save_waveform_csv(2, destination) == destination
    assert destination.read_bytes() == csv_data
    scope_path = resource.writes[3].split('"')[1]
    assert resource.writes[-2:] == [
        f'FILESYSTEM:READFILE "{scope_path}"',
        f'FILESYSTEM:DELETE "{scope_path}"',
    ]
    assert resource.writes[:4] == [
        "SELECT:CH2 ON",
        "SAVE:WAVEFORM:RECALL 0",
        "SAVE:WAVEFORM:GATING NONE",
        resource.writes[3],
    ]
    assert resource.writes[3].startswith('SAVE:WAVEFORM CH2,"C:/HPAT_')
    assert resource.writes[3].endswith('.csv"')
    assert resource.read_termination == "\n"


def test_scope_saves_and_downloads_png(tmp_path: Path) -> None:
    png = b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+X2ss"
        "AAAAASUVORK5CYII="
    )
    resource = FakeResource({"*OPC?": "1"}, raw_response=png + b"\n")
    scope = ScopeMso46Driver("scope", make_config(), resource_obj=resource)
    destination = tmp_path / "screen.png"

    assert scope.save_screenshot(destination) == destination
    assert destination.read_bytes() == png
    assert resource.writes[0] == "SAVE:IMAGE:VIEWTYPE FULLSCREEN"
    assert resource.writes[1].startswith('SAVE:IMAGE "C:/HPAT_')
    assert resource.writes[1].endswith('.png"')
    assert resource.writes[-2].startswith("FILESYSTEM:READFILE ")
    assert resource.writes[-1].startswith("FILESYSTEM:DELETE ")
    assert resource.read_termination == "\n"


def test_scope_reports_event_queue_errors() -> None:
    resource = FakeResource(
        {
            "EVQty?": "EVQTY 1",
            "EVMsg?": 'EVMSG 110,"Command header error"',
        }
    )
    scope = ScopeMso46Driver("scope", make_config(), resource_obj=resource)

    with pytest.raises(InstrumentError, match="Command header error"):
        scope.check_error()


def test_scope_registry_exposes_real_and_simulated_drivers() -> None:
    real = create_instrument("scope", make_config(), simulation=False)
    simulated = create_instrument("scope", make_config(), simulation=True)

    assert isinstance(real, ScopeMso46Driver)
    assert isinstance(simulated, SimScopeMso46)
    simulated.open()
    assert simulated.identify().startswith("SIM,TEKTRONIX,MSO46")


def test_scope_screenshot_cli_accepts_mso46(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    png = b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+X2ss"
        "AAAAASUVORK5CYII="
    )
    resource = FakeResource({"*OPC?": "1"}, raw_response=png)
    scope = ScopeMso46Driver("scope", make_config(), resource_obj=resource)
    config = tmp_path / "instruments.yaml"
    config.write_text(
        """
instruments:
  psu: {driver: gwinstek_gpd3303s, resource: "ASRL3::INSTR"}
  eload: {driver: prodigit_3315g, resource: "GPIB0::5::INSTR"}
  scope: {driver: scope_mso46, resource: "TCPIP0::scope::INSTR"}
  ft232h: {driver: ft232h, resource: "FT232H-A"}
safety:
  max_voltage_v: 12.0
  max_current_a: 15.0
""",
        encoding="utf-8",
    )
    monkeypatch.setattr("hpat.cli.create_instrument", lambda *_args, **_kwargs: scope)
    destination = tmp_path / "screen.png"

    result = CliRunner().invoke(
        app, ["scope-screenshot", str(destination), "--config", str(config)]
    )

    assert result.exit_code == 0
    assert destination.read_bytes() == png
    assert f"Saved {destination}" in result.output
