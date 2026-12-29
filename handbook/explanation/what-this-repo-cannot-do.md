# What this repository cannot do

This repository is a Python controller, a HIL bridge, Compose images, and CI. It is not the Unity project.

## Unity world

This repository cannot:

- Add a Unity menu item
- Spawn the aircraft on a pad or a runway
- Draw a runway about 1743 m east
- Detect wheels on the ground
- Grade a pad landing
- Open TCP 5760 without the GUI **Run Python code** click
- Reset the player onto a pad over MAVLink

Player 0.2.1 offers scenarios 0 through 13. Do not invent a pad, runway, landing, or PX4 scenario that the closed player does not have.

Sidecar patches in `patches/fcnd_unity/` can declare synthesized sensor rates, wrap the player in Xvfb, and report reset status. They cannot rewrite the Unity binary, add physics, or create a pad world.

## Vehicle and control

This repository cannot treat the FlyingCar VTOL panel as the vehicle for the pad mission. The vehicle is the fixed wing. Scenario 13 is a flying-car task with unimplemented Python callbacks.

The student path cannot send PX4 offboard setpoints while it keeps `PX4=False`. PX4 will not interpret Unity plane sub-modes.

The bridge cannot reuse student `plane_control.py` gains as PX4 `FW_*` gains. Those two controllers are not evidence for each other.

Surface signs and throttle scale on the HIL path stay unverified until a first live flight. This checkout has not flown that flight.

## Runtime services

Compose cannot start Gazebo. PX4 uses `simulator_mavlink` and airframe 22010. The entrypoint refuses airframes 22001 and 4003.

`ros_apps` cannot fly a landing mission. Its default command is `python3 -m sim_bridge --probe-capability`. Landing `mission_service`, `fake_rl`, `e2e_grader`, and `rl_service` stay in `px4-fixwing-autoland`. They are not defined in this Compose file.

`micro_xrce_agent` cannot replace `sim_bridge`. XRCE carries PX4 DDS topics. It does not translate HIL to Unity MAVLink.

## CI and Graphify

Live `e2e`, `e2e-rl`, `autotune`, and `retain` cannot gate while Unity start stays GUI-only and no pad scenario exists.

Graphify `--code-only` cannot extract `README.md` scenario text or `Diagrams/` topology. A full extract of those files needs an LLM key. The code graph does not replace reading `docs/` or this handbook.

## Student lab completeness

`plane_control.py` still contains `# STUDENT CODE HERE` stubs that return zero. Scenarios 2 through 12 cannot pass until those loops are filled. This handbook does not fill them.
