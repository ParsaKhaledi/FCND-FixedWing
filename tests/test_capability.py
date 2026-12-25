from sim_bridge.capability import (
    README_RUN_STEPS,
    UDACIDRONE_GIT,
    UNITY_LINUX_SHA256,
    UNITY_LINUX_URL,
    blocked_report,
    current_player_capability,
)


def test_current_player_cannot_fly_the_pad_mission() -> None:
    cap = current_player_capability()
    assert cap.pad_scenario is False
    assert cap.headless_start is False
    assert cap.pad_reset is False
    assert cap.live_flight_allowed is False


def test_blocked_report_does_not_claim_a_pass() -> None:
    text = blocked_report()
    assert text.startswith("BLOCKED")
    assert "passed" not in text.lower()
    assert "0.2.1" in text


def test_readme_setup_is_recorded() -> None:
    joined = " ".join(README_RUN_STEPS)
    assert "Run Python code" in joined
    assert "5760" in joined
    assert "udacity/udacidrone" in UDACIDRONE_GIT
    assert UNITY_LINUX_URL.endswith("FCND-FlyingCar_Linux_64.zip")
    assert len(UNITY_LINUX_SHA256) == 64
