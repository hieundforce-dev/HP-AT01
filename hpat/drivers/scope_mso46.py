"""Tektronix 4/5/6 Series MSO46 oscilloscope driver."""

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

_ACQUISITION_MODES = {"SAMPLE", "PEAKDETECT", "HIRES", "AVERAGE", "ENVELOPE"}
_COUPLING_MODES = {"AC", "DC", "DCR"}
_GRATICULE_MODES = {"GRID", "TIME", "FULL", "NONE"}
_MEASUREMENTS = {
    "VPP": "PK2PK",
    "VRMS": "RMS",
    "FREQ": "FREQUENCY",
    "MEAN": "MEAN",
    "PERIOD": "PERIOD",
    "RISETIME": "RISETIME",
    "FALLTIME": "FALLTIME",
    "MAX": "MAXIMUM",
    "MIN": "MINIMUM",
    "AMPLITUDE": "AMPLITUDE",
    "DUTY": "PDUTTY",
    "WIDTH": "PWIDTH",
}
_MEASUREMENT_STATISTICS = {"MEAN", "MAXIMUM", "MINIMUM", "PK2PK", "STDDEV", "POPULATION"}


@dataclass(frozen=True)
class Mso46Waveform:
    """Waveform samples converted to engineering units."""

    channel: int
    time_s: np.ndarray
    values: np.ndarray
    x_unit: str
    y_unit: str


class ScopeMso46Driver(VisaInstrument):
    """MSO46 control for acquisition, measurements, waveform export, and screenshots."""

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

    def reset(self) -> None:
        """Reset the instrument to its default state."""
        self.write("*RST")

    def clear_status(self) -> None:
        """Clear the event queue and status registers."""
        self.write("*CLS")

    def check_error(self) -> None:
        """Raise when the instrument event queue contains an error."""
        quantity = self._query_positive_or_zero_int("EVQty?")
        if quantity == 0:
            return
        event = self.query("EVMsg?")
        raise InstrumentError(f"{self.role}: scope error: {event}")

    def wait_for_operation(self) -> None:
        """Wait for pending operation completion."""
        response = self._query_int("*OPC?")
        if response != 1:
            raise InstrumentError(f"{self.role}: expected '*OPC?' to return 1, got {response!r}")

    def self_test(self) -> None:
        """Run the instrument self-test."""
        response = self._query_int("*TST?")
        if response != 0:
            raise InstrumentError(f"{self.role}: scope self-test failed with code {response}")

    def set_acquisition_mode(self, mode: str) -> None:
        """Set SAMPLE, PEAKDETECT, HIRES, AVERAGE, or ENVELOPE acquisition."""
        selected_mode = mode.strip().upper()
        self._validate_choice(selected_mode, _ACQUISITION_MODES, "acquisition mode")
        self.write(f"ACQUIRE:MODE {selected_mode}")

    def set_acquisition_state(self, enabled: bool) -> None:
        """Start or stop acquisition."""
        self.write(f"ACQUIRE:STATE {'ON' if enabled else 'STOP'}")

    def acquire_single(self, channel: int) -> None:
        """Acquire one sequence and wait for operation completion."""
        self._validate_channel(channel)
        self.set_channel_enabled(channel)
        self.write("ACQUIRE:STOPAFTER SEQUENCE")
        self.set_acquisition_state(True)
        self.wait_for_operation()

    def set_record_length(self, record_length: int) -> None:
        """Set the horizontal record length."""
        self._validate_positive_int(record_length, "record length")
        self.write("HORIZONTAL:MODE MANUAL")
        self.write("HORIZONTAL:MODE:MANUAL:CONFIGURE RECORDLENGTH")
        self.write(f"HORIZONTAL:RECORDLENGTH {record_length}")

    def set_sample_rate(self, samples_per_second: float) -> None:
        """Set the horizontal sample rate in samples per second."""
        self._require_positive_finite(samples_per_second, "sample rate")
        self.write("HORIZONTAL:MODE MANUAL")
        self.write(f"HORIZONTAL:SAMPLERATE {samples_per_second:.12g}")

    def set_horizontal_scale(self, seconds_per_division: float) -> None:
        """Set the horizontal scale in seconds per division."""
        self._require_positive_finite(seconds_per_division, "horizontal scale")
        self.write(f"HORIZONTAL:SCALE {seconds_per_division:.12g}")

    def set_horizontal_position(self, percent: float) -> None:
        """Set the horizontal position in percent."""
        self._require_finite(percent, "horizontal position")
        self.write(f"HORIZONTAL:POSITION {percent:.12g}")

    def set_channel_enabled(self, channel: int, enabled: bool = True) -> None:
        """Show or hide an analog channel."""
        self._validate_channel(channel)
        self.write(f"SELECT:CH{channel} {'ON' if enabled else 'OFF'}")

    def set_vertical_scale(self, channel: int, volts_per_division: float) -> None:
        """Set a channel's vertical scale in volts per division."""
        self._validate_channel(channel)
        self._require_positive_finite(volts_per_division, "vertical scale")
        self.write(f"CH{channel}:SCALE {volts_per_division:.12g}")

    def set_vertical_offset(self, channel: int, volts: float) -> None:
        """Set a channel's vertical offset in volts."""
        self._validate_channel(channel)
        self._require_finite(volts, "vertical offset")
        self.write(f"CH{channel}:OFFSET {volts:.12g}")

    def set_channel_coupling(self, channel: int, coupling: str) -> None:
        """Set channel coupling to AC, DC, or DCR."""
        self._validate_channel(channel)
        selected_coupling = coupling.strip().upper()
        self._validate_choice(selected_coupling, _COUPLING_MODES, "channel coupling")
        self.write(f"CH{channel}:COUPLING {selected_coupling}")

    def set_channel_bandwidth(self, channel: int, bandwidth_hz: float | str) -> None:
        """Set channel bandwidth in Hz or select FULL."""
        self._validate_channel(channel)
        if isinstance(bandwidth_hz, str):
            if bandwidth_hz.strip().upper() != "FULL":
                raise InstrumentError(f"{self.role}: bandwidth must be a positive value or 'FULL'")
            value = "FULL"
        else:
            self._require_positive_finite(bandwidth_hz, "bandwidth")
            value = f"{bandwidth_hz:.12g}"
        self.write(f"CH{channel}:BANDWIDTH {value}")

    def set_channel_termination(self, channel: int, ohms: float) -> None:
        """Set channel input termination in ohms."""
        self._validate_channel(channel)
        self._require_positive_finite(ohms, "channel termination")
        self.write(f"CH{channel}:TERMINATION {ohms:.12g}")

    def set_channel_deskew(self, channel: int, seconds: float) -> None:
        """Set channel deskew in seconds."""
        self._validate_channel(channel)
        self._require_finite(seconds, "channel deskew")
        self.write(f"CH{channel}:DESKEW {seconds:.12g}")

    def set_channel_invert(self, channel: int, enabled: bool) -> None:
        """Invert or uninvert a channel."""
        self._validate_channel(channel)
        self.write(f"CH{channel}:INVERT {'ON' if enabled else 'OFF'}")

    def set_channel_label(self, channel: int, label: str) -> None:
        """Set the channel label."""
        self._validate_channel(channel)
        if not label or '"' in label:
            raise InstrumentError(
                f"{self.role}: channel label must be non-empty and contain no quotes"
            )
        self.write(f'CH{channel}:LABEL:NAME "{label}"')

    def probe_type(self, channel: int) -> str:
        """Return the probe type attached to a channel."""
        self._validate_channel(channel)
        return self._query_string(f"CH{channel}:PROBETYPE?")

    def probe_serial(self, channel: int) -> str:
        """Return the probe serial number attached to a channel."""
        self._validate_channel(channel)
        return self._query_string(f"CH{channel}:PROBE:ID:SERNUMBER?")

    def configure_edge_trigger(
        self,
        channel: int,
        level_v: float = 0.0,
        slope: str = "RISE",
        coupling: str = "DC",
    ) -> None:
        """Configure an edge trigger on an analog channel."""
        self._validate_channel(channel)
        self._require_finite(level_v, "trigger level")
        selected_slope = slope.strip().upper()
        selected_coupling = coupling.strip().upper()
        self._validate_choice(selected_slope, {"RISE", "FALL", "EITHER"}, "trigger slope")
        self._validate_choice(
            selected_coupling,
            {"DC", "HFREJ", "LFREJ", "NOISEREJ"},
            "trigger coupling",
        )
        self.write("TRIGGER:A:TYPE EDGE")
        self.write(f"TRIGGER:A:EDGE:SOURCE CH{channel}")
        self.write(f"TRIGGER:A:EDGE:SLOPE {selected_slope}")
        self.write(f"TRIGGER:A:EDGE:COUPLING {selected_coupling}")
        self.write(f"TRIGGER:A:LEVEL:CH{channel} {level_v:.12g}")

    def set_trigger_mode(self, mode: str) -> None:
        """Set trigger mode to AUTO or NORMAL."""
        selected_mode = mode.strip().upper()
        self._validate_choice(selected_mode, {"AUTO", "NORMAL"}, "trigger mode")
        self.write(f"TRIGGER:A:MODE {selected_mode}")

    def set_trigger_holdoff(self, seconds: float) -> None:
        """Set A-trigger holdoff time in seconds."""
        self._require_finite(seconds, "trigger holdoff")
        if seconds < 0 or seconds > 10:
            raise InstrumentError(f"{self.role}: trigger holdoff must be between 0 and 10 seconds")
        self.write("TRIGGER:A:HOLDOFF:BY TIME")
        self.write(f"TRIGGER:A:HOLDOFF:TIME {seconds:.12g}")

    def force_trigger(self) -> None:
        """Force a trigger event."""
        self.write("TRIGGER FORCE")

    def configure_measurement(
        self,
        slot: int,
        channel: int,
        measurement: str,
    ) -> None:
        """Configure a measurement slot for an analog channel."""
        self._validate_measurement_slot(slot)
        self._validate_channel(channel)
        selected_measurement = measurement.strip().upper()
        measurement_type = _MEASUREMENTS.get(selected_measurement)
        if measurement_type is None:
            supported = ", ".join(_MEASUREMENTS)
            raise InstrumentError(
                f"{self.role}: unsupported measurement {measurement!r}; choose {supported}"
            )
        self.write(f"MEASUREMENT:MEAS{slot}:SOURCE CH{channel}")
        self.write(f"MEASUREMENT:MEAS{slot}:TYPE {measurement_type}")

    def measure(self, slot: int, statistic: str = "MEAN") -> float:
        """Read a configured measurement statistic."""
        self._validate_measurement_slot(slot)
        selected_statistic = statistic.strip().upper()
        self._validate_choice(
            selected_statistic,
            _MEASUREMENT_STATISTICS,
            "measurement statistic",
        )
        value = self._query_float(
            f"MEASUREMENT:MEAS{slot}:RESULTS:CURRENTACQ:{selected_statistic}?"
        )
        if not math.isfinite(value) or value >= 9.9e36:
            raise InstrumentError(f"{self.role}: invalid measurement in slot {slot}: {value!r}")
        return value

    def measure_channel(
        self,
        channel: int,
        measurement: str,
        slot: int = 1,
        statistic: str = "MEAN",
    ) -> float:
        """Configure and read a channel measurement."""
        self.configure_measurement(slot, channel, measurement)
        return self.measure(slot, statistic)

    def measure_vpp(self, channel: int, slot: int = 1) -> float:
        """Measure peak-to-peak voltage."""
        return self.measure_channel(channel, "VPP", slot)

    def measure_vrms(self, channel: int, slot: int = 1) -> float:
        """Measure RMS voltage."""
        return self.measure_channel(channel, "VRMS", slot)

    def measure_frequency(self, channel: int, slot: int = 1) -> float:
        """Measure frequency."""
        return self.measure_channel(channel, "FREQ", slot)

    def measure_mean(self, channel: int, slot: int = 1) -> float:
        """Measure mean voltage."""
        return self.measure_channel(channel, "MEAN", slot)

    def measure_period(self, channel: int, slot: int = 1) -> float:
        """Measure period."""
        return self.measure_channel(channel, "PERIOD", slot)

    def measure_rise_time(self, channel: int, slot: int = 1) -> float:
        """Measure rise time."""
        return self.measure_channel(channel, "RISETIME", slot)

    def measure_fall_time(self, channel: int, slot: int = 1) -> float:
        """Measure fall time."""
        return self.measure_channel(channel, "FALLTIME", slot)

    def read_waveform(self, channel: int) -> Mso46Waveform:
        """Read an ASCII waveform and convert digitizing levels to engineering units."""
        self._validate_channel(channel)
        self.set_channel_enabled(channel)
        self.write(f"DATA:SOURCE CH{channel}")
        self.write("DATA:MODE VECTOR")
        self.write("DATA:ENCDG ASCII")

        record_length = self._query_positive_int("WFMOUTPRE:NR_PT?")
        self.write("DATA:START 1")
        self.write(f"DATA:STOP {record_length}")
        point_format = self._query_string("WFMOUTPRE:PT_FMT?")
        if point_format.upper() != "Y":
            raise InstrumentError(
                f"{self.role}: unsupported waveform point format {point_format!r}"
            )

        x_increment = self._query_finite_float("WFMOUTPRE:XINCR?")
        if x_increment <= 0:
            raise InstrumentError(
                f"{self.role}: waveform sample interval must be greater than zero"
            )
        x_zero = self._query_finite_float("WFMOUTPRE:XZERO?")
        y_multiplier = self._query_finite_float("WFMOUTPRE:YMULT?")
        y_offset = self._query_finite_float("WFMOUTPRE:YOFF?")
        y_zero = self._query_finite_float("WFMOUTPRE:YZERO?")
        x_unit = self._query_string("WFMOUTPRE:XUNIT?")
        y_unit = self._query_string("WFMOUTPRE:YUNIT?")

        curve = self.query("CURVE?")
        values = self._parse_curve(curve, channel)
        if values.size != record_length:
            raise InstrumentError(
                f"{self.role}: expected {record_length} waveform samples for CH{channel}, "
                f"got {values.size}"
            )

        times = x_zero + np.arange(values.size, dtype=np.float64) * x_increment
        engineering_values = (values - y_offset) * y_multiplier + y_zero
        return Mso46Waveform(channel, times, engineering_values, x_unit, y_unit)

    def save_waveform_csv(
        self,
        channel: int,
        destination: Path,
        gating: str = "NONE",
    ) -> Path:
        """Save a channel waveform to scope storage, download it, and delete scope copy."""
        destination = self._validate_destination(destination, ".csv")
        self._validate_channel(channel)
        selected_gating = gating.strip().upper()
        self._validate_choice(
            selected_gating,
            {"NONE", "CURSORS", "SCREEN", "RESAMPLE", "SELECTED"},
            "waveform save gating",
        )
        scope_path = self._scope_path(".csv")
        self.set_channel_enabled(channel)
        self.write("SAVE:WAVEFORM:RECALL 0")
        self.write(f"SAVE:WAVEFORM:GATING {selected_gating}")
        self.write(f'SAVE:WAVEFORM CH{channel},"{scope_path}"')
        self.wait_for_operation()
        data = self._download_scope_file(scope_path)
        self._delete_scope_file(scope_path)
        if not data.strip():
            raise InstrumentError(f"{self.role}: scope returned an empty CSV waveform")
        with destination.open("xb") as output:
            output.write(data)
        return destination

    def save_screenshot(self, destination: Path) -> Path:
        """Save the full screen as PNG to the PC."""
        destination = self._validate_destination(destination, ".png")
        scope_path = self._scope_path(".png")
        self.write("SAVE:IMAGE:VIEWTYPE FULLSCREEN")
        self.write(f'SAVE:IMAGE "{scope_path}"')
        self.wait_for_operation()
        image = self._download_scope_file(scope_path).rstrip(b"\r\n")
        self._delete_scope_file(scope_path)
        if not image.startswith(_PNG_SIGNATURE) or not image.endswith(_PNG_END):
            raise InstrumentError(f"{self.role}: received an invalid or incomplete PNG")
        with destination.open("xb") as output:
            output.write(image)
        return destination

    def set_waveform_display(self, enabled: bool) -> None:
        """Enable or disable the global waveform display."""
        self.write(f"DISPLAY:WAVEFORM {'ON' if enabled else 'OFF'}")

    def set_graticule(self, graticule: str) -> None:
        """Set the waveform graticule to GRID, TIME, FULL, or NONE."""
        selected_graticule = graticule.strip().upper()
        self._validate_choice(selected_graticule, _GRATICULE_MODES, "graticule")
        self.write(f"DISPLAY:WAVEVIEW1:GRATICULE {selected_graticule}")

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

    def _validate_measurement_slot(self, slot: int) -> None:
        if not isinstance(slot, int) or isinstance(slot, bool) or slot not in range(1, 9):
            raise InstrumentError(f"{self.role}: measurement slot must be an integer from 1 to 8")

    def _validate_choice(self, value: str, choices: set[str], description: str) -> None:
        if value not in choices:
            supported = ", ".join(sorted(choices))
            raise InstrumentError(
                f"{self.role}: {description} must be one of {supported}; got {value!r}"
            )

    def _validate_destination(self, destination: Path, suffix: str) -> Path:
        destination = Path(destination)
        if destination.suffix.lower() != suffix:
            raise InstrumentError(f"{self.role}: destination must end in {suffix}")
        if destination.exists() or destination.is_symlink():
            raise InstrumentError(f"{self.role}: destination already exists")
        return destination

    def _scope_path(self, suffix: str) -> str:
        return f"C:/HPAT_{uuid4().hex[:12].upper()}{suffix}"

    def _download_scope_file(self, scope_path: str) -> bytes:
        resource = self.resource
        termination = resource.read_termination
        try:
            resource.read_termination = None
            self.write(f'FILESYSTEM:READFILE "{scope_path}"')
            response = resource.read_raw()
        except (AttributeError, OSError) as exc:
            raise InstrumentError(
                f"{self.role}: could not download {scope_path}; check scope storage "
                "and the VISA connection"
            ) from exc
        finally:
            resource.read_termination = termination
        if not isinstance(response, bytes):
            raise InstrumentError(f"{self.role}: scope returned non-binary file data")
        return response

    def _delete_scope_file(self, scope_path: str) -> None:
        self.write(f'FILESYSTEM:DELETE "{scope_path}"')

    def _parse_curve(self, response: str, channel: int) -> np.ndarray:
        value_text = self._response_value(response, "CURVE?")
        try:
            values = np.asarray(
                [float(value) for value in value_text.split(",")],
                dtype=np.float64,
            )
        except ValueError as exc:
            raise InstrumentError(
                f"{self.role}: malformed ASCII waveform data for CH{channel}"
            ) from exc
        if values.size == 0:
            raise InstrumentError(f"{self.role}: scope returned an empty waveform for CH{channel}")
        if not np.isfinite(values).all():
            raise InstrumentError(
                f"{self.role}: scope returned non-finite waveform data for CH{channel}"
            )
        return values

    def _query_positive_int(self, command: str) -> int:
        value = self._query_float(command)
        self._validate_positive_int(value, command)
        return int(value)

    def _query_positive_or_zero_int(self, command: str) -> int:
        value = self._query_float(command)
        if not math.isfinite(value) or value < 0 or not value.is_integer():
            raise InstrumentError(
                f"{self.role}: expected a non-negative integer from {command!r}, got {value!r}"
            )
        return int(value)

    def _query_int(self, command: str) -> int:
        value = self._query_float(command)
        if not math.isfinite(value) or not value.is_integer():
            raise InstrumentError(
                f"{self.role}: expected an integer from {command!r}, got {value!r}"
            )
        return int(value)

    def _query_finite_float(self, command: str) -> float:
        value = self._query_float(command)
        if not math.isfinite(value):
            raise InstrumentError(f"{self.role}: expected a finite number from {command!r}")
        return value

    def _query_float(self, command: str) -> float:
        response = self.query(command)
        value_text = self._response_value(response, command)
        try:
            return float(value_text)
        except ValueError as exc:
            raise InstrumentError(
                f"{self.role}: expected a number from {command!r}, got {response!r}"
            ) from exc

    def _query_string(self, command: str) -> str:
        response = self.query(command)
        value = self._response_value(response, command)
        if len(value) >= 2 and value[0] == value[-1] == '"':
            value = value[1:-1]
        return value

    def _response_value(self, response: str, command: str) -> str:
        value = response.strip()
        if value.startswith(":"):
            value = value[1:].strip()
        prefix = command.removesuffix("?").strip().upper()
        if value.upper().startswith(prefix):
            value = value[len(prefix) :].strip()
        return value

    def _validate_positive_int(self, value: int | float, description: str) -> None:
        if (
            not isinstance(value, (int, float))
            or isinstance(value, bool)
            or not math.isfinite(value)
            or value <= 0
            or not float(value).is_integer()
        ):
            raise InstrumentError(
                f"{self.role}: {description} must be a positive integer; got {value!r}"
            )

    def _require_positive_finite(self, value: float, description: str) -> None:
        self._require_finite(value, description)
        if value <= 0:
            raise InstrumentError(f"{self.role}: {description} must be greater than zero")

    def _require_finite(self, value: float, description: str) -> None:
        if (
            not isinstance(value, (int, float))
            or isinstance(value, bool)
            or not math.isfinite(value)
        ):
            raise InstrumentError(f"{self.role}: {description} must be finite")
