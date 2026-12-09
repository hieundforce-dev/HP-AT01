"""UNI-T UT8805E digital multimeter driver."""

from __future__ import annotations

import math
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
_TEMPERATURE_UNITS = {"C", "F", "K"}
_TEMPERATURE_PROBE_TYPES = {
    "FRTD",
    "RTD",
    "FTHERMISTOR",
    "THERMISTOR",
    "TCOUPLE",
}
_TEMPERATURE_SENSOR_TYPES = {
    "FRTD": {"PT100"},
    "RTD": {"PT100"},
    "FTHERMISTOR": {
        "BITS90",
        "EITS90",
        "JITS90",
        "KITS90",
        "NITS90",
        "RITS90",
        "SITS90",
        "TITS90",
    },
    "THERMISTOR": {
        "BITS90",
        "EITS90",
        "JITS90",
        "KITS90",
        "NITS90",
        "RITS90",
        "SITS90",
        "TITS90",
    },
    "TCOUPLE": {"E", "J", "K", "N", "R", "T"},
}
_DIRECT_TEMPERATURE_PROBES = {"RTD", "THER"}
_DIRECT_TEMPERATURE_SENSOR_TYPES = {
    "RTD": {"PT100"},
    "THER": _TEMPERATURE_SENSOR_TYPES["THERMISTOR"],
}


class Ut8805EDriver(VisaInstrument):
    """Measurements using the documented UT8805E SCPI."""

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

    def configure_temperature(
        self,
        probe_type: str = "RTD",
        sensor_type: str | None = None,
        unit: str = "C",
    ) -> None:
        """Configure temperature probe and result units for a subsequent ``read``."""
        selected_probe, selected_sensor, selected_unit = self._temperature_settings(
            probe_type, sensor_type, unit, _TEMPERATURE_PROBE_TYPES
        )
        command = f"CONF:TEMP {selected_probe}"
        if selected_sensor is not None:
            command += f",{selected_sensor}"
        self.write(command)
        self.write(f"UNIT:TEMP {selected_unit}")

    def read(self) -> float:
        """Start the configured measurement and return its single reading."""
        value = self.query_float("READ?")
        if not math.isfinite(value):
            raise InstrumentError(f"{self.role}: expected a finite reading from 'READ?'")
        return value

    def measure_temperature(
        self,
        probe_type: str = "RTD",
        sensor_type: str | None = None,
        unit: str = "C",
    ) -> float:
        """Perform and return one temperature reading in the selected unit."""
        selected_probe, selected_sensor, selected_unit = self._temperature_settings(
            probe_type, sensor_type, unit, _DIRECT_TEMPERATURE_PROBES
        )
        self.write(f"UNIT:TEMP {selected_unit}")
        command = f"MEAS:TEMP? {selected_probe}"
        if selected_sensor is not None:
            command += f",{selected_sensor}"
        value = self.query_float(command)
        if not math.isfinite(value):
            raise InstrumentError(f"{self.role}: expected a finite reading from {command!r}")
        return value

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

    def _temperature_settings(
        self,
        probe_type: str,
        sensor_type: str | None,
        unit: str,
        supported_probes: set[str],
    ) -> tuple[str, str | None, str]:
        if not isinstance(probe_type, str):
            raise InstrumentError(f"{self.role}: temperature probe type must be a string")
        selected_probe = probe_type.strip().upper()
        if selected_probe not in supported_probes:
            choices = ", ".join(sorted(supported_probes))
            raise InstrumentError(
                f"{self.role}: unsupported temperature probe type {probe_type!r}; "
                f"choose {choices}"
            )

        if sensor_type is not None and not isinstance(sensor_type, str):
            raise InstrumentError(f"{self.role}: temperature sensor type must be a string")
        selected_sensor = sensor_type.strip().upper() if sensor_type is not None else None
        sensor_choices = _DIRECT_TEMPERATURE_SENSOR_TYPES.get(
            selected_probe, _TEMPERATURE_SENSOR_TYPES.get(selected_probe, set())
        )
        if selected_sensor is None:
            if selected_probe in {"FRTD", "RTD"}:
                selected_sensor = "PT100"
            elif selected_probe == "TCOUPLE":
                selected_sensor = "J"
        elif selected_sensor not in sensor_choices:
            choices = ", ".join(sorted(sensor_choices))
            raise InstrumentError(
                f"{self.role}: unsupported sensor type {sensor_type!r} for "
                f"{selected_probe}; choose {choices}"
            )

        if not isinstance(unit, str) or unit.strip().upper() not in _TEMPERATURE_UNITS:
            choices = ", ".join(sorted(_TEMPERATURE_UNITS))
            raise InstrumentError(f"{self.role}: temperature unit must be one of {choices}")
        return selected_probe, selected_sensor, unit.strip().upper()
