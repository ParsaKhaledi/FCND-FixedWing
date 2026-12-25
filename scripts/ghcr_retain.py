#!/usr/bin/env python3
"""Retain GHCR images after a green e2e on main.

Live e2e is blocked, so this job stays non-gating and exits without deleting
anything until a pad flight can pass.
"""

from __future__ import annotations

import sys

from sim_bridge.capability import blocked_report, current_player_capability


def main() -> int:
    print(blocked_report())
    if not current_player_capability().live_flight_allowed:
        print("retain skipped: e2e cannot pass while Unity start is GUI-only")
        return 2
    print("retain would run after a green pad e2e")
    return 0


if __name__ == "__main__":
    sys.exit(main())
