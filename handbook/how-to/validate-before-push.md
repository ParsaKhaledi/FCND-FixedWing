# Validate before you push

Test the change on your own host. Push only after that host test passes.

A Unity flight is a test only when the player is on that host and the task asks you to fly. If you skip the flight, say so. A skipped flight is not a passed flight.

## Docs-only change

1. Confirm that every new file exists.
2. Confirm that relative links resolve.
3. Confirm that claims match the source. Check ports, scenario numbers, and command names in the files you cite.
4. Run the host checks that do not need Unity.

```bash
python3 -m py_compile sim_bridge/*.py
PYTHONPATH=. python3 -m sim_bridge --probe-capability
```

The probe prints `BLOCKED` and exits 2 on player 0.2.1. That exit is the expected result.

5. If unit tests exist, run them.

```bash
bash scripts/install_udacidrone.sh
PYTHONPATH=. python3 -m pytest tests
```

6. Skip Graphify rebuild unless Python control files changed or the task asks for a rebuild.

## Python control change

1. Run `python3 -m py_compile` on each edited `.py` file.
2. Run unit tests if the change added or touched them.
3. Rebuild Graphify with the code-only path in [rebuild-graphify.md](rebuild-graphify.md).
4. Run lint if the change touched `sim_bridge`, `tests`, or `scripts`.

```bash
scripts/ci_lint.sh
```

## Bridge, Docker, or CI change

1. Run lint, unit tests, and dry autotune.

```bash
scripts/ci_lint.sh
scripts/ci_unit.sh
scripts/ci_dry_autotune.sh
```

2. If Docker is on the host, build the images.

```bash
scripts/ci_build.sh
```

3. Do not treat a skipped flight as a pass. GUI flight jobs are not in CI. A local probe can still record the Unity block:

```bash
scripts/ci_live_blocked.sh e2e
```

That script records `flight=skipped` and exits 2.

## When Unity cannot run

Run every check the host can run. Typical checks are syntax, import, unit tests, docs consistency, and a Graphify rebuild when control files changed. State that the flight test was skipped.
