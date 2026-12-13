#!/bin/sh
# Engine determinism reruns (executed in the 0100z session, ~15 min each
# on one core; artifacts saved under output/rerun78, output/rerun79,
# output/rerun80). a=80 rerun executed in the same session (post-publication
# addendum, see README X6).
# Engine: published extdiag_fast.js (sha256 1d593d7c...) + ablib.js (04d82a10),
# unmodified. Seeds: published witnesses, byte-exact.
set -e
IDX77=$(node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).witness.join(","))' input/extdiag_77x77_84.json)
node input/extdiag_fast.js 77 78 78 "$IDX77" > output/rerun78/step_78_rerun.log 2>&1
node -e 'const l=require("fs").readFileSync(process.argv[1],"utf8");const j=JSON.parse(l.match(/^JSON (.*)$/m)[1]);require("fs").writeFileSync(process.argv[2],JSON.stringify(j));' output/rerun78/step_78_rerun.log output/rerun78/extdiag_78x78_85_rerun.json
IDX78=$(node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).witness.join(","))' input/extdiag_78x78_85.json)
node input/extdiag_fast.js 78 79 79 "$IDX78" > output/rerun79/step_79_rerun.log 2>&1
node -e 'const l=require("fs").readFileSync(process.argv[1],"utf8");const j=JSON.parse(l.match(/^JSON (.*)$/m)[1]);require("fs").writeFileSync(process.argv[2],JSON.stringify(j));' output/rerun79/step_79_rerun.log output/rerun79/extdiag_79x79_86_rerun.json
IDX79=$(node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).witness.join(","))' input/extdiag_79x79_86.json)
node input/extdiag_fast.js 79 80 80 "$IDX79" > output/rerun80/step_80_rerun.log 2>&1
node -e 'const l=require("fs").readFileSync(process.argv[1],"utf8");const j=JSON.parse(l.match(/^JSON (.*)$/m)[1]);require("fs").writeFileSync(process.argv[2],JSON.stringify(j));' output/rerun80/step_80_rerun.log output/rerun80/extdiag_80x80_87_rerun.json
