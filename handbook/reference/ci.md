# CI

Workflow `.github/workflows/ci.yml` runs on push to `master` or `main`, on pull request, and on `workflow_dispatch`. Python version is 3.12. `IMAGE_REGISTRY` is `ghcr.io/parsakhaledi`.

## Jobs

| Job | Gates | What it runs |
| --- | --- | --- |
| `lint` | yes | `scripts/ci_lint.sh` |
| `unit` | yes | Udacidrone install, then `scripts/ci_unit.sh` |
| `autotune-dry` | yes | `scripts/ci_dry_autotune.sh` |
| `build` | yes | Builds `px4_sitl`, `micro_xrce_agent`, `sim_bridge`, `fcnd_sim`, `ros_apps` |
| `e2e` | no | `scripts/ci_live_blocked.sh e2e` |
| `e2e-rl` | no | `scripts/ci_live_blocked.sh e2e-rl` |
| `autotune` | no | `scripts/ci_live_blocked.sh autotune` |
| `retain` | no | `python3 scripts/ghcr_retain.py` after `e2e`, on master or main |

Live jobs set `continue-on-error: true`. They report the Unity block. They do not claim a flight passed.

`build` needs `lint`, `unit`, and `autotune-dry`. Pull requests load images locally. Master and main push to GHCR.

## Image tags

On `master` at `ca0ead9`, the build job tags `${IMAGE_REGISTRY}/${image}:${github.sha}`.

On `cursor/fcnd-landing-mission`, `scripts/ci_image_tags.sh` prints the full hash and the 7-character short hash. A master or main push also gets `latest`. Git tags that point at HEAD are added. The retain job no longer requests `packages: write` and does not delete images.

## Lint contents

`scripts/ci_lint.sh` runs:

- `ruff check sim_bridge tests scripts`
- `ruff format --check sim_bridge tests scripts`
- `py_compile` on `sim_bridge/*.py`
- `shellcheck` on `scripts` and `docker` shell files
- `hadolint` on Dockerfiles when `hadolint` is installed

## Unit tests on master

`tests/` on `master` contains:

- `test_actuators.py`
- `test_autotune.py`
- `test_capability.py`
- `test_clock.py`
- `test_control_owner.py`
- `test_reset.py`
- `test_scenario_wiring.py`
- `test_sensors.py`
- `test_setup_contract.py`

Host run on this checkout: 47 passed.

`cursor/fcnd-landing-mission` adds `tests/test_image_tags.py` and extra setup-contract checks.

## Other workflow

`.github/workflows/manual.yml` opens a Udacity Jira ticket when a pull request opens or reopens against master. It is not a flight test.

## Local equivalents

```bash
scripts/ci_lint.sh
scripts/ci_unit.sh
scripts/ci_dry_autotune.sh
scripts/ci_build.sh
scripts/ci_live_blocked.sh e2e
```

`scripts/ci_build.sh` needs Docker. Live blocked scripts need Python and `sim_bridge`. They exit 2.
