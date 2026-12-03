"""Keithley Model 2100 DMM driver using the supplied SCPI command map."""

from __future__ import annotations

import math
from typing import Any

from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.base import DEFAULT_RETRIES, DEFAULT_RETRY_DELAY_S, VisaInstrument

_RANGE_SELECTORS = {"AUTO", "MIN", "MAX", "DEF"}
_RESOLUTION_SELECTORS = {"MIN", "MAX", "DEF"}


class Keithley2100Driver(VisaInstrument):
    """One-shot measurements from the supplied Keithley 2100 SCPI list."""

    def __init__(
        self,
        role: str,
        config: InstrumentConfig,
        resource_obj: Any | None = None,
        retries: int = DEFAULT_RETRIES,
        retry_delay_s: float = DEFAULT_RETRY_DELAY_S,
    ) -> None:
        super().__init__(role, config, resource_obj, retries, retry_delay_s)

    def measure_voltage_dc(
        self,
        measurement_range: str = "AUTO",
        resolution: str = "DEF",
    ) -> float:
        """Return one DC-voltage reading in volts."""
        return self._measure("MEAS:VOLT:DC?", measurement_range, resolution)

    def measure_voltage_ac(
        self,
        measurement_range: str = "AUTO",
        resolution: str = "DEF",
    ) -> float:
        """Return one AC-voltage reading in volts."""
        return self._measure("MEAS:VOLT:AC?", measurement_range, resolution)

    def measure_current_dc(
        self,
        measurement_range: str = "AUTO",
        resolution: str = "DEF",
    ) -> float:
        """Return one direct DC-current reading in amperes."""
        return self._measure("MEAS:CURR:DC?", measurement_range, resolution)

    def measure_current_ac(
        self,
        measurement_range: str = "AUTO",
        resolution: str = "DEF",
    ) -> float:
        """Return one AC-current reading in amperes."""
        return self._measure("MEAS:CURR:AC?", measurement_range, resolution)

    def measure_resistance(
        self,
        measurement_range: str = "AUTO",
        resolution: str = "DEF",
    ) -> float:
        """Return one two-wire resistance reading in ohms."""
        return self._measure("MEAS:RES?", measurement_range, resolution)

    def measure_four_wire_resistance(
        self,
        measurement_range: str = "AUTO",
        resolution: str = "DEF",
    ) -> float:
        """Return one four-wire resistance reading in ohms."""
        return self._measure("MEAS:FRES?", measurement_range, resolution)

    def measure_frequency(
        self,
        measurement_range: str = "AUTO",
        resolution: str = "DEF",
    ) -> float:
        """Return one frequency reading in hertz."""
        return self._measure("MEAS:FREQ?", measurement_range, resolution)

    def measure_period(
        self,
        measurement_range: str = "AUTO",
        resolution: str = "DEF",
    ) -> float:
        """Return one period reading in seconds."""
        return self._measure("MEAS:PER?", measurement_range, resolution)

    def measure_temperature(self) -> float:
        """Return one temperature reading in the instrument's selected unit."""
        return self._query_finite_float("MEAS:TEMP?")

    def measure_continuity(self) -> float:
        """Return the continuity reading in ohms."""
        return self._query_finite_float("MEAS:CONT?")

    def measure_diode(self) -> float:
        """Return the diode-test reading in volts."""
        return self._query_finite_float("MEAS:DIOD?")

    def measure_current_from_shunt_dc(self, shunt_ohm: float | None = None) -> float:
        """Measure shunt voltage and calculate DC current in amperes.

        If ``shunt_ohm`` is omitted, the driver's ``shunt_ohm`` config option
        is required.
        """
        resistance = (
            self.config.options.get("shunt_ohm") if shunt_ohm is None else shunt_ohm
        )
        if (
            isinstance(resistance, bool)
            or not isinstance(resistance, (int, float))
            or not math.isfinite(resistance)
            or resistance <= 0
        ):
            raise InstrumentError(f"{self.role}: shunt resistance must be a positive finite number")
        return self.measure_voltage_dc() / resistance

    def read_error(self) -> str:
        """Return the instrument's queued SCPI error response."""
        return self.query("SYST:ERR?")

    def _measure(self, command: str, measurement_range: str, resolution: str) -> float:
        selected_range = self._selector(
            measurement_range, _RANGE_SELECTORS, "measurement range"
        )
        selected_resolution = self._selector(
            resolution, _RESOLUTION_SELECTORS, "resolution"
        )
        return self._query_finite_float(f"{command} {selected_range},{selected_resolution}")

    def _selector(self, value: str, supported: set[str], name: str) -> str:
        if not isinstance(value, str) or value.strip().upper() not in supported:
            choices = ", ".join(sorted(supported))
            raise InstrumentError(f"{self.role}: {name} must be one of {choices}")
        return value.strip().upper()

    def _query_finite_float(self, command: str) -> float:
        value = self.query_float(command)
        if not math.isfinite(value):
            raise InstrumentError(f"{self.role}: expected a finite reading from {command!r}")
        return value
