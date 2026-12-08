#!/usr/bin/env bash
# The post-edit hook's OKF conformance step (planning-board#367):
# report-only by default, fails on a touched-file error when enforced,
# and a baseline keeps known errors from blocking.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOOK="$ROOT/scripts/okf-hook-validate.sh"
python3 -c 'import yaml' 2>/dev/null || { echo "skip: PyYAML not installed"; exit 0; }
# A throwaway bundle with one known E004: a folder index.md that carries
# frontmatter. sample-okf has none left since #364, so the test makes its own.
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/bundle/agents"
printf -- '---\ntype: Catalog\nokf_version: "0.3"\ntitle: Hook test\n---\n\n# Hook test\n' > "$TMP/bundle/index.md"
printf -- '---\ntitle: Agents\n---\n\n# Agents\n' > "$TMP/bundle/agents/index.md"
BUNDLE="$(cd "$TMP/bundle" && pwd)"
FILE="$BUNDLE/agents/index.md"
BASELINE="$TMP/baseline.json"
printf '{"bundles": {"%s": {"errors": ["agents/index.md E004"], "warnings": []}}}\n' "$BUNDLE" > "$BASELINE"
payload="{\"tool_input\":{\"file_path\":\"$FILE\"}}"
cd "$ROOT"

out="$(echo "$payload" | bash "$HOOK" 2>&1)" || { echo "FAIL: report-only hook exited non-zero"; echo "$out"; exit 1; }
grep -q "okf-conformance: agents/index.md:1: error E004" <<<"$out" || { echo "FAIL: finding not reported"; echo "$out"; exit 1; }
grep -q "report only" <<<"$out" || { echo "FAIL: report-only notice missing"; exit 1; }

if echo "$payload" | OKF_CONFORMANCE_ENFORCE=1 bash "$HOOK" >/dev/null 2>&1; then
  echo "FAIL: enforced hook should fail on an error in the touched file"; exit 1
fi

echo "$payload" | OKF_CONFORMANCE_ENFORCE=1 OKF_CONFORMANCE_BASELINE="$BASELINE" bash "$HOOK" >/dev/null 2>&1 \
  || { echo "FAIL: a baselined error should not block"; exit 1; }

echo "ok: hook conformance step"
