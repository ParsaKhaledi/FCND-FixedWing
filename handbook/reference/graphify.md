# Graphify output

Graphify writes the code graph under `docs/graphify-out/`. Query `docs/graphify-out/graph.json`. If that file is missing, rebuild it. Do not invent graph contents.

## Files

| File | Role |
| --- | --- |
| `docs/graphify-out/graph.json` | Queryable graph |
| `docs/graphify-out/GRAPH_REPORT.md` | Hubs, communities, suggested questions |
| `docs/graphify-out/graph.html` | Interactive graph. Loads vis-network from a CDN |
| `docs/graphify-out/FCND-FixedWing-callflow.html` | Call-flow diagrams |
| `docs/graphify-out/manifest.json` | Extract manifest |
| `GRAPHIFY.md` | Short rebuild note |
| `docs/graphify.md` | When to run Graphify and where output lives |
| `docs/graphify-rule.md` | Agent rule: keep Graphify output under `docs/` |

## Counts on this checkout

These counts come from `docs/graphify-out/GRAPH_REPORT.md`. Re-read that report after a rebuild.

| Field | Value |
| --- | --- |
| Nodes | 569 |
| Edges | 1007 |
| Communities | 39 |
| Extracted | 91 percent |
| Inferred | 9 percent |
| Ambiguous | 0 percent |
| Built from commit | `a602cdab` |
| Token cost | 0 |

God nodes on that report include `UnityState`, `UnityLink`, `MonotonicClock`, `BridgeConfig`, `Udaciplane`, and `LateralAutoPilot`. Treat GitHub workflow YAML keys as tooling.

A docs-only change does not require a rebuild. Rebuild after Python control files change.

## Code-only versus full extract

| Extract | LLM key | Covers |
| --- | --- | --- |
| `graphify extract . --code-only` | no | Python and workflow files |
| Full extract of `README.md` and `Diagrams/` | yes | Scenario text, gain names, loop diagrams |

`--code-only` skips documents and images. Call edges from callbacks into autopilot methods may be marked INFERRED. Confirm those edges in the Python source.

Rebuild commands are in [../how-to/rebuild-graphify.md](../how-to/rebuild-graphify.md).
