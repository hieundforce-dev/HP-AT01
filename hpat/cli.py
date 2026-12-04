"""Command line interface for HP-AT01.

Commands are registered here; the heavy lifting lives in ``hpat.core`` and
``hpat.tests``.
"""

from __future__ import annotations

from contextlib import ExitStack
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from hpat import __version__
from hpat.core.bench import check_bench
from hpat.core.config import load_config
from hpat.core.errors import HpatError
from hpat.core.logging_setup import setup_logging
from hpat.core.runfolder import create_run_folder
from hpat.drivers.base import Instrument
from hpat.drivers.registry import create_instrument
from hpat.tests.base import TestContext
from hpat.tests.registry import list_tests as registered_tests
from hpat.tests.runner import load_plan, run_cases

app = typer.Typer(
    name="hpat",
    help="HP-AT01 - PMIC automated test software.",
    no_args_is_help=True,
    add_completion=False,
)

_CONFIG_OPTION = typer.Option(
    Path("config/instruments.yaml"),
    "--config",
    "-c",
    help="Path to the instrument configuration file.",
)
_DUT_OPTION = typer.Option(
    "NA",
    "--dut-sn",
    help="DUT serial number (used in the run folder name).",
)
_VERBOSE_OPTION = typer.Option(
    False,
    "--verbose",
    "-v",
    help="Enable DEBUG logging (raw SCPI TX/RX).",
)


def _show_results(
    results: list[dict[str, object]],
    summary: list[dict[str, object]],
    run_root: Path,
) -> None:
    result_table = Table(title="Test results")
    for column in ("#", "Test ID", "Test item", "Run", "Value", "Expected", "Unit", "Status"):
        result_table.add_column(column)
    for index, row in enumerate(results, start=1):
        result_table.add_row(
            str(index),
            str(row["test_id"]),
            str(row["test_item"]),
            str(row["run_index"]),
            str(row["value"]),
            str(row["expected"]),
            str(row["unit"]),
            str(row["pass_fail"]),
        )
    Console(width=110).print(result_table)

    summary_table = Table(title="Summary")
    for column in ("Test ID", "Test item", "N", "Mean", "Min", "Max", "Unit", "Status"):
        summary_table.add_column(column)
    for row in summary:
        summary_table.add_row(
            str(row["test_id"]),
            str(row["test_item"]),
            str(row["n"]),
            str(row["mean"]),
            str(row["min"]),
            str(row["max"]),
            str(row["unit"]),
            str(row["pass_fail"]),
        )
    Console(width=110).print(summary_table)

    passed = sum(row["pass_fail"] == "PASS" for row in results)
    failed = len(results) - passed
    typer.echo(f"Result: {passed} PASS / {failed} FAIL")
    typer.echo(f"Output: {run_root}")
    if failed:
        raise typer.Exit(code=1)


def _execute_plan(
    plan: Path,
    config: Path,
    dut_sn: str,
    verbose: bool,
    simulation: bool | None,
) -> None:
    try:
        bench = load_config(config)
        cases = load_plan(plan)
        run_dir = create_run_folder(Path("runs"), plan, dut_sn)
        logger = setup_logging(run_dir.log_file, verbose)
        is_simulation = bench.simulation if simulation is None else simulation
        logger.info(
            "start run plan=%s dut=%s simulation=%s",
            plan.name,
            dut_sn,
            is_simulation,
        )
        instruments: dict[str, Instrument] = {}
        with ExitStack() as stack:
            required_roles = sorted(
                {role for case in cases for role in case.test.required_instruments}
            )
            for role in required_roles:
                instrument = create_instrument(role, bench.instrument(role), is_simulation)
                stack.callback(instrument.close)
                instrument.open()
                instruments[role] = instrument
            results, summary = run_cases(
                cases,
                run_dir.results,
                TestContext(simulation=is_simulation, instruments=instruments),
            )
    except HpatError as exc:
        typer.secho(f"Error: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc

    typer.echo(f"Run folder: {run_dir.root}")
    _show_results(results, summary, run_dir.root)


@app.command()
def run(
    plan: Path = typer.Argument(
        ...,
        exists=True,
        dir_okay=False,
        help="Test plan CSV file.",
    ),
    config: Path = _CONFIG_OPTION,
    dut_sn: str = _DUT_OPTION,
    verbose: bool = _VERBOSE_OPTION,
) -> None:
    """Run a test plan on the real bench."""
    _execute_plan(plan, config, dut_sn, verbose, simulation=None)


@app.command()
def sim(
    plan: Path = typer.Argument(
        ...,
        exists=True,
        dir_okay=False,
        help="Test plan CSV file.",
    ),
    config: Path = _CONFIG_OPTION,
    dut_sn: str = _DUT_OPTION,
    verbose: bool = _VERBOSE_OPTION,
) -> None:
    """Run a test plan against simulated instruments."""
    _execute_plan(plan, config, dut_sn, verbose, simulation=True)


@app.command()
def validate(
    plan: Path = typer.Argument(
        ...,
        exists=True,
        dir_okay=False,
        help="Test plan CSV file.",
    ),
) -> None:
    """Validate a test plan without opening any instrument."""
    try:
        cases = load_plan(plan)
    except HpatError as exc:
        typer.secho(f"Error: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc

    measurement_count = sum(case.repeat for case in cases)
    typer.echo(
        f"Plan valid: {len(cases)} case(s), {measurement_count} measurement(s), "
        f"{len(registered_tests())} test item(s) registered."
    )


@app.command("list-tests")
def list_tests() -> None:
    """List registered test items and their CSV columns."""
    table = Table(title="Registered test items")
    table.add_column("Test item", style="bold")
    table.add_column("Required plan columns")
    table.add_column("Common plan columns")
    table.add_column("Required instruments")
    for test in registered_tests():
        required = ", ".join(test.required_columns) or "-"
        common = "test_id, test_item, enabled, repeat, limit_min, limit_max"
        instruments = ", ".join(test.required_instruments) or "-"
        table.add_row(test.item_name, required, common, instruments)
    Console(width=110).print(table)


@app.command("bench-check")
def bench_check(
    config: Path = _CONFIG_OPTION,
    verbose: bool = _VERBOSE_OPTION,
    simulate: bool = typer.Option(
        False,
        "--sim",
        help="Check simulated instruments instead of real ones.",
    ),
) -> None:
    """Check connectivity of every configured instrument."""
    try:
        bench = load_config(config)
    except HpatError as exc:
        typer.secho(f"Error: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc

    setup_logging(None, verbose)
    results = check_bench(bench, simulation=simulate or bench.simulation)

    table = Table(title="Bench check")
    table.add_column("Role", style="bold")
    table.add_column("Driver")
    table.add_column("Resource", overflow="fold")
    table.add_column("Status")
    table.add_column("Detail", overflow="fold")
    for result in results:
        status = "[green]OK[/green]" if result.ok else "[red]FAIL[/red]"
        table.add_row(result.role, result.driver, result.resource or "-", status, result.detail)
    Console(width=110).print(table)

    failures = sum(1 for result in results if not result.ok)
    if failures:
        typer.secho(
            f"{failures}/{len(results)} instrument(s) failed.",
            fg=typer.colors.RED,
            err=True,
        )
        raise typer.Exit(code=1)
    typer.secho(f"All {len(results)} instruments OK.", fg=typer.colors.GREEN)


def _version_callback(value: bool | None) -> None:
    if value:
        typer.echo(f"hpat {__version__}")
        raise typer.Exit()


@app.callback()
def _root(
    version: bool | None = typer.Option(
        None,
        "--version",
        callback=_version_callback,
        is_eager=True,
        help="Show version and exit.",
    ),
) -> None:
    """HP-AT01 - PMIC automated test software."""


def main() -> None:
    """Console script entry point."""
    app()


if __name__ == "__main__":
    main()
