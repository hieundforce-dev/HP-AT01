"""Tektronix TBS2204B oscilloscope driver."""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from uuid import uuid4

import numpy as np

from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.base import DEFAULT_RETRIES, DEFAULT_RETRY_DELAY_S, VisaInstrument

_PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
_PNG_END = bytes.fromhex("0000000049454e44ae426082")

_MEASUREMENT_TYPES = {
    "VPP": "PK2PK",
    "VRMS": "RMS",
    "FREQ": "FREQUENCY",
    "MEAN": "MEAN",
}


@dataclass(frozen=True)
class Waveform:
    """Waveform samples converted to engineering units."""

    channel: int
    time_s: np.ndarray
    values: np.ndarray
    x_unit: str
    y_unit: str


class TektronixTbs2204bDriver(VisaInstrument):
    """TBS2000B-series SCPI control for measurements, waveforms, and screen images."""

    def __init__(
        self,
        role: str,
        config: InstrumentConfig,
        resource_obj: Any | None = None,
        retries: int = DEFAULT_RETRIES,
        retry_delay_s: float = DEFAULT_RETRY_DELAY_S,
    ) -> None:
        super().__init__(role, config, resource_obj, retries, retry_delay_s)
        configured_channels = self.config.options.get("channels", (1, 2, 3, 4))
        if not isinstance(configured_channels, (list, tuple)):
            raise InstrumentError(f"{self.role}: scope option 'channels' must be a list")
        if any(
            not isinstance(channel, int) or isinstance(channel, bool) or channel not in range(1, 5)
            for channel in configured_channels
        ):
            raise InstrumentError(f"{self.role}: scope channels must be integers from 1 to 4")
        self._channels = frozenset(configured_channels)
        if not self._channels:
            raise InstrumentError(f"{self.role}: scope option 'channels' cannot be empty")

    def set_channel_enabled(self, channel: int, enabled: bool = True) -> None:
        """Show or hide a configured analog channel."""
        self._validate_channel(channel)
        self.write(f"SELECT:CH{channel} {'ON' if enabled else 'OFF'}")

    def set_vertical_scale(self, channel: int, volts_per_division: float) -> None:
        """Set a channel's vertical scale in volts per division."""
        self._validate_channel(channel)
        self._require_positive_finite(volts_per_division, "vertical scale")
        self.write(f"CH{channel}:SCALE {volts_per_division:.12g}")

    def set_timebase(self, seconds_per_division: float) -> None:
        """Set the horizontal time scale in seconds per division."""
        self._require_positive_finite(seconds_per_division, "timebase")
        self.write(f"HOR:MAIN:SCALE {seconds_per_division:.12g}")

    def configure_edge_trigger(
        self,
        channel: int,
        level_v: float = 0.0,
        slope: str = "RISE",
    ) -> None:
        """Configure an edge trigger on a channel."""
        self._validate_channel(channel)
        self._require_finite(level_v, "trigger level")
        selected_slope = slope.strip().upper()
        if selected_slope not in {"RISE", "FALL"}:
            raise InstrumentError(f"{self.role}: trigger slope must be 'RISE' or 'FALL'")
        self.write("TRIG:A:TYPE EDGE")
        self.write(f"TRIG:A:EDGE:SOURCE CH{channel}")
        self.write(f"TRIG:A:EDGE:SLOPE {selected_slope}")
        self.write(f"TRIG:A:LEVEL:CH{channel} {level_v:.12g}")

    def acquire_single(self, channel: int) -> None:
        """Start a single acquisition and wait for its documented OPC completion."""
        self._validate_channel(channel)
        self.set_channel_enabled(channel)
        self.write("ACQUIRE:MODE SAMPLE")
        self.write("ACQUIRE:STOPAFTER SEQUENCE")
        self.write("ACQUIRE:STATE ON")
        response = self.query("*OPC?")
        if response != "1":
            raise InstrumentError(f"{self.role}: expected '*OPC?' to return '1', got {response!r}")

    def measure(self, channel: int, measurement: str) -> float:
        """Return VPP, VRMS, FREQ, or MEAN for a channel."""
        self._validate_channel(channel)
        selected_measurement = measurement.strip().upper()
        scpi_type = _MEASUREMENT_TYPES.get(selected_measurement)
        if scpi_type is None:
            supported = ", ".join(_MEASUREMENT_TYPES)
            raise InstrumentError(
                f"{self.role}: unsupported measurement {measurement!r}; choose {supported}"
            )
        self.write(f"MEAS:IMMED:SOURCE1 CH{channel}")
        self.write(f"MEAS:IMMED:TYPE {scpi_type}")
        response = self.query("MEAS:IMMED:VALUE?")
        try:
            value = float(response)
        except ValueError as exc:
            raise InstrumentError(
                f"{self.role}: expected a number for {selected_measurement} on CH{channel}, "
                f"got {response!r}"
            ) from exc
        if not math.isfinite(value) or value >= 9.9e36:
            raise InstrumentError(
                f"{self.role}: invalid {selected_measurement} measurement on CH{channel}: "
                f"{response!r}"
            )
        return value

    def save_screenshot(self, destination: Path) -> Path:
        """Save the displayed screen as a PNG on the scope's USB drive and the PC.

        The caller must prepare the display and wait for any intended capture.
        The scope must have writable USB storage mounted as USB0.
        """
        destination = Path(destination)
        if destination.suffix.lower() != ".png":
            raise InstrumentError(f"{self.role}: screenshot destination must end in .png")
        if destination.exists() or destination.is_symlink():
            raise InstrumentError(f"{self.role}: screenshot destination already exists")

        scope_path = f"USB0/{uuid4().hex[:8].upper()}.PNG"
        self.write("SAVE:IMAGE:FILEFORMAT PNG")
        self.write(f'SAVE:IMAGE "{scope_path}"')
        if self.query("*OPC?") != "1":
            raise InstrumentError(f"{self.role}: scope did not confirm screenshot save completion")

        resource = self.resource
        termination = resource.read_termination
        try:
            # PNG data can contain the text terminator. Use VISA end-of-message.
            resource.read_termination = None
            self.write(f'FILESYSTEM:READFILE "{scope_path}"')
            response = resource.read_raw()
        except Exception as exc:
            raise InstrumentError(
                f"{self.role}: could not download {scope_path}; check scope USB storage "
                "and the VISA connection"
            ) from exc
        finally:
            resource.read_termination = termination

        image = response.rstrip(b"\r\n")
        if not image.startswith(_PNG_SIGNATURE) or not image.endswith(_PNG_END):
            raise InstrumentError(f"{self.role}: received an invalid or incomplete PNG")
        with destination.open("xb") as output:
            output.write(image)
        return destination

    def read_waveform(self, channel: int) -> Waveform:
        """Read an ASCII waveform and convert digitizing levels using its preamble."""
        self._validate_channel(channel)
        self.set_channel_enabled(channel)
        self.write(f"DATA:SOURCE CH{channel}")

        record_length = self._query_positive_int("WFMOUTPRE:RECORDLENGTH?")
        self.write("DATA:START 1")
        self.write(f"DATA:STOP {record_length}")
        self.write("WFMOUTPRE:ENCDG ASCII")

        x_increment = self._query_finite_float("WFMOUTPRE:XINCR?")
        if x_increment <= 0:
            raise InstrumentError(
                f"{self.role}: waveform sample interval must be greater than zero"
            )
        x_zero = self._query_finite_float("WFMOUTPRE:XZERO?")
        y_multiplier = self._query_finite_float("WFMOUTPRE:YMULT?")
        y_offset = self._query_finite_float("WFMOUTPRE:YOFF?")
        y_zero = self._query_finite_float("WFMOUTPRE:YZERO?")
        x_unit = self.query("WFMOUTPRE:XUNIT?")
        y_unit = self.query("WFMOUTPRE:YUNIT?")

        curve = self.query("CURVE?")
        try:
            digitizing_levels = np.asarray(
                [float(value) for value in curve.split(",")], dtype=np.float64
            )
        except ValueError as exc:
            raise InstrumentError(
                f"{self.role}: malformed ASCII waveform data for CH{channel}"
            ) from exc
        if digitizing_levels.size == 0:
            raise InstrumentError(f"{self.role}: scope returned an empty waveform for CH{channel}")
        if not np.isfinite(digitizing_levels).all():
            raise InstrumentError(
                f"{self.role}: scope returned non-finite waveform data for CH{channel}"
            )
        if digitizing_levels.size != record_length:
            raise InstrumentError(
                f"{self.role}: expected {record_length} waveform samples for CH{channel}, "
                f"got {digitizing_levels.size}"
            )

        times = x_zero + np.arange(digitizing_levels.size, dtype=np.float64) * x_increment
        values = (digitizing_levels - y_offset) * y_multiplier + y_zero
        return Waveform(channel, times, values, x_unit, y_unit)

    def _validate_channel(self, channel: int) -> None:
        if (
            not isinstance(channel, int)
            or isinstance(channel, bool)
            or channel not in self._channels
        ):
            supported = ", ".join(str(item) for item in sorted(self._channels))
            raise InstrumentError(
                f"{self.role}: channel {channel!r} is not configured; available: {supported}"
            )

    def _query_positive_int(self, command: str) -> int:
        value = self.query_float(command)
        if not math.isfinite(value) or value <= 0 or not value.is_integer():
            raise InstrumentError(
                f"{self.role}: expected a positive integer from {command!r}, got {value!r}"
            )
        return int(value)

    def _query_finite_float(self, command: str) -> float:
        value = self.query_float(command)
        if not math.isfinite(value):
            raise InstrumentError(f"{self.role}: expected a finite number from {command!r}")
        return value

    def _require_positive_finite(self, value: float, description: str) -> None:
        self._require_finite(value, description)
        if value <= 0:
            raise InstrumentError(f"{self.role}: {description} must be greater than zero")

    def _require_finite(self, value: float, description: str) -> None:
        if not math.isfinite(value):
            raise InstrumentError(f"{self.role}: {description} must be finite")
