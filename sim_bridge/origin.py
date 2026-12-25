"""Unity local-origin policy for the pad landing mission.

Current FCND scenarios 0-13 start in the air. Scenario 12 starts near
Down = -450 m. Mapping that origin onto PX4_HOME_ALT=0 would tell PX4 the
airplane spawned on the pad while it is hundreds of metres up.

Pad mapping is allowed only after a pad-origin scenario is observed:
local down near 0 at the first pose. This module does not invent that
scenario. Player 0.2.1 never provides it.
"""

from __future__ import annotations

from sim_bridge.sensors import UnityState

# Landing reset uses a 5 m home window. The same band marks pad origin.
PAD_ORIGIN_DOWN_TOLERANCE_M = 5.0
# Stock player scenarios. None of these is the pad spawn.
FCND_AIRBORNE_SCENARIO_MAX = 13


def origin_down_m(state: UnityState) -> float | None:
    if state.origin_down_m is not None:
        return state.origin_down_m
    if state.seen_local_position:
        return state.down_m
    return None


def unity_origin_is_pad(state: UnityState) -> bool:
    """True only when the first Unity pose is on the pad, not airborne."""
    down = origin_down_m(state)
    if down is None:
        return False
    if 1 <= int(state.scenario_id) <= FCND_AIRBORNE_SCENARIO_MAX:
        return False
    return abs(down) <= PAD_ORIGIN_DOWN_TOLERANCE_M


def pad_mapping_blocked_reason(state: UnityState) -> str | None:
    if unity_origin_is_pad(state):
        return None
    down = origin_down_m(state)
    if down is None:
        return "Unity local origin is unknown; pad mapping waits for a pose"
    return (
        f"Unity origin down={down:.1f} m scenario={state.scenario_id} is not "
        "the pad; refusing to map it onto PX4_HOME_ALT as pad home"
    )
