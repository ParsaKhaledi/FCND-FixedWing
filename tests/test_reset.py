import socket
import threading
import time

from sim_bridge.config import BridgeConfig
from sim_bridge.reset import BLOCKED, ResetHook, serve_reset


def test_reset_reports_blocked_until_pad_respawn() -> None:
    hook = ResetHook(BridgeConfig(pad_reset_supported=False))
    result = hook.request_reset()
    assert result.status == BLOCKED
    assert b"BLOCKED" in result.wire()
    assert b"pad" in result.wire()


def test_reset_socket_answers_blocked() -> None:
    hook = ResetHook(BridgeConfig())
    stop = threading.Event()
    port = 45991
    thread = threading.Thread(
        target=serve_reset,
        args=(hook, "127.0.0.1", port, stop),
        daemon=True,
    )
    thread.start()
    time.sleep(0.1)
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=2.0) as sock:
            sock.sendall(b"RESET\n")
            reply = sock.recv(128)
        assert reply.startswith(b"BLOCKED")
    finally:
        stop.set()
