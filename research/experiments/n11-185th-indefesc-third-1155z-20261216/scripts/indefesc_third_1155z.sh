#!/bin/bash
# indefesc_third_1155z.sh -- 185th class-14102 lane indef-row third-cap escalation
# battery (claim 5919d76d, claim-before-measure, 1155z session, 2026-12-16).
# Scope: r3294/r3333 (indef-third, gate-decisive@30M) third A/B @40M with a
# single 60M ladder step if A is INDET; r3310/r3326 (complete-INDEF) third A
# @40M ladder data (B side iff A resolves). Gate binary is dirent-only on the
# mount this turn: NO gate pass runs here (disclosed in the claim).
# Resume-safe: per-side output files, .done markers skipped if present.
# Verdicts are NOT consumed; rows remain adoption-pending scratch.
# The 11x11 empty board remains UNKNOWN.
set -u
WORK=/home/user/kwork/indefesc1155z
TJS=$WORK/third_impl.js
BANK=/home/user/knowledge/kyouen-research/_n11-185th-indefesc-third-1155z-20261216-bank
LOG=$BANK/output/battery.log
mkdir -p "$BANK/output"

tpin=08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
[ "$(sha256sum "$TJS" | cut -d' ' -f1)" = "$tpin" ] || { echo "THIRD_PIN_FAIL" >> "$LOG"; exit 1; }

echo "$(date -u +%F' '%T) INDEFESC1155Z_START pid=$$ third=$(sha256sum "$TJS" | cut -c1-16) claim=5919d76d" >> "$LOG"

# ---- k18cal third pass (gate passes skipped: binary unavailable, disclosed) ----
if [ ! -s "$BANK/output/k18cal.third.txt" ]; then
  (cd "$WORK" && node "$TJS" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=15000000 2>/dev/null > "$BANK/output/k18cal.third.txt")
  t1=$(cat "$BANK/output/k18cal.third.txt")
  texp="third,k18cal,5,88,88,2,3206199,1825665"
  if [ "${t1:0:38}" = "$texp" ]; then
    echo "$(date -u +%T) k18cal third OK [${t1:0:38}...] (gate passes skipped: binary dirent-only this turn)" >> "$LOG"
  else
    echo "$(date -u +%T) k18cal third MISMATCH [$t1] -- ABORT" >> "$LOG"; exit 1
  fi
fi

run_third () { # row lo hi legal cap side
  local row=$1 lo=$2 hi=$3 legal=$4 cap=$5 side=$6
  local out="$BANK/output/r${row}.third.${side}.${cap}"
  [ -s "$out" ] && return 0
  echo "$(date -u +%T) THIRD_START r$row cap=$cap side=$side" >> "$LOG"
  (cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "$out")
  echo "$(date -u +%T) THIRD_DONE r$row cap=$cap side=$side -> $(cat "$out")" >> "$LOG"
}

resolve_row () { # row lo hi legal  -- A@40M, B@40M if resolved, else A@60M ladder
  local row=$1 lo=$2 hi=$3 legal=$4
  local a="$BANK/output/r${row}.third.A.40000000"
  local b="$BANK/output/r${row}.third.B.40000000"
  local esc="$BANK/output/r${row}.third.esc.done"
  [ -s "$esc" ] && { echo "$(date -u +%T) r$row SKIP (esc.done)" >> "$LOG"; return 0; }
  run_third "$row" "$lo" "$hi" "$legal" 40000000 A
  local res=$(cut -d, -f6 "$a" 2>/dev/null)
  if [ "$res" = "1" ] || [ "$res" = "2" ]; then
    run_third "$row" "$lo" "$hi" "$legal" 40000000 B
    local A=$(cut -d, -f1-8,10- "$a"); local B=$(cut -d, -f1-8,10- "$b")
    local nodes=$(cut -d, -f7 "$a")
    if [ "$A" = "$B" ]; then
      echo "$res $nodes 40000000 pair-identical" > "$esc"
      echo "$(date -u +%T) r$row third pair node-identical cap=40000000 result=$res nodes=$nodes -- ESC_RESOLVED" >> "$LOG"
    else
      echo "$(date -u +%T) r$row third PAIR_MISMATCH cap=40000000" >> "$LOG"
    fi
  elif [ "$res" = "0" ]; then
    echo "$(date -u +%T) r$row third INDET at 40M (A side) -> 60M ladder" >> "$LOG"
    local a6="$BANK/output/r${row}.third.A.60000000"
    run_third "$row" "$lo" "$hi" "$legal" 60000000 A
    local res6=$(cut -d, -f6 "$a6" 2>/dev/null)
    if [ "$res6" = "1" ] || [ "$res6" = "2" ]; then
      run_third "$row" "$lo" "$hi" "$legal" 60000000 B
      local A6=$(cut -d, -f1-8,10- "$a6")
      local B6=$(cut -d, -f1-8,10- "$BANK/output/r${row}.third.B.60000000")
      local nodes6=$(cut -d, -f7 "$a6")
      if [ "$A6" = "$B6" ]; then
        echo "$res6 $nodes6 60000000 pair-identical" > "$esc"
        echo "$(date -u +%T) r$row third pair node-identical cap=60000000 result=$res6 nodes=$nodes6 -- ESC_RESOLVED@60M" >> "$LOG"
      else
        echo "$(date -u +%T) r$row third PAIR_MISMATCH cap=60000000" >> "$LOG"
      fi
    else
      echo "$(date -u +%T) r$row third INDET at 60M (A side) -- ladder exhausted, recorded" >> "$LOG"
      echo "0 $(cut -d, -f7 "$a6") 60000000 indef-esc" > "$BANK/output/r${row}.third.esc.done"
    fi
  else
    echo "$(date -u +%T) r$row third.A PARSE_FAIL at 40M (res=$res)" >> "$LOG"
  fi
}

# Phase 1: indef-third rows (gate-decisive @30M)
resolve_row 3294 1154328879490400290 0 100
resolve_row 3333 1189231776602522624 64 87

# Phase 2: complete-INDEF rows (ladder data; gate escalation NOT run, disclosed)
resolve_row 3310 1154346471676444704 0 91
resolve_row 3326 1189236174649032704 64 99

echo "$(date -u +%F' '%T) INDEFESC1155Z_DONE" >> "$LOG"
