#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
PY=../../../.venv/bin/python
export PYTHONPATH=/home/hatch/.cache/uv/archive-v0/W_xmNAAsSEgD120U/lib/python3.12/site-packages
E2531=/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt
E3251=/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt
LOG=logs/w82_jobs_driver.log
: > "$LOG"
run_one() { # p k budget solver wall
  local p=$1 k=$2 budget=$3 solver=$4 wall=$5 edges log rc t0 t1
  case "$p" in 2531) edges=$E2531 ;; 3251) edges=$E3251 ;; esac
  log="logs/w82_p${p}-k${k}-b${budget}-${solver}.log"
  t0=$(date +%s)
  timeout "$wall" "$PY" w76_run.py --p "$p" --edges "$edges" --k "$k" \
    --budget "$budget" --solver "$solver" --outdir output > "$log" 2>&1
  rc=$?
  t1=$(date +%s)
  echo "p=$p k=$k budget=$budget solver=$solver rc=$rc wall=$((t1-t0))s $(date -Is)" >> "$LOG"
  echo "rc=$rc wall=$((t1-t0))s" >> "$log"
}
export -f run_one
export PY E2531 E3251 LOG
# SAT priority first: Kissat404 2M on p=2531 k=7,8,9; then 1M completions.
cat <<'LIST' | xargs -P 4 -n 5 bash -c 'run_one "$0" "$1" "$2" "$3" "$4"' >> "$LOG" 2>&1
2531 7 2000000 Kissat404 1800
2531 8 2000000 Kissat404 1800
2531 9 2000000 Kissat404 1800
3251 7 1000000 Cadical195 1800
3251 8 1000000 Cadical195 1800
3251 9 1000000 Cadical195 1800
2531 44 1000000 Cadical195 1800
LIST
echo ALL_DONE >> "$LOG"
