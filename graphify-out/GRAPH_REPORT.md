# Graph Report - FCND-FixedWing  (2026-12-25)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 88 nodes · 123 edges · 7 communities (3 shown, 4 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 15 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6f7f6786`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Community 0
- Community 1
- Community 2
- Community 3
- Community 5
- Community 6

## God Nodes (most connected - your core abstractions)
1. `Udaciplane` - 14 edges
2. `LateralAutoPilot` - 13 edges
3. `FixedWingProject` - 11 edges
4. `LongitudinalAutoPilot` - 11 edges
5. `steps` - 7 edges
6. `with` - 6 edges
7. `euler2RM()` - 4 edges
8. `env` - 4 edges
9. `test-transition-issue` - 4 edges
10. `Scenario` - 3 edges

## Surprising Connections (you probably didn't know these)
- `FixedWingProject` --uses--> `LongitudinalAutoPilot`  [INFERRED]
  fixed_wing_project.py → plane_control.py
- `FixedWingProject` --uses--> `LateralAutoPilot`  [INFERRED]
  fixed_wing_project.py → plane_control.py
- `FixedWingProject` --inherits--> `Udaciplane`  [EXTRACTED]
  fixed_wing_project.py → plane_drone.py

## Import Cycles
- None detected.

## Communities (7 total, 4 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.17
Nodes (3): Scenario, euler2RM(), PlaneMode

### Community 1 - "Community 1"
Cohesion: 0.13
Nodes (15): JIRA_API_TOKEN, JIRA_BASE_URL, JIRA_USER_EMAIL, env, id, name, run, uses (+7 more)

### Community 5 - "Community 5"
Cohesion: 0.20
Nodes (9): jobs, test-transition-issue, name, on, pull_request_target, workflow_dispatch, types, name (+1 more)

## Knowledge Gaps
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Udaciplane` connect `Community 3` to `Community 0`, `Community 2`, `Community 4`?**
  _High betweenness centrality (0.232) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FixedWingProject` (e.g. with `LateralAutoPilot` and `LongitudinalAutoPilot`) actually correct?**
  _`FixedWingProject` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `FixedWingProject` connect `Community 2` to `Community 0`, `Community 3`, `Community 4`, `Community 6`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._
- **Why does `LateralAutoPilot` connect `Community 2` to `Community 0`, `Community 4`, `Community 6`?**
  _High betweenness centrality (0.103) - this node is a cross-community bridge._