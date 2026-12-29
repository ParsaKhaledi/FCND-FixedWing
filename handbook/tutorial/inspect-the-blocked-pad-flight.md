# Inspect the blocked pad flight

You will confirm, on this host, that player 0.2.1 cannot fly the pad mission. You will not start Unity. You will not start PX4.

You need Python 3.12 and a clone of this repository.

## 1. Probe capability

From the repository root:

```bash
PYTHONPATH=. python3 -m sim_bridge --probe-capability
echo $?
```

You should see a report that starts with `BLOCKED`. The fields `pad_scenario`, `headless_start`, and `pad_reset` are `False`. The exit code is `2`.

That report is the live-flight gate. A later step that claims a pad pass would contradict this output.

## 2. Ask the reset hook

```bash
PYTHONPATH=. python3 - <<'PY'
from sim_bridge.reset import ResetHook
print(ResetHook().request_reset())
PY
```

You should see status `BLOCKED` and the message `Unity player cannot respawn on the pad`.

## 3. Read the scenario enum

Open `fixed_wing_project.py`. Find `class Scenario`. The last value is `FLYINGCAR = 13`. There is no pad-landing member.

`sim_bridge/config.py` stores `pad_scenario_id = 14`. That number is a placeholder. The player menu does not list 14.

## 4. Run the unit tests that lock the block

```bash
bash scripts/install_udacidrone.sh
PYTHONPATH=. python3 -m pytest tests/test_capability.py tests/test_reset.py -q
```

You should see those tests pass. They pass because they assert the block. They do not fly.

## What you did not prove

You did not open the Unity menu. You did not click **Run Python code**. You did not fly. If a later task asks for a flight, run it only when the player is on the host. A skipped flight is not a passed flight.
