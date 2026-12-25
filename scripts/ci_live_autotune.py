#!/usr/bin/env python3
"""Live Autotune entry. Reports blocked until the pad scenario can start."""

from sim_bridge.capability import blocked_report, current_player_capability

if __name__ == "__main__":
    print(blocked_report())
    cap = current_player_capability()
    raise SystemExit(0 if cap.live_flight_allowed else 2)
