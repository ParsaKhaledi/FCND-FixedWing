"""Monotonic bridge timestamps and a ROS-style ``/clock`` stream.

Unity boot time can restart. PX4 HIL stamps and ``/clock`` must not go
backwards, so the bridge owns a monotonic microsecond clock. A process
restart resumes from a persisted stamp so PX4 ``CLOCK_MONOTONIC`` does not
jump backward. Unity ``time_boot_ms`` is ignored.
"""

from __future__ import annotations

import os
import socket
import threading
import time
from pathlib import Path


class MonotonicClock:
    def __init__(self, state_path: str | os.PathLike[str] | None = None) -> None:
        self._lock = threading.Lock()
        self._t0 = time.monotonic()
        self._state_path = Path(state_path) if state_path else None
        persisted = self._read_persisted()
        self._base_usec = persisted
        self._last_usec = persisted
        self._last_persist = 0.0

    def now_usec(self) -> int:
        with self._lock:
            elapsed = int((time.monotonic() - self._t0) * 1_000_000)
            usec = self._base_usec + elapsed
            if usec < self._last_usec:
                usec = self._last_usec
            self._last_usec = usec
            self._persist_locked(usec)
            return usec

    def now_msec(self) -> int:
        return self.now_usec() // 1000

    def observe_unity_boot_ms(self, _time_boot_ms: int) -> int:
        """Unity boot time is not the bridge clock. A restart must not rewind."""
        return self.now_usec()

    def _read_persisted(self) -> int:
        if self._state_path is None or not self._state_path.is_file():
            return 0
        try:
            raw = self._state_path.read_text(encoding="utf-8").strip()
            return max(0, int(raw))
        except (OSError, ValueError):
            return 0

    def _persist_locked(self, usec: int) -> None:
        if self._state_path is None:
            return
        now = time.monotonic()
        if now - self._last_persist < 0.2 and usec - self._base_usec > 0:
            return
        self._last_persist = now
        try:
            self._state_path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self._state_path.with_suffix(self._state_path.suffix + ".tmp")
            tmp.write_text(str(usec), encoding="utf-8")
            tmp.replace(self._state_path)
        except OSError:
            pass


def serve_clock(
    clock: MonotonicClock,
    host: str,
    port: int,
    stop: threading.Event,
    hz: float = 50.0,
) -> None:
    """Publish ``sec nsec`` lines from the monotonic clock.

    This is the bridge ``/clock`` source. It does not follow Unity boot time
    and it does not rewind if the player or the bridge restarts.
    """
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen(4)
    server.settimeout(0.2)
    clients: list[socket.socket] = []
    period = 1.0 / max(hz, 1.0)
    try:
        while not stop.is_set():
            try:
                conn, _addr = server.accept()
                conn.settimeout(0.0)
                clients.append(conn)
            except TimeoutError:
                pass
            usec = clock.now_usec()
            line = f"{usec // 1_000_000} {(usec % 1_000_000) * 1000}\n".encode()
            alive: list[socket.socket] = []
            for client in clients:
                try:
                    client.sendall(line)
                    alive.append(client)
                except OSError:
                    try:
                        client.close()
                    except OSError:
                        pass
            clients = alive
            stop.wait(period)
    finally:
        for client in clients:
            try:
                client.close()
            except OSError:
                pass
        server.close()
