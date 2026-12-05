#!/usr/bin/env bash
# run_calibration.sh -- every calibration run, with its exact command.
# Output: logs/calib_*.json and logs/calib_summary.txt
set -u
cd "$(dirname "$0")"
mkdir -p logs output
: > logs/calib_summary.txt

run () {  # run <tag> <cmd...>
  tag=$1; shift
  "$@" > logs/calib_$tag.json 2> logs/calib_$tag.err
  echo "$tag : $(cat logs/calib_$tag.json)" | tee -a logs/calib_summary.txt
}

echo "== W(3,3): complete spectrum ==" | tee -a logs/calib_summary.txt
for m in 0 1 2 3 4; do run q3_m$m ./search_fast data/w3_3.inc $m; done

echo "== W(3,5) ==" | tee -a logs/calib_summary.txt
for m in 0 1 5 6; do run q5_m$m ./search_fast data/w3_5.inc $m; done
# m = 2,3,4 of W(3,5) have very many solutions: bound them and stop at the first
for m in 2 3 4; do run q5_m${m}_first ./search_fast data/w3_5.inc $m --first --max-nodes 40000000; done

echo "== W(3,7): boundary values ==" | tee -a logs/calib_summary.txt
for m in 0 1 7 8; do run q7_m$m ./search_fast data/w3_7.inc $m; done

echo "== the original engine must reproduce the same node counts ==" | tee -a logs/calib_summary.txt
for spec in "data/w3_3.inc 0" "data/w3_3.inc 1" "data/w3_3.inc 2" "data/w3_3.inc 3" "data/w3_3.inc 4" \
            "data/w3_5.inc 0" "data/w3_5.inc 1" "data/w3_7.inc 0" "data/w3_7.inc 1" "data/w3_7.inc 7" "data/w3_7.inc 8"; do
  echo "search.c $spec : $(./search $spec 2>/dev/null)" | tee -a logs/calib_summary.txt
done

echo "== python reference: different search tree ==" | tee -a logs/calib_summary.txt
for m in 0 1 3 4; do
  echo "pyref q3 m=$m : $(python pyref.py data/w3_3.inc $m)" | tee -a logs/calib_summary.txt
done
