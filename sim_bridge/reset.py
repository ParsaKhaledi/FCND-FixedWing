"""Sim reset hook equivalent in role to landing ``/rl_landing/reset``.

The landing ready check is: aircraft on the ground, speed 0, within 5 m of
``PX4_HOME_*``, still in preflight. The current Unity player cannot respawn
on the pad, so this hook reports BLOCKED and does not claim ready.
"""

from __future__ import annotations

import socket
import threading
from dataclasses import dataclass

from sim_bridge.capability import current_player_capability
from sim_bridge.config import BridgeConfig

READY = "ready"
BUSY = "BUSY"
TIMEOUT = "TIMEOUT"
FAILED = "FAILED"
BLOCKED = "BLOCKED"


@dataclass
class ResetResult:
    status: str
    message: str

    def wire(self) -> bytes:
        if self.status == READY:
            return b"OK\n"
        if self.status == BUSY:
            return b"BUSY\n"
        if self.status == BLOCKED:
            return f"BLOCKED {self.message}\n".encode()
        return f"{self.status}\n".encode()


class ResetHook:
    def __init__(self, config: BridgeConfig | None = None) -> None:
        self.config = config or BridgeConfig.from_env()
        self._lock = threading.Lock()
        self._busy = False

    def request_reset(self) -> ResetResult:
        if not self._lock.acquire(blocking=False):
            return ResetResult(BUSY, "reset already in progress")
        self._busy = True
        try:
            cap = current_player_capability()
            if not self.config.pad_reset_supported or not cap.pad_reset:
                return ResetResult(
                    BLOCKED,
                    "Unity player cannot respawn on the pad",
                )
            # A later player that can respawn would: stop actuators, shut PX4
            # down, ask Unity to reset onto the pad, reconnect TCP 5760, set
            # SUB_MODE_MANUAL, start PX4, then report ready. That path stays
            # unimplemented until the player provides pad respawn.
            return ResetResult(FAILED, "pad reset path is not implemented")
        finally:
            self._busy = False
            self._lock.release()


def serve_reset(hook: ResetHook, host: str, port: int, stop: threading.Event) -> None:
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen(4)
    server.settimeout(0.5)
    try:
        while not stop.is_set():
            try:
                conn, _addr = server.accept()
            except TimeoutError:
                continue
            threading.Thread(target=_handle, args=(hook, conn), daemon=True).start()
    finally:
        server.close()


def _handle(hook: ResetHook, conn: socket.socket) -> None:
    conn.settimeout(5.0)
    try:
        data = b""
        while b"\n" not in data and len(data) < 64:
            chunk = conn.recv(64)
            if not chunk:
                break
            data += chunk
        command = data.strip()
        if command not in {b"RESET", b"reset"}:
            conn.sendall(b"FAILED unknown\n")
            return
        result = hook.request_reset()
        conn.sendall(result.wire())
    finally:
        conn.close()
