#!/usr/bin/env bash
# W82: finish the UNKNOWN 1M points and retry p=2531 k=7,8,9 at 2M.
# Each job: class CNF (1,1,3) size h-1 + unit B_d, Cadical195, conf budget.
set -u
cd "$(dirname "$0")"
PY=../../../.venv/bin/python
# python-sat 1.9.dev27 (Cadical195) from the uv cache; the repo .venv has only pyyaml
export PYTHONPATH=/home/hatch/.cache/uv/archive-v0/W_xmNAAsSEgD120U/lib/python3.12/site-packages
LOG=logs/w82_1m_driver.log
: > "$LOG"
E2531=/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt
E3251=/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt
run_one() { # p k budget wall
  local p=$1 k=$2 budget=$3 wall=$4 edges log rc t0 t1
  case "$p" in
    2531) edges=$E2531 ;;
    3251) edges=$E3251 ;;
  esac
  log="logs/p${p}-k${k}-b${budget}-w82.log"
  t0=$(date +%s)
  timeout "$wall" "$PY" w76_run.py --p "$p" --edges "$edges" --k "$k" \
      --budget "$budget" --outdir output > "$log" 2>&1
  rc=$?
  t1=$(date +%s)
  echo "p=$p k=$k budget=$budget rc=$rc wall=$((t1-t0))s $(date -Is)" >> "$LOG"
  echo "rc=$rc wall=$((t1-t0))s" >> "$log"
}
export -f run_one
export PY E2531 E3251 LOG
# batch A: the four incomplete 1M points (one core each)
printf '%s\n' "2531 44 1000000" "3251 7 1000000" "3251 8 1000000" "3251 9 1000000" \
  | xargs -P 4 -n 3 bash -c 'run_one "$0" "$1" "$2" 3600'
# batch B: p=2531 k=7,8,9 at 2M
printf '%s\n' "2531 7 2000000" "2531 8 2000000" "2531 9 2000000" \
  | xargs -P 3 -n 3 bash -c 'run_one "$0" "$1" "$2" 7200'
echo ALL_DONE >> "$LOG"
