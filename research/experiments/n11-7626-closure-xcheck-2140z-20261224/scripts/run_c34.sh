#!/bin/bash
# run_c34.sh -- c3/c4-only continuation of the published supp200gate_274934.sh
# gate 200M quad (c1/c2 rows already published in output/supp/gate-274934-200m.txt
# by the 2240z lineage, commits 6bb24d43 + 3841fe7d). This redo follows the
# ~05:05Z reset loss: the 0405z host's c3 pass (LOSS @74,315,341 node-exact,
# wall 1936s, done 05:01:47Z) was lost unpublished, c4 never started.
# Resume-safe via skip-grep on the c3/c4 rows. Same engine pins as the
# published script.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SUPP="$ROOT/output/supp"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
LO=1152921504606847008
HI=17196908544
LEGAL=106
CAP=200000000
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
echo "SUPP200GATE_C34_START 274934 $(ts)"
printf '274934,res,5,%s,%s,%s,0,0,0,0,0\n' "$LO" "$HI" "$LEGAL" > "$ROOT/input/gate-274934.csv"
for tag in c3 c4; do
  if grep -q "^274934,$CAP,$tag,replay," "$SUPP/gate-274934-200m.txt" 2>/dev/null; then
    echo "SUPP200GATE 274934 $tag already-present $(ts)"
    continue
  fi
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-274934.csv" --exact-replay-budget=$CAP --only=5 --memo=22 \
    | sed "s/^/274934,$CAP,$tag,/" >> "$SUPP/gate-274934-200m.txt"
  echo "SUPP200GATE 274934 $tag done $(ts)"
done
echo "SUPP200GATE_C34_END 274934 $(ts)"
