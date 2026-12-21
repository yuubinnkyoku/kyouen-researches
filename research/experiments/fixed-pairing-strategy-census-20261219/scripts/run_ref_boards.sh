#!/bin/sh
# usage: run_ref_boards.sh <pair_ref binary> <n> "cx cy" ["cx cy" ...]
# Runs the exhaustive census for each opening stone (cx cy) on B_n and prints one line per opening:
#   n=<n> opening=(cx,cy) rc=<return code> elapsed=<seconds>s :: exhaustive: nodes=<k> zero_danger_matchings=<k> seconds=<t>
# cx = cy = -1 means S0 = empty (second player's fixed pairing, even n only).
BIN=$1; N=$2; shift 2
for o in "$@"; do
    set -- $o
    s=$(date +%s)
    out=$("$BIN" "$N" exh "$1" "$2" 2>&1 | grep '^exhaustive:' | tail -1)
    rc=$?
    echo "n=$N opening=($1,$2) rc=$rc elapsed=$(( $(date +%s) - s ))s :: $out"
done
