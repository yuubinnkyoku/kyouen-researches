#!/usr/bin/env bash
# W82 long-running 1M/2M completions. Cadical195, class CNF + unit B_d.
# Detached: receipts land in output/ when each point finishes.
set -u
cd "$(dirname "$0")"
PY=../../../.venv/bin/python
export PYTHONPATH=/home/hatch/.cache/uv/archive-v0/W_xmNAAsSEgD120U/lib/python3.12/site-packages
E2531=/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt
E3251=/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt
LOG=logs/w82_long_driver.log
: > "$LOG"
run_one() {
  local p=$1 k=$2 budget=$3 wall=$4 edges log rc t0 t1
  case "$p" in 2531) edges=$E2531 ;; 3251) edges=$E3251 ;; esac
  log="logs/w82_long_p${p}-k${k}-b${budget}.log"
  t0=$(date +%s)
  timeout "$wall" "$PY" w76_run.py --p "$p" --edges "$edges" --k "$k" \
    --budget "$budget" --solver Cadical195 --outdir output > "$log" 2>&1
  rc=$?
  t1=$(date +%s)
  echo "p=$p k=$k budget=$budget rc=$rc wall=$((t1-t0))s $(date -Is)" >> "$LOG"
  echo "rc=$rc wall=$((t1-t0))s" >> "$log"
}
export -f run_one
export PY E2531 E3251 LOG
cat <<'LIST' | xargs -P 7 -n 4 bash -c 'run_one "$0" "$1" "$2" "$3"' >> "$LOG" 2>&1
2531 7 2000000 14400
2531 8 2000000 14400
2531 9 2000000 14400
2531 44 1000000 14400
3251 7 1000000 14400
3251 8 1000000 14400
3251 9 1000000 14400
LIST
echo ALL_DONE >> "$LOG"
