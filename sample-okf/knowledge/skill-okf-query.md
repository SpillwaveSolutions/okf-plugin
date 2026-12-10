---
type: Catalog
title: okf-query skill
description: Multi-hop subgraph extraction for progressive disclosure context packs.
tags:
  - skill
  - query
  - progressive-disclosure
timestamp: "2026-07-29T00:00:00Z"
status: stable
verified:
  - by: okf-migrate/0.3
    at: "2026-07-29T00:00:00Z"
x-sbc-legacy:
  verified: true
---

# okf-query skill

## Overview

Extracts N-hop neighborhoods and formats minimal context packs for long-running agents.

## Uses tools

- [ToolCapability: okf-graph.py](/knowledge/tool-okf-graph-py.md) (`subgraph`, `backlinks`)

## Used by

- [Graph Engineer](/agents/graph-engineer.md)
- [Impact-first change](/workflows/impact-first-change.md)

## Related

- [okf-impact skill](/knowledge/skill-okf-impact.md)
