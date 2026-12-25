"""TCP server for PX4 ``simulator_mavlink``.

PX4 v1.18 ``simulator_mavlink start -c 4560`` connects as a TCP client to
localhost. Compose sets ``PX4_SIM_HOSTNAME`` so PX4 uses ``-h <bridge> 4560``.
This process listens with pymavlink ``tcpin`` and speaks HIL: send sensors,
read ``HIL_ACTUATOR_CONTROLS``.
"""

from __future__ import annotations

import os
from typing import Any

os.environ.setdefault("MAVLINK20", "1")


class Px4HilLink:
    def __init__(self, host: str, port: int) -> None:
        self.host = host
        self.port = port
        self._conn: Any | None = None
        self.last_controls: list[float] = [0.0] * 16

    def listen(self) -> None:
        from pymavlink import mavutil

        url = f"tcpin:{self.host}:{self.port}"
        self._conn = mavutil.mavlink_connection(
            url,
            source_system=1,
            source_component=51,
        )

    def accept(self, timeout_s: float = 1.0) -> bool:
        if self._conn is None:
            self.listen()
        assert self._conn is not None
        msg = self._conn.recv_match(blocking=True, timeout=timeout_s)
        if msg is None:
            # tcpin accepts on first traffic; a silent connect is still open.
            return bool(getattr(self._conn, "port", None))
        if msg.get_type() == "HIL_ACTUATOR_CONTROLS":
            self.last_controls = [float(v) for v in msg.controls]
        return True

    @property
    def connected(self) -> bool:
        return self._conn is not None and getattr(self._conn, "port", None) is not None

    def close(self) -> None:
        if self._conn is not None:
            try:
                self._conn.close()
            except Exception:
                pass
            self._conn = None

    def send_heartbeat(self) -> None:
        if self._conn is None:
            return
        self._conn.mav.heartbeat_send(6, 8, 0, 0, 4)

    def send_hil_sensor(self, sample: dict[str, float | int]) -> None:
        if self._conn is None:
            return
        self._conn.mav.hil_sensor_send(
            int(sample["time_usec"]),
            float(sample["xacc"]),
            float(sample["yacc"]),
            float(sample["zacc"]),
            float(sample["xgyro"]),
            float(sample["ygyro"]),
            float(sample["zgyro"]),
            float(sample["xmag"]),
            float(sample["ymag"]),
            float(sample["zmag"]),
            float(sample["abs_pressure"]),
            float(sample["diff_pressure"]),
            float(sample["pressure_alt"]),
            float(sample["temperature"]),
            int(sample["fields_updated"]),
            int(sample["id"]),
        )

    def send_hil_gps(self, sample: dict[str, float | int]) -> None:
        if self._conn is None:
            return
        self._conn.mav.hil_gps_send(
            int(sample["time_usec"]),
            int(sample["fix_type"]),
            int(sample["lat"]),
            int(sample["lon"]),
            int(sample["alt"]),
            int(sample["eph"]),
            int(sample["epv"]),
            int(sample["vel"]),
            int(sample["vn"]),
            int(sample["ve"]),
            int(sample["vd"]),
            int(sample["cog"]),
            int(sample["satellites_visible"]),
        )

    def poll_actuators(self) -> list[float] | None:
        if self._conn is None:
            return None
        latest = None
        while True:
            msg = self._conn.recv_match(blocking=False)
            if msg is None:
                break
            if msg.get_type() == "HIL_ACTUATOR_CONTROLS":
                latest = [float(v) for v in msg.controls]
                self.last_controls = latest
        return latest
