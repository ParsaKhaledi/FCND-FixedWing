"""Dry Autotune merge for the Unity plant.

Live Autotune needs PX4 SITL, sim_bridge, and a Unity pad start. That flight
is blocked. The dry path uses a fake link, requires Autotune progress, and
merges rate gains into a Unity-plant params file. Speed is 1x only: Unity
has no documented speed factor.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

MAV_CMD_DO_AUTOTUNE_ENABLE = 212
AUTOTUNE_GAIN_NAMES: tuple[str, ...] = (
    "FW_RR_P",
    "FW_RR_I",
    "FW_RR_FF",
    "FW_PR_P",
    "FW_PR_I",
    "FW_PR_FF",
    "FW_YR_P",
    "FW_YR_I",
    "FW_YR_FF",
    "FW_R_TC",
    "FW_P_TC",
)
MIN_ACTIVE_PERCENT = 20
UNITY_PLANT_PARAMS = "includes/px4_params/unity_plant.params"


class AutotuneError(RuntimeError):
    pass


@dataclass(frozen=True)
class AutotuneProgress:
    done: bool
    failed: bool
    percent: int


@dataclass
class FakeAutotuneLink:
    progress_sequence: list[AutotuneProgress]
    gains: dict[str, float]
    actions: list[str] = field(default_factory=list)
    _poll_i: int = 0

    def wait_heartbeat(self) -> None:
        self.actions.append("wait_heartbeat")

    def arm(self) -> None:
        self.actions.append("arm")

    def takeoff(self, alt_m: float) -> None:
        self.actions.append(f"takeoff:{alt_m}")

    def set_hold(self) -> None:
        self.actions.append("set_hold")

    def enable_autotune(self) -> None:
        self.actions.append("enable_autotune")

    def poll_autotune_progress(self) -> AutotuneProgress:
        self.actions.append("poll")
        if self._poll_i >= len(self.progress_sequence):
            raise AutotuneError("no more fake Autotune progress")
        prog = self.progress_sequence[self._poll_i]
        self._poll_i += 1
        return prog

    def dump_gains(self, names: Sequence[str]) -> dict[str, float]:
        self.actions.append("dump_gains")
        return {n: float(self.gains[n]) for n in names if n in self.gains}

    def disarm(self) -> None:
        self.actions.append("disarm")


def run_autotune_episode(link: FakeAutotuneLink, climb_alt_m: float = 30.0) -> dict[str, float]:
    """Arm, takeoff, Hold, Autotune command 212, dump gains. Fake link only."""
    link.wait_heartbeat()
    link.arm()
    link.takeoff(climb_alt_m)
    link.set_hold()
    link.enable_autotune()
    saw_active = False
    while True:
        prog = link.poll_autotune_progress()
        if prog.failed:
            raise AutotuneError(f"Autotune failed at {prog.percent}%")
        if (not prog.done) and prog.percent >= MIN_ACTIVE_PERCENT:
            saw_active = True
        if prog.done:
            if not saw_active:
                raise AutotuneError("Autotune completed without progress")
            break
    gains = link.dump_gains(AUTOTUNE_GAIN_NAMES)
    link.disarm()
    missing = [n for n in AUTOTUNE_GAIN_NAMES if n not in gains]
    if missing:
        raise AutotuneError(f"missing Autotune gains: {missing}")
    return gains


def merge_gains(params_text: str, gains: Mapping[str, float]) -> str:
    lines = params_text.splitlines()
    seen: set[str] = set()
    out: list[str] = []
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            out.append(line)
            continue
        name = stripped.split()[0]
        if name in gains:
            out.append(f"{name} {gains[name]}")
            seen.add(name)
        else:
            out.append(line)
    for name in AUTOTUNE_GAIN_NAMES:
        if name not in seen and name in gains:
            out.append(f"{name} {gains[name]}")
    return "\n".join(out) + "\n"


def dry_autotune(base_params: Path, artifact_dir: Path) -> Path:
    progress = [
        AutotuneProgress(done=False, failed=False, percent=20),
        AutotuneProgress(done=True, failed=False, percent=100),
    ]
    gains = {n: 0.2 + i * 0.01 for i, n in enumerate(AUTOTUNE_GAIN_NAMES)}
    link = FakeAutotuneLink(progress_sequence=list(progress), gains=gains)
    dumped = run_autotune_episode(link)
    merged = merge_gains(base_params.read_text(encoding="utf-8"), dumped)
    artifact_dir.mkdir(parents=True, exist_ok=True)
    out = artifact_dir / "unity_plant.params"
    out.write_text(merged, encoding="utf-8")
    (artifact_dir / "autotune_report.txt").write_text(
        "mode=dry\nspeed_factor=1\nlive_flight=blocked\n",
        encoding="utf-8",
    )
    return out
