#!/bin/bash
# Sequential rerun driver: kit engine + independent engine, in priority order.
cd /home/user/xcheck1425z/kit/solver
OUT=/home/user/xcheck1425z/output
run_kit() {
  local n=$1 k=$2
  local t0=$(date +%s)
  local out=$(node satsearch.mjs instance_n$n.json $k 2000000000 2>/dev/null)
  local t1=$(date +%s)
  echo "{\"n\":$n,\"k\":$k,\"engine\":\"kit-satsearch\",\"wall_s\":$((t1-t0)),$(echo "$out" | sed 's/^.//;s/.$//')}" >> $OUT/kit_reruns.jsonl
  echo "done kit n=$n k=$k wall=$((t1-t0))s"
}
run_indep() {
  local n=$1 k=$2
  local t0=$(date +%s)
  local out=$(node /home/user/xcheck1425z/indep/indep_search.mjs instance_n$n.json $k 2000000000 2>/dev/null)
  local t1=$(date +%s)
  echo "{\"n\":$n,\"k\":$k,\"engine\":\"indep-forward-lex-bigint\",\"wall_s\":$((t1-t0)),$(echo "$out" | sed 's/^.//;s/.$//')}" >> $OUT/indep_reruns.jsonl
  echo "done indep n=$n k=$k wall=$((t1-t0))s"
}
# P1: kit engine on the refutation-critical search
run_kit 25 8
# P2: witness searches (kit engine)
run_kit 23 8
run_kit 24 8
run_kit 25 9
run_kit 26 9
run_kit 27 9
run_kit 28 9
# P3: my independent engine on witness searches (node-for-node)
run_indep 23 8
run_indep 24 8
run_indep 25 9
# P4: heavy k=8 absences (kit engine)
run_kit 26 8
run_kit 27 8
run_kit 28 8
# P5: redundant k<=7 spot checks (kit engine)
run_kit 23 6
run_kit 25 7
# P6: my independent engine on one heavy k=8
run_indep 26 8
echo "RERUN_DRIVER_DONE $(date -u +%FT%TZ)"
