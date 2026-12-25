from sim_bridge.clock import MonotonicClock


def test_clock_never_goes_backwards() -> None:
    clock = MonotonicClock()
    first = clock.now_usec()
    second = clock.now_usec()
    assert second >= first
    clock._last_usec = second + 1000
    held = clock.now_usec()
    assert held >= second + 1000
