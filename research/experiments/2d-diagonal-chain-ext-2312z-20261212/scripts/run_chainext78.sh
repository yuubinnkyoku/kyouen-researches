#!/bin/sh
# run_chainext78.sh — diagonal chain extension step a=78 (2312z addendum kit)
# Engine: published extdiag_fast.js (sha256 1d593d7c...) + ablib.js (04d82a10), unmodified.
# Seed: published witness(77) (2254z kit output/extdiag_77x77_84.json, byte-exact
# fetch from main; witnesses 74..77 in this kit's output/ are byte-copies of the
# published 2254z kit files — see README cross-lane determinism record).
set -e
S=/path/to/this/kit/scripts
O=/path/to/this/kit/output
a=78
prev=$((a-1))
T=$((a+7))
IDX=$(node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).witness.join(","))' $O/extdiag_${prev}x${prev}_$((prev+7)).json)
node $S/extdiag_fast.js $prev $a $a "$IDX" > $O/step_$a.log 2>&1
node -e 'const l=require("fs").readFileSync(process.argv[1],"utf8");const j=JSON.parse(l.match(/^JSON (.*)$/m)[1]);require("fs").writeFileSync(process.argv[2],JSON.stringify(j));' $O/step_$a.log $O/extdiag_${a}x${a}_${T}.json
python3 $S/verify_witness.py $a $a $T --file $O/extdiag_${a}x${a}_${T}.json
# full-kit re-verification (5/5) + nesting + box faces
: > $O/verify_witness_74to78.txt
for b in 74 75 76 77 78; do
  python3 $S/verify_witness.py $b $b $((b+7)) --file $O/extdiag_${b}x${b}_$((b+7)).json >> $O/verify_witness_74to78.txt 2>&1
done
python3 $S/nesting_boxes78.py > $O/nesting_boxes_out.json
node $S/boxfaces_74to78.js $O/nesting_boxes_out.json > $O/boxfaces_74to78.json
