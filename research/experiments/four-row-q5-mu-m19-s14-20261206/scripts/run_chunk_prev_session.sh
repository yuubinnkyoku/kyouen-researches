#!/bin/bash
# run_chunk.sh <perm> <from> <to> — one Sigma=14 m=19 chunk (<=270s)
# v2: OUT is passed on the command env prefix line (v1 lost records: OUT was a
# non-exported shell variable, node never saw it — tally only in .log).
cd /home/user/work/kr || { echo "workdir missing"; exit 9; }
KIT=/home/user/knowledge/kyouen-research/_fastlane-q5-m19-s14-kit
PERM=$1; PF=$2; PT=$3
OUTF="$KIT/chunks/s14_p${PERM}_${PF}_${PT}.jsonl"
LOG="$KIT/chunks/s14_p${PERM}_${PF}_${PT}.log"
OUT="$OUTF" PAIR_FROM=$PF PAIR_TO=$PT timeout 270 node search_mu5.js run 19 14 $PERM $((PERM+1)) > "$LOG" 2>&1
rc=$?
sz=$(wc -c < "$OUTF" 2>/dev/null || echo 0)
echo "perm=$PERM [$PF,$PT) rc=$rc recbytes=$sz $(tail -1 "$LOG" 2>/dev/null | head -c 160)"
