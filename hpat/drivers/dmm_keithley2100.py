"""Keithley Model 2100 DMM driver using the supplied SCPI command map."""

from __future__ import annotations

import math

from hpat.core.errors import InstrumentError
from hpat.drivers.dmm import VisaDmm

_RANGE_SELECTORS = {"AUTO", "MIN", "MAX", "DEF"}
_RESOLUTION_SELECTORS = {"MIN", "MAX", "DEF"}


class Keithley2100Driver(VisaDmm):
    """Keithley 2100 measurements and configuration."""

    _ranges = {
        "VOLT:DC": ("100mV", "1V", "10V", "100V", "1000V"),
        "VOLT:AC": ("100mV", "1V", "10V", "100V", "750V"),
        "CURR:DC": ("10mA", "100mA", "1A", "3A"),
        "CURR:AC": ("10mA", "100mA", "1A", "3A"),
    }
    _autorange_modes = frozenset({"VOLT:DC", "VOLT:AC", "CURR:DC", "RES"})
    _nplc_values = (0.02, 0.1, 1, 10, "MIN", "MAX")

    def set_display(self, enabled: bool) -> None:
        """Enable or disable the front-panel display."""
        self.write(f"DISP {self._switch(enabled)}")

    def set_ac_bandwidth(self, bandwidth_hz: int) -> None:
        """Set the AC detector bandwidth to 3, 20, or 200 Hz."""
        if bandwidth_hz not in (3, 20, 200):
            raise InstrumentError(f"{self.role}: AC detector bandwidth must be 3, 20, or 200 Hz")
        self.write(f"SENS:DET:BAND {bandwidth_hz:g}")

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
        resistance = self.config.options.get("shunt_ohm") if shunt_ohm is None else shunt_ohm
        if (
            isinstance(resistance, bool)
            or not isinstance(resistance, (int, float))
            or not math.isfinite(resistance)
            or resistance <= 0
        ):
            raise InstrumentError(f"{self.role}: shunt resistance must be a positive finite number")
        return self.measure_voltage_dc() / resistance

    def _measure(self, command: str, measurement_range: str, resolution: str) -> float:
        selected_range = self._selector(measurement_range, _RANGE_SELECTORS, "measurement range")
        selected_resolution = self._selector(resolution, _RESOLUTION_SELECTORS, "resolution")
        return self._query_finite_float(f"{command} {selected_range},{selected_resolution}")

    def _selector(self, value: str, supported: set[str], name: str) -> str:
        if not isinstance(value, str) or value.strip().upper() not in supported:
            choices = ", ".join(sorted(supported))
            raise InstrumentError(f"{self.role}: {name} must be one of {choices}")
        return value.strip().upper()
