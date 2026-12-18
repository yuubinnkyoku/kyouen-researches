#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
PY=../../../.venv/bin/python
BUDGET=1000000
WALL=${WALL:-1500}
run_one() {
  local p=$1 k=$2
  local edges log rc t0 t1
  case "$p" in
    2531) edges=/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt ;;
    3251) edges=/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt ;;
  esac
  log="logs/p${p}-k${k}-b${BUDGET}.log"
  t0=$(date +%s)
  timeout "$WALL" "$PY" w76_run.py --p "$p" --edges "$edges" --k "$k" --budget "$BUDGET" --outdir output > "$log" 2>&1
  rc=$?
  t1=$(date +%s)
  echo "rc=$rc wall=$((t1-t0))s" >> "$log"
}
export -f run_one
export PY BUDGET WALL
printf '%s\n' \
  "2531 7" "2531 8" "2531 9" "2531 44" \
  "3251 7" "3251 8" "3251 9" \
  | xargs -P 4 -n 2 bash -c 'run_one "$0" "$1"'
