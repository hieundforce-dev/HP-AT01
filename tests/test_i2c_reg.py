"""Tests for I2C register write/readback test item."""

from __future__ import annotations

import pytest
from hpat.core.config import InstrumentConfig
from hpat.core.errors import PlanError
from hpat.drivers.sim.instruments import SimFt232h
from hpat.tests.base import TestContext as PluginContext
from hpat.tests.i2c_reg import I2cRegisterTest


def make_test_context() -> tuple[PluginContext, SimFt232h]:
    config = InstrumentConfig(driver="ft232h", resource="SIM::FT232H")
    ft232h = SimFt232h("ft232h", config)
    ft232h.open()
    context = PluginContext(simulation=True, instruments={"ft232h": ft232h})
    return context, ft232h


def test_i2c_register_case_writes_and_verifies_readback() -> None:
    plugin = I2cRegisterTest()
    context, _ = make_test_context()
    case = plugin.parse_case(
        {"address": "0x50", "register": "0x10", "value": "0xAB", "expected": "0xAB"}
    )

    measurement = plugin.measure(case, context)

    assert measurement.value == 0xAB
    assert measurement.expected_value == 0xAB
    assert measurement.condition == "address=0x50;register=0x10;write=0xAB"


def test_simulated_i2c_register_map_isolated_by_slave_address() -> None:
    _, ft232h = make_test_context()

    ft232h.i2c_write(0x50, 0x10, 0xAB)
    ft232h.i2c_write(0x51, 0x10, 0xCD)

    assert ft232h.i2c_read(0x50, 0x10) == 0xAB
    assert ft232h.i2c_read(0x51, 0x10) == 0xCD


@pytest.mark.parametrize(
    ("field", "value", "error"),
    [
        ("address", "0x80", "address.*7 bits"),
        ("register", "256", "register.*8 bits"),
        ("value", "-1", "value.*8 bits"),
        ("expected", "oops", "expected.*integer"),
    ],
)
def test_i2c_register_case_rejects_invalid_fields(field: str, value: str, error: str) -> None:
    row = {"address": "0x50", "register": "0x10", "value": "0xAB", "expected": "0xAB"}
    row[field] = value

    with pytest.raises(PlanError, match=error):
        I2cRegisterTest().parse_case(row)
