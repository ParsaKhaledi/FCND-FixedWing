from sim_bridge.actuators import (
    FLAP_CHANNELS_DROPPED,
    MIN_ACTUATOR_HZ,
    HoldLastCommand,
    hil_controls_to_unity,
    idle_controls,
)
from sim_bridge.config import BridgeConfig


def test_maps_sih_channel_order() -> None:
    controls = [0.2, -0.3, 0.4, 0.7] + [0.0] * 12
    mapped = hil_controls_to_unity(controls)
    assert mapped.aileron == 0.2
    assert mapped.elevator == -0.3
    assert mapped.rudder == 0.4
    assert mapped.throttle == 0.7
    assert mapped.as_list() == [0.2, -0.3, 0.4, 0.7]


def test_clamps_surfaces_and_throttle() -> None:
    mapped = hil_controls_to_unity([2.0, -2.0, 1.5, 1.4])
    assert mapped.aileron == 1.0
    assert mapped.elevator == -1.0
    assert mapped.rudder == 1.0
    assert mapped.throttle == 1.0


def test_negative_throttle_is_scaled_from_minus_one_one() -> None:
    mapped = hil_controls_to_unity([0.0, 0.0, 0.0, -1.0])
    assert mapped.throttle == 0.0
    mapped = hil_controls_to_unity([0.0, 0.0, 0.0, 0.0])
    assert mapped.throttle == 0.0


def test_idle_is_zero() -> None:
    idle = idle_controls()
    assert idle.as_list() == [0.0, 0.0, 0.0, 0.0]


def test_flaps_are_dropped() -> None:
    mapped = hil_controls_to_unity([0.1, 0.2, 0.3, 0.4, 0.9, 0.8])
    assert FLAP_CHANNELS_DROPPED is True
    assert mapped.as_list() == [0.1, 0.2, 0.3, 0.4]


def test_hold_last_on_px4_pause() -> None:
    held = HoldLastCommand()
    first = held.update_from_hil([0.1, -0.2, 0.3, 0.5])
    paused = held.update_from_hil(None)
    assert paused == first
    assert held.on_px4_pause() == first


def test_actuator_rate_is_at_least_50_hz() -> None:
    assert MIN_ACTUATOR_HZ >= 50.0
    assert BridgeConfig().actuator_hz >= 50.0
    assert BridgeConfig().speed_factor == 1.0
