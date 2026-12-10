"""Apply and verify a setting by its DUT-defined name."""

from __future__ import annotations

from collections.abc import Mapping

from hpat.core.errors import PlanError
from hpat.dut.base import Dut
from hpat.tests.base import BaseTest, Measurement, TestContext


class DutSettingTest(BaseTest):
    """Check readback of a named DUT setting."""

    item_name = "dut_setting"
    required_columns = ("setting", "value")

    def parse_case(self, row: Mapping[str, str]) -> Mapping[str, object]:
        """Read the setting name and decimal value from the plan."""
        setting = row["setting"].strip()
        if not setting:
            raise PlanError("dut_setting: setting name is required")
        try:
            value = int(row["value"])
        except ValueError as exc:
            raise PlanError("dut_setting: value must be an integer") from exc
        return {"setting": setting, "value": value}

    def validate_dut(self, case: Mapping[str, object], dut: Dut | None) -> None:
        """Require a selected DUT and check its setting before startup."""
        if dut is None:
            raise PlanError("dut_setting requires --dut and --fixture")
        dut.validate_setting(str(case["setting"]), int(case["value"]))

    def measure_dut(self, case: Mapping[str, object], context: TestContext) -> Measurement:
        """Apply the named setting and read it back."""
        dut = context.dut
        if dut is None:
            raise PlanError("dut_setting requires a selected DUT")
        setting = str(case["setting"])
        value = int(case["value"])
        dut.write_setting(setting, value)
        return Measurement(
            value=float(dut.read_setting(setting)),
            expected_value=float(value),
            unit="code",
            measurement=setting,
        )
