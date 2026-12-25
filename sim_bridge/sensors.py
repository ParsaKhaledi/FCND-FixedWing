"""Build PX4 HIL_SENSOR / HIL_GPS from Unity telemetry.

Unity local position is not fed to PX4 as an external pose. Mag is required
and is synthesized unless a later capture finds a magnetometer on the wire.
Airspeed uses Unity airspeed when present; otherwise ground-speed magnitude
with a no-wind assumption, matching the FCND Python proxy. That proxy is
wrong if Unity has wind.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

from sim_bridge.frames import (
    PAD_MAG_NED_GAUSS,
    isa_pressure_hpa,
    isa_temperature_c,
    ned_to_geodetic,
    quat_rotate_ned_to_body,
)

# PX4 SimulatorMavlink SensorSource bits.
HIL_ACCEL = 0b111
HIL_GYRO = 0b111000
HIL_MAG = 0b111000000
HIL_DIFF_PRESS = 0b10000000000
HIL_BARO = 0b1101000000000
HIL_FIELDS = HIL_ACCEL | HIL_GYRO | HIL_MAG | HIL_DIFF_PRESS | HIL_BARO

GRAVITY = 9.80665
RHO0 = 1.225


@dataclass
class UnityState:
    north_m: float = 0.0
    east_m: float = 0.0
    down_m: float = 0.0
    vn_mps: float = 0.0
    ve_mps: float = 0.0
    vd_mps: float = 0.0
    q_wxyz: tuple[float, float, float, float] = (1.0, 0.0, 0.0, 0.0)
    p_rps: float = 0.0
    q_rps: float = 0.0
    r_rps: float = 0.0
    accel_body: tuple[float, float, float] | None = None
    mag_body_gauss: tuple[float, float, float] | None = None
    abs_pressure_hpa: float | None = None
    airspeed_mps: float | None = None
    scenario_id: int = 0
    last_update_usec: int = 0
    seen_local_position: bool = False
    seen_attitude: bool = False
    message_counts: dict[str, int] = field(default_factory=dict)

    def note(self, name: str) -> None:
        self.message_counts[name] = self.message_counts.get(name, 0) + 1


def ground_speed(state: UnityState) -> float:
    return math.sqrt(state.vn_mps**2 + state.ve_mps**2 + state.vd_mps**2)


def pitot_airspeed(state: UnityState) -> float:
    if state.airspeed_mps is not None and math.isfinite(state.airspeed_mps):
        return max(0.0, float(state.airspeed_mps))
    return ground_speed(state)


def synthesize_hil_sensor(state: UnityState, time_usec: int) -> dict[str, float | int]:
    if state.accel_body is not None:
        ax, ay, az = state.accel_body
    else:
        # Stationary specific force is -g in NED (up). Rotate into body FRD.
        ax, ay, az = quat_rotate_ned_to_body(state.q_wxyz, (0.0, 0.0, -GRAVITY))
    if state.mag_body_gauss is not None:
        mx, my, mz = state.mag_body_gauss
    else:
        mx, my, mz = quat_rotate_ned_to_body(state.q_wxyz, PAD_MAG_NED_GAUSS)
    alt = -state.down_m
    pressure = (
        state.abs_pressure_hpa if state.abs_pressure_hpa is not None else isa_pressure_hpa(alt)
    )
    tas = pitot_airspeed(state)
    diff_hpa = 0.5 * RHO0 * tas * tas / 100.0
    return {
        "time_usec": int(time_usec),
        "xacc": ax,
        "yacc": ay,
        "zacc": az,
        "xgyro": state.p_rps,
        "ygyro": state.q_rps,
        "zgyro": state.r_rps,
        "xmag": mx,
        "ymag": my,
        "zmag": mz,
        "abs_pressure": pressure,
        "diff_pressure": diff_hpa,
        "pressure_alt": alt,
        "temperature": isa_temperature_c(alt),
        "fields_updated": HIL_FIELDS,
        "id": 0,
    }


def synthesize_hil_gps(
    state: UnityState,
    time_usec: int,
    home_lat_deg: float,
    home_lon_deg: float,
    home_alt_m: float,
) -> dict[str, float | int]:
    lat, lon, alt = ned_to_geodetic(
        state.north_m,
        state.east_m,
        state.down_m,
        home_lat_deg,
        home_lon_deg,
        home_alt_m,
    )
    cog_deg = math.degrees(math.atan2(state.ve_mps, state.vn_mps)) % 360.0
    vel = ground_speed(state)
    return {
        "time_usec": int(time_usec),
        "fix_type": 3,
        "lat": int(round(lat * 1e7)),
        "lon": int(round(lon * 1e7)),
        "alt": int(round(alt * 1000.0)),
        "eph": 100,
        "epv": 150,
        "vel": int(round(vel * 100.0)),
        "vn": int(round(state.vn_mps * 100.0)),
        "ve": int(round(state.ve_mps * 100.0)),
        "vd": int(round(state.vd_mps * 100.0)),
        "cog": int(round(cog_deg * 100.0)),
        "satellites_visible": 10,
    }
