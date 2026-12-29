#!/bin/bash
# supp60-323428-resume.sh (1115z lane): ad-hoc 323428 supp60 escalation, same
# command shape as measure_one_9399.sh gate_pass / third_run with cap=60M,
# skip-grep on gate-323428.txt / third-323428.txt so published partial rows are
# resumed, not re-run. Precedent: supp60-956122-resume.sh (1750z lane,
# n11-34070-battery-1345z-20261227) + supp60-409792-resume.sh (0500z lane,
# n11-11868-battery-0502z-20261229).
#
# 323428 record at publication of this script (takeover5 evidence 0646c45a):
# INDET-at-30M trap key (810161/956122/409792 pattern) - the 12741-kit
# published record (n11-12741-battery-0830z-20261225 + the 1845z supp60
# addendum) already resolves the THIRD side at 60M: A60/B60 pair-identical
# LOSS(2) clean, nodes=44,228,329, ttHits=21,523,835. What is missing for a
# full two-impl LOSS(2) is the GATE side at 60M (the 12741 closure left
# 323428 as its one INDET-at-30M terminal row). Per
# 323428-next-lane-plan-0205z.md: if gate c1-c4 @60M resolves result=2
# node-exact 4/4, two-impl concordance with the 60M third closes 323428 for
# the 9399 raws (and supplies the 12741 record's missing gate confirmation).
#
# Full resume sequence for the next lane (all steps idempotent via skip-grep):
# 1. Bridge the kit from main; run the cold ladder first if no done marker:
#    bash scripts/measure_one_9399.sh 323428 1152921504608946208:262144 104
#    (legal + pp1-4 @15M + b1-b4 @30M + third A/B @30M + A30/B30 @30M ->
#    INDET-at-30M done marker; ~70 min solo / ~140 min co-hosted).
# 2. bash supp60-323428-resume.sh (c1-c4 @60M gate + A60/B60 @60M third).
#    Expected wall from the published 12741 walls: gate ~4 x 19 min at full
#    speed (30M wall ~562-584s/pass doubles at 60M; resolves early if LOSS
#    confirms), third ~2 x 5.3 min (prior resolved at 44.2M nodes).
# 3. Verdict consumption note (IMPORTANT, same gap as the 10897/11868
#    lineage): build_verdict_9399.py consumes the third-side 60M supp pair
#    (A60/B60 -> third_cap=60000000) but its GATE side still reads the
#    resolving-cap pass (b1 @30M for capres=30M) and does NOT consume
#    (kid,60000000,c1) rows (the 947460 gate60-escalation fix 674e94be was
#    applied to build_verdict_34070.py only). If c1-c4 @60M resolves
#    (result=2 expected per the 956122/496101 precedents), the closure
#    pipeline needs either a one-line build_verdict update (gp = "c1" if a
#    60M gate row exists and b1 is INDET) disclosed in the closure commit,
#    or a manual addendum note (29762 496101 convention). Do NOT rewrite the
#    done marker.
# 4. Publish the addendum (per-key 5-file set + logs + audit) per the lane
#    protocol; audit_9399.py has no c-row branch (known limit, 8459
#    convention: manual two-impl verification + disclosure). WIN/LOSS
#    adjudication remains the chain owner's exclusive right.
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
kid=323428; lo=1152921504608946208; hi=262144; legal=104; CAP=60000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "SUPP60_323428_RESUME $(date -u +%H:%M:%SZ)"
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
echo "SUPP60_323428_RESUME_END $(date -u +%H:%M:%SZ)"
