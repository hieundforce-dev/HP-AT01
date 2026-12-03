"""GW Instek GPD-3303S programmable power supply driver."""

from __future__ import annotations

import math
import time
from typing import Any

from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.base import DEFAULT_RETRIES, DEFAULT_RETRY_DELAY_S, VisaInstrument

_MAX_VOLTAGE_V = 30.0
_MAX_CURRENT_A = 3.0
_SET_COMMANDS = ("VSET", "ISET", "TRACK", "OUT", "BEEP", "RCL", "SAV")


class GwinstekGpd3303sDriver(VisaInstrument):
    """VISA driver for independent CH1/CH2 programming and global output control."""

    def __init__(
        self,
        role: str,
        config: InstrumentConfig,
        resource_obj: Any | None = None,
        retries: int = DEFAULT_RETRIES,
        retry_delay_s: float = DEFAULT_RETRY_DELAY_S,
    ) -> None:
        super().__init__(role, config, resource_obj, retries, retry_delay_s)
        self.channel = self._read_channel_option()
        self.max_voltage_v = self._read_limit_option("max_voltage_v", _MAX_VOLTAGE_V)
        self.max_current_a = self._read_limit_option("max_current_a", _MAX_CURRENT_A)

    def open(self) -> None:
        """Open VISA and configure documented serial parameters for ASRL resources."""
        super().open()
        if not self.config.resource.upper().startswith("ASRL"):
            return
        resource = self.resource
        if resource is None:
            raise InstrumentError(f"{self.role}: VISA resource was not opened")
        try:
            import pyvisa

            resource.baud_rate = int(self.config.options.get("baud_rate", 9600))
            resource.data_bits = 8
            resource.stop_bits = pyvisa.constants.StopBits.one
            resource.parity = pyvisa.constants.Parity.none
            resource.flow_control = pyvisa.constants.ControlFlow.none
        except Exception as exc:
            self.close()
            raise InstrumentError(
                f"{self.role}: cannot configure serial VISA resource "
                f"'{self.config.resource}': {exc}"
            ) from exc

    def write(self, command: str) -> None:
        """Send a command and honor the documented minimum set-command delay."""
        super().write(command)
        if command.strip().upper().startswith(_SET_COMMANDS):
            time.sleep(0.07)

    def query(self, command: str) -> str:
        """Query using the model-specific minimum response delay."""
        resource = self.resource
        if resource is None or not hasattr(resource, "query_delay"):
            return super().query(command)

        normalized = command.strip().upper()
        if normalized == "*IDN?":
            delay_s = 0.3
        elif normalized == "STATUS?":
            delay_s = 0.4
        elif normalized == "HELP?":
            delay_s = 1.0
        elif normalized == "ERR?":
            delay_s = 0.07
        else:
            delay_s = 0.08

        previous_delay = resource.query_delay
        resource.query_delay = delay_s
        try:
            return super().query(command)
        finally:
            resource.query_delay = previous_delay

    def set_voltage(self, voltage_v: float, channel: int | None = None) -> None:
        """Set a channel's voltage setpoint, bounded by the configured and rated limits."""
        selected_channel = self._resolve_channel(channel)
        self._validate_setpoint(voltage_v, self.max_voltage_v, "voltage")
        self.write(f"VSET{selected_channel}:{voltage_v:.3f}")

    def set_current_limit(self, current_a: float, channel: int | None = None) -> None:
        """Set a channel's current limit, bounded by the configured and rated limits."""
        selected_channel = self._resolve_channel(channel)
        self._validate_setpoint(current_a, self.max_current_a, "current")
        self.write(f"ISET{selected_channel}:{current_a:.3f}")

    def get_voltage_setpoint(self, channel: int | None = None) -> float:
        """Read a channel's programmed voltage setpoint in volts."""
        selected_channel = self._resolve_channel(channel)
        return self.query_float(f"VSET{selected_channel}?")

    def get_current_limit(self, channel: int | None = None) -> float:
        """Read a channel's programmed current limit in amperes."""
        selected_channel = self._resolve_channel(channel)
        return self.query_float(f"ISET{selected_channel}?")

    def measure_voltage(self, channel: int | None = None) -> float:
        """Read actual output voltage in volts (zero when output is off)."""
        selected_channel = self._resolve_channel(channel)
        return self.query_float(f"VOUT{selected_channel}?")

    def measure_current(self, channel: int | None = None) -> float:
        """Read actual output current in amperes (zero when output is off)."""
        selected_channel = self._resolve_channel(channel)
        return self.query_float(f"IOUT{selected_channel}?")

    def set_output(self, enabled: bool) -> None:
        """Enable or disable all three PSU outputs using the documented global command."""
        if not isinstance(enabled, bool):
            raise InstrumentError(f"{self.role}: output state must be a bool")
        self.write(f"OUT{int(enabled)}")

    def set_tracking_mode(self, mode: int) -> None:
        """Select independent (0), tracking-series (1), or tracking-parallel (2) mode.

        The supply turns its outputs off when the mode changes; ``OUT0`` is sent
        first so that the shutdown is explicit.
        """
        if isinstance(mode, bool) or not isinstance(mode, int) or mode not in {0, 1, 2}:
            raise InstrumentError(f"{self.role}: tracking mode must be 0, 1, or 2")
        self.set_output(False)
        self.write(f"TRACK{mode}")

    def read_status(self) -> str:
        """Return the raw 8-bit status response from the supply."""
        return self.query("STATUS?")

    def read_error(self) -> str:
        """Return the most recent instrument error message."""
        return self.query("ERR?")

    def _read_channel_option(self) -> int:
        channel = self.config.options.get("channel", 1)
        if isinstance(channel, bool) or not isinstance(channel, int) or channel not in {1, 2}:
            raise InstrumentError(f"{self.role}: option 'channel' must be 1 or 2")
        return channel

    def _read_limit_option(self, name: str, rated_limit: float) -> float:
        value = self.config.options.get(name, rated_limit)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise InstrumentError(f"{self.role}: option {name!r} must be a number")
        limit = float(value)
        if not math.isfinite(limit) or not 0 < limit <= rated_limit:
            raise InstrumentError(
                f"{self.role}: option {name!r} must be greater than 0 and no more than "
                f"{rated_limit:g}"
            )
        return limit

    def _resolve_channel(self, channel: int | None) -> int:
        selected = self.channel if channel is None else channel
        if isinstance(selected, bool) or not isinstance(selected, int) or selected not in {1, 2}:
            raise InstrumentError(f"{self.role}: channel must be 1 or 2")
        return selected

    def _validate_setpoint(self, value: float, maximum: float, name: str) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise InstrumentError(f"{self.role}: {name} setpoint must be a number")
        if not math.isfinite(value) or not 0 <= value <= maximum:
            raise InstrumentError(
                f"{self.role}: {name} setpoint must be between 0 and {maximum:g}"
            )
