"""Load wiring for DUT logical rails and GPIO signals."""

from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict

from hpat.core.errors import ConfigError


class FixtureConfig(BaseModel):
    """Map logical rail and GPIO names to physical channel and pin numbers."""

    model_config = ConfigDict(extra="forbid", strict=True)
    psu_channels: dict[str, int]
    gpio_pins: dict[str, int]


def load_fixture(path: Path) -> FixtureConfig:
    """Read and validate a fixture YAML file."""
    try:
        return FixtureConfig.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")))
    except (OSError, ValueError, yaml.YAMLError) as exc:
        raise ConfigError(f"Invalid fixture {path}: {exc}") from exc
