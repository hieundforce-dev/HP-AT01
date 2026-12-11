"""Driver registry: map each configured driver name to its implementation."""

from __future__ import annotations

from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.base import Instrument
from hpat.drivers.dmm_keithley2100 import Keithley2100Driver
from hpat.drivers.dmm_ut8805e import Ut8805EDriver
from hpat.drivers.ft232h_driver import Ft232hDriver
from hpat.drivers.gwinstek_gpd3303s import GwinstekGpd3303sDriver
from hpat.drivers.keysight_33500b import Keysight33500BDriver
from hpat.drivers.scope_mso46 import ScopeMso46Driver
from hpat.drivers.sim.instruments import (
    SimEload,
    SimFt232h,
    SimKeithley2000,
    SimKeithley2100,
    SimPsu,
    SimScope,
    SimScopeMso46,
    SimUt8805E,
)
from hpat.drivers.tektronix_tbs2204b import TektronixTbs2204bDriver

SIM_DRIVERS: dict[str, type[Instrument]] = {
    "gwinstek_gpd3303s": SimPsu,
    "prodigit_3315g": SimEload,
    "tektronix_tbs2204b": SimScope,
    "scope_mso46": SimScopeMso46,
    "dmm_ut8805e": SimUt8805E,
    "dmm_keithley2000": SimKeithley2000,
    "dmm_keithley2100": SimKeithley2100,
    "ft232h": SimFt232h,
}

REAL_DRIVERS: dict[str, type[Instrument]] = {
    "ft232h": Ft232hDriver,
    "dmm_ut8805e": Ut8805EDriver,
    "dmm_keithley2100": Keithley2100Driver,
    "tektronix_tbs2204b": TektronixTbs2204bDriver,
    "scope_mso46": ScopeMso46Driver,
    "gwinstek_gpd3303s": GwinstekGpd3303sDriver,
    "keysight_33500b": Keysight33500BDriver,
}


def create_instrument(
    role: str,
    config: InstrumentConfig,
    simulation: bool,
) -> Instrument:
    """Instantiate the driver configured for ``role``.

    Raises:
        InstrumentError: the driver name is unknown, or only a simulation
            exists while ``simulation`` is false.
    """
    drivers = SIM_DRIVERS if simulation else REAL_DRIVERS
    driver_class = drivers.get(config.driver)
    if driver_class is not None:
        return driver_class(role, config)

    if not simulation and config.driver in SIM_DRIVERS:
        raise InstrumentError(
            f"{role}: driver '{config.driver}' has no real implementation yet "
            "(run with --sim to use the simulated bench)"
        )
    raise InstrumentError(f"{role}: unknown driver '{config.driver}' (simulation={simulation})")
