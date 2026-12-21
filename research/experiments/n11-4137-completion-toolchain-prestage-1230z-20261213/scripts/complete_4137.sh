#!/bin/bash
# complete_4137.sh -- one-shot 4137 lane completion flow (run AFTER LANE4137_DONE).
# assembler -> consolidate -> gather -> parse-exact verify -> pincheck -> kit staging.
# Adapted from complete_7791.sh (1000z pre-staged toolchain, 20423 completion
# pattern). The kit dir lives OUTSIDE the lane (no self-inclusion hazard).
set -u
set -o pipefail
L=/home/user/knowledge/kyouen-research/_n11-174th-class4137-lane
S=$L/scripts
KIT=/home/user/kwork/4137-completion-kit
STAMP=$(date -u +%H%M)
echo "=== 4137 completion flow start $(date -u +%F' '%T)"
n=$(ls $L/output | grep -cE "^r[0-9]+\.done$")
t=$(ls $L/output | grep -cE "^r[0-9]+\.third\.done$")
echo "done_rows=$n third_done_rows=$t"
if [ "$n" != "56" ] || [ "$t" != "56" ]; then echo "NOT COMPLETE (expect 56/56) -- abort"; exit 1; fi
mkdir -p $KIT/output $KIT/input $KIT/scripts
{
echo "=== 1. assembler"
python3 $S/assemble_lane4137.py || exit 1
echo "=== 2. consolidate"
python3 $S/consolidate_lane4137.py || exit 1
echo "=== 3. gather"
bash $S/build_gather_4137.sh $KIT/input/lane-output-gather-4137.txt || exit 1
echo "=== 4. parse-exact verify"
python3 $S/verify_gather_parse_exact.py $KIT/input/lane-output-gather-4137.txt $L/output || exit 1
echo "=== 5. pincheck"
bash $S/pincheck_4137_completion.sh || exit 1
echo "=== 6. kit outputs"
cp $L/output/results-gate-4137.csv $L/output/verify-report-4137.txt \
   $L/output/lane4137.log $KIT/output/
cp $S/assemble_lane4137.py $S/consolidate_lane4137.py $S/gen_manifest.py $S/lane4137.sh \
   $S/pincheck_4137_completion.sh $S/build_gather_4137.sh $S/verify_gather_parse_exact.py $KIT/scripts/
sha256sum $KIT/input/lane-output-gather-4137.txt
echo "=== flow OK $(date -u +%T) -- next: write README/session-log, gen_manifest, re-fetch latest main, publish"
} 2>&1 | tee $KIT/output/build.log
rc=$?
if [ $rc -ne 0 ]; then echo "COMPLETE_4137 FAILED rc=$rc (see build.log; do NOT stage/publish)"; fi
exit $rc
