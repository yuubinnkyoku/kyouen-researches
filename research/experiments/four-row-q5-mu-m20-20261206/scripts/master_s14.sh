#!/bin/bash
# master_s14.sh — loop drive_m20s14.sh until ALL_CHUNKS_DONE or witness.
# Survives bash-call boundaries via setsid nohup. Idempotent via .done markers.
K=/home/user/knowledge/kyouen-research/_fastlane-q5-m20-s14-kit
LOG=$K/master_s14.log
echo "=== master_s14 start $(date -u) ===" >> $LOG
while :; do
  out=$(cd $K && bash drive_m20s14.sh 2>&1 | tail -2 | tr '\n' ' ')
  echo "[$(date -u +%H:%M:%S)] $out" >> $LOG
  if [ -s $K/output/m20s14/witness.jsonl ]; then
    echo "[master_s14] WITNESS at Sigma=14 — STOP $(date -u)" >> $LOG; exit 12
  fi
  case "$out" in
    *ALL_CHUNKS_DONE*) echo "[master_s14] Sigma=14 COMPLETE $(date -u)" >> $LOG; exit 0;;
  esac
done
