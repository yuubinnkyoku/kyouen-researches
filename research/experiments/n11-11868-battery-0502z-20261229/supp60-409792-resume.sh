#!/bin/bash
# supp60-409792-resume.sh (0500z lane): ad-hoc 409792 supp60 escalation, same
# command shape as measure_one_11868.sh gate_pass / third_run with cap=60M,
# skip-grep on gate-409792.txt / third-409792.txt so published partial rows are
# resumed, not re-run. Precedent: supp60-956122-resume.sh (1750z lane,
# n11-34070-battery-1345z-20261227) + gate60-resume.sh 947460 (0505z lane).
#
# 409792 record at publication of this script (ck4, 4cd385b9): INDET-at-30M
# trap key - gate pp1-pp4 INDET budget-exact 4/4 @15M, b1-b4 INDET
# budget-exact 4/4 @30M, third A/B + A30/B30 @30M all pair-identical INDET
# runlimit:cap 30,000,001 / ttHits 14,564,547; legal 104=104; done marker
# capres=30000000 res15=0 (06:28:48Z). Dual {11868, 13547} priority 516.
#
# Full resume sequence for the next lane (all steps idempotent via skip-grep):
# 1. Bridge the kit from main (46+ published files; 409792 partials are in
#    ck2/ck3/ck4: legal / gate pp1-pp4 @15M + b1-b4 @30M / third A/B + A30/B30
#    @30M / done marker).
# 2. bash scripts/measure_one_11868.sh 409792 1152930309289803808:1099511627776 104
#    (skip-grep finds every phase already present and re-writes nothing; the
#    done marker exists - expected no-op, run only to confirm the cold state).
# 3. bash supp60-409792-resume.sh (c1-c4 @60M gate + A60/B60 @60M third).
#    Expected wall: ~4 x 8-10 min gate + 2 x 3-4 min third (956122 resolved
#    LOSS(2) node-exact 30,912,577 4/4 in ~100-105 min cold).
# 4. Verdict consumption note (IMPORTANT, differs from the 34070 kit):
#    build_verdict_11868.py (10897 lineage) consumes the third-side 60M supp
#    pair (A60/B60 -> third_cap=60000000, note
#    third-INDET-at-30M-escalated-60M-supp) but its GATE side still reads the
#    resolving-cap pass (b1 @30M for capres=30M) and does NOT consume
#    (kid,60000000,c1) rows (the 947460 gate60-escalation fix 674e94be was
#    applied to build_verdict_34070.py only). If the c1-c4 @60M gate resolves
#    (result=2 expected per the 956122 precedent), the closure pipeline needs
#    either a one-line build_verdict update (gp = "c1" if a 60M gate row
#    exists and b1 is INDET) disclosed in the closure commit, or a manual
#    addendum note (29762 496101 convention). Do NOT rewrite the done marker.
# 5. Publish the addendum (per-key 5-file set + logs + audit) per the lane
#    protocol; WIN/LOSS adjudication remains the chain owner's exclusive
#    right.
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
kid=409792; lo=1152930309289803808; hi=1099511627776; legal=104; CAP=60000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "SUPP60_409792_RESUME $(date -u +%H:%M:%SZ)"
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
echo "SUPP60_409792_RESUME_END $(date -u +%H:%M:%SZ)"
