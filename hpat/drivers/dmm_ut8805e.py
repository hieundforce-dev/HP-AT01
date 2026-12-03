"""UNI-T UT8805E digital multimeter driver."""

from __future__ import annotations

from typing import Any

from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.base import DEFAULT_RETRIES, DEFAULT_RETRY_DELAY_S, VisaInstrument

_VOLTAGE_RANGES = {
    "AUTO": "AUTO",
    "200MV": "200mV",
    "2V": "2V",
    "20V": "20V",
    "200V": "200V",
    "1000V": "1000V",
}
_CURRENT_RANGES = {
    "AUTO": "AUTO",
    "200UA": "200uA",
    "2MA": "2mA",
    "20MA": "20mA",
    "200MA": "200mA",
    "2A": "2A",
    "10A": "10A",
}


class Ut8805EDriver(VisaInstrument):
    """DC voltage and current measurements using the documented UT8805E SCPI."""

    def __init__(
        self,
        role: str,
        config: InstrumentConfig,
        resource_obj: Any | None = None,
        retries: int = DEFAULT_RETRIES,
        retry_delay_s: float = DEFAULT_RETRY_DELAY_S,
    ) -> None:
        super().__init__(role, config, resource_obj, retries, retry_delay_s)

    def measure_voltage_dc(self, measurement_range: str = "AUTO") -> float:
        """Perform and return a DC voltage measurement in volts."""
        selected_range = self._select_range(measurement_range, _VOLTAGE_RANGES)
        return self.query_float(f"MEAS:VOLT:DC? {selected_range}")

    def measure_current_dc(
        self,
        measurement_range: str = "AUTO",
        terminals: str = "SMALL",
    ) -> float:
        """Perform and return a DC current measurement in amperes.

        Select ``terminals="BIG"`` for measurements above the small-terminal
        200 mA range.
        """
        selected_range = self._select_range(measurement_range, _CURRENT_RANGES)
        if not isinstance(terminals, str):
            raise InstrumentError(f"{self.role}: current terminals must be 'SMALL' or 'BIG'")
        selected_terminals = terminals.strip().upper()
        if selected_terminals not in {"SMALL", "BIG"}:
            raise InstrumentError(
                f"{self.role}: current terminals must be 'SMALL' or 'BIG', got {terminals!r}"
            )
        if selected_range in {"2A", "10A"} and selected_terminals != "BIG":
            raise InstrumentError(
                f"{self.role}: range {selected_range} requires terminals='BIG'"
            )
        self.write(f"CURR:DC:TERM {selected_terminals}")
        return self.query_float(f"MEAS:CURR:DC? {selected_range}")

    def _select_range(self, value: str, supported: dict[str, str]) -> str:
        if not isinstance(value, str):
            raise InstrumentError(f"{self.role}: measurement range must be a string")
        selected = supported.get(value.strip().upper())
        if selected is None:
            choices = ", ".join(supported.values())
            raise InstrumentError(
                f"{self.role}: unsupported measurement range {value!r}; choose {choices}"
            )
        return selected
