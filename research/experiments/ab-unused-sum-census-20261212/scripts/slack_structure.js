#!/usr/bin/env node
// slack_structure.js — quantify the (2,2) slack-structure censuses:
// for m=9 (slack 3) and m=10 (slack 5), compare achieved unused-sets against
// all parity-valid subsets, and describe the missing ones.
'use strict';
const fs = require('fs');
function subsets(arr, k) {
  const out = [];
  const rec = (start, cur) => {
    if (cur.length === k) { out.push(cur.slice()); return; }
    for (let i = start; i < arr.length; i++) { cur.push(arr[i]); rec(i + 1, cur); cur.pop(); }
  };
  rec(0, []);
  return out;
}
for (const m of [9, 10]) {
  const d = JSON.parse(fs.readFileSync('/home/user/kyouen_fastlane/census/reduced_enum_m' + m + '.json', 'utf8'));
  const W = 2 * m - 3;
  const slack = W - 12;
  const tot = W * (W + 1) / 2;
  const needParity = tot % 2;
  const all = subsets([...Array(W)].map((_, i) => i + 1), slack);
  const valid = all.filter(s => s.reduce((x, y) => x + y, 0) % 2 === needParity);
  const achieved = new Set(d.sets.map(s => s.unused.join(',')));
  const missing = valid.filter(s => !achieved.has(s.join(',')));
  console.log(JSON.stringify({
    m, W, slack, needParity,
    parityValidSets: valid.length, achieved: achieved.size, missing: missing.length,
    missingSample: missing.slice(0, 12),
    missingAllContainExtremes: missing.every(s => s.includes(1) || s.includes(W)),
    achievedCountSum: d.sets.reduce((x, s) => x + s.count, 0),
  }, null, 1));
}
