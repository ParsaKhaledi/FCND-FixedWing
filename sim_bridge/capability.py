"""What the current Unity player can and cannot do.

This repository cannot add a Unity scenario. Release 0.2.1 only offers
scenarios 0-13. Pad spawn, pad reset, and a documented non-GUI start are
absent. Live flight jobs must report that, not invent a pass.
"""

from __future__ import annotations

from dataclasses import dataclass

UNITY_RELEASE = "0.2.1"
UNITY_LINUX_ZIP = "FCND-FlyingCar_Linux_64.zip"
UNITY_LINUX_URL = (
    "https://github.com/udacity/FCND-FixedWing/releases/download/0.2.1/FCND-FlyingCar_Linux_64.zip"
)
UNITY_LINUX_SHA256 = "cfcbce65244895468b33ffe8a5e58f936e552e36517da7032326563dfd6cb102"
UDACIDRONE_GIT = (
    "git+https://github.com/udacity/udacidrone.git@4d0addf86055f622b313a977913ab5372fb11ac1"
)
UDACIDRONE_MIN_VERSION = "0.3.4"

# README run start: select scenario, click Run Python code, then connect 5760.
README_RUN_STEPS = (
    "Download the Linux Unity player from the FCND-FixedWing GitHub releases.",
    "Install Udacidrone 0.3.4 or later.",
    "Start the Unity simulator.",
    "Select the scenario in the Unity menu.",
    "Click Run Python code and wait for the Waiting for Python screen.",
    "Connect a MAVLink client to tcp:127.0.0.1:5760.",
)

BLOCKED_REASONS = (
    "Unity release 0.2.1 has no pad scenario (scenarios 0-13 only).",
    "Selecting a scenario and clicking Run Python code are Unity GUI actions.",
    "TCP 5760 listens only after Run Python code; sandbox does not open it.",
    "The player has no documented MAVLink reset onto the pad.",
    "This repository cannot add a Unity scenario or change the closed player.",
)


@dataclass(frozen=True)
class PlayerCapability:
    unity_release: str
    pad_scenario: bool
    headless_start: bool
    pad_reset: bool
    tcp_5760_without_gui: bool
    reasons: tuple[str, ...]

    @property
    def live_flight_allowed(self) -> bool:
        return self.pad_scenario and self.headless_start and self.pad_reset


def current_player_capability() -> PlayerCapability:
    return PlayerCapability(
        unity_release=UNITY_RELEASE,
        pad_scenario=False,
        headless_start=False,
        pad_reset=False,
        tcp_5760_without_gui=False,
        reasons=BLOCKED_REASONS,
    )


def blocked_report() -> str:
    cap = current_player_capability()
    lines = [
        "BLOCKED: live FCND-SIM flight cannot run with the current Unity player.",
        f"unity_release={cap.unity_release}",
        f"pad_scenario={cap.pad_scenario}",
        f"headless_start={cap.headless_start}",
        f"pad_reset={cap.pad_reset}",
        "reasons:",
    ]
    lines.extend(f"- {reason}" for reason in cap.reasons)
    return "\n".join(lines)
