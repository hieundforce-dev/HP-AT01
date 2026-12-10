"""Resolve a registered DUT model and revision before opening the bench."""

from hpat.core.errors import ConfigError
from hpat.dut.base import Dut
from hpat.dut.demo_pmic.device import DemoPmic

_DUTS: dict[str, type[Dut]] = {"demo_pmic:v1": DemoPmic}


def get_dut(name: str, simulation: bool) -> type[Dut]:
    """Return a controller type available for the requested bench mode."""
    dut = _DUTS.get(name)
    if dut is None:
        raise ConfigError(f"Unknown DUT {name!r}. Available DUTs: {', '.join(sorted(_DUTS))}")
    if dut.simulation_only and not simulation:
        raise ConfigError(f"DUT {name!r} is available only in simulation")
    return dut
