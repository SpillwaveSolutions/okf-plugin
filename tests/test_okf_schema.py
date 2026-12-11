#!/usr/bin/env python3
"""Tests for the shared OKF concept schema pack."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from okf_schema import SchemaRegistry, TRUTH_STATES, load_default_registry  # noqa: E402


def test_base_concept_required_is_only_type_and_title():
    base = json.loads((REPO / "schemas/okf-concepts/BaseConcept.schema.json").read_text())
    assert base["required"] == ["type", "title"]
    assert base["additionalProperties"] is True
    enum = set(base["properties"]["truth_state"]["enum"])
    assert enum == set(TRUTH_STATES)


def test_legacy_minimal_frontmatter_has_zero_errors():
    reg = load_default_registry()
    issues = reg.validate_frontmatter({"type": "Catalog", "title": "How to pack"})
    assert not any(i.severity == "error" for i in issues), issues


def test_missing_title_is_error():
    reg = load_default_registry()
    issues = reg.validate_frontmatter({"type": "Catalog"})
    assert any(i.severity == "error" and "title" in i.message for i in issues)


def test_truth_state_union_accepts_dekc_and_pkc():
    reg = load_default_registry()
    for ts in ("current", "snapshot", "superseded", "archived", "historical", "proposed"):
        issues = reg.validate_frontmatter(
            {"type": "Catalog", "title": "x", "truth_state": ts}
        )
        assert not any("truth_state" in i.message for i in issues), (ts, issues)
    issues = reg.validate_frontmatter(
        {"type": "Catalog", "title": "x", "truth_state": "nope"}
    )
    assert any(i.severity == "warn" and "truth_state" in i.message for i in issues)


def test_core_owns_only_catalog_and_contextpack():
    """Domain nouns must not ship in okf-plugin schemas/."""
    core = {p.name[: -len(".schema.json")] for p in (REPO / "schemas/okf-concepts").glob("*.schema.json")}
    assert core == {"BaseConcept", "Catalog", "ContextPack"}, core
    forbidden = {
        "AgentNode", "Workflow", "Harness", "SharedState", "ToolCapability",
        "Dataset", "Table", "Metric", "TicketLink", "DecisionRecord", "Feature",
        "Meeting", "System", "Service",
    }
    assert not (forbidden & core)


def test_bug_kind_warns_without_structural_link():
    """Bug/TicketLink refinement lives in okf_schema.py so mixed brains still
    warn, even though the TicketLink *schema* now ships in PKC."""
    reg = load_default_registry()
    issues = reg.validate_frontmatter(
        {"type": "TicketLink", "title": "crash", "kind": "bug"}
    )
    assert any(i.severity == "warn" and "kind=bug" in i.message for i in issues)
    issues = reg.validate_frontmatter(
        {
            "type": "TicketLink",
            "title": "crash",
            "kind": "bug",
            "links": [{"target": "/modules/auth.md", "rel": "affects"}],
        }
    )
    assert not any("kind=bug" in i.message for i in issues)


def test_sample_okf_has_zero_schema_errors():
    proc = subprocess.run(
        [sys.executable, str(REPO / "scripts/okf-graph.py"), "validate", "sample-okf"],
        cwd=REPO,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    out = json.loads(proc.stdout)
    assert out["error_count"] == 0, out["issues"]
    assert out["concept_count"] == 24
    proc = subprocess.run(
        [sys.executable, str(REPO / "scripts/okf-graph.py"), "validate", "sample-okf", "--strict"],
        cwd=REPO,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    strict = json.loads(proc.stdout)
    assert strict["error_count"] == 0 and strict["warn_count"] == 0, strict["issues"]
    unknown = [i for i in strict["issues"] if "unknown type" in i.get("message", "")]
    assert not unknown, unknown


def test_schemas_subcommand_lists_base():
    proc = subprocess.run(
        [sys.executable, str(REPO / "scripts/okf-graph.py"), "schemas"],
        cwd=REPO,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    out = json.loads(proc.stdout)
    assert out["base_required"] == ["type", "title"]
    assert "Catalog" in out["types"]
    assert "ContextPack" in out["types"]
    assert "BaseConcept" in out["types"]


def test_first_class_work_types_are_not_core():
    """Epic/Story/Task/… are PKC nouns. Core must not register them itself."""
    core_reg = json.loads((REPO / "schemas/okf-concepts/registry.json").read_text())
    core_set = set(core_reg["concepts"])
    for t in ("Epic", "Story", "Task", "Subtask", "Bug", "Branch", "TicketLink", "AgentNode"):
        assert t not in core_set, t


def test_recommended_fields_are_warnings_not_errors():
    """When PKC schemas are merged (sibling checkout), DecisionRecord/TicketLink
    recommended fields stay warnings. Isolated CI skips the assertion."""
    reg = load_default_registry()
    if "DecisionRecord" not in reg.known_types:
        return
    issues = reg.validate_frontmatter({"type": "DecisionRecord", "title": "Use Postgres"})
    assert any(i.severity == "warn" and "status" in i.message for i in issues)
    assert not any(i.severity == "error" for i in issues)
    issues = reg.validate_frontmatter(
        {"type": "DecisionRecord", "title": "Use Postgres", "status": "accepted"}
    )
    assert not any("status" in i.message for i in issues)
    issues = reg.validate_frontmatter({"type": "TicketLink", "title": "no id"})
    assert any(i.severity == "warn" and "worklog_id" in i.message for i in issues)
    assert not any(i.severity == "error" for i in issues)


def test_bug_type_warns_without_structural_link():
    reg = load_default_registry()
    issues = reg.validate_frontmatter({"type": "Bug", "title": "crash", "status": "open"})
    assert any(i.severity == "warn" and "Bug" in i.message for i in issues)
    issues = reg.validate_frontmatter(
        {
            "type": "Bug",
            "title": "crash",
            "status": "open",
            "links": [{"target": "/modules/auth.md", "rel": "affects"}],
        }
    )
    assert not any("should link" in i.message or "recommended link" in i.message for i in issues)


def test_strict_promotes_recommended_to_error():
    reg = load_default_registry()
    if "DecisionRecord" not in reg.known_types:
        return
    issues = reg.validate_frontmatter(
        {"type": "DecisionRecord", "title": "x"}, strict=True
    )
    assert any(i.severity == "error" and "status" in i.message for i in issues)


def test_strict_unknown_type_is_error_not_write_authorization():
    """Fallback parses the envelope; --strict must not treat that as a valid write."""
    reg = load_default_registry()
    soft = reg.validate_frontmatter({"type": "NotARegisteredType", "title": "x"})
    assert any(i.severity == "info" and "unknown type" in i.message for i in soft)
    assert not any(i.severity == "error" and "unknown type" in i.message for i in soft)
    hard = reg.validate_frontmatter({"type": "NotARegisteredType", "title": "x"}, strict=True)
    assert any(i.severity == "error" and "unknown type" in i.message for i in hard)
    assert any("read-only" in i.message for i in hard)




def test_mixed_fixture_validates():
    fixture = REPO / "tests/fixtures/mixed-second-brain"
    if not fixture.is_dir():
        return
    proc = subprocess.run(
        [sys.executable, str(REPO / "scripts/okf-graph.py"), "validate", str(fixture)],
        cwd=REPO,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    out = json.loads(proc.stdout)
    assert out["error_count"] == 0, out["issues"]


def test_368_okf_0_3_is_declared_where_this_plugin_writes_it():
    """#368: the sample root, the init template and the registry declare "0.3", quoted, with a license."""
    for rel in ("sample-okf/index.md", "skills/okf-init-graph/templates/index-root.md"):
        text = (REPO / rel).read_text()
        assert 'okf_version: "0.3"\n' in text, rel
        assert "\nlicense: MIT\n" in text, rel
    assert json.loads((REPO / "schemas/okf-concepts/registry.json").read_text())["okf_version"] == "0.3"
    pack = json.loads((REPO / "schemas/okf-concepts/ContextPack.schema.json").read_text())
    assert pack["properties"]["generated"]["type"] == "object"


def test_368_review3_legacy_context_pack_generated_flag_is_flagged():
    """#368 review 3: a legacy ContextPack with generated: true is reported; {by, at} is clean.

    validate --strict gates on warnings, so a legacy pack fails it until it is migrated.
    """
    reg = load_default_registry()
    legacy = reg.validate_frontmatter({"type": "ContextPack", "title": "x", "generated": True})
    assert any("generated" in i.message for i in legacy), legacy
    current = reg.validate_frontmatter(
        {"type": "ContextPack", "title": "x", "generated": {"by": "okf/pack", "at": "2026-01-01T00:00:00Z"}},
        strict=True,
    )
    assert not any("generated" in i.message for i in current), current


def test_368_sample_okf_is_strictly_conformant():
    out = subprocess.run([sys.executable, str(REPO / "tools/okf-conformance/validate.py"), "--strict",
                          str(REPO / "sample-okf")], capture_output=True, text=True)
    assert out.returncode == 0, out.stdout + out.stderr


def test_368_substack_integration_bundle_declares_0_3_and_conforms():
    """#368 review 2: the Substack integration writer emits a strictly conformant v0.3 bundle.

    Synthetic articles only, no network: emit reads a cached articles.json.
    """
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        (out / "substack").mkdir()
        articles = [
            {"id": i, "slug": f"synthetic-{i}", "title": title, "url": f"https://example.invalid/p/synthetic-{i}",
             "post_date": f"2026-11-0{i + 1}T10:00:00+00:00", "subtitle": "Synthetic fixture", "excerpt": "Fixture"}
            for i, title in enumerate(["CrewAI tutorial: build a crew", "AI News: harness engineering week",
                                       "Guide to AgentCore on Bedrock", "OKF graph engineering one-off"])
        ]
        (out / "substack" / "articles.json").write_text(json.dumps({"articles": articles}))
        emit = subprocess.run([sys.executable, str(REPO / "scripts/substack_okf.py"), "emit", "--out", str(out)],
                              capture_output=True, text=True)
        assert emit.returncode == 0, emit.stdout + emit.stderr
        bundle = out / "substack-okf"
        root = (bundle / "index.md").read_text()
        assert 'okf_version: "0.3"\n' in root and "\nlicense: MIT\n" in root
        check = subprocess.run([sys.executable, str(REPO / "tools/okf-conformance/validate.py"), "--strict",
                                str(bundle)], capture_output=True, text=True)
        assert check.returncode == 0, check.stdout + check.stderr


if __name__ == "__main__":
    tests = [v for k, v in globals().items() if k.startswith("test_")]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"ok   {fn.__name__}")
        except Exception as exc:
            failed += 1
            print(f"FAIL {fn.__name__}: {exc}")
    raise SystemExit(1 if failed else 0)
