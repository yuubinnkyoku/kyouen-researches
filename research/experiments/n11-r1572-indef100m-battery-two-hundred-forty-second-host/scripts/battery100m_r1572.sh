#!/bin/bash
# battery100m_r1572.sh <deadline-epoch> -- exploratory 100M battery for r1572 (class-15453 gate-indef-30m row)
# (class-15453 lane, 09:50Z session's): gate fully INDET at the 30M cap (r1572.done "0 30000000 30000000 indef").
# Context: the 158th-host class-16901 battery measured r818 (key
# 1155454779397242882:131072, legal 97) and r847 (key
# 1152922054362923008:288, legal 91) gate 15M 4/4 INDET -> 30M 4/4
# node-exact INDET (gate-indef-30m) and third A/B pair INDET at 30M
# (runlimit:cap, 30,000,001 nodes, both rows). This battery follows the
# 170th/177th/188th exploratory 100M battery precedent: gate 4 fresh-cold
# passes @100M (node-exact on replay fields 4-8), then third A/B pair @100M
# (node-identical on fields 1-8,10-, wallS excluded). 4/4 INDET at 100M ->
# recorded indef-100m, no further escalation in this battery.
# Resume-safe (per-pass .out with "# replay_done" skipped; .done markers skipped).
# Reset-safe: all outputs on the knowledge mount; binary restored from kit bin.
# Verdicts are NOT consumed here; the rows remain adoption-pending scratch.
BAT=/home/user/knowledge/kyouen-research/_n11-r1572-indef100m-battery
WORK=/home/user/kwork/n1572b100m
mkdir -p "$WORK"
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
[ -x "$BIN" ] || { cp "$BAT/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/battery100m.log
CAP=100000000

echo "$(date -u +%F' '%T) BATTERY100M_R1572_START pid=$$ deadline=$DL bin=$(sha256sum "$BIN" | cut -c1-16) third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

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

for ROW in 1572; do
  case $ROW in
    1572) LO=1153202979583557896; HI=16777216; LEGAL=94 ;;
  esac
  [ -s "$BAT/output/r${ROW}.done" ] && [ -s "$BAT/output/r${ROW}.third.done" ] && { echo "$(date -u +%T) r$ROW SKIP (done)" >> "$LOG"; continue; }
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
    f1=$(grep -a "^replay," "$BAT/output/r${ROW}.100000000.pp1.out" | cut -d, -f4-8)
    f2=$(grep -a "^replay," "$BAT/output/r${ROW}.100000000.pp2.out" | cut -d, -f4-8)
    f3=$(grep -a "^replay," "$BAT/output/r${ROW}.100000000.pp3.out" | cut -d, -f4-8)
    f4=$(grep -a "^replay," "$BAT/output/r${ROW}.100000000.pp4.out" | cut -d, -f4-8)
    if [ -z "$f1" ] || [ -z "$f4" ]; then echo "$(date -u +%T) r$ROW GATE_PARSE_FAIL" >> "$LOG"; exit 1; fi
    if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
      res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
      if [ "$res" = "0" ]; then
        echo "$(date -u +%T) r$ROW 100M 4/4 node-exact INDET (indef-100m)" >> "$LOG"
        echo "0 $nodes $CAP indef" > "$BAT/output/r${ROW}.done"
      else
        echo "$(date -u +%T) r$ROW 100M 4/4 node-exact result=$res nodes=$nodes" >> "$LOG"
        echo "$res $nodes $CAP" > "$BAT/output/r${ROW}.done"
      fi
    else
      echo "$(date -u +%T) r$ROW 100M NOT_NODE_EXACT: [$f1][$f2][$f3][$f4]" >> "$LOG"
      exit 1
    fi
  else
    echo "$(date -u +%T) r$ROW gate SKIP (done)" >> "$LOG"
  fi

  # ---- third-impl pair @100M ----
  if [ ! -s "$BAT/output/r${ROW}.third.done" ]; then
    [ -s "$BAT/output/r${ROW}.third.A.${CAP}" ] || \
      (cd "$WORK" && node "$TJS" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=$ROW --cap=$CAP 2>/dev/null > "$BAT/output/r${ROW}.third.A.${CAP}")
    res=$(cut -d, -f6 "$BAT/output/r${ROW}.third.A.${CAP}" 2>/dev/null)
    if [ "$res" = "1" ] || [ "$res" = "2" ]; then
      [ -s "$BAT/output/r${ROW}.third.B.${CAP}" ] || \
        (cd "$WORK" && node "$TJS" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=$ROW --cap=$CAP 2>/dev/null > "$BAT/output/r${ROW}.third.B.${CAP}")
      A=$(cut -d, -f1-8,10- "$BAT/output/r${ROW}.third.A.${CAP}")
      B=$(cut -d, -f1-8,10- "$BAT/output/r${ROW}.third.B.${CAP}")
      if [ "$A" = "$B" ]; then
        nodes=$(cut -d, -f7 "$BAT/output/r${ROW}.third.A.${CAP}")
        echo "$(date -u +%T) r$ROW third pair node-identical cap=$CAP result=$res nodes=$nodes" >> "$LOG"
        echo "$res $nodes $CAP pair-identical" > "$BAT/output/r${ROW}.third.done"
      else
        echo "$(date -u +%T) r$ROW third PAIR_MISMATCH cap=$CAP" >> "$LOG"
        exit 1
      fi
    elif [ "$res" = "0" ]; then
      nodes=$(cut -d, -f7 "$BAT/output/r${ROW}.third.A.${CAP}")
      echo "$(date -u +%T) r$ROW third INDET at 100M (indef-100m)" >> "$LOG"
      echo "0 $nodes $CAP indef" > "$BAT/output/r${ROW}.third.done"
    else
      echo "$(date -u +%T) r$ROW third PARSE_FAIL [$res]" >> "$LOG"; exit 1
    fi
  else
    echo "$(date -u +%T) r$ROW third SKIP (done)" >> "$LOG"
  fi
done
echo "$(date -u +%T) BATTERY100M_R1572_ALL_COMPLETE" >> "$LOG"
