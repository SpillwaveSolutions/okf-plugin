---
type: Catalog
title: okf-impact skill
description: Key differentiator — transitive impact / blast-radius analysis over OKF concepts.
tags:
  - skill
  - impact
  - playbook
timestamp: "2026-07-29T00:00:00Z"
status: stable
verified:
  - by: okf-migrate/0.3
    at: "2026-07-29T00:00:00Z"
x-sbc-legacy:
  verified: true
---

# okf-impact skill

## Overview

Computes inbound and outbound closures for a concept, ranks dependents, and suggests update order. Primary differentiator of okf-graph-eng.

## Uses tools

- [ToolCapability: okf-graph.py](/knowledge/tool-okf-graph-py.md) (`impact` subcommand)
- Optional host `okf` / `okfcli` when installed

## Used by

- [Graph Engineer](/agents/graph-engineer.md)
- [Impact-first change](/workflows/impact-first-change.md)
- [Plugin maintenance](/workflows/plugin-maintenance.md)

## Related skills

- [okf-query skill](/knowledge/skill-okf-query.md)
- [okf-validate skill](/knowledge/skill-okf-validate.md)
