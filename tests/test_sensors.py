import math

from sim_bridge.frames import ned_to_geodetic
from sim_bridge.sensors import (
    HIL_FIELDS,
    UnityState,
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
