"""GCS client for Unity MAVLink TCP 5760.

README start sequence: Unity must already be waiting after **Run Python
code**. Connecting first stalls. This client uses ``SUB_MODE_MANUAL`` and
``cmd_controls`` packing from Udacidrone: ``SET_ACTUATOR_CONTROL_TARGET``
group 1, four surfaces plus throttle. Mixed Unity modes are not used.
"""

from __future__ import annotations

import os
import time
from typing import Any

from sim_bridge.actuators import UnityControls, idle_controls
from sim_bridge.control_owner import BRIDGE_UNITY_MODE, FORBIDDEN_BRIDGE_MODES
from sim_bridge.sensors import UnityState

os.environ.setdefault("MAVLINK20", "1")

# Udacidrone PlaneMode.SUB_MODE_MANUAL and PX4 OFFBOARD main mode.
SUB_MODE_MANUAL = 1
PX4_CUSTOM_MAIN_OFFBOARD = 6
MAV_MODE_FLAG_CUSTOM_MODE_ENABLED = 1


class UnityLink:
    def __init__(self, host: str, port: int, timeout_s: float = 5.0) -> None:
        self.host = host
        self.port = port
        self.timeout_s = timeout_s
        self._conn: Any | None = None
        self.state = UnityState()
        self._last_mode_sent = 0.0

    @property
    def connected(self) -> bool:
        return self._conn is not None

    def connect(self) -> None:
        from pymavlink import mavutil

        url = f"tcp:{self.host}:{self.port}"
        self._conn = mavutil.mavlink_connection(
            url,
            source_system=255,
            source_component=190,
        )
        deadline = time.monotonic() + self.timeout_s
        while time.monotonic() < deadline:
            self.send_gcs_heartbeat()
            msg = self._conn.recv_match(type="HEARTBEAT", blocking=True, timeout=0.5)
            if msg is not None:
                self._ingest(msg)
                return
        raise TimeoutError(
            f"no Unity HEARTBEAT on {url} within {self.timeout_s:.0f}s; "
            "README: click Run Python code before connecting"
        )

    def close(self) -> None:
        if self._conn is not None:
            try:
                self._conn.close()
            except Exception:
                pass
            self._conn = None

    def send_gcs_heartbeat(self) -> None:
        if self._conn is None:
            return
        self._conn.mav.heartbeat_send(6, 8, 0, 0, 0)  # MAV_TYPE_GCS

    def set_manual_mode(self) -> None:
        if self._conn is None:
            return
        if BRIDGE_UNITY_MODE != "SUB_MODE_MANUAL":
            raise RuntimeError("bridge Unity mode must stay SUB_MODE_MANUAL")
        if any(mode == BRIDGE_UNITY_MODE for mode in FORBIDDEN_BRIDGE_MODES):
            raise RuntimeError("mixed Unity modes are forbidden on the bridge")
        self._conn.mav.command_long_send(
            1,
            1,
            176,  # MAV_CMD_DO_SET_MODE
            0,
            float(MAV_MODE_FLAG_CUSTOM_MODE_ENABLED),
            float(PX4_CUSTOM_MAIN_OFFBOARD),
            float(SUB_MODE_MANUAL),
            0,
            0,
            0,
            0,
        )
        self._last_mode_sent = time.monotonic()

    def arm(self) -> None:
        if self._conn is None:
            return
        self._conn.mav.command_long_send(1, 1, 400, 0, 1, 0, 0, 0, 0, 0, 0)

    def send_controls(self, controls: UnityControls, time_usec: int) -> None:
        if self._conn is None:
            return
        packed = controls.as_list() + [0.0, 0.0, 0.0, 0.0]
        self._conn.mav.set_actuator_control_target_send(
            int(time_usec),
            1,
            1,
            1,
            packed,
        )

    def send_idle(self, time_usec: int) -> None:
        self.send_controls(idle_controls(), time_usec)

    def poll(self) -> None:
        if self._conn is None:
            return
        self.send_gcs_heartbeat()
        if time.monotonic() - self._last_mode_sent > 1.0:
            self.set_manual_mode()
        while True:
            msg = self._conn.recv_match(blocking=False)
            if msg is None:
                break
            self._ingest(msg)

    def _ingest(self, msg: Any) -> None:
        name = msg.get_type()
        self.state.note(name)
        if name == "HEARTBEAT":
            # Unity overloads system_status with the scenario number.
            self.state.scenario_id = int(getattr(msg, "system_status", 0))
        elif name == "LOCAL_POSITION_NED":
            now = time.monotonic()
            self.state.north_m = float(msg.x)
            self.state.east_m = float(msg.y)
            self.state.down_m = float(msg.z)
            if self.state.origin_down_m is None:
                self.state.origin_down_m = self.state.down_m
            self.state.note_velocity(float(msg.vx), float(msg.vy), float(msg.vz), now)
            self.state.seen_local_position = True
            self.state.mark_update(now)
        elif name == "ATTITUDE_QUATERNION":
            self.state.q_wxyz = (float(msg.q1), float(msg.q2), float(msg.q3), float(msg.q4))
            self.state.p_rps = float(msg.rollspeed)
            self.state.q_rps = float(msg.pitchspeed)
            self.state.r_rps = float(msg.yawspeed)
            self.state.seen_attitude = True
            self.state.mark_update(time.monotonic())
        elif name == "ATTITUDE":
            from sim_bridge.frames import euler_to_quat

            self.state.q_wxyz = euler_to_quat(float(msg.roll), float(msg.pitch), float(msg.yaw))
            self.state.p_rps = float(msg.rollspeed)
            self.state.q_rps = float(msg.pitchspeed)
            self.state.r_rps = float(msg.yawspeed)
            self.state.seen_attitude = True
            self.state.mark_update(time.monotonic())
        elif name == "SCALED_IMU":
            # Udacidrone stores accel/gyro only. Mag is not on this message.
            self.state.accel_body = (
                float(msg.xacc) / 1000.0 * 9.80665,
                float(msg.yacc) / 1000.0 * 9.80665,
                float(msg.zacc) / 1000.0 * 9.80665,
            )
        elif name == "SCALED_PRESSURE":
            self.state.abs_pressure_hpa = float(msg.press_abs)
        elif name == "VFR_HUD":
            self.state.airspeed_mps = float(msg.airspeed)
        elif name == "GLOBAL_POSITION_INT":
            # Recorded for capture. Pad HIL_GPS is sent only for a pad origin.
            pass
