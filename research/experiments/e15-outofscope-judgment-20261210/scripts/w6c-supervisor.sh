#!/bin/bash
# w6c-supervisor.sh — wave-6c (pos(301729,60817)) e16 checkpoint/resume generation loop.
# usage: w6c-supervisor.sh <runname> <ckptdir>
# Each generation runs the full kit (S0-S4 + S1 57/57 + S2 walk) with a soft
# time budget (E16_TIME_BUDGET_SEC, fires at cycle boundaries only); its
# stdout/stderr go to per-generation files that are CLOSED on exit (so the
# environment artifact sync captures them). The per-cycle checkpoint in
# <ckptdir> (atomic tmp+rename, closed after write) survives resets.
# The supervisor loops until the checkpoint reads complete=true.
set -u
cd "$(dirname "$0")"
RUN="${1:?runname}"
CKPTDIR="${2:?ckptdir}"
CKPT="$CKPTDIR/pos_301729_60817_.e16ckpt.json"
BUDGET="${W6C_BUDGET_SEC:-2400}"
GEN=0
while true; do
  GEN=$((GEN+1))
  RESUME=0
  if [ -f "$CKPT" ]; then
    if grep -q '"complete": *true' "$CKPT"; then
      echo "supervisor $RUN: checkpoint already complete - exiting (gen $GEN) $(date -u)"
      exit 0
    fi
    RESUME=1
  fi
  echo "supervisor $RUN: launching gen $GEN (resume=$RESUME, budget=${BUDGET}s) $(date -u)"
  env E15_WALK_CAP=900000000 E15_STREAM_DIAG=1 E16_CKPT_DIR="$CKPTDIR" \
      E16_RESUME="$RESUME" E16_TIME_BUDGET_SEC="$BUDGET" \
      node e15w6c_wave6c.js inputs \
      > "runs/wave6c-$RUN-gen$GEN.out" 2> "runs/wave6c-$RUN-gen$GEN.diag"
  RC=$?
  echo "supervisor $RUN: gen $GEN exited rc=$RC $(date -u)"
  if [ -f "$CKPT" ] && grep -q '"complete": *true' "$CKPT"; then
    echo "supervisor $RUN: complete=true - done $(date -u)"
    exit 0
  fi
  sleep 2
done
