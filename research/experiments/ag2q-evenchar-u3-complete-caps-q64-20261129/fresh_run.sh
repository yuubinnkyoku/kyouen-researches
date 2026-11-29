#!/bin/bash
# fresh_run.sh — regenerate outputs from published sources and verify byte-exactness.
# Default (fast): calibration + q64 5000 + q64b/q64w 50000 + witness verify (~40s).
# HEAVY=1: additionally regenerate the two 500k runs (~9 min; may exceed per-command
# time limits — run in chunks if needed).
set -euo pipefail
KITROOT="$(cd "$(dirname "$0")" && pwd)"
W="$(mktemp -d)"
trap 'rm -rf "$W"' EXIT
cp "$KITROOT"/scripts/*.js "$KITROOT"/scripts/*.py "$KITROOT"/scripts/spec_*.json "$W"/
cd "$W"
mkdir -p out
node greedy_u.js spec_cal.json >/dev/null
node greedy_u.js spec_q64.json >/dev/null
node greedy_u.js spec_q64b.json >/dev/null
node greedy_u.js spec_q64w.json >/dev/null
if [ "${HEAVY:-0}" = "1" ]; then
  node greedy_u.js spec_q64c.json >/dev/null
  node greedy_u.js spec_q64w2.json >/dev/null
fi
node - <<'EOF'
const fs = require('fs');
const a = JSON.parse(fs.readFileSync('out/out_q64w.json','utf8'))[0];
const witnesses = a.witnesses.u3.slice();
if (fs.existsSync('out/out_q64w2.json')) {
  const b = JSON.parse(fs.readFileSync('out/out_q64w2.json','utf8'))[0];
  witnesses.push(...b.witnesses.u3);
}
fs.writeFileSync('out/witness_u3.json', JSON.stringify({q:64, e:6, modulus:67, witnesses}, null, 1));
EOF
python3 verify_u3.py > out/verify_u3_out.json
grep -q '^VERIFY: PASS' out/verify_u3_out.json || { echo "VERIFY-FAIL"; exit 1; }
FILES="out_cal.json out_q64.json out_q64b.json out_q64w.json"
if [ "${HEAVY:-0}" = "1" ]; then FILES="$FILES out_q64c.json out_q64w2.json witness_u3.json verify_u3_out.json"; fi
status=0
for f in $FILES; do
  a=$(sha256sum "out/$f" | cut -d' ' -f1)
  b=$(sha256sum "$KITROOT/out/$f" | cut -d' ' -f1)
  if [ "$a" = "$b" ]; then echo "OK   $f"; else echo "FAIL $f"; status=1; fi
done
# MANIFEST check (all published kit files)
cd "$KITROOT"
while read -r sha path; do
  [ -f "$path" ] || { echo "MISSING $path"; status=1; continue; }
  a=$(sha256sum "$path" | cut -d' ' -f1)
  [ "$a" = "$sha" ] || { echo "MANIFEST-FAIL $path"; status=1; }
done < MANIFEST-sha256.txt
echo "FRESH-RUN $([ $status -eq 0 ] && echo OK || echo FAIL) (HEAVY=${HEAVY:-0})"
exit $status
