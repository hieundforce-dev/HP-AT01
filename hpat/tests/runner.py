"""CSV plan loading, test execution, and result aggregation."""

from __future__ import annotations

import csv
import math
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from statistics import fmean

from hpat.core.errors import PlanError
from hpat.tests.base import BaseTest, TestContext
from hpat.tests.registry import create_test

COMMON_COLUMNS = (
    "test_id",
    "test_item",
    "enabled",
    "repeat",
    "limit_min",
    "limit_max",
)
RESULT_COLUMNS = (
    "timestamp",
    "test_id",
    "test_item",
    "rail",
    "run_index",
    "condition",
    "measurement",
    "value",
    "expected",
    "unit",
    "limit_min",
    "limit_max",
    "pass_fail",
    "waveform",
    "notes",
)
SUMMARY_COLUMNS = (
    "test_id",
    "test_item",
    "rail",
    "n",
    "mean",
    "min",
    "max",
    "unit",
    "pass_fail",
)


@dataclass(frozen=True)
class PlanCase:
    """One validated, enabled plan row."""

    test_id: str
    test: BaseTest
    repeat: int
    parameters: Mapping[str, object]
    limit_min: float | None
    limit_max: float | None


def load_plan(plan_path: Path | str) -> list[PlanCase]:
    """Load and validate all enabled plan rows."""
    path = Path(plan_path)
    try:
        with path.open(encoding="utf-8-sig", newline="") as plan_file:
            reader = csv.DictReader(plan_file)
            headers = reader.fieldnames
            if not headers:
                raise PlanError(f"Plan is empty or has no CSV header: {path}")
            if len(headers) != len(set(headers)):
                raise PlanError(f"Plan contains duplicate column names: {path}")
            if any(not header.strip() for header in headers):
                raise PlanError(f"Plan contains an empty column name: {path}")

            missing_common = sorted(set(COMMON_COLUMNS) - set(headers))
            if missing_common:
                raise PlanError(f"Plan is missing required column(s): {', '.join(missing_common)}")

            cases: list[PlanCase] = []
            seen_ids: set[str] = set()
            for line_number, raw_row in enumerate(reader, start=2):
                if None in raw_row:
                    raise PlanError(f"Plan line {line_number} has more values than its header")
                row = {
                    key: (value or "").strip() for key, value in raw_row.items() if key is not None
                }
                test_id = row["test_id"]
                if not test_id:
                    raise PlanError(f"Plan line {line_number}: 'test_id' must not be empty")
                if test_id in seen_ids:
                    raise PlanError(f"Plan line {line_number}: duplicate test_id '{test_id}'")
                seen_ids.add(test_id)

                test_item = row["test_item"]
                if not test_item:
                    raise PlanError(f"Plan line {line_number}: 'test_item' must not be empty")
                test = create_test(test_item)
                missing_item = sorted(set(test.required_columns) - set(headers))
                if missing_item:
                    raise PlanError(
                        f"Plan is missing column(s) for {test_item}: {', '.join(missing_item)}"
                    )

                enabled = row["enabled"].lower()
                if enabled not in {"0", "1", "true", "false", "yes", "no"}:
                    raise PlanError(
                        f"Plan line {line_number}: 'enabled' must be 0/1, true/false, or yes/no"
                    )
                if enabled in {"0", "false", "no"}:
                    continue

                try:
                    repeat = int(row["repeat"])
                except ValueError as exc:
                    raise PlanError(
                        f"Plan line {line_number}: 'repeat' must be an integer"
                    ) from exc
                if repeat < 1:
                    raise PlanError(f"Plan line {line_number}: 'repeat' must be at least 1")
                limit_min = _parse_limit(row["limit_min"], "limit_min", line_number)
                limit_max = _parse_limit(row["limit_max"], "limit_max", line_number)
                if limit_min is not None and limit_max is not None and limit_min > limit_max:
                    raise PlanError(
                        f"Plan line {line_number}: 'limit_min' must not exceed 'limit_max'"
                    )
                try:
                    parameters = test.parse_case(row)
                except PlanError as exc:
                    raise PlanError(f"Plan line {line_number}: {exc}") from exc
                cases.append(PlanCase(test_id, test, repeat, parameters, limit_min, limit_max))

            if not cases:
                raise PlanError("Plan has no enabled test rows")
            return cases
    except PlanError:
        raise
    except (OSError, UnicodeError, csv.Error) as exc:
        raise PlanError(f"Cannot read plan '{path}': {exc}") from exc


def run_plan(
    plan_path: Path | str,
    results_dir: Path | str,
    context: TestContext,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    """Run an enabled CSV plan and write per-item results plus summary CSV."""
    return run_cases(load_plan(plan_path), results_dir, context)


def run_cases(
    cases: list[PlanCase],
    results_dir: Path | str,
    context: TestContext,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    """Run already-validated cases and write per-item results plus summary CSV."""
    output_dir = Path(results_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    results: list[dict[str, object]] = []
    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)

    for case in cases:
        for run_index in range(1, case.repeat + 1):
            measurement = case.test.measure(case.parameters, context)
            if not math.isfinite(measurement.value):
                raise PlanError(f"{case.test_id}: test item returned a non-finite measurement")
            limit_min = case.limit_min
            limit_max = case.limit_max
            passed = _within_limits(measurement.value, limit_min, limit_max) and (
                measurement.expected_value is None
                or measurement.value == measurement.expected_value
            )
            row: dict[str, object] = {
                "timestamp": datetime.now().isoformat(timespec="milliseconds"),
                "test_id": case.test_id,
                "test_item": case.test.item_name,
                "rail": measurement.rail,
                "run_index": run_index,
                "condition": measurement.condition,
                "measurement": measurement.measurement,
                "value": measurement.value,
                "expected": (
                    "" if measurement.expected_value is None else measurement.expected_value
                ),
                "unit": measurement.unit,
                "limit_min": "" if limit_min is None else limit_min,
                "limit_max": "" if limit_max is None else limit_max,
                "pass_fail": "PASS" if passed else "FAIL",
                "waveform": "",
                "notes": measurement.notes,
            }
            results.append(row)
            grouped[case.test.item_name].append(row)

    for item_name, rows in grouped.items():
        _write_csv(output_dir / f"{item_name}.csv", RESULT_COLUMNS, rows)

    summary = _summarize(results)
    _write_csv(output_dir / "summary.csv", SUMMARY_COLUMNS, summary)
    return results, summary


def _within_limits(
    value: float,
    limit_min: object,
    limit_max: object,
) -> bool:
    if limit_min is not None:
        minimum = float(limit_min)
        if value < minimum and not math.isclose(value, minimum, rel_tol=1e-6, abs_tol=1e-8):
            return False
    if limit_max is not None:
        maximum = float(limit_max)
        if value > maximum and not math.isclose(value, maximum, rel_tol=1e-6, abs_tol=1e-8):
            return False
    return True


def _parse_limit(value: str, column: str, line_number: int) -> float | None:
    if not value:
        return None
    try:
        limit = float(value)
    except ValueError as exc:
        raise PlanError(f"Plan line {line_number}: '{column}' must be a number or empty") from exc
    if not math.isfinite(limit):
        raise PlanError(f"Plan line {line_number}: '{column}' must be finite")
    return limit


def _summarize(results: list[dict[str, object]]) -> list[dict[str, object]]:
    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in results:
        grouped[str(row["test_id"])].append(row)

    summary: list[dict[str, object]] = []
    for rows in grouped.values():
        values = [float(row["value"]) for row in rows]
        summary.append(
            {
                "test_id": rows[0]["test_id"],
                "test_item": rows[0]["test_item"],
                "rail": rows[0]["rail"],
                "n": len(values),
                "mean": fmean(values),
                "min": min(values),
                "max": max(values),
                "unit": rows[0]["unit"],
                "pass_fail": (
                    "PASS" if all(row["pass_fail"] == "PASS" for row in rows) else "FAIL"
                ),
            }
        )
    return summary


def _write_csv(
    path: Path,
    columns: tuple[str, ...],
    rows: list[Mapping[str, object]],
) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=columns, extrasaction="raise")
        writer.writeheader()
        writer.writerows(rows)
