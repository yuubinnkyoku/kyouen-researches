#!/bin/sh
# battery.sh — differential validation of colfull8 (mirror-slope) vs colfull6.
# Runs both engines on 6 instances x 2 modes and prints a field-by-field
# comparison. colfull8 must reproduce colfull6's nodes/sumPruned/symPruned/
# status/witness EXACTLY (tree preservation); checks/ms differ by design.
# Then the a=7 scale run (7,12)@21 sym (expect nodes=482487 sumPruned=95504335
# symPruned=110, colfull6 published values).
set -e
cd "$(dirname "$0")/.."
mkdir -p output
for inst in "3 6 9" "3 7 9" "3 9 9" "3 11 9" "5 10 15" "5 11 15"; do
  set -- $inst
  for mode in noflip sym; do
    node scripts/colfull8.js $1 $2 120 output/bat_c8_$1x$2_$3_$mode.json $mode
    node scripts/colfull6.js $1 $2 120 output/bat_c6_$1x$2_$3_$mode.json $mode
  done
done
node scripts/colfull8.js 7 12 600 output/bat_v8s_7x12_21.json sym
echo "--- field comparison (python3) ---"
python3 - << 'EOF'
import json
ok = True
for inst in ["3x6_9","3x7_9","3x9_9","3x11_9","5x10_15","5x11_15"]:
    for mode in ["noflip","sym"]:
        c8 = json.load(open(f"output/bat_c8_{inst}_{mode}.json"))
        c6 = json.load(open(f"output/bat_c6_{inst}_{mode}.json"))
        m = all(c8[f]==c6[f] for f in ["status","nodes","sumPruned","symPruned","witness"])
        ok = ok and m
        print(inst, mode, "nodes", c8["nodes"], c6["nodes"], "MATCH" if m else "MISMATCH")
c8 = json.load(open("output/bat_v8s_7x12_21.json"))
m = c8["nodes"]==482487 and c8["sumPruned"]==95504335 and c8["symPruned"]==110
ok = ok and m
print("7x12 sym nodes", c8["nodes"], "expect 482487", "MATCH" if m else "MISMATCH")
print("BATTERY_OK" if ok else "BATTERY_BAD")
EOF
