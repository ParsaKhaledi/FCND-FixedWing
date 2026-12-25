"""Monotonic bridge timestamps and a ROS-style ``/clock`` stream.

Unity boot time can restart. PX4 HIL stamps and ``/clock`` must not go
backwards, so the bridge owns a monotonic microsecond clock that starts at
process launch and never rewinds. Unity ``time_boot_ms`` is ignored.
"""

from __future__ import annotations

import socket
import threading
import time


class MonotonicClock:
    def __init__(self) -> None:
        self._t0 = time.monotonic()
        self._last_usec = 0

    def now_usec(self) -> int:
        usec = int((time.monotonic() - self._t0) * 1_000_000)
        if usec < self._last_usec:
            usec = self._last_usec
        self._last_usec = usec
        return usec

    def now_msec(self) -> int:
        return self.now_usec() // 1000

    def observe_unity_boot_ms(self, _time_boot_ms: int) -> int:
        """Unity boot time is not the bridge clock. A restart must not rewind."""
        return self.now_usec()


def serve_clock(
    clock: MonotonicClock,
    host: str,
    port: int,
    stop: threading.Event,
    hz: float = 50.0,
) -> None:
    """Publish ``sec nsec`` lines from the monotonic clock.

    This is the bridge ``/clock`` source. It does not follow Unity boot time
    and it does not rewind if the player restarts.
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
