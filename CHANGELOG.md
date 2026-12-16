# Changelog

## Unreleased

## 0.9.1 — 2026-12-16

OKF v0.3 declaration release (planning-board #368). What changes for you:

- **This plugin now writes OKF v0.3.** `sample-okf`, the `okf-init-graph`
  template, and the core schema registry declare `okf_version: "0.3"` with
  `license: MIT`, and `sample-okf` passes the validator in `--strict` mode.
- **The Substack writer emits v0.3 bundles.** `scripts/substack_okf.py`
  writes a v0.3 root, `generated: {by, at}`, status `stable`, and folder
  indexes without frontmatter.
- **`okf-author` asks for `generated: {by, at}`** instead of
  `generated: true`, and the maintain skill names the 0.3 gate: a root
  `license` plus a clean `validate.py --strict` run.
- **Legacy packs need a rewrite.** A `ContextPack` that still says
  `generated: true` now warns, so `okf-graph.py validate --strict` fails on
  it until you migrate it (see the upgrade note below).

### Methodology

- **New tests pin the change.** `tests/test_okf_schema.py` gains four #368
  tests: the declaration (sample root, init template, registry and the
  `ContextPack.generated` object shape), the legacy `generated: true`
  warning, `sample-okf` passing `tools/okf-conformance/validate.py --strict`,
  and a synthetic, offline Substack emit that must also pass `--strict`.
- **The schema suite now runs in CI.** The worklog workflow gained a
  "schema and declaration tests" step that runs `tests/test_okf_schema.py`.
- **Conformance baseline cleared.** `okf-baseline.json` dropped all 33
  entries it held (33 to 0).
- **Three review rounds on #368.** Rounds 2 and 3 found the Substack writer
  still emitting v0.2, the tests sitting below `__main__`, the
  legacy-pack upgrade gap, folder-index wording, and a 0.3 gate that did not
  name the license or `--strict`. All were fixed before merge. No scores were
  recorded for this release. The tests are deterministic and offline and
  make no model calls.

### Changed

- Declare OKF v0.3 (planning-board #368). `sample-okf` declares
  `okf_version: "0.3"` with `license: MIT` and passes the validator in
  `--strict` mode: it was migrated with second-brain-core's one-pass
  `okf_migrate.py` (status words to `stable`, edges with `to`), and its two
  agent `resource` paths no longer rely on the v0.2 bundle-root fallback.
  The `okf-init-graph` template declares "0.3" with a license, the
  maintain and validate skills point at "0.3", the core schema registry
  says "0.3", and `ContextPack.generated` takes the v0.3 `{by, at}` shape.
  A test pins the declaration. The conformance baseline drops all 33
  entries it held (33 to 0). The Substack integration writer
  (`scripts/substack_okf.py`) now emits a v0.3 bundle: a root with
  `okf_version: "0.3"` and `license: MIT`, `generated: {by, at}`, status
  `stable`, quoted timestamps, `sources` entries with a `resource`, and
  folder indexes without frontmatter. A synthetic emit passes the validator
  in `--strict` mode. The `okf-author` skill now asks for `generated: {by,
  at}` instead of `generated: true`. CI now runs `tests/test_okf_schema.py`.
- Upgrade note (#368 review 3): a legacy `ContextPack` that still says
  `generated: true` now gets a "wrong type" warning, so `okf-graph.py
  validate --strict` fails on it. Rewrite it as `generated: {by, at}`, or run
  second-brain-core's `okf_migrate.py apply`, which converts the flag when
  the file has an author and a timestamp and holds it otherwise.

## 0.9.0 — 2026-12-08

OKF v0.3 release. What changes for you:

- **Trust tiers.** `okf-graph.py` derives unverified, machine-confirmed, or
  human-reviewed from `generated: {by, at}` and `verified` events.
- **Typed edges in the body.** `validate` warns when a frontmatter edge has
  no plain body link to the same target.
- **Schema shapes.** `BaseConcept` types `generated` and `verified` as OKF
  v0.3 events, and accepts `to` wherever it accepts `target`.
- **Derived ranking ships off.** `OKF_RANK=derived` is opt-in.

### Methodology

- **One-pass migration, tested on heavy legacy fixtures.** Second Brain
  Core's `okf_migrate.py` does every OKF v0.3 repair in one pass. Its suite
  (more than 270 tests) runs it on fixtures that carry the legacy spellings found in real
  brains.
- **Retrieval checked before and after.** Each apply runs the real recall and
  the trust tier for every concept before and after the rewrite. If the
  rewrite breaks recall, the run rolls back and keeps the old bytes.
- **13 Tech Council review rounds.** Three reviewer seats (Grok, Codex, and
  Claude Opus) graded the migration in each round. The final round passed at
  79/100 with no reproduced blockers.
- **A live repair of one private brain.** The migration ran on a
  2,535-file private brain: it rewrote 2,293 files and held 242 for a later
  fix. Retrieval did not change, and a second run found 0 changes.
- **Derived ranking measured before release.** The retrieval lab ran
  `OKF_RANK=derived` on the #315 KPIs. Recall and tokens were identical to
  the default ranking, so derived ranking ships off.


### Changed

- **Derived-signal pack ranking, opt-in (planning-board #370).** With
  `OKF_RANK=derived`, `pack` ranks the neighborhood by trust tier,
  freshness (an unparseable `stale_after` is never fresh), inbound
  `supports`/`evidenced_by`, open `contradicts`, then `confidence`, before
  the node cut. Pack JSON reports `rank` and, when derived, the signals.
  `scripts/okf_rank.py` is vendored from second-brain-core. Default
  ranking is unchanged until the retrieval lab measures a gain.
- **Typed edges need a body link (planning-board #369, OKF v0.3 section
  6.1, AI-XF 6.4).** `validate` warns when a frontmatter `links` edge has no
  plain body link to the same target, since OKF-only readers follow body
  links. `--strict` gates it. The AI-XF key `to` is accepted wherever
  `target` is, including the schema's `required` check, and `BaseConcept`
  documents `to`. `substack_okf.py` writes both keys for the transition
  release. sample-okf already mirrors every edge.
- **Trust tiers follow OKF v0.3 (planning-board #365).** `okf-graph.py`
  derives each concept's tier with the section 5.3 rule: only `verified`
  events at or after `generated.at` count. Output carries `trust`
  (`unverified`, `machine-confirmed`, `human-reviewed`) beside `verified`,
  which now means "a current event exists". A boolean `verified: true`
  (OKF v0.2) carries no event and reads as unverified; Second Brain Core's
  `okf_migrate.py` converts it. The HTML map shows the tier.
- **Schema:** `BaseConcept` types `generated` as `{by, at}` and `verified`
  as a list of `{by, at}` events.
- **Parser:** a one-level map under a bare key (`generated:` / `  by: x`)
  is read as a mapping. Deeper lines are still skipped.
- **sample-okf (#364, #365):** folder `index.md` pages have no frontmatter,
  and `verified: true` became a current event by `okf-migrate/0.3`, with the
  original kept under `x-sbc-legacy`. The OKF validator reports no E004.

## 0.8.5 — 2026-12-05

### Fixed

- **Nested map keys no longer overwrite top-level keys.** In frontmatter such as

  ```yaml
  type: Tool
  input_schema:
    type: object
    required: [q]
  ```

  `okf-graph.py` treated each indented `key: value` as a top-level key, so
  `type: object` replaced `type: Tool` and `validate --strict` failed with
  `unknown type object`. Other nested keys (`required`, `fixed_usd`, `mode`)
  leaked the same way. Indented keys outside `links:`, `rel:` and block lists
  are now ignored by the flat parser.

### How we found and checked it (methodology)

- Found while moving okf-agent-graph's CI from okf-plugin v0.3.2 to the
  current release: its sample `tools/web-search.md` failed strict validation.
- A regression test (`test_frontmatter_nested_map_keys_stay_nested`) fails
  without the fix and passes with it. The full okf-plugin suite and
  `validate sample-okf --strict` pass, and okf-agent-graph's 36 tests pass
  against this build.

## 0.8.4 — 2026-12-05

### Fixed

- **Nested `rel:` maps.** Typed links written as a map

  ```yaml
  rel:
    decides:
      - /decisions/use-queue.md
    follows_up: /meetings/kickoff.md
  ```

  were mis-parsed by `okf-graph.py`: each relation name (`decides`,
  `follows_up`) became a top-level frontmatter key and the targets were lost,
  so the graph, packs, backlinks and impact walks never saw those edges.
  `parse_frontmatter` now reads the map into `meta["rel"]`, and
  `extract_frontmatter_links` adds one typed edge per target alongside
  `links:`. Same fix ships in project-knowledge-capture 0.10.2 and
  system-architecture-capture 0.6.0.

### How we found and checked it (methodology)

- The second-brain retrieval lab (planning-board #344) loaded a real private
  client PKC brain (not named; no content in this repo) and found 597 edges in
  this form that readers dropped.
- A synthetic fixture reproduces it. `test_frontmatter_nested_rel_map_parses`
  and `test_frontmatter_links_include_rel_map_edges` fail on 0.8.3 and pass on
  0.8.4; the full suite (57 tests) passes.
- Retrieval scores on that brain (36 frozen questions, Haiku answers, blind
  Sonnet judge) did not change with the fix alone. Following the restored
  edges one extra hop was measured and not adopted: it cost 1.9x the tokens
  and lowered recall@5 from 0.69 to 0.53. No default changed.

## 0.8.3 — 2026-11-05

### Fixed

- **Lists of maps outside `links:`.** `parse_frontmatter` reads a block list
  of maps under any key (for example `resources:` with `- url:` and an
  indented `title:`). Before this fix, each item became a string and each
  indented `key:` line became a top-level key, so a nested `title:`
  overwrote the concept title. A `- https://x` item stays a string.
- **Quoted commas in inline lists.** `["a, b", c]` now gives two items, not
  three.

## 0.8.2 — 2026-08-30

### Added

- **rg-backed `backlinks`**. `okf-graph.py backlinks` uses ripgrep (when on
  PATH, or `OKF_RG_PATH` / `PKC_RG_PATH`) to find inbound files and parse only
  those hits. Ranking/identity matches a full `load_bundle`. `--no-rg` forces
  the previous scan. Ambiguous title/stem queries still load the bundle so they
  keep erroring instead of silently picking a file.

## 0.8.1 — 2026-08-24

- Noun-ownership migration guide for existing second brains:
  [`docs/user_guide/noun-ownership-migration.md`](docs/user_guide/noun-ownership-migration.md).

## 0.8.0 — 2026-08-24

### Changed

- **Noun split.** Core owns `Catalog` and `ContextPack` only. Domain schemas
  (`TicketLink`, `Feature`, `Epic`/`Story`/`Task`/`Subtask`/`Bug`/`Branch`/`Project`,
  `DecisionRecord`, …) moved to PKC. Agent/harness types were never supposed to
  live here; AGER owns them. DEKC keeps the data plane.
- Impact criticality is loaded from sibling schema `x-impact` instead of a
  hardcoded `AgentNode` / `Dataset` list. Isolated CI sees every type as `low`.
- `scripts/okf-ticket-link.py` is a stub. Emission lives in PKC
  (`scripts/pkc_ticket_link.py`).
- `sample-okf/` is Catalog + ContextPack only (24 files / 89 edges). Unknown
  types are not a write authorization; `validate --strict` rejects them.
- README rewritten around OKF + how ContextPacks optimize reads
  (outbound-only, hop cap, node cap, trust-first ranking, read order).
- Domain templates (`agent-node`, `workflow`, `ticket-link`, `decision-record`,
  `shared-state`) removed from `okf-author` / `okf-init-graph`.
- Plugin description / keywords no longer claim agent-graph or TicketLink.

### Added

- Schema registry 2.0.0: `BaseConcept`, `Catalog`, `ContextPack`.

## 0.7.4

- Three-host hooks: Codex + Cursor-native when Claude hooks exist.


## 0.7.3 — 2026-08-17

- **Cursor host.** `.cursor-plugin/plugin.json` (Cursor Plugins) plus `.cursor/rules/second-brain.mdc`. Docs: `docs/CURSOR.md`. `docs/GROK_BOT.md` now covers Grok Bot spawning Cursor cloud agents.

Notable changes to **okf-graph-eng**. Newest first. Released sections are
frozen — corrections go in the next release's notes.

## Unreleased

- Host manifests (`.claude-plugin/plugin.json` and marketplace copies) now
  match root `plugin.json` **0.7.2**. Claude Code was still labeled 0.5.0
  so `claude plugin update` reported "already current."

## 0.7.2 — 2026-08-17

### Changed

- PostToolUse hook is **fail-closed validate**, named that way.
  `hooks/hooks.json` now runs `scripts/okf-hook-validate.sh`.
- This pack **validates**. It does not curate (no catalog rewrite after Write).
- `scripts/okf-curate.sh` remains a one-line exec shim for old skill text.
- Codex `.codex-plugin/plugin.json` still points at `hooks/hooks.json`; the
  command behind that file is now the validate script.
- Implements the hook close-bar on [okf-plugin#55](https://github.com/SpillwaveSolutions/okf-plugin/issues/55).

## 0.7.1 — 2026-08-16

### Changed

- Post-edit hook is **fail-closed**. `scripts/okf-curate.sh` now propagates
  `okf-graph.py validate` (or `okf` / `okfcli` on PATH) instead of swallowing
  the exit code.
- Matcher includes Codex `apply_patch` as well as Claude `Write|Edit|MultiEdit`.
- Hook parses `apply_patch` payloads. Writes outside an OKF bundle stay a
  silent no-op. No SessionStart reminder.

## 0.7.0 — 2026-08-15

### Added

- **Multi-host bindings** for Grok Bot, LangChain Deep Agents, Codex, and
  Agent Plugins 1.0 (master plan okf-plugin#55, implementation #56):
  - `docs/GROK_BOT.md` — Grok Bot binding contract (identity, isolation, pack-first)
  - `docs/LANG_CHAIN_DEEP_AGENTS.md` — SkillsMiddleware / filesystem `skills=` path
  - `docs/ISOLATION.md` — worktree + PR write isolation for shared OKF trees
  - `docs/ONBOARDING.md` — LLM-wiki history, destination state, public repo list
  - Root `plugin.json` conforming to Agent Plugins 1.0
  - `.codex-plugin/plugin.json` pointing at existing post-edit curation hooks
  - Thin host skills under `hosts/grok-bot/` and `hosts/deep-agents/`
- README multi-host install table covering Claude Code, Grok Build, Codex,
  Agent Plugins, Grok Bot, and Deep Agents.

### Notes

- No graph-engine behavior change. Existing Claude Code / Grok Build install
  paths are unchanged.
- Canonical session helper for multi-writer knowledge trees remains
  second-brain-core `scripts/brain_session.py`; this release documents how
  okf-graph-eng agents use that protocol.

## 0.6.0 — 2026-08-14

### Added

- **First-class work items:** `Epic`, `Story`, `Task`, `Subtask`, `Bug` are
  concept types (catalogs `epics/`, `stories/`, `tasks/`, `subtasks/`, `bugs/`).
  `TicketLink` remains valid for existing files.
- **`Branch` concept** (`branches/`). Prefer `on_branch` links from Bug/CodeChange
  over a bare `branch:` string.
- **Per-type recommended fields** via `x-recommended` / `x-recommended-any` /
  `x-recommended-link-rels`. Soft (warn) by default; `--strict` promotes them
  to errors. BaseConcept required fields stay `type` + `title` only.

## 0.5.0 — 2026-08-13

### Added

- **Shared concept schema pack** at `schemas/okf-concepts/`.
- `scripts/okf_schema.py` — stdlib subset validator.
- `okf-graph.py schemas` and schema-aware `validate`.
- Catalog ownership map in `registry.json`.

## 0.4.1 — 2026-08-10

### Fixed

- `KNOWN_RELS` expanded to cover sibling plugin vocabularies (AGER, PKC, SAC, DEKC). (#51)

## 0.4.0 — 2026-08-10

### Fixed

- Bracketed link labels no longer drop edges. (#48)

### Added

- `released_in` is a known relation. (#49)

## 0.3.2 — 2026-08-03

### Fixed

- Root `index.md` and `log.md` now participate in link checks.

## 0.3.1 — 2026-08-02

Correctness release. See git history for full notes.

## 0.3.0 — 2026-08-01

Bug-fix and hardening release. See git history for full notes.

## 0.2.0 — 2026-07-31

First tagged release. See
<https://github.com/SpillwaveSolutions/okf-plugin/releases/tag/v0.2.0>
