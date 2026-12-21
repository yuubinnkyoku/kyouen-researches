#!/bin/bash
# runall52.sh — s=52 (k=26) full pipeline: run-1, run-2, MERGE, xcheck, singleprobe
# (0010z resume of the 1815z claim; base files sha256-verified from the published
#  K2740 kit, prescan52.js generated deterministically via adapt52.js —
#  byte-identical regeneration after the 0103Z env reset verified by sha256)
# Sequential window execution (2000z s54 claim form — the 1820z lesson:
# parallel windows on a 2-core host cause ~4x contention).
cd /home/user/s52
echo "START $(date -u +%H:%M:%SZ)"
WINDOWS=epminus SPOTJSONL=run1-epminus.jsonl node prescan52.js > run1-epm.out 2>run1-epm.err
echo "RUN1-EPMINUS-DONE $(date -u +%H:%M:%SZ)"
WINDOWS=epplus SPOTJSONL=run1-epplus.jsonl node prescan52.js > run1-epp.out 2>run1-epp.err
echo "RUN1-DONE $(date -u +%H:%M:%SZ)"
WINDOWS=epminus SPOTJSONL=run2-epminus.jsonl node prescan52.js > run2-epm.out 2>run2-epm.err
echo "RUN2-EPMINUS-DONE $(date -u +%H:%M:%SZ)"
WINDOWS=epplus SPOTJSONL=run2-epplus.jsonl node prescan52.js > run2-epp.out 2>run2-epp.err
echo "RUN2-DONE $(date -u +%H:%M:%SZ)"
mkdir -p outputs
MERGE=1 SPOTJSONL=run1-epminus.jsonl,run1-epplus.jsonl node prescan52.js > outputs/prescan52-run1.json 2>merge1.err
MERGE=1 SPOTJSONL=run2-epminus.jsonl,run2-epplus.jsonl node prescan52.js > outputs/prescan52-run2.json 2>merge2.err
cp outputs/prescan52-run1.json outputs/prescan52.json
echo "MERGE-DONE $(date -u +%H:%M:%SZ)"
node xcheck52.js > outputs/xcheck52.json 2>xcheck52.err
echo "XCHECK-DONE $(date -u +%H:%M:%SZ)"
node singleprobe-run52.js > outputs/singleprobe-0010z.json 2>singleprobe52.err
echo "SINGLEPROBE-DONE $(date -u +%H:%M:%SZ)"
node gapforms52.js > outputs/gapforms52.json 2>gapforms52.err
echo "GAPFORMS-DONE $(date -u +%H:%M:%SZ)"
echo "ALL-DONE $(date -u +%H:%M:%SZ)"
