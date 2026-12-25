"""Runtime configuration for the FCND-SIM bridge."""

from __future__ import annotations

import os
from dataclasses import dataclass


def _env_float(name: str, default: float) -> float:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    return float(raw)


def _env_int(name: str, default: int) -> int:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    return int(raw)


@dataclass(frozen=True)
class BridgeConfig:
    """Ports and pad-home defaults.

    PX4 ``simulator_mavlink start -c 4560`` connects as a TCP client, so this
    process listens on 4560. Unity listens on TCP 5760 after the README
    **Run Python code** step. Pad home matches the landing stack.
    """

    px4_hil_host: str = "127.0.0.1"
    px4_hil_port: int = 4560
    unity_host: str = "127.0.0.1"
    unity_port: int = 5760
    reset_host: str = "127.0.0.1"
    reset_port: int = 4599
    clock_host: str = "127.0.0.1"
    clock_port: int = 4570
    clock_state_path: str = "/tmp/fcnd_sim_bridge_clock"
    speed_factor: float = 1.0
    home_lat_deg: float = 47.397742
    home_lon_deg: float = 8.545594
    home_alt_m: float = 0.0
    hil_sensor_hz: float = 250.0
    hil_gps_hz: float = 30.0
    actuator_hz: float = 50.0
    unity_connect_timeout_s: float = 5.0
    # Current Unity player 0.2.1 has no pad scenario and no documented MAVLink
    # reset. Keep this false until a later player can respawn on the pad.
    pad_reset_supported: bool = False
    pad_scenario_id: int = 14

    @classmethod
    def from_env(cls) -> BridgeConfig:
        return cls(
            px4_hil_host=os.environ.get("PX4_HIL_HOST", "127.0.0.1"),
            px4_hil_port=_env_int("PX4_HIL_PORT", 4560),
            unity_host=os.environ.get("UNITY_HOST", "127.0.0.1"),
            unity_port=_env_int("UNITY_PORT", 5760),
            reset_host=os.environ.get("RESET_HOST", "127.0.0.1"),
            reset_port=_env_int("RESET_PORT", 4599),
            clock_host=os.environ.get("CLOCK_HOST", "127.0.0.1"),
            clock_port=_env_int("CLOCK_PORT", 4570),
            clock_state_path=os.environ.get("FCND_CLOCK_STATE", "/tmp/fcnd_sim_bridge_clock"),
            speed_factor=_env_float("PX4_SIM_SPEED_FACTOR", 1.0),
            home_lat_deg=_env_float("PX4_HOME_LAT", 47.397742),
            home_lon_deg=_env_float("PX4_HOME_LON", 8.545594),
            home_alt_m=_env_float("PX4_HOME_ALT", 0.0),
            pad_reset_supported=os.environ.get("FCND_PAD_RESET", "0") == "1",
        )
