# Graphify knowledge graph

This repository includes a [Graphify](https://github.com/Graphify-Labs/graphify) knowledge graph of the Python control code.

The official package is [`graphifyy`](https://pypi.org/project/graphifyy/) (double y). The CLI command is `graphify`.

## Rebuild

```bash
uv tool install graphifyy   # or: pip install graphifyy
export GRAPHIFY_OUT=docs/graphify-out
graphify extract . --code-only
graphify cluster-only . --no-label --graph docs/graphify-out/graph.json
graphify export html --graph docs/graphify-out/graph.json
graphify export callflow-html --graph docs/graphify-out/graph.json --output docs/graphify-out/FCND-FixedWing-callflow.html
```

`--code-only` indexes the Python and workflow files with local AST parsing and needs no API key. A full extract of `README.md` and `Diagrams/` needs a Graphify LLM backend.

## Outputs

| File | Role |
| --- | --- |
| `docs/graphify-out/graph.json` | Queryable graph used by `graphify query`, `path`, and `explain` |
| `docs/graphify-out/GRAPH_REPORT.md` | Hubs, communities, and suggested questions |
| `docs/graphify-out/graph.html` | Interactive graph |
| `docs/graphify-out/FCND-FixedWing-callflow.html` | Call-flow diagrams |

Query examples:

```bash
graphify query "How do attitude callbacks reach elevator and aileron commands?" --graph docs/graphify-out/graph.json
graphify path "FixedWingProject" "cmd_controls" --graph docs/graphify-out/graph.json
graphify explain "Udaciplane" --graph docs/graphify-out/graph.json
```
