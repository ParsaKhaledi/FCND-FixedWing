from sim_bridge.actuators import hil_controls_to_unity, idle_controls


def test_maps_sih_channel_order() -> None:
    controls = [0.2, -0.3, 0.4, 0.7] + [0.0] * 12
    mapped = hil_controls_to_unity(controls)
    assert mapped.aileron == 0.2
    assert mapped.elevator == -0.3
    assert mapped.rudder == 0.4
    assert mapped.throttle == 0.7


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
