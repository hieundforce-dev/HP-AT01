"""Power and register control for the synthetic PMIC."""

import logging
from collections.abc import Mapping

from hpat.core.config import BenchConfig
from hpat.core.errors import ConfigError, PlanError, SafetyError
from hpat.drivers.base import Instrument
from hpat.drivers.sim.instruments import SimFt232h, SimPsu
from hpat.dut.base import Dut
from hpat.dut.fixture import FixtureConfig

from .limits import VIN_ABSOLUTE_MAX_V, VIN_CURRENT_LIMIT_A, VIN_TEST_V
from .registers import I2C_ADDRESS, SETTINGS

logger = logging.getLogger(__name__)


class DemoPmic(Dut):
    """Demonstrate a DUT lifecycle without accessing real hardware."""

    required_instruments = ("psu", "ft232h")
    simulation_only = True

    def __init__(
        self, instruments: Mapping[str, Instrument], bench: BenchConfig, fixture: FixtureConfig
    ) -> None:
        super().__init__(instruments, bench, fixture)
        psu = instruments.get("psu")
        bridge = instruments.get("ft232h")
        if not isinstance(psu, SimPsu) or not isinstance(bridge, SimFt232h):
            raise ConfigError("demo_pmic requires simulated GPD-3303S and FT232H")
        self.psu = psu
        self.bridge = bridge
        channel = fixture.psu_channels.get("VIN")
        enable_pin = fixture.gpio_pins.get("EN")
        if (
            channel is None
            or channel not in (1, 2)
            or enable_pin is None
            or enable_pin not in range(8)
        ):
            raise ConfigError("demo_pmic fixture requires VIN on PSU CH1/CH2 and EN on GPIO 0–7")
        self.channel = channel
        self.enable_pin = enable_pin
        safety = bench.safety
        if (
            VIN_TEST_V >= VIN_ABSOLUTE_MAX_V
            or safety.max_voltage_v < VIN_TEST_V
            or safety.max_current_a < VIN_CURRENT_LIMIT_A
            or (
                safety.max_power_w is not None
                and safety.max_power_w < VIN_TEST_V * VIN_CURRENT_LIMIT_A
            )
        ):
            raise SafetyError("demo_pmic VIN setpoint exceeds the DUT or bench limits")

    def turn_on(self) -> None:
        """Hold EN low, establish VIN, then enable the DUT."""
        self.bridge.set_gpio(self.enable_pin, False)
        self.psu.write("OUT0")
        self.psu.write(f"ISET{self.channel}:{VIN_CURRENT_LIMIT_A:.3f}")
        self.psu.write(f"VSET{self.channel}:{VIN_TEST_V:.3f}")
        self.psu.write("OUT1")
        self.write_setting("MODE", 0)
        self.bridge.set_gpio(self.enable_pin, True)

    def turn_off(self) -> None:
        """Lower EN and shut off the PSU even if lowering EN fails."""
        try:
            self.bridge.set_gpio(self.enable_pin, False)
        finally:
            self.psu.write("OUT0")
        if any(self.psu.output.values()):
            raise SafetyError("demo_pmic PSU output is still enabled")

    def handle_fault(self, error: BaseException) -> None:
        """Record the VIN and enable state before shutdown."""
        logger.warning(
            "demo_pmic fault: VIN output=%s EN=%s: %s",
            self.psu.output[self.channel],
            self.bridge.gpio_state & (1 << self.enable_pin) != 0,
            error,
        )

    def validate_setting(self, name: str, value: int) -> None:
        """Check that the setting exists and the value fits its field."""
        if name not in SETTINGS:
            raise PlanError(f"demo_pmic: unknown setting {name!r}")
        _, maximum = SETTINGS[name]
        if not 0 <= value <= maximum:
            raise PlanError(f"demo_pmic: {name} must be in 0..{maximum}")

    def write_setting(self, name: str, value: int) -> None:
        """Write a named setting through the simulated bridge."""
        self.validate_setting(name, value)
        register, _ = SETTINGS[name]
        self.bridge.i2c_write(I2C_ADDRESS, register, value)

    def read_setting(self, name: str) -> int:
        """Read a named setting through the simulated bridge."""
        self.validate_setting(name, 0)
        register, mask = SETTINGS[name]
        return self.bridge.i2c_read(I2C_ADDRESS, register) & mask
