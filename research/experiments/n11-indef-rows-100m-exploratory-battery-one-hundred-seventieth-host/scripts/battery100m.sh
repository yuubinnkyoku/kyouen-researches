#!/bin/bash
# Exploratory 100M battery (158th-host protocol, as used for r818/r847):
# the three gate-indef-30m rows r735, r750 (class 31600, lane150) and
# r985 (class 25835, lane25835). NOT part of the pinned 15M/30M batteries;
# those published results are unchanged. Verdicts are NOT consumed here; all
# rows remain adoption-pending scratch; WIN/LOSS adjudication belongs to the
# chain owner.
#   gate:  4 independent fresh-cold passes @100M budget (node-exact on
#          replay fields 4-8 = legal,is_or,budget,result,nodes)
#   third: pinned third_impl.js A/B pair @100M cap (node-identical on
#          fields 1-8,10-; wallS excluded)
# Resume-safe per pass / per side ("# replay_done" / "^third," markers).
L3=/home/user/knowledge/kyouen-research/_n11-150th-class31600-lane
L2=/home/user/knowledge/kyouen-research/_n11-156th-class25835-lane
WORK=/home/user/kwork/n170
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
BLOG=$WORK/battery100m.log

[ -x "$BIN" ] || { cp "$L3/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || { cp "$L3/third/third_impl.js" "$TJS"; }

ts() { date -u +%F' '%T; }

gate_row() { # $1=lane $2=lane-log $3=row
  local LANE=$1 LOG=$2 row=$3
  echo "$(ts) EXPLORATORY r$row 100M 4-pass start (not part of pinned battery)" | tee -a "$BLOG" >> "$LOG"
  for i in 1 2 3 4; do
    if [ -s "$LANE/output/r${row}.100000000.pp${i}.out" ] && grep -aq "# replay_done" "$LANE/output/r${row}.100000000.pp${i}.out"; then
      echo "$(ts) r$row pp$i SKIP (replay_done)" >> "$BLOG"; continue
    fi
    "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$LANE/input/r${row}.input.csv" --exact-replay-budget=100000000 \
      > "$LANE/output/r${row}.100000000.pp${i}.out" 2> "$LANE/output/r${row}.100000000.pp${i}.err"
    echo "$(ts) r$row pp$i done rc=$?" >> "$BLOG"
  done
  f1=$(grep -a "^replay," "$LANE/output/r${row}.100000000.pp1.out" | cut -d, -f4-8)
  f2=$(grep -a "^replay," "$LANE/output/r${row}.100000000.pp2.out" | cut -d, -f4-8)
  f3=$(grep -a "^replay," "$LANE/output/r${row}.100000000.pp3.out" | cut -d, -f4-8)
  f4=$(grep -a "^replay," "$LANE/output/r${row}.100000000.pp4.out" | cut -d, -f4-8)
  if [ -z "$f1" ] || [ -z "$f4" ]; then
    echo "$(ts) EXPLORATORY r$row 100M GATE_PARSE_FAIL [$f1][$f4]" | tee -a "$BLOG" >> "$LOG"; return 1
  fi
  if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
    echo "$(ts) EXPLORATORY r$row 100M 4/4 node-exact [$f1]" | tee -a "$BLOG" >> "$LOG"
  else
    echo "$(ts) EXPLORATORY r$row 100M NOT_NODE_EXACT [$f1][$f2][$f3][$f4]" | tee -a "$BLOG" >> "$LOG"
  fi
}

third_row() { # $1=lane $2=lane-log $3=row $4=lo $5=hi $6=legal
  local LANE=$1 LOG=$2 row=$3 lo=$4 hi=$5 legal=$6
  for side in A B; do
    out=$LANE/output/r${row}.thirdx.100000000.$side
    if [ -s "$out" ] && grep -aq "^third," "$out"; then
      echo "$(ts) r$row thirdx $side SKIP (done)" >> "$BLOG"; continue
    fi
    (cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=r${row}x100m --cap=100000000 2>/dev/null > "$out")
    echo "$(ts) r$row thirdx $side done" >> "$BLOG"
  done
  A=$(cut -d, -f1-8,10- "$LANE/output/r${row}.thirdx.100000000.A")
  B=$(cut -d, -f1-8,10- "$LANE/output/r${row}.thirdx.100000000.B")
  if [ "$A" = "$B" ] && [ -n "$A" ]; then
    echo "$(ts) EXPLORATORY r$row thirdx pair node-identical cap=100000000 [$(cut -d, -f6,7 "$LANE/output/r${row}.thirdx.100000000.A")]" | tee -a "$BLOG" >> "$LOG"
  else
    echo "$(ts) EXPLORATORY r$row thirdx PAIR_MISMATCH cap=100000000" | tee -a "$BLOG" >> "$LOG"
  fi
}

worker() { # $1=lane $2=lane-log $3=row $4=lo $5=hi $6=legal
  gate_row "$1" "$2" "$3"
  third_row "$1" "$2" "$3" "$4" "$5" "$6"
  echo "$(ts) WORKER r$3 COMPLETE" >> "$BLOG"
}

worker "$L3" "$L3/output/lane150.log" 735 1152921505162592256 32768 95 &
worker "$L3" "$L3/output/lane150.log" 750 1152921538966585856 2214592512 95 &
worker "$L2" "$L2/output/lane25835.log" 985 1152921504606983168 8 91 &
wait
echo "$(ts) BATTERY100M_ALL_COMPLETE" | tee -a "$BLOG"
