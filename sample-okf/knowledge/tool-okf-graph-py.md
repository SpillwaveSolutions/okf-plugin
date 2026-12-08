---
type: Catalog
title: okf-graph.py
description: Bundled Python fallback for impact, subgraph, validate, and orphan detection when okfcli is unavailable.
tags:
  - tool
  - cli
  - python
timestamp: "2026-07-29T00:00:00Z"
status: active
verified:
  - by: okf-migrate/0.3
    at: "2026-07-29T00:00:00Z"
x-sbc-legacy:
  verified: true
---

# okf-graph.py

## Overview

Portable graph utility shipped under `scripts/okf-graph.py`.

## Commands

```bash
python3 scripts/okf-graph.py impact <bundle> <concept>
python3 scripts/okf-graph.py backlinks <bundle> <concept>
python3 scripts/okf-graph.py subgraph <bundle> <concept> [--hops N]
python3 scripts/okf-graph.py pack <bundle> <concept> [--hops 2] [--max-nodes 20]
python3 scripts/okf-graph.py edges <bundle> [--from PATH] [--rel REL]
python3 scripts/okf-graph.py graph <bundle> [--format mermaid|json|html] [--focus PATH] [--hops 2]
python3 scripts/okf-graph.py validate <bundle> [--strict]
python3 scripts/okf-graph.py orphans <bundle>
```

`graph` backs the okf-visualize skill: `--format json` prints JSON like the
other subcommands, while `mermaid` (default) and `html` print the artifact
itself. The `html` view is self-contained — no CDN, no network fetches.

Related: `scripts/okf-ticket-link.py` is a stub. Work-item emission lives in PKC.

## Used by

- [okf-impact skill](/knowledge/skill-okf-impact.md)
- [okf-query skill](/knowledge/skill-okf-query.md)
- [okf-validate skill](/knowledge/skill-okf-validate.md)
- [Graph Engineer](/agents/graph-engineer.md)
