#!/bin/bash
# gateesc_1250z.sh <deadline-epoch> -- 185th class-14102 lane complete-INDEF rows
# r3310/r3326 GATE-cap escalation battery (1250z session, 2026-12-16,
# claim-before-measure; claim hash recorded in the claim commit and battery.log).
# Context: both rows are complete-INDEF on the lane (gate 4/4 node-exact INDET
# @15M and @30M, lane .done "0 30000000 30000000 indef"). The third side was
# resolved by the 1155z indefesc third battery (kit
# n11-185th-indefesc-third-1155z-20261216): r3310 third pair node-identical
# @60M result=1 nodes=42,089,949; r3326 third pair node-identical @40M
# result=2 nodes=36,263,631. This battery escalates the GATE side only:
#   4 fresh-cold passes @40M (node-exact on replay fields 4-8);
#   4/4 INDET -> 60M (4 passes); 4/4 INDET -> 100M (4 passes);
#   4/4 INDET @100M -> recorded indef-100m, no further escalation
#   (170th/177th/188th/219th indef100m precedent).
# Predictions from third-side measurements (1155z session handoff):
#   r3310 gate ~35.0-36.7M nodes (third 42,089,949 @60M);
#   r3326 gate ~30.1-31.6M nodes (third 36,263,631 @40M).
# Cross-impl agreement is checked against the third-side results when the gate
# resolves (result equality; conflict is recorded, never adjudicated here).
# Resume-safe: per-pass .out with "# replay_done" skipped; .done markers skipped.
# Reset-safe: all outputs on the knowledge mount bank; binary restored from bank bin.
# Verdicts are NOT consumed; rows remain adoption-pending scratch.
# The 11x11 empty board remains UNKNOWN.
set -u
BANK=/home/user/knowledge/kyouen-research/_n11-185th-gateesc-1250z-20261216-bank
WORK=/home/user/kwork/gateesc1250z
mkdir -p "$WORK"
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
[ -x "$BIN" ] || { cp "$BANK/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || { cp "$BANK/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BANK/output/battery.log
CLAIM=2b3068f3

bpin=36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
tpin=08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
[ "$(sha256sum "$BIN" | cut -d' ' -f1)" = "$bpin" ] || { echo "$(date -u +%T) BIN_PIN_FAIL" >> "$LOG"; exit 1; }
[ "$(sha256sum "$TJS" | cut -d' ' -f1)" = "$tpin" ] || { echo "$(date -u +%T) THIRD_PIN_FAIL" >> "$LOG"; exit 1; }

echo "$(date -u +%F' '%T) GATEESC1250Z_START pid=$$ deadline=$DL bin=$(sha256sum "$BIN" | cut -c1-16) third=$(sha256sum "$TJS" | cut -c1-16) claim=$CLAIM" >> "$LOG"

# ---- k18 calibration: gate 2 passes @15M + third 1 pass (unless recorded) ----
if [ ! -s "$BANK/output/k18cal.gate.ok" ]; then
  for i in 1 2; do
    [ -s "$BANK/output/k18cal.pp$i.out" ] && grep -aq "# replay_done" "$BANK/output/k18cal.pp$i.out" || \
    "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$BANK/input/k18.input.csv" --exact-replay-budget=15000000 \
      > "$BANK/output/k18cal.pp$i.out" 2> "$BANK/output/k18cal.pp$i.err"
  done
  c1=$(grep -a "^replay," "$BANK/output/k18cal.pp1.out" | cut -d, -f4-8)
  c2=$(grep -a "^replay," "$BANK/output/k18cal.pp2.out" | cut -d, -f4-8)
  t1=$(cd "$WORK" && node "$TJS" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=15000000 2>/dev/null)
  echo "$t1" > "$BANK/output/k18cal.third.txt"
  texp="third,k18cal,5,88,88,2,3206199,1825665"
  if [ "$c1" = "88,0,15000000,2,2794769" ] && [ "$c1" = "$c2" ] && [ "${t1:0:38}" = "$texp" ]; then
    echo "$(date -u +%T) k18cal OK gate[$c1] third-pair-prefix-ok" >> "$LOG"; echo ok > "$BANK/output/k18cal.gate.ok"
  else
    echo "$(date -u +%T) k18cal MISMATCH [$c1][$c2][$t1] -- ABORT" >> "$LOG"; exit 1
  fi
fi

gate_pass () { # row cap i
  local row=$1 cap=$2 i=$3
  [ -s "$BANK/output/r${row}.${cap}.pp${i}.out" ] && grep -aq "# replay_done" "$BANK/output/r${row}.${cap}.pp${i}.out" && return 0
  "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$BANK/input/r${row}.input.csv" --exact-replay-budget=$cap \
    > "$BANK/output/r${row}.${cap}.pp${i}.out" 2> "$BANK/output/r${row}.${cap}.pp${i}.err"
}

resolve_gate () { # row third_res third_nodes third_cap
  local row=$1 tres=$2 tnodes=$3 tcap=$4
  [ -s "$BANK/output/r${row}.gate.esc.done" ] && { echo "$(date -u +%T) r$row SKIP (gate.esc.done)" >> "$LOG"; return 0; }
  for CAP in 40000000 60000000 100000000; do
    if [ "$(date +%s)" -ge "$DL" ]; then echo "$(date -u +%T) DEADLINE_STOP r$row before cap=$CAP" >> "$LOG"; return 0; fi
    echo "$(date -u +%T) GATE_START r$row cap=$CAP (4 fresh-cold passes)" >> "$LOG"
    for i in 1 2 3 4; do gate_pass "$row" "$CAP" "$i"; done
    f1=$(grep -a "^replay," "$BANK/output/r${row}.${CAP}.pp1.out" | cut -d, -f4-8)
    f2=$(grep -a "^replay," "$BANK/output/r${row}.${CAP}.pp2.out" | cut -d, -f4-8)
    f3=$(grep -a "^replay," "$BANK/output/r${row}.${CAP}.pp3.out" | cut -d, -f4-8)
    f4=$(grep -a "^replay," "$BANK/output/r${row}.${CAP}.pp4.out" | cut -d, -f4-8)
    if [ -z "$f1" ] || [ -z "$f4" ]; then echo "$(date -u +%T) r$row GATE_PARSE_FAIL cap=$CAP" >> "$LOG"; return 1; fi
    if [ "$f1" != "$f2" ] || [ "$f1" != "$f3" ] || [ "$f1" != "$f4" ]; then
      echo "$(date -u +%T) r$row GATE_NOT_NODE_EXACT cap=$CAP [$f1][$f2][$f3][$f4] -- ABORT row" >> "$LOG"; return 1
    fi
    res=$(echo "$f1" | cut -d, -f4)
    nodes=$(echo "$f1" | cut -d, -f5)
    if [ "$res" = "0" ]; then
      echo "$(date -u +%T) r$row cap=$CAP 4/4 node-exact INDET (nodes=$nodes)" >> "$LOG"
      if [ "$CAP" = "100000000" ]; then
        echo "0 $nodes 100000000 indef-100m" > "$BANK/output/r${row}.gate.esc.done"
        echo "$(date -u +%T) r$row recorded indef-100m (ladder exhausted, 219th precedent)" >> "$LOG"
      fi
    else
      echo "$res $nodes $CAP esc-resolved" > "$BANK/output/r${row}.gate.esc.done"
      if [ "$res" = "$tres" ]; then
        echo "$(date -u +%T) r$row cap=$CAP 4/4 node-exact result=$res nodes=$nodes -- ESC_RESOLVED, CROSS_IMPL_AGREE (third result=$tres nodes=$tnodes cap=$tcap)" >> "$LOG"
      else
        echo "$(date -u +%T) r$row cap=$CAP 4/4 node-exact result=$res nodes=$nodes -- ESC_RESOLVED, CROSS_IMPL_CONFLICT (third result=$tres nodes=$tnodes cap=$tcap) -- recorded, not adjudicated" >> "$LOG"
      fi
      return 0
    fi
  done
}

# Phase 1: r3326 (predicted ~30.1-31.6M -> expected to resolve @40M)
resolve_gate 3326 2 36263631 40000000
# Phase 2: r3310 (predicted ~35.0-36.7M -> expected to resolve @40M)
resolve_gate 3310 1 42089949 60000000

echo "$(date -u +%F' '%T) GATEESC1250Z_DONE" >> "$LOG"
