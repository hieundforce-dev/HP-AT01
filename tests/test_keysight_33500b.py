"""Tests for the Keysight 33500B waveform generator driver."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest
from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.keysight_33500b import Keysight33500BDriver
from hpat.drivers.registry import create_instrument


class FakeResource:
    def __init__(self, responses: dict[str, str | list[str]] | None = None) -> None:
        self.responses = responses or {}
        self.writes: list[str] = []
        self.queries: list[str] = []
        self.binary_writes: list[tuple[str, np.ndarray, str, bool]] = []

    def write(self, command: str) -> None:
        self.writes.append(command)

    def query(self, command: str) -> str:
        self.queries.append(command)
        response = self.responses.get(command, "0")
        if isinstance(response, list):
            if len(response) > 1:
                return response.pop(0)
            return response[0]
        return response

    def write_binary_values(
        self,
        command: str,
        values: np.ndarray,
        *,
        datatype: str,
        is_big_endian: bool,
    ) -> None:
        self.binary_writes.append((command, values.copy(), datatype, is_big_endian))

    def close(self) -> None:
        pass


def make_config(**options: object) -> InstrumentConfig:
    return InstrumentConfig(
        driver="keysight_33500b",
        resource="FAKE::INSTR",
        options=options,
    )


def test_standard_waveform_configuration_and_queries() -> None:
    resource = FakeResource(
        {
            "*OPT?": "MYOPT",
            "SOUR2:FREQ?": "1250",
            "OUTP2?": "1",
            "*TST?": "0",
            "*OPC?": "1",
            "SYST:ERR?": '0,"No error"',
        }
    )
    generator = Keysight33500BDriver(
        "awg",
        make_config(channels=[1, 2], channel=2),
        resource_obj=resource,
    )

    assert generator.get_options() == "MYOPT"
    generator.set_function("SIN")
    generator.set_frequency(1250)
    assert generator.get_frequency() == 1250
    generator.set_voltage_amplitude(3.5, "VPP")
    generator.set_voltage_offset(0.25)
    generator.set_output_load("INF")
    generator.set_output(True)
    assert generator.get_output()
    assert generator.self_test()
    generator.wait_for_operation_complete()
    assert generator.check_errors() == []

    assert resource.writes == [
        "SOUR2:FUNC SIN",
        "SOUR2:FREQ 1250",
        "SOUR2:VOLT:UNIT VPP",
        "SOUR2:VOLT 3.5",
        "SOUR2:VOLT:OFFS 0.25",
        "OUTP2:LOAD INF",
        "OUTP2 1",
    ]
    assert resource.queries == [
        "*OPT?",
        "SOUR2:FREQ?",
        "OUTP2?",
        "*TST?",
        "*OPC?",
        "SYST:ERR?",
    ]


def test_arb_ascii_and_binary_downloads_with_attribute_queries() -> None:
    resource = FakeResource(
        {
            "SOUR1:DATA:ATTR:AVER? MYWAVE": "0",
            "SOUR1:DATA:ATTR:CFAC? MYWAVE": "1.414",
            "SOUR1:DATA:ATTR:POIN? MYWAVE": "8",
            "SOUR1:DATA:ATTR:PTP? MYWAVE": "2",
        }
    )
    generator = Keysight33500BDriver("awg", make_config(), resource_obj=resource)
    samples = [-1, -0.5, 0, 0.5, 1, 0.5, 0, -0.5]

    generator.download_arb("MYWAVE", samples)
    generator.download_arb("MYWAVE", samples, binary=True)
    attributes = generator.get_arb_attributes("MYWAVE")

    assert resource.writes == [
        "SOUR1:DATA:ARB MYWAVE,-1,-0.5,0,0.5,1,0.5,0,-0.5",
        "FORM:BORD NORM",
    ]
    assert resource.binary_writes[0][0] == "SOUR1:DATA:ARB MYWAVE,"
    assert resource.binary_writes[0][1].dtype == np.float32
    np.testing.assert_allclose(resource.binary_writes[0][1], samples)
    assert resource.binary_writes[0][2:] == ("f", True)
    assert attributes.points == 8
    assert attributes.peak_to_peak == pytest.approx(2)


def test_csv_configuration_uses_inferred_rate_and_leaves_output_off(
    tmp_path: Path,
) -> None:
    csv_path = tmp_path / "wave.csv"
    csv_path.write_text(
        "time,value\n"
        "0,-1\n"
        "0.000001,-0.5\n"
        "0.000002,0\n"
        "0.000003,0.5\n"
        "0.000004,1\n"
        "0.000005,0.5\n"
        "0.000006,0\n"
        "0.000007,-0.5\n"
    )
    resource = FakeResource()
    generator = Keysight33500BDriver(
        "awg",
        make_config(max_output_voltage_v=5.0),
        resource_obj=resource,
    )

    generator.configure_arb_from_csv(
        csv_path,
        "CSVWAVE",
        amplitude_vpp=2,
        offset_v=0,
        load_ohms="INF",
    )

    assert resource.writes == [
        "OUTP1 0",
        "SOUR1:DATA:ARB CSVWAVE,-1,-0.5,0,0.5,1,0.5,0,-0.5",
        "SOUR1:FUNC:ARB CSVWAVE",
        "SOUR1:FUNC ARB",
        "SOUR1:FUNC:ARB:ADV SRAT",
        "SOUR1:FUNC:ARB:SRAT 1000000",
        "SOUR1:VOLT:UNIT VPP",
        "SOUR1:VOLT 2",
        "SOUR1:VOLT:OFFS 0",
        "OUTP1:LOAD INF",
    ]


def test_trigger_burst_sweep_list_and_arb_management_commands() -> None:
    resource = FakeResource(
        {
            "SOUR1:DATA:VOL:CAT?": '"WAVE1","SEQ1"',
            "SOUR1:DATA:ATTR:POIN? WAVE1": "8",
        }
    )
    generator = Keysight33500BDriver("awg", make_config(), resource_obj=resource)

    generator.set_trigger_source("BUS")
    generator.set_trigger_slope("POS")
    generator.trigger()
    generator.set_burst(True, cycles=3, mode="TRIG", period_s=0.02)
    generator.set_sweep(
        True,
        start_hz=50,
        stop_hz=5000,
        spacing="LIN",
        duration_s=1,
    )
    generator.set_frequency_list([100, 1000, 5000], dwell_s=0.005)
    generator.set_pulse_parameters(
        width_s=5e-6,
        duty_cycle_percent=20,
        leading_transition_s=20e-9,
        trailing_transition_s=30e-9,
    )
    generator.set_arb_advance("SRAT")
    generator.set_arb_filter("STEP")
    generator.set_arb_sample_rate(1e6)
    generator.set_arb_frequency(1000)
    generator.set_arb_period(0.001)
    assert generator.get_arb_points("WAVE1") == 8
    assert generator.list_volatile_arbs() == ["WAVE1", "SEQ1"]
    generator.clear_volatile_arbs()
    generator.save_arb("INT:\\WAVE1.arb")
    generator.load_arb("INT:\\WAVE1.arb")

    assert resource.writes == [
        "TRIG1:SOUR BUS",
        "TRIG1:SLOP POS",
        "*TRG",
        "SOUR1:BURS:MODE TRIG",
        "SOUR1:BURS:NCYC 3",
        "SOUR1:BURS:INT:PER 0.02",
        "SOUR1:BURS:STAT 1",
        "SOUR1:FREQ:STAR 50",
        "SOUR1:FREQ:STOP 5000",
        "SOUR1:SWE:SPAC LIN",
        "SOUR1:SWE:TIME 1",
        "SOUR1:SWE:STAT 1",
        "SOUR1:LIST:FREQ 100,1000,5000",
        "SOUR1:LIST:DWEL 0.005",
        "SOUR1:FUNC:PULS:WIDT 5e-06",
        "SOUR1:FUNC:PULS:DCYC 20",
        "SOUR1:FUNC:PULS:TRAN:LEAD 2e-08",
        "SOUR1:FUNC:PULS:TRAN:TRA 3e-08",
        "SOUR1:FUNC:ARB:ADV SRAT",
        "SOUR1:FUNC:ARB:FILT STEP",
        "SOUR1:FUNC:ARB:SRAT 1000000",
        "SOUR1:FUNC:ARB:FREQ 1000",
        "SOUR1:FUNC:ARB:PER 0.001",
        "SOUR1:DATA:VOL:CLE",
        'MMEM:STOR:DATA1 "INT:\\WAVE1.arb"',
        'MMEM:LOAD:DATA1 "INT:\\WAVE1.arb"',
    ]


def test_safety_and_validation_failures_are_explicit() -> None:
    resource = FakeResource(
        {"SYST:ERR?": ['-222,"Settings conflict"', '0,"No error"']}
    )
    generator = Keysight33500BDriver(
        "awg",
        make_config(channels=[1], arbitrary_waveform=False),
        resource_obj=resource,
    )

    with pytest.raises(InstrumentError, match="arbitrary waveform capability"):
        generator.download_arb("WAVE", [-1, -0.5, 0, 0.5, 1, 0.5, 0, -0.5])
    with pytest.raises(InstrumentError, match="configured limit"):
        generator.validate_output_safety(18, 2, "INF")
    with pytest.raises(InstrumentError, match="-222"):
        generator.check_errors()


def test_registry_returns_real_keysight_driver() -> None:
    generator = create_instrument(
        "awg",
        make_config(),
        simulation=False,
    )

    assert isinstance(generator, Keysight33500BDriver)
