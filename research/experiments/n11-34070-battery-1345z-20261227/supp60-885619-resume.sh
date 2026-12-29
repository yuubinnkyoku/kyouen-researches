#!/bin/bash
# supp60-885619-resume.sh (0314z lane, sed-port of the 956122 precedent): ad-hoc 885619 supp60 escalation, same
# command shape as measure_one_34070.sh gate_pass / third_run with cap=60M,
# skip-grep on gate-885619.txt / third-885619.txt so published partial rows are
# resumed, not re-run. Precedent: gate60-resume.sh 947460 (0505z lane) + the
# 1515z 885619 structural-trap analysis (~100-105 min cold supp60 resolution
# vs the ~95-105 min session lifespan; four consecutive red-out losses).
#
# Full resume sequence for the next lane (all steps idempotent via skip-grep):
# 1. Bridge the kit from main (partials for 885619 are published by the 1750z
#    lane's evidence-protection note: legal / gate pp1-pp4 @15M / b1-b4 @30M /
#    third A/B @30M / A30/B30 as far as the session reached).
# 2. bash scripts/measure_one_34070.sh 885619 1152921505682686464:4 100
#    (skip-grep completes the remaining measure_one phases and writes the
#    done marker; expected INDET-at-30M shape per the 1215z b1/b2 record).
# 3. If the A30/B30 pair is INDET @30M: bash supp60-885619-resume.sh
#    (c1-c4 @60M gate + A60/B60 @60M third; build_verdict_34070.py consumes
#    (kid,60000000,c1) gate rows and (kid,60000000,A60/B60) third rows per
#    the 947460 gate60-escalation fix 674e94be).
# 4. Publish the addendum (per-key 5-file set + logs + audit) per the lane
#    protocol; WIN/LOSS adjudication remains the chain owner's exclusive
#    right.
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
kid=885619; lo=1152921505682686464; hi=4; legal=100; CAP=60000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "SUPP60_885619_RESUME $(date -u +%H:%M:%SZ)"
for pp in c1 c2 c3 c4; do
  if grep -q "^$kid,$CAP,$pp,replay," "$RAW/gate-$kid.txt" 2>/dev/null; then
    echo "GATE60 $kid $pp already-present skip"; continue
  fi
  printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP --only=5 --memo=22 \
    | sed "s/^/$kid,$CAP,$pp,/" >> "$RAW/gate-$kid.txt"
  echo "GATE60 $kid $pp done $(date -u +%H:%M:%SZ)"
done
for tag in A60 B60; do
  if grep -q "^$kid,$CAP,$tag,third," "$RAW/third-$kid.txt" 2>/dev/null; then
    echo "THIRD60 $kid $tag already-present skip"; continue
  fi
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$CAP --memo-power=22 \
    | sed "s/^/$kid,$CAP,$tag,/" >> "$RAW/third-$kid.txt"
  echo "THIRD60 $kid $tag done $(date -u +%H:%M:%SZ)"
done
echo "SUPP60_885619_RESUME_END $(date -u +%H:%M:%SZ)"
