# Run the student lab

Use this procedure when a task asks you to run the Udacity student controller. Do not start Unity or fly unless the task asks.

The Unity binary is not in this repository. Download it from [FCND-FixedWing releases](https://github.com/udacity/FCND-FixedWing/releases).

## Install

1. Clone this repository.
2. Install Udacidrone 0.3.4 or later.

On Python 3.12, use the repository installer. Udacidrone 0.3.5 pins do not build on that interpreter.

```bash
bash scripts/install_udacidrone.sh
```

The README also documents:

```bash
pip install -U git+https://github.com/udacity/udacidrone.git
```

3. Download the Unity player for the host OS.
4. Copy `gains.txt` next to the Unity executable if you will use **Tune parameters**.

## Start Unity first

1. Start the Unity simulator. It opens in sandbox.
2. Pick a scenario from the menu. The aircraft resets to that scenario start.
3. Click **Run Python code**. Wait for the **Waiting for Python** screen.

TCP 5760 listens after that click. Sandbox does not open it.

If you only need Unity's own controllers, click **Tune parameters** instead. That path does not run Python.

## Start Python

After Unity is waiting:

```bash
python3 fixed_wing_project.py
python3 fixed_wing_project.py -2
```

With no flag, the script starts in sandbox (`0`). Udacidrone 0.3.3 or later can publish the Unity scenario number on `Drone.status`. `state_callback` then leaves sandbox and calls `init_scenario`.

The CLI flag is a leading-dash number. `-2` means altitude hold. A bad token falls back to sandbox.

The connection stays:

```python
MavlinkConnection('tcp:127.0.0.1:5760', threaded=False, PX4=False)
```

## If connect stalls

If Python starts before Unity is waiting, connect stalls.

1. Leave the Python script running.
2. Cancel the **Waiting for Python** dialog.
3. Click **Run Python code** again.

## What success still needs

Fill `plane_control.py` before you expect scenarios 2 through 12 to pass. With the current stubs, callbacks still send commands. Those commands are zeros unless a Unity mixed-mode stabilizer holds the other axis.

Unity grades the flight from its true aircraft state. Repeat runs can differ because MAVLink is asynchronous.

This procedure is the student path. It does not start PX4. For the HIL stack, see [build-or-pull-compose-images.md](build-or-pull-compose-images.md).
