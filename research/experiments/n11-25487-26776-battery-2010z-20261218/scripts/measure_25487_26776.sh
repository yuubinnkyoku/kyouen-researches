#!/bin/bash
# measure_25487_26776.sh -- direct df-pn measurement of the unknown cost children
# of classes 25487 and 26776 (viable_rank 19/20 under ifadopted_r6/r6w, both
# unknown_now 56, the 2-class dual-service key pair of the r6 u56 worklist),
# published by n11-next-bracket-r6-worklist-1700z-20261218
# (next-bracket-children-r6-u56.csv; 56 keys each, 111 distinct, dual key
# 1161928703862767616:65536 = s5_index 800305 first). Claim pushed before the
# battery (research/claims/2026-12-18-2010z-25487-26776-battery-claim.md).
# Protocol (n11 lane convention, unchanged from the 1730z/1745z/1910z batteries):
#   gate : 4 fresh-cold passes @15M node budget, node-exact on replay fields
#          (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M battery (4 passes).
#   third: pinned third_impl.js A/B pair at the resolving cap, node-identical
#          on fields 1-8,10- (wallS excluded).
# k18cal bracket (gate 2 passes + third 1 run) before and after the battery,
# pins: gate `88,0,15000000,2,2794769`, third
# `third,k18cal,5,88,88,2,3206199,1825665`.
# Primary engine note: the pinned host bin (36542394eb3f7ab0) is a native cpp
# build unavailable in this sandbox (no compiler); the PRIMARY here is the
# published node-exact replica jsreplay.js (sha256 845856175d3c793a...) of the
# cpp exact-replay path, k18-calibrated against the same pins.
# Third engine: third_impl.js, byte-identical to the lane pin
# (sha256 08ea958ff59c3234...).
# Two phases (25487 then 26776), stop-at-first-WIN PER CLASS: a fully
# two-impl-confirmed WIN in phase 1 halts phase 1 and moves to phase 2; if the
# WIN key is the dual key 800305 (serves BOTH classes), phase 2 halts
# immediately too (both classes excluded under adoption). A WIN among
# 26776-only keys halts phase 2 (battery complete).
# Resume-safe: per-key done markers + append-only raw transcripts. This host
# kills background processes between tool calls, so the driver is invoked in
# foreground slices with a wall budget (seconds, arg 1; default 240).
# Usage: bash scripts/measure_25487_26776.sh [budget_seconds]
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
BUDGET="${1:-240}"
DUAL_KID=800305
SECONDS=0
ts() { date -u +%H:%M:%SZ; }

# engine sha pins (fail-closed)
sha_pin() { # $1=file $2=expected
  got=$(sha256sum "$1" | cut -d' ' -f1)
  if [ "$got" != "$2" ]; then echo "ENGINE_SHA_DRIFT $1 $got"; exit 1; fi
}
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

echo "K25487_26776_SLICE_START $(ts) budget=$BUDGET pid=$$"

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

# k18cal START only if not yet done (resume-safe)
if [ ! -f "$RAW/k18cal-start.done" ]; then
  k18cal START
  touch "$RAW/k18cal-start.done"
fi

# result of a key at its resolving cap: "1" WIN / "2" LOSS / "0" INDET / "" none
res_at_cap() { # $1=keyid
  local kid="$1"
  local res15 capres
  res15=$(awk -F, -v k="$kid" '$1==k && $2==15000000 && $3 ~ /^pp/ && $4=="replay" {print $10}' "$RAW/raw-gate-passes.txt" 2>/dev/null | sort -u)
  if [ "$res15" = "0" ]; then capres=$CAP30; else capres=$CAP15; fi
  awk -F, -v k="$kid" -v c="$capres" '$1==k && $2==c && $4=="replay" && ($3 ~ /^pp[0-9]/ || $3 ~ /^b[0-9]/) {print $10}' "$RAW/raw-gate-passes.txt" 2>/dev/null | sort -u
}

# ---------- one key: full two-impl protocol ----------
measure_key() { # $1=keyid $2=key $3=legal_exp ; returns 0=done, 1=budget-stop, 2=WIN
  local kid="$1" key="$2" legal_exp="$3"
  local lo="${key%%:*}" hi="${key##*:}" legal capres res15 resfin
  if [ -f "$RAW/done-$kid.txt" ]; then return 0; fi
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
  # third A/B pair at the resolving cap
  third_run "$kid" "$lo" "$hi" "$legal" $capres A
  echo "THIRD $kid A done $(ts)"
  third_run "$kid" "$lo" "$hi" "$legal" $capres B
  echo "THIRD $kid B done $(ts)"
  echo "KEY_DONE $kid capres=$capres res15=$res15 $(ts)" | tee -a "$RAW/done-$kid.txt"
  resfin=$(res_at_cap "$kid")
  echo "RESFIN $kid $resfin $(ts)"
  if [ "$resfin" = "1" ]; then return 2; fi
  return 0
}

# ---------- phase driver ----------
phase() { # $1=class $2=keysfile ; echoes HALT_WIN / PHASE_DONE / BUDGET_STOP
  local cls="$1" keysfile="$ROOT/input/$2"
  local kid key legal_exp rc
  while read -r kid key legal_exp; do
    [ -z "${kid:-}" ] && continue
    if [ -f "$RAW/done-$kid.txt" ]; then
      # already done (e.g. the dual key measured in phase 1): check WIN
      if [ "$(res_at_cap "$kid")" = "1" ]; then
        echo "HALT_WIN $cls already-WIN key $kid $(ts)"
        return 0
      fi
      continue
    fi
    if [ "$SECONDS" -gt "$BUDGET" ]; then
      echo "BUDGET_STOP $cls $(ts) elapsed=$SECONDS next=$kid"
      return 1
    fi
    measure_key "$kid" "$key" "$legal_exp"
    rc=$?
    if [ "$rc" = "2" ]; then
      echo "STOP_FIRST_WIN $cls key $kid $(ts)" | tee -a "$RAW/stop-first-win-$cls.txt"
      echo "HALT_WIN $cls key $kid $(ts)"
      return 0
    fi
  done < "$keysfile"
  echo "PHASE_DONE $cls $(ts)"
  return 0
}

# phase 1: class 25487 (dual key first)
phase 25487 keys-25487.txt
p1=$?
# phase 2: class 26776 -- halt immediately if the dual key is WIN
if [ -f "$RAW/done-$DUAL_KID.txt" ] && [ "$(res_at_cap "$DUAL_KID")" = "1" ]; then
  echo "HALT_WIN 26776 dual-key WIN (both classes excluded under adoption) $(ts)" | tee -a "$RAW/stop-first-win-26776.txt"
  p2=0
else
  phase 26776 keys-26776.txt
  p2=$?
fi

# k18cal END when both phases complete or both halted at WIN
n_done=$(ls "$RAW"/done-*.txt 2>/dev/null | wc -l)
if { [ "$p1" = "0" ] && [ "$p2" = "0" ]; } && [ ! -f "$RAW/k18cal-end.done" ]; then
  k18cal END
  touch "$RAW/k18cal-end.done"
fi
echo "K25487_26776_SLICE_END $(ts) done=$n_done/111 elapsed=$SECONDS p1=$p1 p2=$p2"
