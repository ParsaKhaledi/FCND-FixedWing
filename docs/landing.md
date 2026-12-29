# Pad landing mission

The landing mission is a fixed-wing pad landing. The aircraft starts on the pad at speed 0, flies an approach, and lands.

This repository cannot run that mission on Unity player 0.2.1. The closed player has scenarios 0 through 13. None of those items is a fixed-wing pad start, a runway, or a pad reset.

## Why the mission stops

Player 0.2.1 offers Sandbox through Flying Car Challenge. Scenario 13 is the flying-car VTOL task. It is not a PX4 fixed-wing pad landing. Do not select scenario 13 for this mission.

`sim_bridge/capability.py` records that the player has no pad scenario, no headless start, and no pad reset. The reset hook on TCP 4599 answers:

```text
BLOCKED Unity player cannot respawn on the pad
```

Python cannot add a Unity menu item, spawn pose, runway, or success gate. See [out-of-scope.md](out-of-scope.md) and [scenarios.md](scenarios.md).

## What still runs

The PX4 path stays in place for a later player that can host the pad.

```text
PX4 SITL (airframe 22010)
    <-> sim_bridge
    <-> Unity FCND-SIM
```

`sim_bridge` is the only link between PX4 and Unity. The student controller stays on `PX4=False` and is not in this path. The vehicle model is the fixed wing. Airframe `22010` is a plane with one motor, aileron, elevator, and rudder.

The RL landing service is not in this Compose file. How it would join this plant is in [rl-service.md](rl-service.md).

Compose can still build or pull every stack image. See [compose.md](compose.md).

A live pad flight stays skipped until a Unity player can start on the pad and reset onto the pad. A skipped flight is not a passed flight.
