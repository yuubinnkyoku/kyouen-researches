#!/bin/bash
# runall50.sh — s=50 (k=25) full pipeline: run-1, run-2, MERGE, xcheck, singleprobe
# (relaunch after the 17:20Z environment reset; base files sha256-verified from the
#  published K2739 kit, prescan50.js regenerated deterministically via adapt50.js)
cd /home/user/s50
echo "START $(date -u +%H:%M:%SZ)"
WINDOWS=epminus SPOTJSONL=run1-epminus.jsonl node prescan50.js > run1-epm.out 2>run1-epm.err &
P1=$!
WINDOWS=epplus SPOTJSONL=run1-epplus.jsonl node prescan50.js > run1-epp.out 2>run1-epp.err &
P2=$!
wait $P1 $P2
echo "RUN1-DONE $(date -u +%H:%M:%SZ)"
WINDOWS=epminus SPOTJSONL=run2-epminus.jsonl node prescan50.js > run2-epm.out 2>run2-epm.err &
P1=$!
WINDOWS=epplus SPOTJSONL=run2-epplus.jsonl node prescan50.js > run2-epp.out 2>run2-epp.err &
P2=$!
wait $P1 $P2
echo "RUN2-DONE $(date -u +%H:%M:%SZ)"
MERGE=1 SPOTJSONL=run1-epminus.jsonl,run1-epplus.jsonl node prescan50.js > outputs/prescan50-run1.json 2>merge1.err
MERGE=1 SPOTJSONL=run2-epminus.jsonl,run2-epplus.jsonl node prescan50.js > outputs/prescan50-run2.json 2>merge2.err
cp outputs/prescan50-run1.json outputs/prescan50.json
echo "MERGE-DONE $(date -u +%H:%M:%SZ)"
node xcheck50.js > outputs/xcheck50.json 2>xcheck50.err &
P3=$!
node singleprobe-run50.js > outputs/singleprobe-1710z.json 2>singleprobe50.err &
P4=$!
wait $P3 $P4
echo "ALL-DONE $(date -u +%H:%M:%SZ)"
