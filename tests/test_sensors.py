import math

from sim_bridge.frames import ned_to_geodetic
from sim_bridge.origin import pad_mapping_blocked_reason, unity_origin_is_pad
from sim_bridge.sensors import (
    GRAVITY,
    HIL_FIELDS,
    UnityState,
    amsl_altitude_m,
    specific_force_body,
    synthesize_hil_gps,
    synthesize_hil_sensor,
)


def test_pad_origin_maps_to_home() -> None:
    lat, lon, alt = ned_to_geodetic(0.0, 0.0, 0.0, 47.397742, 8.545594, 0.0)
    assert lat == 47.397742
    assert lon == 8.545594
    assert alt == 0.0


def test_east_offset_increases_longitude() -> None:
    _lat, lon, _alt = ned_to_geodetic(0.0, 1743.0, 0.0, 47.397742, 8.545594, 0.0)
    assert lon > 8.545594


def test_hil_sensor_includes_required_fields() -> None:
    state = UnityState(down_m=0.0, seen_attitude=True)
    sample = synthesize_hil_sensor(state, 1234)
    assert sample["time_usec"] == 1234
    assert sample["fields_updated"] == HIL_FIELDS
    # Level specific force is about -g on body Z when NED gravity is +g down
    # and the quaternion is identity (body aligned with NED).
    assert sample["zacc"] < 0.0
    assert math.isfinite(float(sample["xmag"]))
    assert float(sample["abs_pressure"]) > 900.0


def test_hil_gps_uses_pad_home_not_airborne_origin() -> None:
    state = UnityState(north_m=10.0, east_m=20.0, down_m=-30.0)
    gps = synthesize_hil_gps(state, 50, 47.397742, 8.545594, 0.0)
    assert gps["fix_type"] == 3
    assert gps["alt"] == 30000
    assert gps["lat"] != 0


def test_missing_imu_uses_velocity_derivative_when_moving() -> None:
    state = UnityState(seen_attitude=True, seen_local_position=True)
    state.note_velocity(0.0, 0.0, 0.0, 1.0)
    state.note_velocity(4.0, 0.0, 0.0, 1.1)
    ax, ay, az = specific_force_body(state)
    # 4 m/s in 0.1 s is 40 m/s^2 north. Identity attitude keeps that on body X.
    assert ax > 30.0
    assert abs(ay) < 1e-6
    assert az < -GRAVITY + 1.0
    sample = synthesize_hil_sensor(state, 1)
    assert float(sample["xacc"]) > 30.0


def test_airborne_scenario_is_not_pad_origin() -> None:
    state = UnityState(
        down_m=-450.0,
        scenario_id=12,
        seen_local_position=True,
        origin_down_m=-450.0,
    )
    assert unity_origin_is_pad(state) is False
    reason = pad_mapping_blocked_reason(state)
    assert reason is not None
    assert "not" in reason and "pad" in reason


def test_pad_origin_requires_near_zero_down() -> None:
    state = UnityState(
        down_m=-0.4,
        scenario_id=14,
        seen_local_position=True,
        origin_down_m=-0.4,
    )
    assert unity_origin_is_pad(state) is True


def test_baro_altitude_includes_home_alt() -> None:
    state = UnityState(down_m=-10.0)
    assert amsl_altitude_m(state, 100.0) == 110.0
    sample = synthesize_hil_sensor(state, 1, home_alt_m=100.0)
    gps = synthesize_hil_gps(state, 1, 47.397742, 8.545594, 100.0)
    assert sample["pressure_alt"] == 110.0
    assert gps["alt"] == 110000


def test_stale_unity_sample_is_not_fresh() -> None:
    state = UnityState(seen_local_position=True, seen_attitude=True)
    state.mark_update(10.0)
    assert state.sample_is_fresh(10.1) is True
    assert state.sample_is_fresh(10.5) is False
