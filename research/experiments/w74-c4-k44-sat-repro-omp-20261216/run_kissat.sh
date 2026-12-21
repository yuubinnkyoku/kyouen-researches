#!/bin/sh
# W74: Kissat 4.0.0 over CNF + unit B_d, conflict-capped, no proof stream.
# Usage: run_kissat.sh <k> <budget> <wall-timeout>
set -u
k=$1; budget=$2; wall=$3
d=$((1103-k))
K=../w65-c4-unknown-1m-omp-20261214/kissat
out=output/kissat-k${k}-d${d}-b${budget}
mkdir -p "$out"
cp output/k${k}-d${d}-kissat-b${budget}/input_unit.cnf "$out/input_unit.cnf" 2>/dev/null || true
timeout "$wall" "$K" --conflicts="$budget" "$out/input_unit.cnf" > "$out/stdout.txt" 2>&1
echo $? > "$out/exitcode.txt"
