---
type: Catalog
title: Graph Engineer
description: Specialist agent for OKF impact analysis, multi-hop reasoning, progressive disclosure, and dual-graph curation.
resource: https://github.com/SpillwaveSolutions/okf-plugin/blob/main/agents/graph-engineer.md
tags:
  - agent
  - graph-engineering
timestamp: "2026-07-29T00:00:00Z"
status: stable
links:
  - target: /agents/skill-runner.md
    to: /agents/skill-runner.md
    rel: routes_to
  - target: /knowledge/skill-okf-impact.md
    to: /knowledge/skill-okf-impact.md
    rel: uses
  - target: /knowledge/skill-okf-query.md
    to: /knowledge/skill-okf-query.md
    rel: uses
  - target: /knowledge/skill-okf-validate.md
    to: /knowledge/skill-okf-validate.md
    rel: uses
  - target: /shared/harness-session.md
    to: /shared/harness-session.md
    rel: uses
  - target: /workflows/plugin-maintenance.md
    to: /workflows/plugin-maintenance.md
    rel: implements
verified:
  - by: okf-migrate/0.3
    at: "2026-07-29T00:00:00Z"
x-sbc-legacy:
  verified: true
---

# Graph Engineer

## Overview

Specialist agent shipped with the okf-graph-eng plugin. Treats the OKF repo as a dual knowledge + agent/harness graph.

## Responsibilities

- Run impact / blast-radius analysis before structural changes
- Build progressive disclosure packs (subgraphs)
- Curate indexes, links, and trust signals
- Prefer deterministic CLI (`okf` / `okf-graph.py`) before free-form reasoning

## Routes to

- [Skill Runner](/agents/skill-runner.md) for skill-backed operations

## Uses knowledge

- [okf-impact skill](/knowledge/skill-okf-impact.md)
- [okf-query skill](/knowledge/skill-okf-query.md)
- [okf-validate skill](/knowledge/skill-okf-validate.md)
- [Plugin architecture](/knowledge/plugin-architecture.md)

## Shared state

- [Harness session](/shared/harness-session.md)

## Implements

- Part of [Plugin maintenance workflow](/workflows/plugin-maintenance.md)
