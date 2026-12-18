#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
PY=../../../.venv/bin/python
mkdir -p logs output
EDGES_2531=/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt
EDGES_2647=../w47-conjectures-omp-20261119/edges_2647.txt
EDGES_3251=/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt
JOBS=()
for k in 7 8 9 10 11 12 13 41 42 43 44; do
  for p in 2531 2647 3251; do
    JOBS+=("$p $k")
  done
done
BUDGET=${BUDGET:-100000}
WALL=${WALL:-300}
run_one() {
  local p=$1 k=$2
  local edges log rc t0 t1
  case "$p" in
    2531) edges=/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt ;;
    2647) edges=../w47-conjectures-omp-20261119/edges_2647.txt ;;
    3251) edges=/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt ;;
  esac
  log="logs/p${p}-k${k}-b${BUDGET}.log"
  t0=$(date +%s)
  timeout "$WALL" "$PY" w76_run.py --p "$p" --edges "$edges" --k "$k" \
      --budget "$BUDGET" --outdir output > "$log" 2>&1
  rc=$?
  t1=$(date +%s)
  echo "rc=$rc wall=$((t1-t0))s" >> "$log"
}
export -f run_one
export PY BUDGET WALL
printf '%s\n' "${JOBS[@]}" | xargs -P 4 -n 2 bash -c 'run_one "$0" "$1"'
