"""Tests for the Keithley Model 2100 DMM driver."""

from __future__ import annotations

import pytest

from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.dmm_keithley2100 import Keithley2100Driver
from hpat.drivers.registry import create_instrument
from hpat.drivers.sim.instruments import SimKeithley2100


class FakeResource:
    def __init__(self, responses: dict[str, str] | None = None) -> None:
        self.responses = responses or {}
        self.queries: list[str] = []
        self.writes: list[str] = []

    def query(self, command: str) -> str:
        self.queries.append(command)
        return self.responses.get(command, "0")

    def write(self, command: str) -> None:
        self.writes.append(command)

    def close(self) -> None:
        pass


def make_config(driver: str = "dmm_keithley2100", **options: object) -> InstrumentConfig:
    return InstrumentConfig(driver=driver, resource="FAKE::INSTR", options=options)


def test_one_shot_voltage_and_current_measurements_use_documented_commands() -> None:
    resource = FakeResource(
        {
            "MEAS:VOLT:DC? AUTO,DEF": "12.345\n",
            "MEAS:CURR:DC? AUTO,DEF": "0.456\n",
            "MEAS:VOLT:AC? MAX,MIN": "1.25\n",
        }
    )
    dmm = Keithley2100Driver("dmm_iout", make_config(), resource_obj=resource)

    assert dmm.measure_voltage_dc() == pytest.approx(12.345)
    assert dmm.measure_current_dc() == pytest.approx(0.456)
    assert dmm.measure_voltage_ac("MAX", "MIN") == pytest.approx(1.25)
    assert resource.queries == [
        "MEAS:VOLT:DC? AUTO,DEF",
        "MEAS:CURR:DC? AUTO,DEF",
        "MEAS:VOLT:AC? MAX,MIN",
    ]


def test_supports_other_documented_measurement_functions() -> None:
    resource = FakeResource(
        {
            "MEAS:RES? AUTO,DEF": "1000",
            "MEAS:FRES? AUTO,DEF": "1001",
            "MEAS:FREQ? AUTO,DEF": "100000",
            "MEAS:PER? AUTO,DEF": "0.00001",
            "MEAS:TEMP?": "25",
            "MEAS:CONT?": "0.2",
            "MEAS:DIOD?": "0.7",
            "SYST:ERR?": '0,"No error"',
        }
    )
    dmm = Keithley2100Driver("dmm_iout", make_config(), resource_obj=resource)

    assert dmm.measure_resistance() == pytest.approx(1000)
    assert dmm.measure_four_wire_resistance() == pytest.approx(1001)
    assert dmm.measure_frequency() == pytest.approx(100000)
    assert dmm.measure_period() == pytest.approx(0.00001)
    assert dmm.measure_temperature() == pytest.approx(25)
    assert dmm.measure_continuity() == pytest.approx(0.2)
    assert dmm.measure_diode() == pytest.approx(0.7)
    assert dmm.read_error() == '0,"No error"'


def test_rejects_undocumented_measurement_selectors() -> None:
    dmm = Keithley2100Driver("dmm_iout", make_config(), resource_obj=FakeResource())

    with pytest.raises(InstrumentError, match="measurement range must be one of"):
        dmm.measure_voltage_dc("10V")
    with pytest.raises(InstrumentError, match="resolution must be one of"):
        dmm.measure_voltage_dc(resolution="HIGH")


def test_shunt_current_uses_configured_resistance_and_validates_it() -> None:
    resource = FakeResource({"MEAS:VOLT:DC? AUTO,DEF": "0.025"})
    dmm = Keithley2100Driver(
        "dmm_iout",
        make_config(shunt_ohm=0.01),
        resource_obj=resource,
    )

    assert dmm.measure_current_from_shunt_dc() == pytest.approx(2.5)
    assert dmm.measure_current_from_shunt_dc(shunt_ohm=0.005) == pytest.approx(5.0)

    no_shunt = Keithley2100Driver("dmm_iout", make_config(), resource_obj=FakeResource())
    with pytest.raises(InstrumentError, match="shunt resistance"):
        no_shunt.measure_current_from_shunt_dc()


def test_registry_selects_real_and_simulated_keithley_drivers() -> None:
    config = make_config()
    assert isinstance(
        create_instrument("dmm_iout", config, simulation=False),
        Keithley2100Driver,
    )
    assert isinstance(
        create_instrument("dmm_iout", config, simulation=True),
        SimKeithley2100,
    )
