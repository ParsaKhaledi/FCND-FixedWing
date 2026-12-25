# -*- coding: utf-8 -*-
"""Unit tests for FCND student-loop wiring. Unity is not required."""

import os
import sys
import types
import unittest

import numpy as np

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)


def _install_udacidrone_stubs():
    """Isolate wiring tests from a live Udacidrone / Unity connection."""
    udacidrone = types.ModuleType("udacidrone")
    messaging = types.ModuleType("udacidrone.messaging")
    connection = types.ModuleType("udacidrone.connection")

    class MsgID(object):
        LOCAL_POSITION = "LOCAL_POSITION"
        LOCAL_VELOCITY = "LOCAL_VELOCITY"
        STATE = "STATE"
        ATTITUDE = "ATTITUDE"
        AIRSPEED = "AIRSPEED"
        RAW_GYROSCOPE = "RAW_GYROSCOPE"

    class MavlinkConnection(object):
        def __init__(self, *args, **kwargs):
            pass

    class Drone(object):
        def __init__(self, connection, tlog_name="TLog.txt"):
            self.connection = connection
            self.tlog_name = tlog_name
            self.local_position = np.zeros(3)
            self.local_velocity = np.zeros(3)
            self.attitude = np.zeros(3)
            self.gyro_raw = np.zeros(3)
            self.local_position_time = 0.0
            self.local_velocity_time = 0.0
            self.attitude_time = 0.0
            self.status = 0
            self.guided = True
            self._callbacks = {}

        def register_callback(self, msg_id, callback):
            self._callbacks[msg_id] = callback

        def take_control(self):
            pass

        def arm(self):
            pass

        def stop(self):
            pass

        def start(self):
            pass

    messaging.MsgID = MsgID
    connection.MavlinkConnection = MavlinkConnection
    udacidrone.Drone = Drone
    udacidrone.messaging = messaging
    udacidrone.connection = connection

    sys.modules["udacidrone"] = udacidrone
    sys.modules["udacidrone.messaging"] = messaging
    sys.modules["udacidrone.connection"] = connection


_install_udacidrone_stubs()

from fixed_wing_project import (  # noqa: E402
    FixedWingProject,
    Scenario,
    cli_scenario_or_sandbox,
    parse_cli_scenario,
)
from plane_control import euler2RM  # noqa: E402


class FakeConnection(object):
    def set_sub_mode(self, mode):
        pass

    def cmd_moment(self, *args, **kwargs):
        pass

    def cmd_controls(self, controls):
        pass


def make_project():
    project = FixedWingProject(FakeConnection())
    project._scenario_started = True
    project.airspeed = 41.0
    project.attitude = np.array([0.0, 0.0, 0.0])
    project.gyro_raw = np.array([0.0, 0.0, 0.0])
    return project


def fire_local_position(project, position, t0=1.0, t1=1.05):
    """First sample only seeds dt; the second sample runs the loops."""
    project.local_position = np.array(position, dtype=float)
    if project.last_position_time is None:
        project.local_position_time = t0
        project.local_position_callback()
    project.local_position_time = t1
    project.local_position_callback()


class Scenario3AltitudeWiringTest(unittest.TestCase):
    def test_airspeed_hold_updates_pitch_cmd_from_altitude_error(self):
        project = make_project()
        project.scenario = Scenario.AIRSPEED
        project.init_scenario()
        project._scenario_started = True
        project.pitch_cmd = 0.0

        def altitude_loop(altitude, altitude_cmd, dt):
            return 0.02 * (altitude_cmd - altitude)

        project.longitudinal_autopilot.altitude_loop = altitude_loop

        # 20 m below the 450 m hold: same offset as scenario 2 start.
        fire_local_position(project, [0.0, 0.0, -430.0])

        self.assertAlmostEqual(project.altitude_cmd, 450.0)
        self.assertAlmostEqual(project.pitch_cmd, 0.4)

    def test_altitude_hold_still_updates_pitch_cmd(self):
        project = make_project()
        project.scenario = Scenario.ALTITUDE
        project.init_scenario()
        project._scenario_started = True

        def altitude_loop(altitude, altitude_cmd, dt):
            return 0.01 * (altitude_cmd - altitude)

        project.longitudinal_autopilot.altitude_loop = altitude_loop
        fire_local_position(project, [0.0, 0.0, -430.0])
        self.assertAlmostEqual(project.pitch_cmd, 0.2)


class Scenario7AirspeedCmdTest(unittest.TestCase):
    def test_coordinated_turn_writes_airspeed_cmd(self):
        project = make_project()
        project.airspeed_cmd = 0.0
        project.scenario = Scenario.TURN
        project.init_scenario()
        self.assertAlmostEqual(project.airspeed_cmd, 41.0)
        self.assertFalse(hasattr(project, "airpseed_cmd"))


class Scenario12WaypointWiringTest(unittest.TestCase):
    def test_waypoint_follower_receives_full_ned_position(self):
        project = make_project()
        project.scenario = Scenario.FIXEDWING
        project.init_scenario()
        project._scenario_started = True

        captured = {}

        def waypoint_follower(waypoint_tuple, local_position, yaw, airspeed_cmd):
            captured["position"] = np.array(local_position, dtype=float)
            # Indexing down must succeed; a 2-vector [N, E] raises here.
            _ = local_position[2]
            return (0.0, 0.0, False)

        project.lateral_autopilot.waypoint_follower = waypoint_follower
        fire_local_position(project, [10.0, 20.0, -400.0])

        self.assertEqual(captured["position"].shape, (3,))
        np.testing.assert_array_equal(captured["position"], [10.0, 20.0, -400.0])

    def test_first_leg_holds_gate_1_altitude_at_start(self):
        project = make_project()
        project.scenario = Scenario.FIXEDWING
        project.init_scenario()

        prev_wp, curr_wp, next_wp = project.waypoint_tuple
        self.assertAlmostEqual(-prev_wp[2], 400.0)
        self.assertAlmostEqual(-curr_wp[2], 500.0)
        # Unity starts scenario 12 at Down=-450 m with Alt Error 0.
        # Gate 1 is 450 m. Waypoint altitudes 400 and 500 both miss that gate.
        self.assertAlmostEqual(project.altitude_cmd, 450.0)
        self.assertNotAlmostEqual(project.altitude_cmd, 400.0)
        self.assertNotAlmostEqual(project.altitude_cmd, 500.0)

    def test_waypoint_cycle_commands_the_next_gate_altitude(self):
        project = make_project()
        project.scenario = Scenario.FIXEDWING
        project.init_scenario()
        project._scenario_started = True

        def waypoint_follower(waypoint_tuple, local_position, yaw, airspeed_cmd):
            return (0.0, 0.0, True)

        project.lateral_autopilot.waypoint_follower = waypoint_follower

        fire_local_position(project, [2600.0, 0.0, -450.0], t1=1.05)
        self.assertAlmostEqual(project.altitude_cmd, 500.0)

        fire_local_position(project, [1715.0, -1439.0, -500.0], t1=2.05)
        self.assertAlmostEqual(project.altitude_cmd, 400.0)

        fire_local_position(project, [100.0, -881.0, -400.0], t1=3.05)
        self.assertAlmostEqual(project.altitude_cmd, 450.0)


class CliScenarioParseTest(unittest.TestCase):
    def test_flag_parses_as_int_enum_value(self):
        scenario_number = parse_cli_scenario(["fixed_wing_project.py", "-3"])
        self.assertIsInstance(scenario_number, int)
        self.assertEqual(Scenario(scenario_number), Scenario.AIRSPEED)

    def test_missing_flag_defaults_to_sandbox(self):
        self.assertEqual(parse_cli_scenario(["fixed_wing_project.py"]), 0)
        self.assertEqual(Scenario(0), Scenario.SANDBOX)

    def test_parser_returns_int_rather_than_float(self):
        scenario_number = parse_cli_scenario(["fixed_wing_project.py", "-12"])
        self.assertIs(type(scenario_number), int)
        self.assertEqual(Scenario(scenario_number), Scenario.FIXEDWING)

    def test_bad_cli_token_falls_back_to_sandbox(self):
        self.assertEqual(cli_scenario_or_sandbox(["fixed_wing_project.py", "-nope"]), 0)
        self.assertEqual(Scenario(0), Scenario.SANDBOX)


class EulerTransposePairTest(unittest.TestCase):
    def test_euler2rm_still_returns_transpose(self):
        roll, pitch, yaw = 0.1, -0.2, 0.3
        rotation = euler2RM(roll, pitch, yaw)
        # Body-from-NED rotation used by the sideslip path is the transpose
        # of the matrix euler2RM returns. Keep that pairing intact.
        body_from_ned = rotation.transpose()
        self.assertAlmostEqual(np.linalg.det(body_from_ned), 1.0, places=6)
        np.testing.assert_allclose(rotation, body_from_ned.transpose())


if __name__ == "__main__":
    unittest.main()
