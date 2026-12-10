"""Registry for available test-item plugins."""

from __future__ import annotations

from hpat.core.errors import PlanError
from hpat.tests.base import BaseTest
from hpat.tests.dummy import DummyTest
from hpat.tests.dut_setting import DutSettingTest
from hpat.tests.i2c_reg import I2cRegisterTest

_TESTS: dict[str, type[BaseTest]] = {
    DummyTest.item_name: DummyTest,
    DutSettingTest.item_name: DutSettingTest,
    I2cRegisterTest.item_name: I2cRegisterTest,
}


def create_test(item_name: str) -> BaseTest:
    """Create a plugin by its plan ``test_item`` name."""
    try:
        test_class = _TESTS[item_name]
    except KeyError as exc:
        available = ", ".join(sorted(_TESTS))
        raise PlanError(
            f"Unknown test_item '{item_name}'. Available test items: {available}"
        ) from exc
    return test_class()


def list_tests() -> list[BaseTest]:
    """Return registered plugins in stable name order."""
    return [test_class() for _, test_class in sorted(_TESTS.items())]
