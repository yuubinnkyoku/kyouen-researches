#!/bin/sh
# run_chainext74.sh — diagonal chain extension a=74.. (2254z kit)
# Engine: published extdiag_fast.js (sha256 1d593d7c...) + ablib.js (04d82a10), unmodified.
# Seed: published witness(73) (2121z kit output/extdiag_73x73_80.json, sha256 7fef3d35...).
set -e
S=/path/to/this/kit/scripts
O=/path/to/this/kit/output
IDX=$(node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).witness.join(","))' $O/seed_extdiag_73x73_80.json)
for a in 74 75 76 77; do
  prev=$((a-1))
  T=$((a+7))
  node $S/extdiag_fast.js $prev $a $a "$IDX" > $O/step_$a.log 2>&1
  node -e 'const l=require("fs").readFileSync(process.argv[1],"utf8");const j=JSON.parse(l.match(/^JSON (.*)$/m)[1]);require("fs").writeFileSync(process.argv[2],JSON.stringify(j));' $O/step_$a.log $O/extdiag_${a}x${a}_${T}.json
  python3 $S/verify_witness.py $a $a $T --file $O/extdiag_${a}x${a}_${T}.json
  IDX=$(node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).witness.join(","))' $O/extdiag_${a}x${a}_${T}.json)
done
python3 $S/nesting_boxes74.py > $O/nesting_boxes_out.json
node $S/boxfaces_74to77.js $O/nesting_boxes_out.json > $O/boxfaces_74to77.json
