# CI

Workflow `.github/workflows/ci.yml` runs on push to `master` or `main`, on pull request, and on `workflow_dispatch`. Python version is 3.12. `IMAGE_REGISTRY` is `ghcr.io/parsakhaledi`.

## Jobs

| Job | Gates | What it runs |
| --- | --- | --- |
| `lint` | yes | `scripts/ci_lint.sh` |
| `unit` | yes | Udacidrone install, then `scripts/ci_unit.sh` |
| `autotune-dry` | yes | `scripts/ci_dry_autotune.sh` |
| `build` | yes | Builds `px4_sitl`, `micro_xrce_agent`, `sim_bridge`, `fcnd_sim`, `ros_apps` |

CI runs those non-GUI checks only. GUI flight jobs are not in the workflow while Unity start stays GUI-only. A skipped flight is not a passed flight.

`build` needs `lint`, `unit`, and `autotune-dry`. Pull requests load images locally. Master and main push to GHCR.

## Image tags

`scripts/ci_image_tags.sh` prints the full hash and the 7-character short hash. A master or main push also gets `latest`. Git tags that point at HEAD are added. CI does not delete images.

## Lint contents

`scripts/ci_lint.sh` runs:

- `ruff check sim_bridge tests scripts`
- `ruff format --check sim_bridge tests scripts`
- `py_compile` on `sim_bridge/*.py`
- `shellcheck` on `scripts` and `docker` shell files
- `hadolint` on Dockerfiles when `hadolint` is installed

## Unit tests

`tests/` contains the bridge, wiring, setup-contract, and image-tag tests. Run them with `scripts/ci_unit.sh`.

## Other workflow

`.github/workflows/manual.yml` opens a Udacity Jira ticket when a pull request opens or reopens against master. It is not a flight test.

## Local equivalents

```bash
scripts/ci_lint.sh
scripts/ci_unit.sh
scripts/ci_dry_autotune.sh
scripts/ci_build.sh
```

`scripts/ci_build.sh` needs Docker. `scripts/ci_live_blocked.sh` is a local helper. It needs Python and `sim_bridge`, records `flight=skipped`, and exits 2.
