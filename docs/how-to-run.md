# How to run

Do not start Unity, fly, or connect PX4 unless the current task asks for it. This page is the procedure when a run is requested.

## Setup

1. Clone this repository.
2. Install Udacidrone 0.3.4 or later:

```bash
pip install -U git+https://github.com/udacity/udacidrone.git
```

3. Download the Unity player for the host OS from [FCND-FixedWing releases](https://github.com/udacity/FCND-FixedWing/releases). The binary is not in this repo.

## Unity first

1. Start the Unity simulator. It opens in sandbox.
2. Pick a scenario from the menu. The aircraft resets to that scenario's start.
3. Choose **Tune parameters** or **Run Python code**.

**Tune parameters** uses Unity's own controllers and `gains.txt` next to the executable. Saving writes `gains_new.txt`. Rename it to `gains.txt` to reuse those gains. That path does not run Python.

**Run Python code** shows a wait screen until Python connects and arms.

## Python

After Unity is waiting:

```bash
python fixed_wing_project.py
python fixed_wing_project.py -2
```

With no flag, the script starts in sandbox (`0`). Udacidrone 0.3.3+ can publish the Unity scenario number on `Drone.status`. `state_callback` then leaves sandbox and calls `init_scenario`.

The CLI flag is a leading-dash number (`-2` for altitude hold). The parser reads that token as an integer scenario number. A bad token falls back to sandbox. Auto-detect from `Drone.status` still switches scenarios when no CLI flag is given.

Connection in `fixed_wing_project.py`:

```python
MavlinkConnection('tcp:127.0.0.1:5760', threaded=False, PX4=False)
```

A commented alternative is `WebSocketConnection('ws://127.0.0.1:5760')`. After construction the script sleeps 2 seconds, then `run_scenario`, which calls `Drone.start()` and blocks on the MAVLink read loop.

When a non-sandbox scenario is active and not yet started, `state_callback` calls `take_control()` and `arm()`. If `guided` later becomes false, it calls `stop()`.

## Connection stall

If Python starts before Unity is waiting, connect stalls. README recovery:

1. Leave the Python script running.
2. Cancel the **Waiting for Python** dialog.
3. Click **Run Python code** again.

## What a successful Python run still needs

Filling `plane_control.py` is required before scenarios 2–12 can pass. With the current stubs, callbacks still send commands, and those commands are zeros unless a Unity mixed-mode stabilizer is holding the other axis.

Unity grades the flight from its true aircraft state. Async MAVLink means repeat runs can differ.

The student controller is not the PX4 path. For the HIL bridge, see [bridge.md](bridge.md). To build or pull every Compose image, see [compose.md](compose.md). To connect the RL landing service, see [rl-service.md](rl-service.md). Pad landing is still blocked. See [landing.md](landing.md).
