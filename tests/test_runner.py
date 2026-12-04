"""Tests for CSV test plans, plugin execution, and result aggregation."""

from __future__ import annotations

import csv
from pathlib import Path

import pytest
from hpat.core.errors import PlanError
from hpat.tests.base import TestContext as PluginContext
from hpat.tests.runner import load_plan, run_plan

PLAN_HEADER = "test_id,test_item,enabled,repeat,value,unit,limit_min,limit_max\n"


def write_plan(tmp_path: Path, content: str) -> Path:
    plan = tmp_path / "plan.csv"
    plan.write_text(content, encoding="utf-8")
    return plan


def test_dummy_plan_repeats_three_cases_and_aggregates_summary(tmp_path: Path) -> None:
    plan = write_plan(
        tmp_path,
        PLAN_HEADER
        + "CASE_1,dummy,1,2,1.0,V,0.5,1.5\n"
        + "CASE_2,dummy,1,2,2.0,V,1.5,2.5\n"
        + "CASE_3,dummy,1,2,3.0,V,2.5,3.5\n",
    )

    results, summary = run_plan(plan, tmp_path / "results", PluginContext(True, {}))

    assert len(results) == 6
    assert len(summary) == 3
    assert [row["n"] for row in summary] == [2, 2, 2]
    assert [row["mean"] for row in summary] == [1.0, 2.0, 3.0]
    assert [row["min"] for row in summary] == [1.0, 2.0, 3.0]
    assert [row["max"] for row in summary] == [1.0, 2.0, 3.0]
    assert all(row["pass_fail"] == "PASS" for row in results)

    assert (tmp_path / "results" / "dummy.csv").read_bytes().startswith(b"\xef\xbb\xbf")
    with (tmp_path / "results" / "dummy.csv").open(encoding="utf-8-sig", newline="") as result_file:
        assert len(list(csv.DictReader(result_file))) == 6
    with (tmp_path / "results" / "summary.csv").open(
        encoding="utf-8-sig", newline=""
    ) as summary_file:
        saved_summary = list(csv.DictReader(summary_file))
    assert [float(row["mean"]) for row in saved_summary] == [1.0, 2.0, 3.0]


def test_dummy_limits_produce_fail_and_reject_invalid_bounds(tmp_path: Path) -> None:
    plan = write_plan(
        tmp_path,
        PLAN_HEADER + "CASE_FAIL,dummy,1,1,2.0,V,0.0,1.0\n",
    )
    results, summary = run_plan(plan, tmp_path / "results", PluginContext(False, {}))
    assert results[0]["pass_fail"] == "FAIL"
    assert summary[0]["pass_fail"] == "FAIL"

    bad_plan = write_plan(
        tmp_path,
        PLAN_HEADER + "CASE_BAD,dummy,1,1,2.0,V,3.0,1.0\n",
    )
    with pytest.raises(PlanError, match="limit_min.*must not exceed"):
        load_plan(bad_plan)


@pytest.mark.parametrize(
    ("row", "error"),
    [
        ("CASE,dummy,1,0,1.0,V,,\n", "'repeat' must be at least 1"),
        ("CASE,missing,1,1,1.0,V,,\n", "Unknown test_item"),
        ("CASE,dummy,1,1,nan,V,,\n", "'value' must be finite"),
        ("CASE,dummy,1,1,1.0,,,\n", "'unit' must not be empty"),
    ],
)
def test_plan_validation_reports_bad_rows(tmp_path: Path, row: str, error: str) -> None:
    plan = write_plan(tmp_path, PLAN_HEADER + row)
    with pytest.raises(PlanError, match=error):
        load_plan(plan)


def test_plan_skips_disabled_rows_but_requires_enabled_case(tmp_path: Path) -> None:
    disabled_plan = write_plan(
        tmp_path,
        PLAN_HEADER + "CASE_DISABLED,dummy,0,1,1.0,V,,\n",
    )
    with pytest.raises(PlanError, match="no enabled test rows"):
        load_plan(disabled_plan)
