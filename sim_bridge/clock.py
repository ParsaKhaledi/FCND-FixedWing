"""Monotonic bridge timestamps.

Unity boot time can restart. ROS ``/clock`` and PX4 HIL stamps must not go
backwards, so the bridge owns a monotonic microsecond clock that starts at
process launch and never rewinds.
"""

from __future__ import annotations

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
