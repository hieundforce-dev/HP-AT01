"""Common interface for device-under-test controllers."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

from hpat.core.config import BenchConfig
from hpat.drivers.base import Instrument
from hpat.dut.fixture import FixtureConfig


class Dut(ABC):
    """A DUT model connected to the instruments on one fixture."""

    required_instruments: tuple[str, ...] = ()
    simulation_only: bool = False

    def __init__(
        self, instruments: Mapping[str, Instrument], bench: BenchConfig, fixture: FixtureConfig
    ) -> None:
        self.instruments = instruments
        self.bench = bench
        self.fixture = fixture

    @abstractmethod
    def turn_on(self) -> None:
        """Bring the DUT to the test-ready state."""

    @abstractmethod
    def turn_off(self) -> None:
        """Bring the DUT to a safe state, including after a partial startup."""

    @abstractmethod
    def handle_fault(self, error: BaseException) -> None:
        """Handle a failed measurement or startup before shutdown."""

    @abstractmethod
    def validate_setting(self, name: str, value: int) -> None:
        """Validate a named setting without accessing instruments."""

    @abstractmethod
    def write_setting(self, name: str, value: int) -> None:
        """Apply a validated value to a named setting."""

    @abstractmethod
    def read_setting(self, name: str) -> int:
        """Read the current value of a named setting."""
