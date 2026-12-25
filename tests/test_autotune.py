from pathlib import Path

from sim_bridge.autotune import (
    AUTOTUNE_GAIN_NAMES,
    AutotuneError,
    AutotuneProgress,
    FakeAutotuneLink,
    dry_autotune,
    merge_gains,
    run_autotune_episode,
)


def test_dry_episode_requires_progress() -> None:
    link = FakeAutotuneLink(
        progress_sequence=[AutotuneProgress(done=True, failed=False, percent=100)],
        gains={n: 0.1 for n in AUTOTUNE_GAIN_NAMES},
    )
    try:
        run_autotune_episode(link)
    except AutotuneError as exc:
        assert "progress" in str(exc)
    else:
        raise AssertionError("expected AutotuneError")


def test_dry_autotune_merges_unity_plant_params(tmp_path: Path) -> None:
    base = tmp_path / "base.params"
    base.write_text("FW_RR_P 0.05\nEKF2_MAG_TYPE 0\n", encoding="utf-8")
    out = dry_autotune(base, tmp_path / "artifacts")
    text = out.read_text(encoding="utf-8")
    assert "FW_RR_P 0.2" in text
    assert "EKF2_MAG_TYPE 0" in text
    report = (tmp_path / "artifacts" / "autotune_report.txt").read_text(encoding="utf-8")
    assert "mode=dry" in report
    assert "live_flight=blocked" in report


def test_merge_keeps_unrelated_params() -> None:
    merged = merge_gains("NAV_DLL_ACT 0\n", {"FW_RR_P": 0.3})
    assert "NAV_DLL_ACT 0" in merged
    assert "FW_RR_P 0.3" in merged
