"""NED / geodetic helpers for pad-origin Unity state."""

from __future__ import annotations

import math

# WGS84 metres per degree at the landing-stack home latitude.
_METRES_PER_DEG_LAT = 111_320.0


def ned_to_geodetic(
    north_m: float,
    east_m: float,
    down_m: float,
    home_lat_deg: float,
    home_lon_deg: float,
    home_alt_m: float,
) -> tuple[float, float, float]:
    """Map local NED onto home. Altitude is AMSL metres, positive up."""
    lat = home_lat_deg + north_m / _METRES_PER_DEG_LAT
    metres_per_deg_lon = _METRES_PER_DEG_LAT * math.cos(math.radians(home_lat_deg))
    lon = home_lon_deg + east_m / metres_per_deg_lon
    alt = home_alt_m - down_m
    return lat, lon, alt


def isa_pressure_hpa(alt_amsl_m: float) -> float:
    """ISA troposphere static pressure in hPa."""
    # P = P0 * (1 - L*h/T0)^(g*M/(R*L))
    p0 = 1013.25
    return p0 * (1.0 - 2.25577e-5 * alt_amsl_m) ** 5.25588


def isa_temperature_c(alt_amsl_m: float) -> float:
    return 15.0 - 0.0065 * alt_amsl_m


def quat_rotate_ned_to_body(
    q_wxyz: tuple[float, float, float, float],
    ned: tuple[float, float, float],
) -> tuple[float, float, float]:
    """Rotate a NED vector into body FRD with a body-to-NED quaternion."""
    w, x, y, z = q_wxyz
    # Inverse rotation: conjugate quaternion.
    qw, qx, qy, qz = w, -x, -y, -z
    vx, vy, vz = ned
    # t = 2 * cross(q.xyz, v)
    tx = 2.0 * (qy * vz - qz * vy)
    ty = 2.0 * (qz * vx - qx * vz)
    tz = 2.0 * (qx * vy - qy * vx)
    rx = vx + qw * tx + (qy * tz - qz * ty)
    ry = vy + qw * ty + (qz * tx - qx * tz)
    rz = vz + qw * tz + (qx * ty - qy * tx)
    return rx, ry, rz


def euler_to_quat(roll: float, pitch: float, yaw: float) -> tuple[float, float, float, float]:
    cr, sr = math.cos(roll * 0.5), math.sin(roll * 0.5)
    cp, sp = math.cos(pitch * 0.5), math.sin(pitch * 0.5)
    cy, sy = math.cos(yaw * 0.5), math.sin(yaw * 0.5)
    w = cr * cp * cy + sr * sp * sy
    x = sr * cp * cy - cr * sp * sy
    y = cr * sp * cy + sr * cp * sy
    z = cr * cp * sy - sr * sp * cy
    return w, x, y, z


# Zurich-area field used by the landing pad world, converted to Gauss.
# pad.sdf magnetic_field: 6e-06 2.3e-05 -4.2e-05 Tesla (ENU).
# PX4 HIL_SENSOR mag is Gauss in body FRD. ENU (E, N, U) -> NED (N, E, D).
PAD_MAG_NED_GAUSS = (0.23, 0.06, 0.42)
