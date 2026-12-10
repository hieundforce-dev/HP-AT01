"""Shared measurement and configuration API for VISA multimeters."""

from __future__ import annotations

import math
from statistics import mean

from hpat.core.errors import InstrumentError
from hpat.drivers.base import VisaInstrument

_FUNCTIONS = {
    "vdc": "VOLT:DC",
    "vac": "VOLT:AC",
    "idc": "CURR:DC",
    "iac": "CURR:AC",
    "freq": "FREQ",
    "res2w": "RES",
    "res4w": "FRES",
}


class VisaDmm(VisaInstrument):
    """Shared API with model-specific range and integration settings."""

    _ranges: dict[str, tuple[str, ...]] = {}
    _autorange_modes: frozenset[str] = frozenset()
    _nplc_values: tuple[float | str, ...] = ()
    _max_sample_count: int | None = None

    def reset(self) -> None:
        """Restore the meter's default settings."""
        self.write("*RST")

    def set_mode(self, mode: str) -> None:
        """Select vdc, vac, idc, iac, freq, res2w, or res4w."""
        function = self._function(mode)
        self.write(f'SENS:FUNC "{function}"')

    def set_range(self, mode: str, value: str) -> None:
        """Set a documented range, including its unit, or enable AUTO."""
        function = self._function(mode)
        token = value.strip().upper() if isinstance(value, str) else None
        if token == "AUTO":
            self.set_autorange(mode)
            return

        ranges = self._ranges.get(function, ())
        selected = next((item for item in ranges if item.upper() == token), None)
        if selected is None:
            raise InstrumentError(
                f"{self.role}: unsupported manual range {value!r} for {mode}; "
                f"choose from {', '.join(ranges) or 'no documented ranges'}"
            )
        self._set_manual_range(function, selected)

    def _set_manual_range(self, function: str, value: str) -> None:
        self.write(f"SENS:{function}:RANG {value}")

    def set_autorange(self, mode: str, enabled: bool = True) -> None:
        """Enable or disable automatic range selection for a function."""
        function = self._function(mode)
        if function not in self._autorange_modes:
            raise InstrumentError(f"{self.role}: autorange control for {mode} is undocumented")
        self.write(f"SENS:{function}:RANG:AUTO {self._switch(enabled)}")

    def set_display(self, enabled: bool) -> None:
        """Enable or disable the front-panel display where documented."""
        raise InstrumentError(f"{self.role}: display control is undocumented")

    def set_nplc(self, mode: str, value: float | str) -> None:
        """Set DC integration in line cycles or a model-specific speed preset."""
        function = self._function(mode)
        if function not in {"VOLT:DC", "CURR:DC"}:
            raise InstrumentError(f"{self.role}: set_nplc supports vdc and idc")
        selected = value.strip().upper() if isinstance(value, str) else value
        if isinstance(selected, bool) or selected not in self._nplc_values:
            raise InstrumentError(f"{self.role}: NPLC must be one of {self._nplc_values}")
        self.write(f"SENS:{function}:NPLC {selected}")

    def set_sample_count(self, count: int) -> None:
        """Set the number of readings collected per trigger."""
        self._validate_sample_count(count)
        self.write(f"SAMP:COUN {count}")

    def read(self) -> float:
        """Start the configured measurement and return a single reading."""
        return self._query_finite_float("READ?")

    def read_avg(self) -> float:
        """Start a batch with the current settings and average its readings on the host."""
        return mean(self._read_batch())

    def read_oneshot_avg(self, count: int) -> float:
        """Average one batch with a temporary sample count and one configured trigger."""
        self._validate_sample_count(count)
        response = self.query("SAMP:COUN?")
        try:
            previous_count = int(response)
        except ValueError as exc:
            raise InstrumentError(f"{self.role}: invalid sample count {response!r}") from exc
        self._validate_sample_count(previous_count)
        if previous_count == count:
            return mean(self._read_batch(expected_count=count))

        try:
            self.set_sample_count(count)
            return mean(self._read_batch(expected_count=count))
        finally:
            self.set_sample_count(previous_count)

    def read_error(self) -> str:
        """Return one entry from the instrument's SCPI error queue."""
        return self.query("SYST:ERR?")

    def _read_batch(self, expected_count: int | None = None) -> list[float]:
        response = self.query("READ?")
        try:
            readings = [float(item) for item in response.split(",")]
        except ValueError as exc:
            raise InstrumentError(f"{self.role}: malformed READ? batch response") from exc
        if not all(math.isfinite(value) for value in readings):
            raise InstrumentError(f"{self.role}: READ? returned a non-finite reading")
        if expected_count is not None and len(readings) != expected_count:
            raise InstrumentError(
                f"{self.role}: expected {expected_count} readings, received {len(readings)}"
            )
        return readings

    def _validate_sample_count(self, count: int) -> None:
        if isinstance(count, bool) or not isinstance(count, int) or count < 1:
            raise InstrumentError(f"{self.role}: sample count must be a positive integer")
        if self._max_sample_count is not None and count > self._max_sample_count:
            raise InstrumentError(f"{self.role}: sample count exceeds {self._max_sample_count}")

    def _query_finite_float(self, command: str) -> float:
        value = self.query_float(command)
        if not math.isfinite(value):
            raise InstrumentError(f"{self.role}: expected a finite reading from {command!r}")
        return value

    def _function(self, mode: str) -> str:
        function = _FUNCTIONS.get(mode.strip().lower()) if isinstance(mode, str) else None
        if function is None:
            raise InstrumentError(f"{self.role}: unknown DMM mode {mode!r}")
        return function

    def _switch(self, enabled: bool) -> str:
        if not isinstance(enabled, bool):
            raise InstrumentError(f"{self.role}: expected a boolean setting")
        return "ON" if enabled else "OFF"
