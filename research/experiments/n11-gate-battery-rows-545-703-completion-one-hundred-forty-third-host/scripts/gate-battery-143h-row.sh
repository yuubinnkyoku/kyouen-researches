#!/bin/bash
# gate-battery-143h.sh -- 143rd host gate battery continuation (long-term lane, standard 11x11).
# Segments in run order: class-13758 rows 575..597, class-14103 rows 598..650,
# class-16513 remaining rows (13 rows already gate-confirmed by the unpublished
# 16513 gate kit are excluded from the queue).
# Protocol per row (identical to the 120th-lane gate battery): 4 independent
# fresh-cold passes @15M cap; node-exactness across the 4 passes asserted on
# replay fields 4-8 (legal,is_or,budget,result,nodes). If 4/4 INDET -> decisive
# 30M battery (4 more passes). Verdicts/nodes recorded in the battery log.
# Resume-safe: rows with a valid .done file are skipped. Reset-safe: all outputs
# on the knowledge mount; the engine binary is restored from the lane dir if missing.
# Verdicts are NOT consumed here; all rows remain adoption-pending scratch.
LANE=/home/user/knowledge/kyouen-research/_n11-143rd-gate-lane
BIN=/home/user/work/host_bin
[ -x "$BIN" ] || { mkdir -p /home/user/work && cp "$LANE/bin/host_bin" "$BIN" && chmod +x "$BIN"; }
DEADLINE=${DEADLINE_EPOCH:-$(( $(date +%s) + 12600 ))}
LOG=$LANE/output/gate-battery-143h.log

echo "$(date -u +%F' '%T) BATTERY_START pid=$$ deadline_epoch=$DEADLINE bin=$(sha256sum "$BIN" | cut -c1-16)" >> "$LOG"

# k18 calibration, 2 passes, byte-exact expectation vs the published gate k18 pin.
for i in 1 2; do
  [ -s "$LANE/output/k18cal.pp$i.out" ] && grep -aq "# replay_done" "$LANE/output/k18cal.pp$i.out" || \
  "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$LANE/input/k18.input.csv" --exact-replay-budget=15000000 \
    > "$LANE/output/k18cal.pp$i.out" 2> "$LANE/output/k18cal.pp$i.err"
  c=$(grep -a "^replay," "$LANE/output/k18cal.pp$i.out" | cut -d, -f4-8)
  echo "$(date -u +%T) k18cal pp$i [$c]" >> "$LOG"
done
c1=$(grep -a "^replay," "$LANE/output/k18cal.pp1.out" | cut -d, -f4-8)
c2=$(grep -a "^replay," "$LANE/output/k18cal.pp2.out" | cut -d, -f4-8)
if [ "$c1" = "88,0,15000000,2,2794769" ] && [ "$c1" = "$c2" ]; then
  echo "$(date -u +%T) k18cal OK (result=2 nodes=2794769, pair-identical)" >> "$LOG"
else
  echo "$(date -u +%T) k18cal MISMATCH [$c1] [$c2] -- ABORT" >> "$LOG"
  exit 1
fi

run_pass() { # row pass budget
  local row=$1 p=$2 bud=$3
  [ -s "$LANE/output/r${row}.${bud}.pp${p}.out" ] && grep -aq "# replay_done" "$LANE/output/r${row}.${bud}.pp${p}.out" && return 0
  "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$LANE/input/r${row}.input.csv" --exact-replay-budget=$bud \
    > "$LANE/output/r${row}.${bud}.pp${p}.out" 2> "$LANE/output/r${row}.${bud}.pp${p}.err"
}
fields() { grep -a "^replay," "$LANE/output/r${1}.${3}.pp${2}.out" | cut -d, -f4-8; }

while read -r row; do
  [ -z "$row" ] && continue
  [ -s "$LANE/output/r${row}.done" ] && { echo "$(date -u +%T) r$row SKIP (done)" >> "$LOG"; continue; }
  if [ "$(date +%s)" -ge "$DEADLINE" ]; then
    echo "$(date -u +%T) DEADLINE_STOP before r$row" >> "$LOG"
    exit 0
  fi
  echo "$(date -u +%T) START r$row 15M" >> "$LOG"
  for i in 1 2 3 4; do run_pass "$row" $i 15000000; done
  f1=$(fields "$row" 1 15000000); f2=$(fields "$row" 2 15000000); f3=$(fields "$row" 3 15000000); f4=$(fields "$row" 4 15000000)
  if [ -z "$f1" ] || [ -z "$f4" ]; then echo "$(date -u +%T) r$row PARSE_FAIL" >> "$LOG"; continue; fi
  if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
    res=$(echo "$f1" | cut -d, -f4)
    if [ "$res" = "0" ]; then
      echo "$(date -u +%T) r$row 15M 4/4 INDET -> 30M escalation" >> "$LOG"
      for i in 1 2 3 4; do run_pass "$row" $i 30000000; done
      f5=$(fields "$row" 1 30000000); f6=$(fields "$row" 2 30000000); f7=$(fields "$row" 3 30000000); f8=$(fields "$row" 4 30000000)
      if [ -z "$f5" ] || [ -z "$f8" ]; then echo "$(date -u +%T) r$row 30M PARSE_FAIL" >> "$LOG"; continue; fi
      if [ "$f5" = "$f6" ] && [ "$f5" = "$f7" ] && [ "$f5" = "$f8" ]; then
        res2=$(echo "$f5" | cut -d, -f4)
        nodes2=$(echo "$f5" | cut -d, -f5)
        if [ "$res2" = "0" ]; then
          echo "$(date -u +%T) r$row 30M 4/4 node-exact INDET (gate-indef-30m)" >> "$LOG"
          echo "0 $nodes2 30000000 indef" > "$LANE/output/r${row}.done"
        else
          echo "$(date -u +%T) r$row 30M 4/4 node-exact result=$res2 nodes=$nodes2" >> "$LOG"
          echo "$res2 $nodes2 30000000" > "$LANE/output/r${row}.done"
        fi
      else
        echo "$(date -u +%T) r$row 30M NOT_NODE_EXACT: [$f5][$f6][$f7][$f8]" >> "$LOG"
      fi
    else
      nodes=$(echo "$f1" | cut -d, -f5)
      echo "$(date -u +%T) r$row 15M 4/4 node-exact result=$res nodes=$nodes" >> "$LOG"
      echo "$res $nodes 15000000" > "$LANE/output/r${row}.done"
    fi
  else
    echo "$(date -u +%T) r$row 15M NOT_NODE_EXACT: [$f1][$f2][$f3][$f4]" >> "$LOG"
  fi
done < "${QUEUE_FILE:-$LANE/queue.txt}"
echo "$(date -u +%T) GATE_LANE_DONE (queue complete)" >> "$LOG"
