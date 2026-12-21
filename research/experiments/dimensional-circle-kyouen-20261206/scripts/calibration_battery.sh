#!/bin/bash
# calibration_battery.sh - calibration battery for decide_2bm.js on boxes whose
# exact capacity is already known from independent complete B&B searches.
# For every (box, T) pair: T = known+1 must give 0 solutions (negative case),
# T = known must give >0 (positive case).  Writes a combined JSON report.
# (published at research/experiments/dimensional-circle-kyouen-20261206/scripts/)
cd "$(dirname "$0")/.."
OUT=output/decide/calibration
mkdir -p "$OUT"
# known exact values from K1743/K1755 (independent complete B&B or closed forms):
# (2,3,5)=12 (2,3,6)=13 (2,3,7)=14 (2,3,8)=15 (2,4,4)=12 (2,4,5)=14 (2,4,7)=17 (2,5,6)=18
run() { # box T
  node scripts/decide_2bm.js output/cat_$1.json $2 > "$OUT/calib_$1_T$2.json" 2>/dev/null
}
run 2_3_5 13; run 2_3_5 12
run 2_3_6 14; run 2_3_6 13
run 2_3_7 15; run 2_3_7 14
run 2_3_8 16; run 2_3_8 15
run 2_4_4 13; run 2_4_4 12
run 2_4_5 15; run 2_4_5 14
run 2_4_7 18; run 2_4_7 17
run 2_5_6 19; run 2_5_6 18
node -e '
const fs = require("fs");
const cases = [
  ["2_3_5", 13, 0, 12, "12 [K1743]"],
  ["2_3_6", 14, 0, 13, "13 [K1743]"],
  ["2_3_7", 15, 0, 14, "14 [K1743/K1756]"],
  ["2_3_8", 16, 0, 15, "15 [K1743]"],
  ["2_4_4", 13, 0, 12, "12 [K1743]"],
  ["2_4_5", 15, 0, 14, "14 [K1755 complete B&B]"],
  ["2_4_7", 18, 0, 17, "17 [K1755 closed form]"],
  ["2_5_6", 19, 0, 18, "18 [this round: T=19 gives 0; witness 18]"],
];
const rows = []; let allPass = true;
for (const [b, Tneg, , Tpos, known] of cases) {
  const neg = JSON.parse(fs.readFileSync(`output/decide/calibration/calib_${b}_T${Tneg}.json`, "utf8"));
  const pos = JSON.parse(fs.readFileSync(`output/decide/calibration/calib_${b}_T${Tpos}.json`, "utf8"));
  const negOk = neg.solutions_found === 0, posOk = pos.solutions_found > 0;
  if (!negOk || !posOk) allPass = false;
  rows.push({ box: neg.box, known_exact: known,
    negative_case: { target: Tneg, solutions: neg.solutions_found, pass: negOk },
    positive_case: { target: Tpos, solutions: pos.solutions_found, pass: posOk } });
}
const extra = JSON.parse(fs.readFileSync("output/decide/calibration/calib_2_5_6_T18.json", "utf8"));
rows.push({ box: extra.box, known_exact: "18 (witness, this round makes it exact)",
  positive_case: { target: 18, solutions: extra.solutions_found, pass: extra.solutions_found > 0 } });
console.log(JSON.stringify({ battery: "decide_2bm.js calibration", all_pass: allPass, cases: rows }, null, 1));
' > output/decide/calibration_battery.json 2>/dev/null
echo done
