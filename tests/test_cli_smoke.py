"""Smoke tests for the CLI skeleton (T01)."""

from __future__ import annotations

from hpat import __version__
from hpat.cli import app
from typer.testing import CliRunner

runner = CliRunner()


def test_help_lists_all_commands() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    for command in ("run", "sim", "validate", "list-tests", "bench-check"):
        assert command in result.output


def test_version_option() -> None:
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert __version__ in result.output


def test_list_tests_lists_dummy_plugin_and_schema() -> None:
    result = runner.invoke(app, ["list-tests"])
    assert result.exit_code == 0
    assert "dummy" in result.output
    assert "value, unit" in result.output
    assert "i2c_reg" in result.output
    assert "ft232h" in result.output
