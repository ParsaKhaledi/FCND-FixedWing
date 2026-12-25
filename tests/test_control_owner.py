from pathlib import Path

from sim_bridge.control_owner import (
    BRIDGE_CONTROLLER,
    BRIDGE_UNITY_MODE,
    FORBIDDEN_BRIDGE_IMPORTS,
    FORBIDDEN_BRIDGE_MODES,
    FORBIDDEN_STUDENT_GAIN_NAMES,
    PX4_GAIN_NAMES,
    STUDENT_CONTROLLER,
)

ROOT = Path(__file__).resolve().parents[1]


def test_bridge_does_not_import_student_controller() -> None:
    for path in (ROOT / "sim_bridge").glob("*.py"):
        text = path.read_text(encoding="utf-8")
        for name in FORBIDDEN_BRIDGE_IMPORTS:
            assert f"import {name}" not in text
            assert f"from {name}" not in text


def test_bridge_does_not_copy_student_gains() -> None:
    airframe = (ROOT / "includes/px4_airframes/22010_mavlink_fcnd_plane").read_text(
        encoding="utf-8"
    )
    for name in FORBIDDEN_STUDENT_GAIN_NAMES:
        assert name not in airframe
    for name in PX4_GAIN_NAMES[:6]:
        assert name in airframe
    assert BRIDGE_CONTROLLER == "px4"
    assert STUDENT_CONTROLLER == "plane_control"
    assert BRIDGE_UNITY_MODE == "SUB_MODE_MANUAL"
    assert "SUB_MODE_LONGITUDE" in FORBIDDEN_BRIDGE_MODES
    assert "SUB_MODE_LATERAL" in FORBIDDEN_BRIDGE_MODES


def test_unity_link_source_stays_manual() -> None:
    text = (ROOT / "sim_bridge/unity_link.py").read_text(encoding="utf-8")
    assert "SUB_MODE_MANUAL" in text
    assert "set_actuator_control_target_send" in text
    assert "cmd_longitude_mode" not in text
    assert "cmd_lateral_mode" not in text
