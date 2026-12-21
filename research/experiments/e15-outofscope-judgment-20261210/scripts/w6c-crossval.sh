#!/bin/bash
# w6c-crossval.sh — wave-6c (pos(301729,60817)) per-cycle cross-validation on
# the published artifact layout: the run1/run2 stream diagnostics against the
# published lean census (data/census-mid2.log, 180 cycles), plus the direct
# run1-vs-run2 comparison on the commonly re-walked cycles.
#
# Coverage model (disclosed in README Amendment 7):
#   run1 gen1 diag = cycles 79-180 (takeover lane generation, resumed from
#     the byte-identical-at-78 checkpoints, cyclesDone=78 assigned 6154)
#   run2 gen1 diag = cycles 79-180 (byte-pair generation, same resume point)
#   run2 orig diag = cycles 1-53 (the original wave-6c lane's run2 gen1,
#     archived at takeover; 53 stream lines)
#   cycles 54-78 (25 cycles) have NO surviving diag lines: the original
#     lane's intermediate generations were overwritten before the takeover.
#     They are covered by the DURABLE-FACTS substitution rule: both checkpoint
#     dirs were byte-identical at cyclesDone=78 (sha256
#     5afb2478fc92d55f1dfeab1a11129d35f2cdc1257a98b02c0bcf953dc8c03f7f,
#     assigned 6154/14688), and the census table supplies the lambda values.
# Usage: bash scripts/w6c-crossval.sh   (from the experiment directory)
set -u
cd "$(dirname "$0")/.."
CEN=data/census-mid2.log
R1D=output/w6c-run1/wave6c-run1-gen1.diag
R2D=output/w6c-run2/wave6c-run2-gen1.diag
R2O=output/w6c-run2/wave6c-run2-gen1-orig.diag
for f in "$CEN" "$R1D" "$R2D" "$R2O"; do
  [ -f "$f" ] || { echo "MISSING: $f"; exit 1; }
done

# census (lam,groups) sequence for pos(301729,60817), cycle order 1..180
grep 'cycle#[0-9]* lam=' "$CEN" | grep 'pos(301729,60817)' \
  | sed 's/.*lam=\([0-9]*\) groups=\([0-9]*\).*/\1 \2/' > /tmp/w6c_cen.txt
# diag stream lines carry no cycle number; file position = cycle index
ex() { grep '^\[stream pos(301729,60817)\] cycle ' "$1" \
  | sed 's/.*lam=\([0-9]*\) events=\([0-9]*\) groups=\([0-9]*\).*/\1 \3/'; }
ex "$R1D" > /tmp/w6c_r1.txt
ex "$R2D" > /tmp/w6c_r2.txt
ex "$R2O" > /tmp/w6c_r2o.txt

NC=$(wc -l < /tmp/w6c_cen.txt); N1=$(wc -l < /tmp/w6c_r1.txt)
N2=$(wc -l < /tmp/w6c_r2.txt); NO=$(wc -l < /tmp/w6c_r2o.txt)
echo "census cycles: $NC | run1 gen1 diag: $N1 (cycles 79-180) | run2 gen1 diag: $N2 (cycles 79-180) | run2 orig diag: $NO (cycles 1-53)"
[ "$NC" -eq 180 ] && [ "$N1" -eq 102 ] && [ "$N2" -eq 102 ] && [ "$NO" -eq 53 ] \
  || { echo "UNEXPECTED LINE COUNTS"; exit 1; }

# run1 cycles 79-180 vs census 79-180
sed -n '79,180p' /tmp/w6c_cen.txt > /tmp/w6c_cen79.txt
if diff -q /tmp/w6c_cen79.txt /tmp/w6c_r1.txt > /dev/null; then
  echo "run1 vs census (cycles 79-180): ALL 102 (lam,groups) MATCH"
else
  echo "run1 vs census MISMATCH:"; diff /tmp/w6c_cen79.txt /tmp/w6c_r1.txt | head -5; exit 1
fi
# run2 cycles 79-180 vs census 79-180
if diff -q /tmp/w6c_cen79.txt /tmp/w6c_r2.txt > /dev/null; then
  echo "run2 vs census (cycles 79-180): ALL 102 (lam,groups) MATCH"
else
  echo "run2 vs census MISMATCH:"; diff /tmp/w6c_cen79.txt /tmp/w6c_r2.txt | head -5; exit 1
fi
# run2 orig cycles 1-53 vs census 1-53
sed -n '1,53p' /tmp/w6c_cen.txt > /tmp/w6c_cen153.txt
if diff -q /tmp/w6c_cen153.txt /tmp/w6c_r2o.txt > /dev/null; then
  echo "run2-orig vs census (cycles 1-53): ALL 53 (lam,groups) MATCH"
else
  echo "run2-orig vs census MISMATCH:"; diff /tmp/w6c_cen153.txt /tmp/w6c_r2o.txt | head -5; exit 1
fi
# run1 vs run2 on the commonly re-walked cycles 79-180
if diff -q /tmp/w6c_r1.txt /tmp/w6c_r2.txt > /dev/null; then
  echo "run1 vs run2 (cycles 79-180): ALL 102 (lam,groups) IDENTICAL"
else
  echo "run1 vs run2 MISMATCH:"; diff /tmp/w6c_r1.txt /tmp/w6c_r2.txt | head -5; exit 1
fi
echo "run2 census coverage: 155/180 (lam,groups) pairs MATCH (cycles 1-53 + 79-180); cycles 54-78 (25 cycles) covered by the byte-identical-at-78 checkpoint substitution rule (see header)"
awk '{s+=$1} END{print "census sumLam: "s}' /tmp/w6c_cen.txt
