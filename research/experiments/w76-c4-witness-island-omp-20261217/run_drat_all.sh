#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
PY=../../../.venv/bin/python
BUDGET=100000
run_one() {
  local p=$1 k=$2
  local edges
  case "$p" in
    2531) edges=/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt ;;
    2647) edges=../w47-conjectures-omp-20261119/edges_2647.txt ;;
    3251) edges=/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt ;;
  esac
  "$PY" w76_drat.py --p "$p" --edges "$edges" --k "$k" --budget "$BUDGET" --outdir output > "logs/p${p}-k${k}-drat.log" 2>&1
  echo "rc=$? p=$p k=$k" >> logs/drat_driver.log
}
export -f run_one
export PY BUDGET
printf '%s\n' \
 "2531 10" "2531 11" "2531 12" "2531 41" "2531 42" "2531 43" \
 "2647 7" "2647 8" "2647 9" "2647 10" "2647 11" "2647 12" "2647 13" "2647 41" "2647 42" "2647 43" "2647 44" \
 "3251 10" "3251 11" "3251 12" "3251 13" "3251 41" "3251 42" "3251 43" "3251 44" \
 | xargs -P 3 -n 2 bash -c 'run_one "$0" "$1"'
