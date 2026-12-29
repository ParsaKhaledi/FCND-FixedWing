#!/usr/bin/env python3
"""Keep GHCR image builds.

GitHub Container Registry storage is currently free, so this job does not
delete or prune packages. Live e2e is still blocked, and the job stays
non-gating.
"""

from __future__ import annotations

import sys

from sim_bridge.capability import blocked_report, current_player_capability


def main() -> int:
    print(blocked_report())
    print("retain: keeping every GHCR image build; no packages are deleted")
    if not current_player_capability().live_flight_allowed:
        print("retain skipped: e2e cannot pass while Unity start is GUI-only")
        return 2
    print("retain kept existing GHCR images after e2e")
    return 0


if __name__ == "__main__":
    sys.exit(main())
