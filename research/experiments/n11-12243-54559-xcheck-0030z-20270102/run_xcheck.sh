#!/bin/bash
# xcheck driver for 54559 (resume-safe via skip-grep)
set -u
X="/home/user/work/12243/xcheck54559"
NODE=node
LO=10376293541461624832
HI=34359738369
LEGAL=102
CAP=15000000
ts() { date -u +%H:%M:%SZ; }
echo "XCHECK_START 54559 $(ts)"
if [ ! -f "$X/output/legal-54559.txt" ]; then
  "$NODE" "$X/scripts/third_impl.js" --lo=$LO --hi=$HI --stones=5 --row=54559 --cap=1 --memo-power=22 > "$X/output/legal-54559.txt"
fi
echo "LEGAL_DONE $(ts)"
for g in g1 g2 g3 g4; do
  if ! grep -q "^54559,$CAP,$g,replay," "$X/output/xcheck-gate.txt" 2>/dev/null; then
    "$NODE" "$X/scripts/jsreplay.js" --exact-replay="$X/input/gate-54559.csv" --exact-replay-budget=$CAP --only=5 --memo=22 | sed "s/^/54559,$CAP,$g,/" >> "$X/output/xcheck-gate.txt"
    echo "GATE $g done $(ts)"
  fi
done
for t in X Y; do
  if ! grep -q "^54559,$CAP,$t,third," "$X/output/xcheck-third.txt" 2>/dev/null; then
    "$NODE" "$X/scripts/third_impl.js" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=54559 --cap=$CAP --memo-power=22 | sed "s/^/54559,$CAP,$t,/" >> "$X/output/xcheck-third.txt"
    echo "THIRD $t done $(ts)"
  fi
done
echo "XCHECK_END 54559 $(ts)"
