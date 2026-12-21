#!/usr/bin/env bash
# FRESH-RUN: regenerate all outputs from published kit bytes and byte-compare.
set -euo pipefail
KITROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
node "$KITROOT/scripts/enum_caps.js" 2 > "$TMP/q4_node.json"
node "$KITROOT/scripts/enum_caps.js" 3 > "$TMP/q8_node.json"
python3 "$KITROOT/scripts/verify_b.py" > "$TMP/verify_b.json"
ok=1
for f in q4_node.json q8_node.json verify_b.json; do
  if cmp -s "$TMP/$f" "$KITROOT/out/$f"; then
    echo "FRESH-RUN-OK $f"
  else
    echo "FRESH-RUN-MISMATCH $f"; ok=0
  fi
done
rm -rf "$TMP"
[ "$ok" = 1 ] || exit 1
