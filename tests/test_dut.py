"""Fault injection for a partially started DUT."""

import pytest
from hpat.core.config import BenchConfig, InstrumentConfig, SafetyConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.sim.instruments import SimFt232h, SimPsu
from hpat.dut.demo_pmic.device import DemoPmic
from hpat.dut.fixture import FixtureConfig
from hpat.tests.base import TestContext as Context
from hpat.tests.dut_setting import DutSettingTest


def test_partial_startup_releases_psu_and_gpio(monkeypatch) -> None:
    configs = {role: InstrumentConfig(driver=role) for role in ("psu", "eload", "scope", "ft232h")}
    bench = BenchConfig(
        simulation=True,
        instruments=configs,
        safety=SafetyConfig(max_voltage_v=5, max_current_a=1),
    )
    psu = SimPsu("psu", configs["psu"])
    bridge = SimFt232h("ft232h", configs["ft232h"])
    instruments = {"psu": psu, "ft232h": bridge}
    fixture = FixtureConfig(psu_channels={"VIN": 1}, gpio_pins={"EN": 0})
    dut = DemoPmic(instruments, bench, fixture)

    def fail_write(*args: object) -> None:
        assert psu.output[1]
        raise InstrumentError("I2C unavailable")

    monkeypatch.setattr(bridge, "i2c_write", fail_write)
    with pytest.raises(InstrumentError, match="I2C unavailable"):
        DutSettingTest().measure({"setting": "MODE", "value": 1}, Context(True, instruments, dut))

    assert psu.commands == ["OUT0", "ISET1:0.100", "VSET1:3.300", "OUT1", "OUT0"]
    assert not any(psu.output.values())
    assert not bridge.read_gpio(0)
