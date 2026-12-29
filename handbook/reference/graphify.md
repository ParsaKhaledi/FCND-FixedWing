# Graphify output

Graphify writes the code graph under `graphify-out/`. Query `graphify-out/graph.json`. If that file is missing, rebuild it. Do not invent graph contents.

## Files

| File | Role |
| --- | --- |
| `graphify-out/graph.json` | Queryable graph |
| `graphify-out/GRAPH_REPORT.md` | Hubs, communities, suggested questions |
| `graphify-out/graph.html` | Interactive graph. Loads vis-network from a CDN |
| `graphify-out/FCND-FixedWing-callflow.html` | Call-flow diagrams |
| `graphify-out/manifest.json` | Extract manifest |
| `GRAPHIFY.md` | Short rebuild note |
| `docs/graphify.md` | Agent rule for when to rebuild |

## Counts on master

These counts come from `graphify-out/GRAPH_REPORT.md` and from parsing `graph.json` on `master` at `ca0ead9`.

| Field | Value |
| --- | --- |
| Nodes | 553 |
| Edges | 988 |
| Communities | 36 |
| Extracted | 91 percent |
| Inferred | 9 percent |
| Ambiguous | 0 percent |
| Built from commit | `9a59935b` |
| Token cost | 0 |

God nodes on that report include `UnityState`, `UnityLink`, `MonotonicClock`, `BridgeConfig`, `Udaciplane`, and `LateralAutoPilot`. Treat GitHub workflow YAML keys as tooling.

`graph.json` field `built_at_commit` is `9a59935b956d313f0bb8e522039574a18123997c`. `HEAD` on this handbook branch starts at `ca0ead9`. The graph is older than `HEAD`. A docs-only change does not require a rebuild. Rebuild after Python control files change.

## Counts on cursor/fcnd-landing-mission

The landing-mission report, dated 2026-12-26, lists 568 nodes, 1007 edges, and 39 communities. Built from commit `143e69bc`.

## Code-only versus full extract

| Extract | LLM key | Covers |
| --- | --- | --- |
| `graphify extract . --code-only` | no | Python and workflow files |
| Full extract of `README.md` and `Diagrams/` | yes | Scenario text, gain names, loop diagrams |

`--code-only` skips documents and images. Call edges from callbacks into autopilot methods may be marked INFERRED. Confirm those edges in the Python source.

Rebuild commands are in [../how-to/rebuild-graphify.md](../how-to/rebuild-graphify.md).
