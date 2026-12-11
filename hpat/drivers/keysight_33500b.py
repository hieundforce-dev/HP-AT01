"""Keysight 33500B Series waveform generator driver."""

from __future__ import annotations

import csv
import math
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers.base import DEFAULT_RETRIES, DEFAULT_RETRY_DELAY_S, VisaInstrument

_FUNCTIONS = {"SIN", "SQU", "TRI", "RAMP", "PULS", "PRBS", "NOIS", "ARB", "DC"}
_VOLTAGE_UNITS = {"VPP", "VRMS", "DBM"}
_POLARITIES = {"NORM", "INV"}
_TRIGGER_SOURCES = {"IMM", "EXT", "TIM", "BUS"}
_TRIGGER_SLOPES = {"POS", "NEG"}
_BURST_MODES = {"TRIG", "GAT"}
_SWEEP_SPACING = {"LIN", "LOG"}
_ARB_ADVANCE_MODES = {"TRIG", "SRAT"}
_ARB_FILTER_MODES = {"NORM", "STEP", "OFF"}


@dataclass(frozen=True)
class ArbAttributes:
    """Measured attributes of a volatile arbitrary waveform."""

    average: float
    crest_factor: float
    points: int
    peak_to_peak: float


class Keysight33500BDriver(VisaInstrument):
    """SCPI control for Keysight 33500B waveform generators."""

    def __init__(
        self,
        role: str,
        config: InstrumentConfig,
        resource_obj: Any | None = None,
        retries: int = DEFAULT_RETRIES,
        retry_delay_s: float = DEFAULT_RETRY_DELAY_S,
    ) -> None:
        super().__init__(role, config, resource_obj, retries, retry_delay_s)
        self._channels = self._read_channels()
        self.channel = self._read_default_channel()
        self.arbitrary_waveform_enabled = self._read_bool_option(
            "arbitrary_waveform", default=True
        )
        self.max_output_voltage_v = self._read_positive_option(
            "max_output_voltage_v", default=10.0
        )
        self._arb_filters: dict[int, str] = {}

    def get_options(self) -> str:
        """Return installed instrument options."""
        return self.query("*OPT?")

    def reset(self) -> None:
        """Reset instrument settings."""
        self.write("*RST")

    def clear_status(self) -> None:
        """Clear event registers and the error queue."""
        self.write("*CLS")

    def self_test(self) -> bool:
        """Run the instrument self-test and return whether it passed."""
        return self.query("*TST?").strip() == "0"

    def wait_for_operation_complete(self) -> None:
        """Wait until pending operations finish."""
        if self.query("*OPC?").strip() != "1":
            raise InstrumentError(f"{self.role}: operation did not complete")

    def read_error(self) -> str:
        """Read and remove one queued instrument error."""
        return self.query("SYST:ERR?")

    def check_errors(self) -> list[str]:
        """Drain the error queue and raise if any error is present."""
        errors: list[str] = []
        for _ in range(64):
            response = self.read_error()
            code_text, separator, message = response.partition(",")
            try:
                code = int(code_text.strip())
            except ValueError as exc:
                raise InstrumentError(
                    f"{self.role}: malformed error response {response!r}"
                ) from exc
            if code == 0:
                if errors:
                    raise InstrumentError(
                        f"{self.role}: instrument errors: {'; '.join(errors)}"
                    )
                return errors
            errors.append(response)
            if not separator:
                raise InstrumentError(
                    f"{self.role}: malformed instrument error {response!r}"
                )
            if message.strip().strip('"').lower() in {"no error", "no error."}:
                return errors
        raise InstrumentError(f"{self.role}: error queue exceeded 64 entries")

    def set_function(self, function: str, channel: int | None = None) -> None:
        """Select a standard or arbitrary waveform function."""
        selected = self._choice(function, _FUNCTIONS, "waveform function")
        self.write(f"{self._source(channel)}:FUNC {selected}")

    def set_frequency(self, frequency_hz: float, channel: int | None = None) -> None:
        """Set the standard waveform frequency in hertz."""
        frequency = self._positive_finite(frequency_hz, "frequency")
        self.write(f"{self._source(channel)}:FREQ {frequency:.12g}")

    def get_frequency(self, channel: int | None = None) -> float:
        """Read the programmed standard waveform frequency in hertz."""
        return self._query_finite_float(f"{self._source(channel)}:FREQ?")

    def set_voltage_amplitude(
        self,
        amplitude: float,
        unit: str = "VPP",
        channel: int | None = None,
    ) -> None:
        """Set waveform amplitude in VPP, VRMS, or DBM."""
        selected_unit = self._choice(unit, _VOLTAGE_UNITS, "voltage unit")
        value = self._finite(amplitude, "amplitude")
        if selected_unit != "DBM" and value < 0:
            raise InstrumentError(f"{self.role}: amplitude must not be negative")
        source = self._source(channel)
        self.write(f"{source}:VOLT:UNIT {selected_unit}")
        self.write(f"{source}:VOLT {value:.12g}")

    def set_voltage_offset(self, offset_v: float, channel: int | None = None) -> None:
        """Set waveform DC offset in volts."""
        offset = self._finite(offset_v, "voltage offset")
        self.write(f"{self._source(channel)}:VOLT:OFFS {offset:.12g}")

    def set_voltage_high(self, voltage_v: float, channel: int | None = None) -> None:
        """Set the waveform high level in volts."""
        voltage = self._finite(voltage_v, "high voltage")
        self.write(f"{self._source(channel)}:VOLT:HIGH {voltage:.12g}")

    def set_voltage_low(self, voltage_v: float, channel: int | None = None) -> None:
        """Set the waveform low level in volts."""
        voltage = self._finite(voltage_v, "low voltage")
        self.write(f"{self._source(channel)}:VOLT:LOW {voltage:.12g}")

    def set_output_load(self, load_ohms: float | str, channel: int | None = None) -> None:
        """Set the expected load impedance; INF selects high impedance."""
        if isinstance(load_ohms, str):
            if load_ohms.strip().upper() != "INF":
                raise InstrumentError(f"{self.role}: load must be a number or 'INF'")
            load = "INF"
        else:
            load_value = self._finite(load_ohms, "output load")
            if not 1 <= load_value <= 10_000:
                raise InstrumentError(f"{self.role}: output load must be between 1 and 10000 ohms")
            load = f"{load_value:.12g}"
        self.write(f"OUTP{self._resolve_channel(channel)}:LOAD {load}")

    def set_output(self, enabled: bool, channel: int | None = None) -> None:
        """Enable or disable a channel output connector."""
        self._require_bool(enabled, "output state")
        self.write(f"OUTP{self._resolve_channel(channel)} {int(enabled)}")

    def get_output(self, channel: int | None = None) -> bool:
        """Read whether a channel output connector is enabled."""
        response = self.query(f"OUTP{self._resolve_channel(channel)}?")
        if response.strip() not in {"0", "1"}:
            raise InstrumentError(
                f"{self.role}: expected output state 0 or 1, got {response!r}"
            )
        return response.strip() == "1"

    def set_output_polarity(
        self,
        polarity: str,
        channel: int | None = None,
    ) -> None:
        """Set normal or inverted output polarity."""
        selected = self._choice(polarity, _POLARITIES, "output polarity")
        self.write(f"OUTP{self._resolve_channel(channel)}:POL {selected}")

    def set_square_duty_cycle(
        self,
        percent: float,
        channel: int | None = None,
    ) -> None:
        """Set square-wave duty cycle as a percentage."""
        value = self._percentage(percent, "square duty cycle", minimum=0.01)
        self.write(f"{self._source(channel)}:FUNC:SQU:DCYC {value:.12g}")

    def set_pulse_parameters(
        self,
        *,
        width_s: float | None = None,
        duty_cycle_percent: float | None = None,
        leading_transition_s: float | None = None,
        trailing_transition_s: float | None = None,
        channel: int | None = None,
    ) -> None:
        """Configure one or more pulse timing parameters."""
        if all(
            value is None
            for value in (
                width_s,
                duty_cycle_percent,
                leading_transition_s,
                trailing_transition_s,
            )
        ):
            raise InstrumentError(f"{self.role}: at least one pulse parameter is required")
        source = self._source(channel)
        if width_s is not None:
            width = self._positive_finite(width_s, "pulse width")
            if width < 16e-9:
                raise InstrumentError(f"{self.role}: pulse width must be at least 16 ns")
            self.write(f"{source}:FUNC:PULS:WIDT {width:.12g}")
        if duty_cycle_percent is not None:
            duty = self._percentage(duty_cycle_percent, "pulse duty cycle", minimum=0.01)
            self.write(f"{source}:FUNC:PULS:DCYC {duty:.12g}")
        for name, value, command in (
            ("leading transition", leading_transition_s, "LEAD"),
            ("trailing transition", trailing_transition_s, "TRA"),
        ):
            if value is None:
                continue
            transition = self._positive_finite(value, name)
            if not 8.4e-9 <= transition <= 1e-6:
                raise InstrumentError(
                    f"{self.role}: {name} must be between 8.4 ns and 1 us"
                )
            self.write(f"{source}:FUNC:PULS:TRAN:{command} {transition:.12g}")

    def set_trigger_source(self, source: str, channel: int | None = None) -> None:
        """Select immediate, external, timer, or bus triggering."""
        selected = self._choice(source, _TRIGGER_SOURCES, "trigger source")
        self.write(f"TRIG{self._resolve_channel(channel)}:SOUR {selected}")

    def set_trigger_slope(self, slope: str, channel: int | None = None) -> None:
        """Select the positive or negative external trigger edge."""
        selected = self._choice(slope, _TRIGGER_SLOPES, "trigger slope")
        self.write(f"TRIG{self._resolve_channel(channel)}:SLOP {selected}")

    def trigger(self) -> None:
        """Issue a bus trigger."""
        self.write("*TRG")

    def set_burst(
        self,
        enabled: bool,
        *,
        cycles: int | str = 1,
        mode: str = "TRIG",
        period_s: float | None = None,
        channel: int | None = None,
    ) -> None:
        """Configure and enable or disable burst mode."""
        self._require_bool(enabled, "burst state")
        selected_mode = self._choice(mode, _BURST_MODES, "burst mode")
        source = self._source(channel)
        self.write(f"{source}:BURS:MODE {selected_mode}")
        if isinstance(cycles, str):
            if cycles.strip().upper() != "INF":
                raise InstrumentError(f"{self.role}: burst cycles must be an integer or 'INF'")
            cycle_setting = "INF"
        else:
            if (
                isinstance(cycles, bool)
                or not isinstance(cycles, int)
                or not 1 <= cycles <= 100_000_000
            ):
                raise InstrumentError(
                    f"{self.role}: burst cycles must be an integer from 1 to 100000000"
                )
            cycle_setting = str(cycles)
        self.write(f"{source}:BURS:NCYC {cycle_setting}")
        if period_s is not None:
            period = self._positive_finite(period_s, "burst period")
            if not 1e-6 <= period <= 8000:
                raise InstrumentError(
                    f"{self.role}: burst period must be between 1 us and 8000 s"
                )
            self.write(f"{source}:BURS:INT:PER {period:.12g}")
        self.write(f"{source}:BURS:STAT {int(enabled)}")

    def set_sweep(
        self,
        enabled: bool,
        *,
        start_hz: float | None = None,
        stop_hz: float | None = None,
        spacing: str = "LIN",
        duration_s: float | None = None,
        channel: int | None = None,
    ) -> None:
        """Configure and enable or disable frequency sweep."""
        self._require_bool(enabled, "sweep state")
        source = self._source(channel)
        selected_spacing = self._choice(spacing, _SWEEP_SPACING, "sweep spacing")
        if enabled and (start_hz is None or stop_hz is None):
            raise InstrumentError(
                f"{self.role}: start_hz and stop_hz are required when enabling sweep"
            )
        if start_hz is not None:
            start = self._positive_finite(start_hz, "sweep start frequency")
            self.write(f"{source}:FREQ:STAR {start:.12g}")
        if stop_hz is not None:
            stop = self._positive_finite(stop_hz, "sweep stop frequency")
            self.write(f"{source}:FREQ:STOP {stop:.12g}")
        self.write(f"{source}:SWE:SPAC {selected_spacing}")
        if duration_s is not None:
            duration = self._positive_finite(duration_s, "sweep duration")
            if not 1e-3 <= duration <= 250_000:
                raise InstrumentError(
                    f"{self.role}: sweep duration must be between 1 ms and 250000 s"
                )
            self.write(f"{source}:SWE:TIME {duration:.12g}")
        self.write(f"{source}:SWE:STAT {int(enabled)}")

    def set_frequency_list(
        self,
        frequencies_hz: Sequence[float],
        *,
        dwell_s: float | None = None,
        channel: int | None = None,
    ) -> None:
        """Program a 1-to-128 point frequency list."""
        if len(frequencies_hz) == 0:
            raise InstrumentError(f"{self.role}: frequency list cannot be empty")
        if len(frequencies_hz) > 128:
            raise InstrumentError(f"{self.role}: frequency list cannot exceed 128 points")
        frequencies = [
            self._positive_finite(value, "list frequency") for value in frequencies_hz
        ]
        source = self._source(channel)
        values = ",".join(f"{value:.12g}" for value in frequencies)
        self.write(f"{source}:LIST:FREQ {values}")
        if dwell_s is not None:
            dwell = self._positive_finite(dwell_s, "list dwell")
            if not 1e-6 <= dwell <= 1000:
                raise InstrumentError(
                    f"{self.role}: list dwell must be between 1 us and 1000 s"
                )
            self.write(f"{source}:LIST:DWEL {dwell:.12g}")

    def download_arb(
        self,
        name: str,
        samples: Sequence[float],
        *,
        binary: bool = False,
        channel: int | None = None,
    ) -> None:
        """Download normalized samples to volatile arbitrary-waveform memory."""
        self._require_arb_enabled()
        self._require_bool(binary, "binary transfer state")
        arb_name = self._arb_name(name)
        values = self._normalized_samples(samples)
        selected_channel = self._resolve_channel(channel)
        prefix = f"SOUR{selected_channel}:DATA:ARB"
        if binary:
            self.write("FORM:BORD NORM")
            resource = self.resource
            if resource is None:
                self._require_open()
            if not hasattr(resource, "write_binary_values"):
                raise InstrumentError(
                    f"{self.role}: VISA resource does not support binary writes"
                )

            def action() -> None:
                resource.write_binary_values(
                    f"{prefix} {arb_name},",
                    values.astype(np.float32),
                    datatype="f",
                    is_big_endian=True,
                )

            self._with_retry(action, f"download binary ARB {arb_name!r}")
            return
        if len(values) > 65_536:
            raise InstrumentError(
                f"{self.role}: ASCII ARB transfer supports at most 65536 points"
            )
        encoded = ",".join(f"{value:.9g}" for value in values)
        self.write(f"{prefix} {arb_name},{encoded}")

    def select_arb(self, name: str, channel: int | None = None) -> None:
        """Select a volatile or stored arbitrary waveform."""
        self._require_arb_enabled()
        self.write(f"{self._source(channel)}:FUNC:ARB {self._arb_name(name)}")

    def set_arb_sample_rate(self, sample_rate_hz: float, channel: int | None = None) -> None:
        """Set arbitrary-waveform sample rate in samples per second."""
        self._require_arb_enabled()
        rate = self._positive_finite(sample_rate_hz, "ARB sample rate")
        selected_channel = self._resolve_channel(channel)
        if rate > 250_000_000:
            raise InstrumentError(f"{self.role}: ARB sample rate must not exceed 250 MHz")
        if self._arb_filters.get(selected_channel) == "OFF" and rate > 62_500_000:
            raise InstrumentError(
                f"{self.role}: ARB sample rate must not exceed 62.5 MHz with filter OFF"
            )
        self.write(f"{self._source(selected_channel)}:FUNC:ARB:SRAT {rate:.12g}")

    def set_arb_frequency(self, frequency_hz: float, channel: int | None = None) -> None:
        """Set arbitrary-waveform repetition frequency in hertz."""
        self._require_arb_enabled()
        frequency = self._positive_finite(frequency_hz, "ARB frequency")
        self.write(f"{self._source(channel)}:FUNC:ARB:FREQ {frequency:.12g}")

    def set_arb_period(self, period_s: float, channel: int | None = None) -> None:
        """Set arbitrary-waveform repetition period in seconds."""
        self._require_arb_enabled()
        period = self._positive_finite(period_s, "ARB period")
        self.write(f"{self._source(channel)}:FUNC:ARB:PER {period:.12g}")

    def set_arb_filter(self, mode: str, channel: int | None = None) -> None:
        """Select normal, step, or disabled arbitrary-waveform filtering."""
        self._require_arb_enabled()
        selected = self._choice(mode, _ARB_FILTER_MODES, "ARB filter")
        selected_channel = self._resolve_channel(channel)
        self._arb_filters[selected_channel] = selected
        self.write(f"{self._source(selected_channel)}:FUNC:ARB:FILT {selected}")

    def set_arb_advance(self, mode: str, channel: int | None = None) -> None:
        """Select trigger-step or sample-clock arbitrary-waveform advance."""
        self._require_arb_enabled()
        selected = self._choice(mode, _ARB_ADVANCE_MODES, "ARB advance mode")
        self.write(f"{self._source(channel)}:FUNC:ARB:ADV {selected}")

    def get_arb_points(
        self,
        name: str | None = None,
        channel: int | None = None,
    ) -> int:
        """Read the sample count for the selected or named waveform."""
        self._require_arb_enabled()
        command = f"{self._source(channel)}:FUNC:ARB:POIN?"
        if name is not None:
            command = f"{self._source(channel)}:DATA:ATTR:POIN? {self._arb_name(name)}"
        return self._query_positive_int(command)

    def get_arb_attributes(
        self,
        name: str | None = None,
        channel: int | None = None,
    ) -> ArbAttributes:
        """Read average, crest factor, point count, and peak-to-peak values."""
        self._require_arb_enabled()
        source = self._source(channel)
        suffix = "" if name is None else f" {self._arb_name(name)}"
        average = self._query_finite_float(f"{source}:DATA:ATTR:AVER?{suffix}")
        crest_factor = self._query_finite_float(f"{source}:DATA:ATTR:CFAC?{suffix}")
        points = self._query_positive_int(f"{source}:DATA:ATTR:POIN?{suffix}")
        peak_to_peak = self._query_finite_float(f"{source}:DATA:ATTR:PTP?{suffix}")
        return ArbAttributes(average, crest_factor, points, peak_to_peak)

    def list_volatile_arbs(self, channel: int | None = None) -> list[str]:
        """List arbitrary waveforms and sequences in volatile memory."""
        self._require_arb_enabled()
        response = self.query(f"{self._source(channel)}:DATA:VOL:CAT?")
        if not response.strip():
            return []
        try:
            rows = list(csv.reader([response], skipinitialspace=True))
        except csv.Error as exc:
            raise InstrumentError(
                f"{self.role}: malformed volatile ARB catalog {response!r}"
            ) from exc
        if len(rows) != 1:
            raise InstrumentError(
                f"{self.role}: malformed volatile ARB catalog {response!r}"
            )
        return [item.strip() for item in rows[0] if item.strip()]

    def clear_volatile_arbs(self, channel: int | None = None) -> None:
        """Clear all volatile arbitrary waveforms for a channel."""
        self._require_arb_enabled()
        self.write(f"{self._source(channel)}:DATA:VOL:CLE")

    def save_arb(self, filename: str, channel: int | None = None) -> None:
        """Save a loaded arbitrary waveform to internal or USB storage."""
        self._require_arb_enabled()
        self.write(f"MMEM:STOR:DATA{self._resolve_channel(channel)} {self._filename(filename)}")

    def load_arb(self, filename: str, channel: int | None = None) -> None:
        """Load an arbitrary waveform or sequence from storage."""
        self._require_arb_enabled()
        self.write(f"MMEM:LOAD:DATA{self._resolve_channel(channel)} {self._filename(filename)}")

    def configure_arb_from_csv(
        self,
        path: str | Path,
        name: str,
        *,
        sample_rate_hz: float | None = None,
        amplitude_vpp: float = 2.0,
        offset_v: float = 0.0,
        load_ohms: float | str = "INF",
        binary: bool = False,
        channel: int | None = None,
    ) -> None:
        """Load normalized CSV samples and configure them for playback."""
        samples, inferred_rate = self._read_csv_samples(Path(path))
        rate = sample_rate_hz if sample_rate_hz is not None else inferred_rate
        if rate is None:
            raise InstrumentError(
                f"{self.role}: sample_rate_hz is required for a one-column CSV"
            )
        selected_channel = self._resolve_channel(channel)
        self.validate_output_safety(amplitude_vpp, offset_v, load_ohms)
        self.set_output(False, selected_channel)
        self.download_arb(name, samples, binary=binary, channel=selected_channel)
        self.select_arb(name, selected_channel)
        self.set_function("ARB", selected_channel)
        self.set_arb_advance("SRAT", selected_channel)
        self.set_arb_sample_rate(rate, selected_channel)
        self.set_voltage_amplitude(amplitude_vpp, "VPP", selected_channel)
        self.set_voltage_offset(offset_v, selected_channel)
        self.set_output_load(load_ohms, selected_channel)

    def validate_output_safety(
        self,
        amplitude_vpp: float,
        offset_v: float,
        load_ohms: float | str,
    ) -> None:
        """Validate amplitude, offset, and load against configured output limits."""
        amplitude = self._finite(amplitude_vpp, "output amplitude")
        offset = self._finite(offset_v, "output offset")
        if amplitude < 0:
            raise InstrumentError(f"{self.role}: output amplitude must not be negative")
        if isinstance(load_ohms, str):
            if load_ohms.strip().upper() != "INF":
                raise InstrumentError(f"{self.role}: load must be a number or 'INF'")
        else:
            load = self._finite(load_ohms, "output load")
            if not 1 <= load <= 10_000:
                raise InstrumentError(f"{self.role}: output load must be between 1 and 10000 ohms")
        peak_voltage = abs(offset) + amplitude / 2
        if peak_voltage > self.max_output_voltage_v:
            raise InstrumentError(
                f"{self.role}: output peak voltage {peak_voltage:.12g} V exceeds "
                f"configured limit {self.max_output_voltage_v:.12g} V"
            )

    def _read_channels(self) -> tuple[int, ...]:
        channels_option = self.config.options.get("channels")
        if channels_option is None:
            channel = self.config.options.get("channel", 1)
            channels_option = [channel]
        if not isinstance(channels_option, (list, tuple)):
            raise InstrumentError(f"{self.role}: option 'channels' must be a list")
        channels = tuple(channels_option)
        if not channels:
            raise InstrumentError(f"{self.role}: option 'channels' cannot be empty")
        if any(
            isinstance(channel, bool) or not isinstance(channel, int) or channel not in {1, 2}
            for channel in channels
        ):
            raise InstrumentError(f"{self.role}: channels must contain only 1 or 2")
        if len(set(channels)) != len(channels):
            raise InstrumentError(f"{self.role}: channels cannot contain duplicates")
        return channels

    def _read_default_channel(self) -> int:
        channel = self.config.options.get("channel", self._channels[0])
        if channel not in self._channels:
            raise InstrumentError(
                f"{self.role}: default channel {channel!r} is not configured"
            )
        return channel

    def _read_bool_option(self, name: str, *, default: bool) -> bool:
        value = self.config.options.get(name, default)
        if not isinstance(value, bool):
            raise InstrumentError(f"{self.role}: option {name!r} must be a bool")
        return value

    def _read_positive_option(self, name: str, *, default: float) -> float:
        value = self.config.options.get(name, default)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise InstrumentError(f"{self.role}: option {name!r} must be a number")
        result = float(value)
        if not math.isfinite(result) or result <= 0:
            raise InstrumentError(f"{self.role}: option {name!r} must be positive")
        return result

    def _resolve_channel(self, channel: int | None) -> int:
        selected = self.channel if channel is None else channel
        if (
            isinstance(selected, bool)
            or not isinstance(selected, int)
            or selected not in self._channels
        ):
            supported = ", ".join(str(value) for value in self._channels)
            raise InstrumentError(
                f"{self.role}: channel {selected!r} is not configured; available: {supported}"
            )
        return selected

    def _source(self, channel: int | None) -> str:
        return f"SOUR{self._resolve_channel(channel)}"

    def _require_arb_enabled(self) -> None:
        if not self.arbitrary_waveform_enabled:
            raise InstrumentError(
                f"{self.role}: arbitrary waveform capability is disabled by configuration"
            )

    def _arb_name(self, name: str) -> str:
        if not isinstance(name, str) or not name.strip():
            raise InstrumentError(f"{self.role}: ARB name must not be empty")
        selected = name.strip()
        if len(selected) > 12:
            raise InstrumentError(f"{self.role}: ARB name must not exceed 12 characters")
        if any(character in selected for character in ('"', "\r", "\n")):
            raise InstrumentError(f"{self.role}: ARB name contains an invalid character")
        return selected

    def _filename(self, filename: str) -> str:
        if not isinstance(filename, str) or not filename.strip():
            raise InstrumentError(f"{self.role}: filename must not be empty")
        selected = filename.strip()
        if any(character in selected for character in ('"', "\r", "\n")):
            raise InstrumentError(f"{self.role}: filename contains an invalid character")
        return f'"{selected}"'

    def _normalized_samples(self, samples: Sequence[float]) -> np.ndarray:
        if len(samples) == 0:
            raise InstrumentError(f"{self.role}: ARB samples cannot be empty")
        if len(samples) < 8:
            raise InstrumentError(f"{self.role}: ARB samples require at least 8 points")
        try:
            values = np.asarray(samples, dtype=np.float64)
        except (TypeError, ValueError) as exc:
            raise InstrumentError(f"{self.role}: ARB samples must be numeric") from exc
        if values.ndim != 1:
            raise InstrumentError(f"{self.role}: ARB samples must be a one-dimensional sequence")
        if not np.isfinite(values).all():
            raise InstrumentError(f"{self.role}: ARB samples must be finite")
        if np.any((values < -1) | (values > 1)):
            raise InstrumentError(f"{self.role}: ARB samples must be in the range -1 to +1")
        return values

    def _read_csv_samples(self, path: Path) -> tuple[list[float], float | None]:
        if not path.is_file():
            raise InstrumentError(f"{self.role}: CSV file not found: {path}")
        try:
            with path.open("r", encoding="utf-8-sig", newline="") as csv_file:
                rows = list(csv.reader(csv_file))
        except OSError as exc:
            raise InstrumentError(f"{self.role}: cannot read CSV file '{path}': {exc}") from exc
        rows = [row for row in rows if row and any(cell.strip() for cell in row)]
        if not rows:
            raise InstrumentError(f"{self.role}: CSV file is empty: {path}")
        numeric_rows: list[list[float]] = []
        header_skipped = False
        for row_number, row in enumerate(rows, start=1):
            if len(row) not in {1, 2}:
                raise InstrumentError(
                    f"{self.role}: CSV row {row_number} must contain one or two columns"
                )
            try:
                numeric_rows.append([float(cell.strip()) for cell in row])
            except ValueError:
                if row_number == 1 and len(row) in {1, 2}:
                    header_skipped = True
                    continue
                raise InstrumentError(
                    f"{self.role}: CSV row {row_number} contains a non-numeric value"
                ) from None
        if header_skipped:
            rows = rows[1:]
        if not numeric_rows:
            raise InstrumentError(f"{self.role}: CSV file contains no sample values")
        if any(len(row) != len(numeric_rows[0]) for row in numeric_rows):
            raise InstrumentError(f"{self.role}: CSV columns are inconsistent")
        if len(numeric_rows[0]) == 1:
            return [row[0] for row in numeric_rows], None

        times = [row[0] for row in numeric_rows]
        samples = [row[1] for row in numeric_rows]
        intervals = np.diff(np.asarray(times, dtype=np.float64))
        if len(intervals) == 0:
            raise InstrumentError(f"{self.role}: CSV time column requires at least two samples")
        if not np.isfinite(intervals).all() or np.any(intervals <= 0):
            raise InstrumentError(f"{self.role}: CSV time values must increase")
        interval = float(np.mean(intervals))
        tolerance = max(abs(interval) * 1e-9, 1e-15)
        if not np.allclose(intervals, interval, rtol=1e-9, atol=tolerance):
            raise InstrumentError(f"{self.role}: CSV samples are not equally spaced")
        return samples, 1 / interval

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

    def _choice(self, value: str, choices: set[str], description: str) -> str:
        if not isinstance(value, str) or value.strip().upper() not in choices:
            supported = ", ".join(sorted(choices))
            raise InstrumentError(
                f"{self.role}: {description} must be one of {supported}"
            )
        return value.strip().upper()

    def _finite(self, value: float, description: str) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise InstrumentError(f"{self.role}: {description} must be a number")
        result = float(value)
        if not math.isfinite(result):
            raise InstrumentError(f"{self.role}: {description} must be finite")
        return result

    def _positive_finite(self, value: float, description: str) -> float:
        result = self._finite(value, description)
        if result <= 0:
            raise InstrumentError(f"{self.role}: {description} must be greater than zero")
        return result

    def _percentage(self, value: float, description: str, *, minimum: float) -> float:
        percent = self._finite(value, description)
        if not minimum <= percent <= 99.99:
            raise InstrumentError(
                f"{self.role}: {description} must be between {minimum:g} and 99.99"
            )
        return percent

    def _require_bool(self, value: bool, description: str) -> None:
        if not isinstance(value, bool):
            raise InstrumentError(f"{self.role}: {description} must be a bool")
