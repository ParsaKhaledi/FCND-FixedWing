# Graph Report - FCND-FixedWing  (2026-12-29)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 569 nodes · 1007 edges · 39 communities (32 shown, 7 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 87 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a602cdab`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Community 0
- Community 1
- Community 2
- Community 3
- Community 4
- Community 5
- Community 6
- Community 7
- Community 8
- Community 9
- Community 10
- Community 11
- Community 12
- Community 13
- Community 14
- Community 15
- Community 16
- Community 17
- Community 18
- Community 19
- Community 20
- Community 21
- Community 22
- Community 23
- Community 24
- Community 25
- Community 26
- Community 27
- Community 28
- Community 29
- Community 30
- Community 31
- Community 32
- Community 33
- Community 35
- Community 36
- Community 38

## God Nodes (most connected - your core abstractions)
1. `UnityState` - 28 edges
2. `with` - 26 edges
3. `UnityLink` - 17 edges
4. `MonotonicClock` - 16 edges
5. `environment` - 16 edges
6. `run_autotune_episode()` - 15 edges
7. `BridgeConfig` - 14 edges
8. `Udaciplane` - 14 edges
9. `synthesize_hil_sensor()` - 14 edges
10. `SimBridge` - 13 edges

## Surprising Connections (you probably didn't know these)
- `test_actuator_rate_is_at_least_50_hz()` --calls--> `BridgeConfig`  [EXTRACTED]
  tests/test_actuators.py → sim_bridge/config.py
- `CliScenarioParseTest` --uses--> `Scenario`  [INFERRED]
  tests/test_scenario_wiring.py → fixed_wing_project.py
- `Scenario12WaypointWiringTest` --uses--> `Scenario`  [INFERRED]
  tests/test_scenario_wiring.py → fixed_wing_project.py
- `Scenario3AltitudeWiringTest` --uses--> `Scenario`  [INFERRED]
  tests/test_scenario_wiring.py → fixed_wing_project.py
- `Scenario7AirspeedCmdTest` --uses--> `Scenario`  [INFERRED]
  tests/test_scenario_wiring.py → fixed_wing_project.py

## Import Cycles
- None detected.

## Communities (39 total, 7 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.06
Nodes (13): cli_scenario_or_sandbox(), parse_cli_scenario(), Scenario, euler2RM(), CliScenarioParseTest, EulerTransposePairTest, FakeConnection, fire_local_position() (+5 more)

### Community 1 - "Community 1"
Cohesion: 0.09
Nodes (17): main(), SimBridge, MonotonicClock, serve_clock(), BridgeConfig, _env_float(), _env_int(), _handle() (+9 more)

### Community 2 - "Community 2"
Cohesion: 0.06
Nodes (5): FixedWingProject, LateralAutoPilot, LongitudinalAutoPilot, PlaneMode, Udaciplane

### Community 3 - "Community 3"
Cohesion: 0.12
Nodes (25): euler_to_quat(), isa_pressure_hpa(), isa_temperature_c(), ned_to_geodetic(), quat_rotate_ned_to_body(), origin_down_m(), pad_mapping_blocked_reason(), unity_origin_is_pad() (+17 more)

### Community 4 - "Community 4"
Cohesion: 0.09
Nodes (9): AutotuneError, AutotuneProgress, dry_autotune(), FakeAutotuneLink, merge_gains(), run_autotune_episode(), test_dry_autotune_merges_unity_plant_params(), test_dry_episode_requires_progress() (+1 more)

### Community 5 - "Community 5"
Cohesion: 0.11
Nodes (12): _clamp(), hil_controls_to_unity(), HoldLastCommand, idle_controls(), UnityControls, test_actuator_rate_is_at_least_50_hz(), test_clamps_surfaces_and_throttle(), test_flaps_are_dropped() (+4 more)

### Community 6 - "Community 6"
Cohesion: 0.12
Nodes (7): main(), blocked_report(), current_player_capability(), PlayerCapability, Px4HilLink, test_blocked_report_does_not_claim_a_pass(), test_current_player_cannot_fly_the_pad_mission()

### Community 7 - "Community 7"
Cohesion: 0.13
Nodes (28): AUTOTUNE_ALT_M, CLOCK_HOST, CLOCK_PORT, DISPLAY, FCND_CLOCK_STATE, HEADLESS, LIBGL_ALWAYS_SOFTWARE, LOG_LEVEL (+20 more)

### Community 8 - "Community 8"
Cohesion: 0.08
Nodes (18): concurrency, cancel-in-progress, group, env, IMAGE_REGISTRY, PYTHON_VERSION, name, on (+10 more)

### Community 9 - "Community 9"
Cohesion: 0.08
Nodes (24): JIRA_API_TOKEN, JIRA_BASE_URL, JIRA_USER_EMAIL, jobs, test-transition-issue, name, on, pull_request_target (+16 more)

### Community 10 - "Community 10"
Cohesion: 0.11
Nodes (19): with, build-args, cache-from, cache-to, context, driver, fetch-depth, fetch-tags (+11 more)

### Community 11 - "Community 11"
Cohesion: 0.20
Nodes (16): runs-on, steps, timeout-minutes, steps, steps, steps, DOCKER_BUILD_RECORD_UPLOAD, PYTHONPATH (+8 more)

### Community 13 - "Community 13"
Cohesion: 0.33
Nodes (9): PX4_TAG, args, context, dockerfile, build, build, build, build (+1 more)

### Community 14 - "Community 14"
Cohesion: 0.22
Nodes (9): needs, runs-on, strategy, timeout-minutes, jobs, build, image, fail-fast (+1 more)

### Community 15 - "Community 15"
Cohesion: 0.33
Nodes (4): _run_tags(), test_git_tag_on_commit_is_an_image_tag(), test_master_push_tags_latest_and_commit_hashes(), test_pull_request_build_omits_latest()

### Community 16 - "Community 16"
Cohesion: 0.25
Nodes (8): x-common-env, CLOCK_PORT, LOG_LEVEL, PX4_HOME_ALT, PX4_HOME_LAT, PX4_HOME_LON, PX4_SIM_SPEED_FACTOR, RUN_ID

### Community 17 - "Community 17"
Cohesion: 0.29
Nodes (7): command, depends_on, image, networks, profiles, restart, fw_autotune

### Community 18 - "Community 18"
Cohesion: 0.29
Nodes (7): depends_on, image, networks, profiles, restart, volumes, px4_sitl

### Community 19 - "Community 19"
Cohesion: 0.29
Nodes (7): permissions, permissions, permissions, actions, contents, packages, permissions

### Community 20 - "Community 20"
Cohesion: 0.33
Nodes (5): networks, simnet, services, driver, name

### Community 21 - "Community 21"
Cohesion: 0.33
Nodes (6): image, networks, profiles, restart, volumes, fcnd_sim

### Community 22 - "Community 22"
Cohesion: 0.33
Nodes (6): command, image, networks, profiles, restart, micro_xrce_agent

### Community 23 - "Community 23"
Cohesion: 0.33
Nodes (6): sim_bridge, depends_on, image, networks, profiles, restart

### Community 24 - "Community 24"
Cohesion: 0.33
Nodes (6): continue-on-error, needs, runs-on, steps, timeout-minutes, autotune

### Community 25 - "Community 25"
Cohesion: 0.33
Nodes (6): continue-on-error, needs, permissions, runs-on, timeout-minutes, e2e

### Community 26 - "Community 26"
Cohesion: 0.33
Nodes (6): continue-on-error, needs, permissions, runs-on, timeout-minutes, e2e-rl

### Community 27 - "Community 27"
Cohesion: 0.33
Nodes (6): retain, continue-on-error, if, needs, runs-on, timeout-minutes

### Community 28 - "Community 28"
Cohesion: 0.40
Nodes (5): command, image, networks, profiles, ros_apps

### Community 29 - "Community 29"
Cohesion: 0.50
Nodes (4): log(), PX4_SIM_SPEED_FACTOR, PX4_SYS_AUTOSTART, entrypoint.sh script

### Community 30 - "Community 30"
Cohesion: 0.40
Nodes (5): lint, permissions, runs-on, steps, timeout-minutes

### Community 31 - "Community 31"
Cohesion: 0.40
Nodes (5): unit, permissions, runs-on, steps, timeout-minutes

### Community 32 - "Community 32"
Cohesion: 0.50
Nodes (3): include, path, name

## Knowledge Gaps
- **3 isolated node(s):** `PX4_SIM_SPEED_FACTOR`, `PX4_SYS_AUTOSTART`, `fcnd-sim-bridge`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 249 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `Community 14` to `Community 8`, `Community 11`, `Community 24`, `Community 25`, `Community 26`, `Community 27`, `Community 30`, `Community 31`?**
  _High betweenness centrality (0.188) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `UnityState` (e.g. with `origin_down_m()` and `pad_mapping_blocked_reason()`) actually correct?**
  _`UnityState` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PX4_SIM_SPEED_FACTOR`, `PX4_SYS_AUTOSTART`, `fcnd-sim-bridge` to the rest of the system?**
  _3 weakly-connected nodes found - possible missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.06429070580013976 - nodes in this community are weakly interconnected._
- **Why does `Udaciplane` connect `Community 2` to `Community 0`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `UnityLink` (e.g. with `SimBridge` and `UnityControls`) actually correct?**
  _`UnityLink` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.09216255442670537 - nodes in this community are weakly interconnected._