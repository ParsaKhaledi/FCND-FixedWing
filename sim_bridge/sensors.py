"""Build PX4 HIL_SENSOR / HIL_GPS from Unity telemetry.

Unity local position is not fed to PX4 as an external pose. Mag is required
and is synthesized unless a later capture finds a magnetometer on the wire.
Airspeed uses Unity airspeed when present; otherwise ground-speed magnitude
with a no-wind assumption, matching the FCND Python proxy. That proxy is
wrong if Unity has wind.

When SCALED_IMU is absent, specific force is gravity plus the NED velocity
derivative, rotated into the body frame. Stationary gravity alone is used
only when the aircraft is not moving.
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
# Unity pose older than this is not a live sample.
STALE_SAMPLE_S = 0.3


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
    accel_ned: tuple[float, float, float] | None = None
    mag_body_gauss: tuple[float, float, float] | None = None
    abs_pressure_hpa: float | None = None
    airspeed_mps: float | None = None
    scenario_id: int = 0
    last_update_mono: float = 0.0
    last_velocity_mono: float = 0.0
    origin_down_m: float | None = None
    seen_local_position: bool = False
    seen_attitude: bool = False
    message_counts: dict[str, int] = field(default_factory=dict)

    def note(self, name: str) -> None:
        self.message_counts[name] = self.message_counts.get(name, 0) + 1

    def mark_update(self, now_mono: float) -> None:
        self.last_update_mono = now_mono

    def note_velocity(self, vn: float, ve: float, vd: float, now_mono: float) -> None:
        if self.last_velocity_mono > 0.0:
            dt = now_mono - self.last_velocity_mono
            if 0.0 < dt <= 0.5:
                self.accel_ned = (
                    (vn - self.vn_mps) / dt,
                    (ve - self.ve_mps) / dt,
                    (vd - self.vd_mps) / dt,
                )
        self.vn_mps = vn
        self.ve_mps = ve
        self.vd_mps = vd
        self.last_velocity_mono = now_mono

    def pose_ready(self) -> bool:
        return self.seen_local_position and self.seen_attitude

    def sample_is_fresh(self, now_mono: float, stale_s: float = STALE_SAMPLE_S) -> bool:
        if not self.pose_ready() or self.last_update_mono <= 0.0:
            return False
        return (now_mono - self.last_update_mono) <= stale_s


def ground_speed(state: UnityState) -> float:
    return math.sqrt(state.vn_mps**2 + state.ve_mps**2 + state.vd_mps**2)


def pitot_airspeed(state: UnityState) -> float:
    if state.airspeed_mps is not None and math.isfinite(state.airspeed_mps):
        return max(0.0, float(state.airspeed_mps))
    return ground_speed(state)


def specific_force_body(state: UnityState) -> tuple[float, float, float]:
    """Body FRD specific force. Uses SCALED_IMU when present."""
    if state.accel_body is not None:
        return state.accel_body
    an, ae, ad = state.accel_ned if state.accel_ned is not None else (0.0, 0.0, 0.0)
    # Accelerometer specific force is a_ned - g_ned, g_ned = (0, 0, +g).
    return quat_rotate_ned_to_body(state.q_wxyz, (an, ae, ad - GRAVITY))


def amsl_altitude_m(state: UnityState, home_alt_m: float) -> float:
    """Height AMSL from pad-relative down. Home altitude is included."""
    return home_alt_m - state.down_m


def synthesize_hil_sensor(
    state: UnityState,
    time_usec: int,
    home_alt_m: float = 0.0,
) -> dict[str, float | int]:
    ax, ay, az = specific_force_body(state)
    if state.mag_body_gauss is not None:
        mx, my, mz = state.mag_body_gauss
    else:
        mx, my, mz = quat_rotate_ned_to_body(state.q_wxyz, PAD_MAG_NED_GAUSS)
    alt = amsl_altitude_m(state, home_alt_m)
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


def placeholder_hil_state() -> UnityState:
    """Stationary pad-home pose used only to boot PX4 before Unity is live."""
    state = UnityState(seen_local_position=True, seen_attitude=True)
    state.origin_down_m = 0.0
    return state
