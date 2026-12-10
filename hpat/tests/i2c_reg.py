"""I2C register write/readback test item."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Protocol, runtime_checkable

from hpat.core.errors import PlanError
from hpat.dut.base import Dut
from hpat.tests.base import BaseTest, Measurement, TestContext


@runtime_checkable
class I2cRegisterDevice(Protocol):
    """I2C register access exposed by real and simulated FT232H drivers."""

    def i2c_write(self, address: int, register: int, value: int) -> None: ...

    def i2c_read(self, address: int, register: int) -> int: ...


class I2cRegisterTest(BaseTest):
    """Write a byte to an I2C register and verify its readback."""

    item_name = "i2c_reg"
    required_columns = ("address", "register", "value", "expected")
    required_instruments = ("ft232h",)

    def parse_case(self, row: Mapping[str, str]) -> Mapping[str, object]:
        return {
            "address": _parse_byte_field(row["address"], "address", 0x7F),
            "register": _parse_byte_field(row["register"], "register", 0xFF),
            "value": _parse_byte_field(row["value"], "value", 0xFF),
            "expected": _parse_byte_field(row["expected"], "expected", 0xFF),
        }

    def validate_dut(self, case: Mapping[str, object], dut: Dut | None) -> None:
        """Reject unchecked raw register writes when a DUT is selected."""
        if dut is not None:
            raise PlanError("i2c_reg uses raw addresses; use dut_setting with a selected DUT")

    def measure_dut(self, case: Mapping[str, object], context: TestContext) -> Measurement:
        instrument = context.instruments.get("ft232h")
        if not isinstance(instrument, I2cRegisterDevice):
            raise PlanError("i2c_reg: required instrument 'ft232h' is not available")

        address = int(case["address"])
        register = int(case["register"])
        value = int(case["value"])
        expected = int(case["expected"])

        instrument.i2c_write(address, register, value)
        actual = instrument.i2c_read(address, register)
        return Measurement(
            value=float(actual),
            expected_value=float(expected),
            unit="byte",
            measurement="i2c_register_readback",
            condition=(f"address=0x{address:02X};register=0x{register:02X};write=0x{value:02X}"),
        )


def _parse_byte_field(value: str, field: str, maximum: int) -> int:
    try:
        parsed = int(value, 0) if value.lower().startswith(("0x", "0o", "0b")) else int(value)
    except ValueError as exc:
        raise PlanError(f"i2c_reg: '{field}' must be an integer") from exc
    if not 0 <= parsed <= maximum:
        width = 7 if maximum == 0x7F else 8
        raise PlanError(f"i2c_reg: '{field}' must fit in {width} bits")
    return parsed
