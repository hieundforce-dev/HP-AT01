"""Deterministic test item for exercising the runner without hardware."""

from __future__ import annotations

import math
from collections.abc import Mapping

from hpat.core.errors import PlanError
from hpat.tests.base import BaseTest, Measurement, TestContext


class DummyTest(BaseTest):
    """Return a configured numeric value and evaluate its optional limits."""

    item_name = "dummy"
    required_columns = ("value", "unit")

    def parse_case(self, row: Mapping[str, str]) -> Mapping[str, object]:
        try:
            value = float(row["value"])
        except (KeyError, ValueError) as exc:
            raise PlanError("dummy: 'value' must be a number") from exc
        if not math.isfinite(value):
            raise PlanError("dummy: 'value' must be finite")

        unit = row["unit"].strip()
        if not unit:
            raise PlanError("dummy: 'unit' must not be empty")

        return {"value": value, "unit": unit}

    def measure_dut(self, case: Mapping[str, object], context: TestContext) -> Measurement:
        del context
        value = case["value"]
        unit = case["unit"]
        return Measurement(
            value=float(value),
            unit=str(unit),
            measurement="dummy_value",
            condition=f"value={value}",
        )
