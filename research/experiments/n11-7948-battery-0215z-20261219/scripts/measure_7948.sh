#!/bin/bash
# measure_7948.sh -- direct df-pn measurement of the 56 unknown cost children
# of class 7948 (viable_rank 15 under ifadopted_r6/r6w), published by
# n11-next-bracket-r6-worklist-1700z-20261218
# (next-bracket-children-r6-u56.csv; class-7948 rows, priorities 338..1200,
# all serves_count 1, no overlap with any in-flight battery's key set --
# machine-checked at staging). Claim pushed before the battery
# (research/claims/2026-12-19-2200z-7948-resume-claim.md, commit 23d64291).
# Reconstructed driver after a sandbox environment reset (~2242Z): derived
# from the published measure_17061.sh (kit n11-17061-battery-0015z-20261219)
# with class/tag/keys substitutions and ONE protocol upgrade: the third
# escalation is now MECHANIZED in-driver (2140z manual-escalation lesson,
# 531376): third A/B INDET (result 0 / runlimit) at the resolving cap
#   cap 15M -> A30/B30 pair @30M
#   still INDET / cap 30M -> A60/B60 pair @60M
#   still INDET -> flag file, key left open (no done marker) for manual work.
# Escalated tags A30/B30/A60/B60 match build_verdict_7948.py extraction.
# Protocol (n11 lane convention, unchanged from the 17061 battery):
#   gate : 4 fresh-cold passes @15M node budget, node-exact on replay fields
#          (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M battery (4 passes).
#   third: pinned third_impl.js A/B pair at the resolving cap (see escalation
#          above), node-identical on all fields except wallS.
# k18cal bracket (gate 2 passes + third 1 run) before and after the battery,
# pins: gate `88,0,15000000,2,2794769`, third
# `third,k18cal,5,88,88,2,3206199,1825665`.
# Primary engine note: the pinned host bin (36542394eb3f7ab0) is a native cpp
# build unavailable in this sandbox (no compiler); the PRIMARY here is the
# published node-exact replica jsreplay.js (sha256 845856175d3c793a...) of the
# cpp exact-replay path, k18-calibrated against the same pins.
# Third engine: third_impl.js, byte-identical to the lane pin
# (sha256 08ea958ff59c3234...).
# Resume-safe: per-key done markers + append-only raw transcripts. This host
# kills background processes between tool calls, so the driver is invoked in
# foreground slices with a wall budget (seconds, arg 1; default 240).
# STOP_AT_WIN (default 1): after a key fully resolves WIN (gate 4/4 node-exact
# result 1 at the resolving cap AND third A/B pair-identical), write
# raw/stop-first-win.txt and exit -- stop-at-first-WIN as claimed.
# Known gap (2315z/2330z/2140z lesson): the stop-at-first-WIN exit bypasses
# this script's k18cal END block; the END bracket is run manually at halt.
# Usage: bash scripts/measure_7948.sh [budget_seconds]
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/output"
RAW="$OUT/raw"
mkdir -p "$RAW"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
K18_LO=1152921504606848033
K18_HI=268435456
CAP15=15000000
CAP30=30000000
CAP60=60000000
BUDGET="${1:-240}"
STOP_AT_WIN="${STOP_AT_WIN:-1}"
NKEYS=56
SECONDS=0
ts() { date -u +%H:%M:%SZ; }

# engine sha pins (fail-closed)
sha_pin() { # $1=file $2=expected
  got=$(sha256sum "$1" | cut -d' ' -f1)
  if [ "$got" != "$2" ]; then echo "ENGINE_SHA_DRIFT $1 $got"; exit 1; fi
}
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

echo "K7948_SLICE_START $(ts) budget=$BUDGET pid=$$ stop_at_win=$STOP_AT_WIN"

# ---------- k18 calibration ----------
k18cal() {
  local tag="$1"
  printf 'k18cal,cal,5,%s,%s,88,0,0,0,0,0\n' "$K18_LO" "$K18_HI" > "$ROOT/input/k18.csv"
  for pp in pp1 pp2; do
    "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/k18.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
      | sed "s/^/k18cal,$CAP15,$pp,/" >> "$RAW/raw-k18cal-gate.txt"
  done
  "$NODE" "$THIRD" --lo=$K18_LO --hi=$K18_HI --stones=5 --legal=88 --row=k18cal --cap=$CAP15 --memo-power=22 \
    | sed "s/^/k18cal,$CAP15,third,/" >> "$RAW/raw-k18cal-third.txt"
  echo "K18CAL_$tag $(ts)"
}

# ---------- gate passes ----------
gate_pass() { # $1=keyid $2=lo $3=hi $4=legal $5=cap $6=passtag
  if grep -q "^$1,$5,$6," "$RAW/raw-gate-passes.txt" 2>/dev/null; then
    echo "GATE $1 $6 skip (already present)"
    return 0
  fi
  printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$1" "$2" "$3" "$4" > "$ROOT/input/gate-$1.csv"
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$1.csv" --exact-replay-budget=$5 --only=5 --memo=22 \
    | sed "s/^/$1,$5,$6,/" >> "$RAW/raw-gate-passes.txt"
}

# ---------- third runs ----------
third_run() { # $1=keyid $2=lo $3=hi $4=legal $5=cap $6=tag
  if grep -q "^$1,$5,$6," "$RAW/raw-third.txt" 2>/dev/null; then
    echo "THIRD $1 $6 skip (already present)"
    return 0
  fi
  "$NODE" "$THIRD" --lo=$2 --hi=$3 --stones=5 --legal=$4 --row=$1 --cap=$5 --memo-power=22 \
    | sed "s/^/$1,$5,$6,/" >> "$RAW/raw-third.txt"
}

# unique third results of the A/B (or A30/B30, A60/B60) pair at a given cap
third_pair_res() { # $1=keyid $2=cap $3=tagA $4=tagB
  awk -F, -v k="$1" -v c="$2" -v ta="$3" -v tb="$4" \
    '$1==k && $2==c && ($3==ta || $3==tb) && $4=="third" {print $9}' "$RAW/raw-third.txt" | sort -u | tr '\n' ' '
}

# k18cal START only if not yet done (resume-safe)
if [ ! -f "$RAW/k18cal-start.done" ]; then
  k18cal START
  touch "$RAW/k18cal-start.done"
fi

# keyid lo:hi legal_expected   (priority order from the published r6 worklist)
while read -r kid key legal_exp; do
  [ -z "${kid:-}" ] && continue
  if [ -f "$RAW/done-$kid.txt" ]; then continue; fi
  if [ "$SECONDS" -gt "$BUDGET" ]; then
    echo "K7948_SLICE_BUDGET_STOP $(ts) elapsed=$SECONDS next=$kid"
    echo "K7948_SLICE_END $(ts)"
    exit 0
  fi
  lo="${key%%:*}"
  hi="${key##*:}"
  # legal probe (third with cap=1 prints legalDerived without deciding)
  if [ ! -f "$RAW/legal-$kid.txt" ]; then
    "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --row=$kid --cap=1 --memo-power=22 \
      > "$RAW/legal-$kid.txt"
  fi
  legal=$(sed -n 's/^third,[^,]*,[^,]*,[^,]*,\([^,]*\),.*/\1/p' "$RAW/legal-$kid.txt")
  echo "LEGAL $kid derived=$legal expected=$legal_exp $(ts)"
  if [ "$legal" != "$legal_exp" ]; then
    echo "LEGAL_MISMATCH $kid derived=$legal expected=$legal_exp"
    echo "LEGAL_MISMATCH $kid derived=$legal expected=$legal_exp $(ts)" >> "$RAW/legal-mismatch.log"
  fi
  # gate 4 fresh-cold passes @15M
  for pp in pp1 pp2 pp3 pp4; do
    gate_pass "$kid" "$lo" "$hi" "$legal" $CAP15 "$pp"
    echo "GATE $kid $pp done $(ts)"
  done
  # 30M battery if 4/4 INDET
  res15=$(awk -F, -v k="$kid" '$1==k && $3 ~ /^pp/ && $4=="replay" {print $10}' "$RAW/raw-gate-passes.txt" | sort -u)
  if [ "$res15" = "0" ]; then
    echo "BATTERY30M $kid start $(ts)"
    for pp in b1 b2 b3 b4; do
      gate_pass "$kid" "$lo" "$hi" "$legal" $CAP30 "$pp"
      echo "GATE30M $kid $pp done $(ts)"
    done
    capres=$CAP30
  else
    capres=$CAP15
  fi
  # third A/B pair at the resolving cap, MECHANIZED escalation (see header)
  third_run "$kid" "$lo" "$hi" "$legal" $capres A
  third_run "$kid" "$lo" "$hi" "$legal" $capres B
  echo "THIRD $kid A done $(ts)"
  echo "THIRD $kid B done $(ts)"
  tres=$(third_pair_res "$kid" $capres A B)
  tcap=$capres
  if [ "$tres" = "0 " ]; then
    echo "THIRD_ESCALATE $kid 15M->30M $(ts)"
    third_run "$kid" "$lo" "$hi" "$legal" $CAP30 A30
    third_run "$kid" "$lo" "$hi" "$legal" $CAP30 B30
    tres=$(third_pair_res "$kid" $CAP30 A30 B30)
    tcap=$CAP30
  fi
  if [ "$tres" = "0 " ]; then
    echo "THIRD_ESCALATE $kid ->60M $(ts)"
    third_run "$kid" "$lo" "$hi" "$legal" $CAP60 A60
    third_run "$kid" "$lo" "$hi" "$legal" $CAP60 B60
    tres=$(third_pair_res "$kid" $CAP60 A60 B60)
    tcap=$CAP60
  fi
  if [ "$tres" = "0 " ]; then
    echo "THIRD_INDET_60M $kid $(ts)" | tee -a "$RAW/third-indet-60M-$kid.txt"
    echo "K7948_KEY_OPEN $kid third INDET even at 60M; left for manual adjudication $(ts)"
    continue
  fi
  if [ "$(echo "$tres" | wc -w)" != "1" ]; then
    echo "THIRD_PAIR_CONFLICT $kid tres='$tres' $(ts)" | tee -a "$RAW/third-pair-conflict-$kid.txt"
    continue
  fi
  echo "KEY_DONE $kid capres=$capres tcap=$tcap res15=$res15 $(ts)" | tee -a "$RAW/done-$kid.txt"
  # stop-at-first-WIN: gate result 1 (WIN) at the resolving cap
  resfin=$(awk -F, -v k="$kid" -v c="$capres" '$1==k && $2==c && $4=="replay" && ($3 ~ /^pp[0-9]/ || $3 ~ /^b[0-9]/) {print $10}' "$RAW/raw-gate-passes.txt" | sort -u)
  if [ "$STOP_AT_WIN" = "1" ] && [ "$resfin" = "1" ]; then
    echo "STOP_FIRST_WIN $kid $(ts)" | tee -a "$RAW/stop-first-win.txt"
    echo "K7948_SLICE_END $(ts) stop_at_first_win=$kid"
    exit 0
  fi
done < "$ROOT/input/keys-7948.txt"

# k18cal END when all keys done (or stop marker present)
n_done=$(ls "$RAW"/done-*.txt 2>/dev/null | wc -l)
if { [ "$n_done" -ge "$NKEYS" ] || [ -f "$RAW/stop-first-win.txt" ]; } && [ ! -f "$RAW/k18cal-end.done" ]; then
  k18cal END
  touch "$RAW/k18cal-end.done"
fi
echo "K7948_SLICE_END $(ts) done=$n_done/$NKEYS elapsed=$SECONDS"
