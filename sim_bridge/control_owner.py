"""Control-owner split between the student FCND loops and the PX4 bridge.

The student controller lives in ``plane_control.py`` and may use Unity mixed
modes. The bridge uses PX4 inner loops, ``SUB_MODE_MANUAL`` only, and PX4
``FW_*`` gains. Neither side is evidence for the other.
"""

from __future__ import annotations

BRIDGE_CONTROLLER = "px4"
STUDENT_CONTROLLER = "plane_control"
BRIDGE_UNITY_MODE = "SUB_MODE_MANUAL"
FORBIDDEN_BRIDGE_IMPORTS = (
    "plane_control",
    "plane_drone",
    "fixed_wing_project",
)
FORBIDDEN_BRIDGE_MODES = (
    "SUB_MODE_LONGITUDE",
    "SUB_MODE_LATERAL",
    "SUB_MODE_STABILIZED",
)
FORBIDDEN_STUDENT_GAIN_NAMES = (
    "Kp_speed",
    "Ki_speed",
    "Kp_pitch",
    "Kp_q",
    "Kp_alt",
    "Ki_alt",
    "Kp_roll",
    "Kp_p",
    "Kp_yaw",
)
PX4_GAIN_NAMES = (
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
