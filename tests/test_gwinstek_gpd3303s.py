"""Tests for the GW Instek GPD-3303S driver."""

from __future__ import annotations

import pytest

from hpat.core.config import InstrumentConfig
from hpat.core.errors import InstrumentError
from hpat.drivers import gwinstek_gpd3303s
from hpat.drivers.gwinstek_gpd3303s import GwinstekGpd3303sDriver
from hpat.drivers.registry import create_instrument


class FakeResource:
    def __init__(self, responses: dict[str, str] | None = None) -> None:
        self.responses = responses or {}
        self.writes: list[str] = []
        self.queries: list[str] = []
        self.query_delays: list[float] = []
        self.query_delay = 0.0

    def write(self, command: str) -> None:
        self.writes.append(command)

    def query(self, command: str) -> str:
        self.queries.append(command)
        self.query_delays.append(self.query_delay)
        return self.responses.get(command, "0")

    def close(self) -> None:
        pass


def make_config(**options: object) -> InstrumentConfig:
    return InstrumentConfig(
        driver="gwinstek_gpd3303s",
        resource="FAKE::INSTR",
        options=options,
    )


def test_setpoints_readbacks_and_documented_query_delays(monkeypatch: pytest.MonkeyPatch) -> None:
    resource = FakeResource(
        {
            "*IDN?": "GW INSTEK,GPD-3303S,SN1,V1.0",
            "VSET2?": "12.345",
            "ISET2?": "1.234",
            "VOUT2?": "12.340",
            "IOUT2?": "1.230",
            "STATUS?": "65",
            "ERR?": "No error",
        }
    )
    sleeps: list[float] = []
    monkeypatch.setattr(gwinstek_gpd3303s.time, "sleep", sleeps.append)
    psu = GwinstekGpd3303sDriver(
        "psu",
        make_config(channel=2, max_voltage_v=25.0, max_current_a=2.0),
        resource_obj=resource,
    )

    psu.set_voltage(12.345)
    psu.set_current_limit(1.234)
    assert psu.identify() == "GW INSTEK,GPD-3303S,SN1,V1.0"
    assert psu.get_voltage_setpoint() == pytest.approx(12.345)
    assert psu.get_current_limit() == pytest.approx(1.234)
    assert psu.measure_voltage() == pytest.approx(12.340)
    assert psu.measure_current() == pytest.approx(1.230)
    assert psu.read_status() == "65"
    assert psu.read_error() == "No error"

    assert resource.writes == ["VSET2:12.345", "ISET2:1.234"]
    assert resource.queries == [
        "*IDN?",
        "VSET2?",
        "ISET2?",
        "VOUT2?",
        "IOUT2?",
        "STATUS?",
        "ERR?",
    ]
    assert resource.query_delays == [0.3, 0.08, 0.08, 0.08, 0.08, 0.4, 0.07]
    assert resource.query_delay == 0.0
    assert sleeps == [0.07, 0.07]


def test_global_output_and_tracking_mode_leave_output_off(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    resource = FakeResource()
    sleeps: list[float] = []
    monkeypatch.setattr(gwinstek_gpd3303s.time, "sleep", sleeps.append)
    psu = GwinstekGpd3303sDriver("psu", make_config(), resource_obj=resource)

    psu.set_output(True)
    psu.set_tracking_mode(1)

    assert resource.writes == ["OUT1", "OUT0", "TRACK1"]
    assert sleeps == [0.07, 0.07, 0.07]
    with pytest.raises(InstrumentError, match="tracking mode must be"):
        psu.set_tracking_mode(3)


def test_setpoints_reject_values_above_configured_or_rated_limits() -> None:
    psu = GwinstekGpd3303sDriver(
        "psu",
        make_config(max_voltage_v=12.0, max_current_a=2.0),
        resource_obj=FakeResource(),
    )

    with pytest.raises(InstrumentError, match="voltage setpoint"):
        psu.set_voltage(12.001)
    with pytest.raises(InstrumentError, match="current setpoint"):
        psu.set_current_limit(2.001)
    with pytest.raises(InstrumentError, match="channel must be"):
        psu.set_voltage(1.0, channel=3)


def test_asrl_resource_uses_manual_serial_settings() -> None:
    resource = FakeResource()
    config = InstrumentConfig(
        driver="gwinstek_gpd3303s",
        resource="ASRL3::INSTR",
        options={"baud_rate": 9600},
    )
    psu = GwinstekGpd3303sDriver("psu", config, resource_obj=resource)

    psu.open()

    assert resource.baud_rate == 9600
    assert resource.data_bits == 8
    assert int(resource.stop_bits) == 10
    assert int(resource.parity) == 0
    assert int(resource.flow_control) == 0


def test_registry_returns_real_gpd_driver() -> None:
    config = make_config()
    psu = create_instrument("psu", config, simulation=False)

    assert isinstance(psu, GwinstekGpd3303sDriver)
