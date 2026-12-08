#!/bin/bash
# battery100m.sh <deadline-epoch> -- pinned 100M battery for r1019 (class-25835 gate-indef-30m row)
# Staged by the 19:15Z session on 2026-12-08. The class-25835 segment.s third
# gate-indef-30m row: gate 15M 4/4 INDET -> 30M 4/4 node-exact INDET, third A/B
# INDET at 30M (runlimit:cap). An EXPLORATORY 100M resolution already exists in
# the lane output (2026-12-07 05:21-05:50Z: gate 4/4 result=1 @33,210,132 + third
# pair result=1 @39,762,602, two-impl agree) but was run outside the pinned lane
# battery by a session generation that did not publish it. This battery re-runs
# the same escalation as a PINNED battery (219th/221st precedent): gate 4
# fresh-cold passes @100M (node-exact on replay fields 4-8), then third A/B pair
# @100M (node-identical on fields 1-8,10-, wallS excluded). 4/4 INDET at 100M ->
# recorded indef-100m, no further escalation in this battery.
# Resume-safe (per-pass .out with "# replay_done" skipped; .done markers skipped).
# Reset-safe: all outputs on the knowledge mount; binary restored from kit bin.
# Verdicts are NOT consumed here; the row remains adoption-pending scratch.
BAT=/home/user/knowledge/kyouen-research/_n11-r1019-indef100m-battery-20261208
WORK=/home/user/kwork/n1019b100m
mkdir -p "$WORK"
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
[ -x "$BIN" ] || { cp "$BAT/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/battery100m.log
CAP=100000000

echo "$(date -u +%F' '%T) BATTERY100M_START pid=$$ deadline=$DL bin=$(sha256sum "$BIN" | cut -c1-16) third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

# k18 calibration (gate 2 passes + third 1 pass) unless already recorded
if [ ! -s "$BAT/output/k18cal.gate.ok" ]; then
  for i in 1 2; do
    [ -s "$BAT/output/k18cal.pp$i.out" ] && grep -aq "# replay_done" "$BAT/output/k18cal.pp$i.out" || \
    "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$BAT/input/k18.input.csv" --exact-replay-budget=15000000 \
      > "$BAT/output/k18cal.pp$i.out" 2> "$BAT/output/k18cal.pp$i.err"
  done
  c1=$(grep -a "^replay," "$BAT/output/k18cal.pp1.out" | cut -d, -f4-8)
  c2=$(grep -a "^replay," "$BAT/output/k18cal.pp2.out" | cut -d, -f4-8)
  t1=$(cd "$WORK" && node "$TJS" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=15000000 2>/dev/null)
  echo "$t1" > "$BAT/output/k18cal.third.txt"
  texp="third,k18cal,5,88,88,2,3206199,1825665"
  if [ "$c1" = "88,0,15000000,2,2794769" ] && [ "$c1" = "$c2" ] && [ "${t1:0:38}" = "$texp" ]; then
    echo "$(date -u +%T) k18cal OK gate[$c1] third-pair-prefix-ok" >> "$LOG"; echo ok > "$BAT/output/k18cal.gate.ok"
  else
    echo "$(date -u +%T) k18cal MISMATCH [$c1][$c2][$t1] -- ABORT" >> "$LOG"; exit 1
  fi
fi

ROW=1019
LO=1152921504607928320; HI=34359740416; LEGAL=90
[ -s "$BAT/output/r${ROW}.done" ] && [ -s "$BAT/output/r${ROW}.third.done" ] && { echo "$(date -u +%T) r$ROW SKIP (done)" >> "$LOG"; exit 0; }
if [ "$(date +%s)" -ge "$DL" ]; then echo "$(date -u +%T) DEADLINE_STOP before r$ROW" >> "$LOG"; exit 0; fi

# ---- gate battery: 4 fresh-cold passes @100M ----
if [ ! -s "$BAT/output/r${ROW}.done" ]; then
  echo "$(date -u +%T) START r$ROW gate 100M (key=$LO:$HI legal=$LEGAL)" >> "$LOG"
  for i in 1 2 3 4; do
    [ -s "$BAT/output/r${ROW}.100000000.pp${i}.out" ] && grep -aq "# replay_done" "$BAT/output/r${ROW}.100000000.pp${i}.out" || \
    "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$BAT/input/r${ROW}.input.csv" --exact-replay-budget=$CAP \
      > "$BAT/output/r${ROW}.100000000.pp${i}.out" 2> "$BAT/output/r${ROW}.100000000.pp${i}.err"
  done
  ok=1
  f1=$(grep -a "^replay," "$BAT/output/r${ROW}.100000000.pp1.out" | cut -d, -f4-8)
  for i in 2 3 4; do
    fx=$(grep -a "^replay," "$BAT/output/r${ROW}.100000000.pp${i}.out" | cut -d, -f4-8)
    [ "$fx" = "$f1" ] || ok=0
  done
  if [ "$ok" = "1" ]; then
    echo "$(date -u +%T) r$ROW 100M 4/4 node-exact [$f1]" >> "$LOG"
    echo "$f1" > "$BAT/output/r${ROW}.done"
  else
    echo "$(date -u +%T) r$ROW 100M NODE_MISMATCH -- ABORT" >> "$LOG"; exit 1
  fi
fi

# ---- third-impl pair @100M ----
if [ ! -s "$BAT/output/r${ROW}.third.done" ]; then
  echo "$(date -u +%T) START r$ROW third pair 100M" >> "$LOG"
  for s in A B; do
    [ -s "$BAT/output/r${ROW}.third.${s}.${CAP}" ] || \
      (cd "$WORK" && node "$TJS" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=r1019x100m --cap=$CAP 2>/dev/null > "$BAT/output/r${ROW}.third.${s}.${CAP}")
  done
  A=$(cut -d, -f1-8,10- "$BAT/output/r${ROW}.third.A.${CAP}")
  B=$(cut -d, -f1-8,10- "$BAT/output/r${ROW}.third.B.${CAP}")
  if [ "$A" = "$B" ]; then
    res=$(cut -d, -f6 "$BAT/output/r${ROW}.third.A.${CAP}")
    nodes=$(cut -d, -f7 "$BAT/output/r${ROW}.third.A.${CAP}")
    echo "$(date -u +%T) r$ROW third pair node-identical cap=$CAP result=$res nodes=$nodes" >> "$LOG"
    echo "$res $nodes $CAP pair-identical" > "$BAT/output/r${ROW}.third.done"
  else
    echo "$(date -u +%T) r$ROW third PAIR_MISMATCH cap=$CAP -- ABORT" >> "$LOG"; exit 1
  fi
fi
echo "$(date -u +%T) BATTERY100M_ALL_COMPLETE" >> "$LOG"
