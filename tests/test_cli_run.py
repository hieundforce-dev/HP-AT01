"""Tests for plan execution commands."""

from __future__ import annotations

import csv
from pathlib import Path

import pytest
from hpat.cli import app
from typer.testing import CliRunner

runner = CliRunner()

VALID_CONFIG = """
instruments:
  psu: {driver: gwinstek_gpd3303s, resource: "ASRL3::INSTR"}
  eload: {driver: prodigit_3315g, resource: "GPIB0::5::INSTR"}
  scope: {driver: tektronix_tbs2204b, resource: "USB0::0x0699::0x0000::C000000::INSTR"}
  ft232h: {driver: ft232h, resource: "FT232H-A"}
safety:
  max_voltage_v: 12.0
  max_current_a: 20.0
"""


def prepare(tmp_path: Path, monkeypatch, config_text: str = VALID_CONFIG) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "plan.csv").write_text(
        "test_id,test_item,enabled,repeat,value,unit,limit_min,limit_max\n"
        "DUMMY_1,dummy,1,2,1.25,V,1.0,1.5\n",
        encoding="utf-8",
    )
    (tmp_path / "instruments.yaml").write_text(config_text, encoding="utf-8")


def test_run_executes_plan_and_creates_result_files(tmp_path: Path, monkeypatch) -> None:
    prepare(tmp_path, monkeypatch)

    result = runner.invoke(
        app,
        ["run", "plan.csv", "--config", "instruments.yaml", "--dut-sn", "SN123"],
    )

    assert result.exit_code == 0
    assert "2 PASS / 0 FAIL" in result.output
    assert "Run folder:" in result.output
    runs = list((tmp_path / "runs").iterdir())
    assert len(runs) == 1
    assert runs[0].name.endswith("_plan_SN123")
    assert (runs[0] / "results").is_dir()
    assert (runs[0] / "results" / "dummy.csv").is_file()
    assert (runs[0] / "results" / "summary.csv").is_file()
    assert (runs[0] / "logs" / "run.log").is_file()


def test_run_reports_config_error(tmp_path: Path, monkeypatch) -> None:
    prepare(tmp_path, monkeypatch, VALID_CONFIG.replace("  ft232h:", "  ft232x:"))

    result = runner.invoke(app, ["run", "plan.csv", "--config", "instruments.yaml"])

    assert result.exit_code == 1
    assert "unknown instrument roles: ft232x" in result.output


def test_validate_reports_case_and_measurement_count(tmp_path: Path, monkeypatch) -> None:
    prepare(tmp_path, monkeypatch)

    result = runner.invoke(app, ["validate", "plan.csv"])

    assert result.exit_code == 0
    assert "1 case(s), 2 measurement(s)" in result.output
    assert not (tmp_path / "runs").exists()


def test_sim_runs_dummy_without_hardware(tmp_path: Path, monkeypatch) -> None:
    prepare(tmp_path, monkeypatch)

    result = runner.invoke(
        app,
        ["sim", "plan.csv", "--config", "instruments.yaml", "--dut-sn", "SIM123"],
    )

    assert result.exit_code == 0
    assert "2 PASS / 0 FAIL" in result.output


def test_run_returns_failure_when_limit_is_violated(tmp_path: Path, monkeypatch) -> None:
    prepare(tmp_path, monkeypatch)
    plan = tmp_path / "plan.csv"
    plan.write_text(
        plan.read_text(encoding="utf-8").replace("1.0,1.5", "1.3,1.5"),
        encoding="utf-8",
    )

    result = runner.invoke(app, ["run", "plan.csv", "--config", "instruments.yaml"])

    assert result.exit_code == 1
    assert "0 PASS / 2 FAIL" in result.output


@pytest.mark.parametrize(
    ("expected", "exit_code", "result_text"),
    [
        ("0xAB", 0, "2 PASS / 0 FAIL"),
        ("0xAA", 1, "0 PASS / 2 FAIL"),
    ],
)
def test_sim_i2c_register_readback_passes_or_fails(
    tmp_path: Path,
    monkeypatch,
    expected: str,
    exit_code: int,
    result_text: str,
) -> None:
    prepare(tmp_path, monkeypatch)
    (tmp_path / "plan.csv").write_text(
        "test_id,test_item,enabled,repeat,address,register,value,expected,limit_min,limit_max\n"
        f"I2C_1,i2c_reg,1,2,0x50,0x10,0xAB,{expected},,\n",
        encoding="utf-8",
    )

    result = runner.invoke(app, ["sim", "plan.csv", "--config", "instruments.yaml"])

    assert result.exit_code == exit_code
    assert result_text in result.output
    output_folder = next((tmp_path / "runs").iterdir())
    with (output_folder / "results" / "i2c_reg.csv").open(
        encoding="utf-8-sig", newline=""
    ) as result_file:
        rows = list(csv.DictReader(result_file))
    assert len(rows) == 2
    assert rows[0]["expected"] == ("171.0" if expected == "0xAB" else "170.0")
    assert {row["pass_fail"] for row in rows} == {"PASS" if expected == "0xAB" else "FAIL"}


def test_sim_runs_named_dut_setting_and_rejects_it_on_real_bench(tmp_path, monkeypatch) -> None:
    prepare(tmp_path, monkeypatch)
    (tmp_path / "plan.csv").write_text(
        "test_id,test_item,enabled,repeat,setting,value,limit_min,limit_max\nMODE_1,dut_setting,1,2,MODE,2,,\n",
        encoding="utf-8",
    )
    (tmp_path / "fixture.yaml").write_text(
        "psu_channels: {VIN: 1}\ngpio_pins: {EN: 0}\n", encoding="utf-8"
    )
    args = [
        "plan.csv",
        "--config",
        "instruments.yaml",
        "--dut",
        "demo_pmic:v1",
        "--fixture",
        "fixture.yaml",
    ]

    rejected = runner.invoke(app, ["run", *args])
    assert rejected.exit_code == 1
    assert "only in simulation" in rejected.output

    result = runner.invoke(app, ["sim", *args])
    assert result.exit_code == 0, result.output
    assert "2 PASS / 0 FAIL" in result.output
    run_folder = next((tmp_path / "runs").iterdir())
    log = (run_folder / "logs" / "run.log").read_text(encoding="utf-8")
    assert log.count("DUT shutdown complete") == 2
    assert (run_folder / "fixture.json").is_file()
