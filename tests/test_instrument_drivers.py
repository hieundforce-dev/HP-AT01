"""Tests for the UT8805E and Tektronix oscilloscope drivers."""

from __future__ import annotations

from base64 import b64decode
from pathlib import Path

import numpy as np
import pytest
from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.dmm_ut8805e import Ut8805EDriver
from hpat.drivers.registry import create_instrument
from hpat.drivers.sim.instruments import SimScope
from hpat.drivers.tektronix_tbs2204b import TektronixTbs2204bDriver


class FakeResource:
    def __init__(self, responses: dict[str, str] | None = None) -> None:
        self.responses = responses or {}
        self.writes: list[str] = []
        self.queries: list[str] = []

    def write(self, command: str) -> None:
        self.writes.append(command)

    def query(self, command: str) -> str:
        self.queries.append(command)
        return self.responses.get(command, "0")

    def close(self) -> None:
        pass


def make_config(driver: str, **options: object) -> InstrumentConfig:
    return InstrumentConfig(driver=driver, resource="FAKE::INSTR", options=options)


def test_ut8805e_measures_dc_voltage_and_current_with_range_and_terminals() -> None:
    resource = FakeResource(
        {
            "MEAS:VOLT:DC? 20V": "12.345\n",
            "MEAS:CURR:DC? 10A": "0.456\n",
        }
    )
    dmm = Ut8805EDriver("dmm_vin", make_config("dmm_ut8805e"), resource_obj=resource)

    assert dmm.measure_voltage_dc("20V") == pytest.approx(12.345)
    assert dmm.measure_current_dc("10A", terminals="BIG") == pytest.approx(0.456)
    assert resource.writes == ["CURR:DC:TERM BIG"]


def test_ut8805e_rejects_unsupported_range_or_terminal() -> None:
    dmm = Ut8805EDriver("dmm_vin", make_config("dmm_ut8805e"), resource_obj=FakeResource())

    with pytest.raises(InstrumentError, match="unsupported measurement range"):
        dmm.measure_voltage_dc("12V")
    with pytest.raises(InstrumentError, match="terminals must be"):
        dmm.measure_current_dc(terminals="10A")
    with pytest.raises(InstrumentError, match="requires terminals='BIG'"):
        dmm.measure_current_dc("10A")


def test_ut8805e_configures_temperature_and_reads_configured_measurement() -> None:
    resource = FakeResource({"READ?": "23.5\n"})
    dmm = Ut8805EDriver("dmm_vin", make_config("dmm_ut8805e"), resource_obj=resource)

    dmm.configure_temperature(probe_type="TCOUPLE", unit="F")

    assert dmm.read() == pytest.approx(23.5)
    assert resource.writes == ["CONF:TEMP TCOUPLE,J", "UNIT:TEMP F"]
    assert resource.queries == ["READ?"]


@pytest.mark.parametrize(
    ("probe_type", "sensor_type", "unit", "command"),
    [
        ("RTD", "PT100", "C", "MEAS:TEMP? RTD,PT100"),
        ("THER", "KITS90", "F", "MEAS:TEMP? THER,KITS90"),
    ],
)
def test_ut8805e_measures_temperature_with_documented_probe_types(
    probe_type: str,
    sensor_type: str,
    unit: str,
    command: str,
) -> None:
    resource = FakeResource({command: "36.6"})
    dmm = Ut8805EDriver("dmm_vin", make_config("dmm_ut8805e"), resource_obj=resource)

    assert dmm.measure_temperature(probe_type, sensor_type, unit) == pytest.approx(36.6)
    assert resource.writes == [f"UNIT:TEMP {unit}"]
    assert resource.queries == [command]


def test_ut8805e_rejects_unsupported_temperature_settings_and_nonfinite_readings() -> None:
    resource = FakeResource({"READ?": "nan", "MEAS:TEMP? RTD,PT100": "inf"})
    dmm = Ut8805EDriver("dmm_vin", make_config("dmm_ut8805e"), resource_obj=resource)

    with pytest.raises(InstrumentError, match="unsupported sensor type"):
        dmm.configure_temperature(probe_type="TCOUPLE", sensor_type="PT100")
    with pytest.raises(InstrumentError, match="temperature unit"):
        dmm.configure_temperature(unit="R")
    with pytest.raises(InstrumentError, match="finite reading"):
        dmm.read()
    with pytest.raises(InstrumentError, match="finite reading"):
        dmm.measure_temperature()


def test_scope_configures_immediate_measurement_and_rejects_invalid_sentinel() -> None:
    resource = FakeResource({"MEAS:IMMED:VALUE?": "9.9E37"})
    scope = TektronixTbs2204bDriver(
        "scope", make_config("tektronix_tbs2204b", channels=[1, 2]), resource_obj=resource
    )

    with pytest.raises(InstrumentError, match="invalid VPP measurement"):
        scope.measure(2, "VPP")
    assert resource.writes == [
        "MEAS:IMMED:SOURCE1 CH2",
        "MEAS:IMMED:TYPE PK2PK",
    ]


def test_scope_reads_and_scales_ascii_waveform() -> None:
    resource = FakeResource(
        {
            "WFMOUTPRE:RECORDLENGTH?": "3",
            "WFMOUTPRE:XINCR?": "0.5",
            "WFMOUTPRE:XZERO?": "1",
            "WFMOUTPRE:YMULT?": "0.25",
            "WFMOUTPRE:YOFF?": "2",
            "WFMOUTPRE:YZERO?": "-1",
            "WFMOUTPRE:XUNIT?": "s",
            "WFMOUTPRE:YUNIT?": "V",
            "CURVE?": "2,4,6",
        }
    )
    scope = TektronixTbs2204bDriver(
        "scope", make_config("tektronix_tbs2204b", channels=[1, 2]), resource_obj=resource
    )

    waveform = scope.read_waveform(1)

    np.testing.assert_allclose(waveform.time_s, [1.0, 1.5, 2.0])
    np.testing.assert_allclose(waveform.values, [-1.0, -0.5, 0.0])
    assert waveform.channel == 1
    assert (waveform.x_unit, waveform.y_unit) == ("s", "V")
    assert resource.writes[:4] == [
        "SELECT:CH1 ON",
        "DATA:SOURCE CH1",
        "DATA:START 1",
        "DATA:STOP 3",
    ]
    assert "WFMOUTPRE:ENCDG ASCII" in resource.writes


def test_scope_control_methods_emit_documented_commands() -> None:
    resource = FakeResource()
    scope = TektronixTbs2204bDriver(
        "scope", make_config("tektronix_tbs2204b", channels=[1]), resource_obj=resource
    )

    scope.set_vertical_scale(1, 0.25)
    scope.set_timebase(0.001)
    scope.configure_edge_trigger(1, level_v=0.4, slope="FALL")

    assert resource.writes == [
        "CH1:SCALE 0.25",
        "HOR:MAIN:SCALE 0.001",
        "TRIG:A:TYPE EDGE",
        "TRIG:A:EDGE:SOURCE CH1",
        "TRIG:A:EDGE:SLOPE FALL",
        "TRIG:A:LEVEL:CH1 0.4",
    ]


def test_registry_exposes_real_drivers_and_scope_sim_measurement() -> None:
    dmm_config = make_config("dmm_ut8805e")
    scope_config = make_config("tektronix_tbs2204b", channels=[1, 2, 3, 4])
    assert isinstance(create_instrument("dmm_vin", dmm_config, simulation=False), Ut8805EDriver)
    assert isinstance(
        create_instrument("scope", scope_config, simulation=False), TektronixTbs2204bDriver
    )

    simulated_scope = create_instrument("scope", scope_config, simulation=True)
    assert isinstance(simulated_scope, SimScope)
    simulated_scope.open()
    assert simulated_scope.identify().startswith("SIM,TEKTRONIX,TBS2204B")
    simulated_scope.write("MEAS:IMMED:SOURCE1 CH2")
    simulated_scope.write("MEAS:IMMED:TYPE PK2PK")
    assert simulated_scope.query("MEAS:IMMED:VALUE?") == "0.012000"


@pytest.mark.parametrize("driver_name", ["dmm_ut8805e", "dmm_keithley2100"])
def test_dmm_shared_api_reads_batch_and_restores_sample_count(driver_name: str) -> None:
    from hpat.drivers.dmm import VisaDmm

    dmm = create_instrument("dmm", make_config(driver_name), simulation=False)
    assert isinstance(dmm, VisaDmm)
    resource = FakeResource({"SAMP:COUN?": "1", "READ?": "1,2,3"})
    dmm = type(dmm)("dmm", dmm.config, resource_obj=resource)

    dmm.reset()
    dmm.set_mode("vdc")
    dmm.set_range("vdc", "AUTO")
    assert dmm.read_oneshot_avg(3) == 2
    assert dmm.read_avg() == 2
    assert resource.writes == [
        "*RST",
        'SENS:FUNC "VOLT:DC"',
        "SENS:VOLT:DC:RANG:AUTO ON",
        "SAMP:COUN 3",
        "SAMP:COUN 1",
    ]

    resource.responses["READ?"] = "1,NaN,3"
    with pytest.raises(InstrumentError, match="non-finite"):
        dmm.read_oneshot_avg(3)
    assert resource.writes[-2:] == ["SAMP:COUN 3", "SAMP:COUN 1"]


def test_ut8805e_frequency_range_and_current_terminal_guard() -> None:
    resource = FakeResource({"SENS:CURR:AC:TERM?": "SMALL"})
    dmm = Ut8805EDriver("dmm", make_config("dmm_ut8805e"), resource_obj=resource)

    dmm.set_range("freq", "20V")
    dmm.set_nplc("vdc", "slow")
    with pytest.raises(InstrumentError, match="BIG terminals"):
        dmm.set_range("iac", "2A")
    assert resource.writes == ["SENS:FREQ:VOLT:RANG 20V", "SENS:VOLT:DC:NPLC SLOW"]


@pytest.mark.parametrize("valid", [True, False])
def test_scope_screenshot_downloads_binary_png(tmp_path: Path, valid: bool) -> None:
    png = b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+X2ss"
        "AAAAASUVORK5CYII="
    )

    class ScreenshotResource(FakeResource):
        read_termination = "\n"

        def read_raw(self) -> bytes:
            assert self.queries == ["*OPC?"]
            assert self.read_termination is None
            assert self.writes[-1] == f"FILESYSTEM:READFILE {self.writes[-2].split(' ', 1)[1]}"
            return png + b"\n" if valid else png[:-12]

    resource = ScreenshotResource({"*OPC?": "1"})
    scope = TektronixTbs2204bDriver("scope", make_config("tektronix_tbs2204b"), resource)
    destination = tmp_path / "waveform.png"

    if valid:
        assert scope.save_screenshot(destination) == destination
        assert destination.read_bytes() == png
        with pytest.raises(InstrumentError, match="already exists"):
            scope.save_screenshot(destination)
    else:
        with pytest.raises(InstrumentError, match="incomplete PNG"):
            scope.save_screenshot(destination)
        assert not destination.exists()

    assert resource.queries == ["*OPC?"]
    assert resource.writes[0] == "SAVE:IMAGE:FILEFORMAT PNG"
    assert resource.writes[1].startswith('SAVE:IMAGE "USB0/')
    assert resource.read_termination == "\n"
