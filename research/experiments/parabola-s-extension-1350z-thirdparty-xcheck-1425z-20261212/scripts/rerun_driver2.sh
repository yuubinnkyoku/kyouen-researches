#!/bin/bash
# Stage 2: n=29 reruns (batch3 claims published 14:48:58Z). Waits for stage 1.
cd /home/user/xcheck1425z/kit/solver
OUT=/home/user/xcheck1425z/output
while ! grep -q RERUN_DRIVER_DONE $OUT/rerun_driver.log 2>/dev/null; do sleep 15; done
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
python3 /home/user/xcheck1425z/kit/gen_instances.py 29 > /dev/null 2>&1 || python3 /home/user/xcheck1425z/kitpub/published/gen_instances.py 29
run_kit 29 9
run_kit 29 8
run_indep 29 9
run_indep 29 8
echo "RERUN_DRIVER2_DONE $(date -u +%FT%TZ)"
