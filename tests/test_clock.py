import socket
import threading
import time

from sim_bridge.clock import MonotonicClock, serve_clock


def test_clock_never_goes_backwards() -> None:
    clock = MonotonicClock()
    first = clock.now_usec()
    second = clock.now_usec()
    assert second >= first
    clock._last_usec = second + 1000
    held = clock.now_usec()
    assert held >= second + 1000


def test_bridge_restart_does_not_rewind_clock(tmp_path) -> None:
    path = tmp_path / "clock"
    first = MonotonicClock(path)
    stamp = first.now_usec()
    path.write_text(str(stamp + 5_000_000), encoding="utf-8")
    restarted = MonotonicClock(path)
    assert restarted.now_usec() >= stamp + 5_000_000


def test_unity_boot_restart_does_not_rewind_clock() -> None:
    clock = MonotonicClock()
    before = clock.observe_unity_boot_ms(50_000)
    after = clock.observe_unity_boot_ms(10)
    assert after >= before


def test_clock_server_emits_monotonic_samples() -> None:
    clock = MonotonicClock()
    stop = threading.Event()
    port = 45701
    thread = threading.Thread(
        target=serve_clock,
        args=(clock, "127.0.0.1", port, stop, 50.0),
        daemon=True,
    )
    thread.start()
    time.sleep(0.1)
    samples: list[int] = []
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=2.0) as sock:
            sock.settimeout(1.0)
            buf = b""
            deadline = time.monotonic() + 0.4
            while time.monotonic() < deadline and len(samples) < 3:
                chunk = sock.recv(128)
                if not chunk:
                    break
                buf += chunk
                while b"\n" in buf:
                    line, buf = buf.split(b"\n", 1)
                    sec, nsec = line.decode().split()
                    samples.append(int(sec) * 1_000_000 + int(nsec) // 1000)
    finally:
        stop.set()
    assert len(samples) >= 2
    assert samples == sorted(samples)
