"""Base types shared by test-item plugins."""

from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from collections.abc import Mapping
from dataclasses import dataclass

from hpat.core.errors import SafetyError
from hpat.drivers.base import Instrument
from hpat.dut.base import Dut

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class TestContext:
    """Resources made available to a test item during execution."""

    simulation: bool
    instruments: Mapping[str, Instrument]
    dut: Dut | None = None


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

    def validate_dut(self, case: Mapping[str, object], dut: Dut | None) -> None:
        """Validate DUT settings and compatibility before opening the bench."""
        return None

    def measure(self, case: Mapping[str, object], context: TestContext) -> Measurement:
        """Measure once, managing the selected DUT through startup and shutdown."""
        dut = context.dut
        self.validate_dut(case, dut)
        if dut is None:
            return self.measure_dut(case, context)

        try:
            logger.info("%s: turning DUT on", self.item_name)
            dut.turn_on()
            return self.measure_dut(case, context)
        except BaseException as error:
            try:
                dut.handle_fault(error)
            except Exception:
                logger.exception("%s: DUT fault handling failed", self.item_name)
            raise
        finally:
            try:
                dut.turn_off()
                logger.info("%s: DUT shutdown complete", self.item_name)
            except Exception as error:
                logger.exception("%s: DUT shutdown failed", self.item_name)
                raise SafetyError("DUT shutdown could not be confirmed; check the bench") from error

    @abstractmethod
    def measure_dut(self, case: Mapping[str, object], context: TestContext) -> Measurement:
        """Perform the test item's measurement."""
