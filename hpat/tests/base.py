"""Base types shared by test-item plugins."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping
from dataclasses import dataclass

from hpat.drivers.base import Instrument


@dataclass(frozen=True)
class TestContext:
    """Resources made available to a test item during execution."""

    simulation: bool
    instruments: Mapping[str, Instrument]


@dataclass(frozen=True)
class Measurement:
    """One numeric measurement produced by a test item."""

    value: float
    unit: str
    measurement: str
    condition: str = ""
    rail: str = ""
    notes: str = ""
    expected_value: float | None = None


class BaseTest(ABC):
    """Interface implemented by each registered test item."""

    item_name: str
    required_columns: tuple[str, ...] = ()
    required_instruments: tuple[str, ...] = ()

    @abstractmethod
    def parse_case(self, row: Mapping[str, str]) -> Mapping[str, object]:
        """Validate and convert one enabled CSV row."""

    @abstractmethod
    def measure(self, case: Mapping[str, object], context: TestContext) -> Measurement:
        """Run one measurement for a test case."""
