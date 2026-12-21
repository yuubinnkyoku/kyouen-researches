#!/bin/bash
# Exploratory 100M battery (158th/170th-host protocol):
# the three gate-indef-30m rows of the class-5690 segment 1075-1127
# battery: r1079, r1112, r1119. NOT part of the pinned 15M/30M
# batteries; those published results are unchanged. Verdicts are NOT
# consumed here; all rows remain adoption-pending scratch; WIN/LOSS
# adjudication belongs to the chain owner.
#   cal:   k18 gate 2 passes + third 1 pass (must match pinned values)
#   gate:  4 independent fresh-cold passes @100M budget (node-exact on
#          replay fields 4-8 = legal,is_or,budget,result,nodes)
#   third: pinned third_impl.js A/B pair @100M cap (node-identical on
#          fields 1-8,10-; wallS excluded)
# Resume-safe per pass / per side ("# replay_done" / "^third," markers).
# Relaunched 2026-12-07 ~10:13Z after an environment reset killed the
# first launch; per-pass outputs on the lane mount survived and are
# picked up by the resume guards.
LANE=/home/user/knowledge/kyouen-research/_n11-161st-class5690-lane
WORK=/home/user/kwork/n5690x100m
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
BLOG=$WORK/battery100m.log
LOG=$LANE/output/lane5690.log

[ -x "$BIN" ] || { cp "$LANE/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || { cp "$LANE/third/third_impl.js" "$TJS"; }

ts() { date -u +%F' '%T; }

if [ ! -s "$WORK/k18cal.gate.ok" ]; then
  for i in 1 2; do
    [ -s "$WORK/k18cal.pp$i.out" ] && grep -aq "# replay_done" "$WORK/k18cal.pp$i.out" || \
    "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$LANE/input/k18.input.csv" --exact-replay-budget=15000000 \
      > "$WORK/k18cal.pp$i.out" 2> "$WORK/k18cal.pp$i.err"
  done
  c1=$(grep -a "^replay," "$WORK/k18cal.pp1.out" | cut -d, -f4-8)
  c2=$(grep -a "^replay," "$WORK/k18cal.pp2.out" | cut -d, -f4-8)
  t1=$(cd "$WORK" && node "$TJS" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=15000000 2>/dev/null)
  echo "$t1" > "$WORK/k18cal.third.txt"
  texp="third,k18cal,5,88,88,2,3206199,1825665"
  if [ "$c1" = "88,0,15000000,2,2794769" ] && [ "$c1" = "$c2" ] && [ "${t1:0:38}" = "$texp" ]; then
    echo "$(ts) k18cal OK gate[$c1] third-pair-prefix-ok (relaunch)" | tee -a "$BLOG" >> "$LOG"; echo ok > "$WORK/k18cal.gate.ok"
  else
    echo "$(ts) k18cal MISMATCH [$c1][$c2][$t1] -- ABORT" | tee -a "$BLOG" >> "$LOG"; exit 1
  fi
fi

gate_row() { # $1=row
  local row=$1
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

third_row() { # $1=row $2=lo $3=hi $4=legal
  local row=$1 lo=$2 hi=$3 legal=$4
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

worker() { # $1=row $2=lo $3=hi $4=legal
  gate_row "$1"
  third_row "$1" "$2" "$3" "$4"
  echo "$(ts) WORKER r$1 COMPLETE" >> "$BLOG"
}

worker 1079 1189513251579232260 2 95 &
worker 1112 1189513251579232256 18 89 &
worker 1119 1188950301625810952 130 95 &
wait
echo "$(ts) BATTERY100M5690_ALL_COMPLETE" | tee -a "$BLOG"
