#!/bin/bash
# Deterministic regeneration of all published outputs for the q=49/64/81
# prime-power complete-cap bounds kit. ~2-3 minutes. Byte-identical reruns
# (all randomness is seeded).
set -e
cd "$(dirname "$0")/.."
KIT="$(pwd)"
PARENT="$(cd .. && pwd)"
if [ ! -x "$PARENT/gfcap" ]; then
  # build from the pinned zig if no binary next to the kit
  if [ -x zig/zig ]; then ZIG=zig/zig; elif command -v zig >/dev/null; then ZIG=zig; else
    echo "zig not found; install zig 0.13.0 (pin d45312e6...) or provide gfcap next to the kit"; exit 2; fi
  $ZIG cc -O2 -o "$PARENT/gfcap" scripts/gfcap.c
fi
cd "$PARENT"
G=./gfcap

echo "== field selftests (irreducibility = full field axioms)"
$G 7 2 1,0,1 selftest | tee "$KIT/out/selftest_q49.log"
$G 2 6 1,1,0,0,0,0,1 selftest | tee "$KIT/out/selftest_q64.log"
$G 3 4 2,1,0,0,1 selftest | tee "$KIT/out/selftest_q81.log"

echo "== deterministic greedy (witness source, 40 restarts seed 1, exact scan)"
$G 7 2 1,0,1 greedy 40 1 0 > "$KIT/out/q49_greedy40.log"
$G 2 6 1,1,0,0,0,0,1 greedy 40 1 0 > "$KIT/out/q64_greedy40.log"
$G 3 4 2,1,0,0,1 greedy 40 1 0 > "$KIT/out/q81_greedy40.log"

echo "== 400-restart greedy (secondary context, seed 2)"
$G 7 2 1,0,1 greedy 400 2 0 > "$KIT/out/q49_greedy400.log"
$G 2 6 1,1,0,0,0,0,1 greedy 400 2 0 > "$KIT/out/q64_greedy400.log"
$G 3 4 2,1,0,0,1 greedy 400 2 0 > "$KIT/out/q81_greedy400.log"

echo "== lemma table (field-free)"
python3 "$KIT/scripts/lemma_bounds_fieldfree.py" 49,64,81 > "$KIT/out/lemma_bounds.json"

echo "== calibration: K1414 published witnesses reproduced (p=5/3/2 code paths)"
$G 5 2 2,0,1 census 12 28 106 120 160 197 271 287 386 415 478 584 623 > "$KIT/out/calibration.log"
$G 3 3 1,2,0,1 census 12 129 187 190 227 240 282 295 309 449 463 489 615 >> "$KIT/out/calibration.log"
$G 2 5 1,0,1,0,0,1 census 14 37 40 151 271 298 329 463 491 503 544 617 706 787 930 >> "$KIT/out/calibration.log"
grep -c "RESULT cap=yes complete=yes all_dirs=yes" "$KIT/out/calibration.log" | grep -qx 3 || { echo "CALIBRATION-FAIL"; exit 3; }

echo "== outputs + dual-implementation witness gate"
python3 "$KIT/scripts/make_outputs_ext.py"

echo "FRESH-RUN-OK"
