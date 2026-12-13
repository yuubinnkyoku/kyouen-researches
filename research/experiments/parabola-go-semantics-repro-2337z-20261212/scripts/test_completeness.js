// test_v4.js — instance completeness check for the complement-sum precondition.
// Independently enumerates ALL distinct zero-sum 4-subsets of the point list
// and compares with the instance's quads (as sets).
"use strict";
const fs = require("fs");
const instPath = process.argv[2];
const inst = JSON.parse(fs.readFileSync(instPath, "utf8"));
const pts = inst.points, quads = inst.quads, m = pts.length;

// canonical key of a 4-set of indices
const key = (a, b, c, d) => a + "," + b + "," + c + "," + d;

// brute force over index quadruples i<j<k<l
const found = new Set();
let cnt = 0;
for (let i = 0; i < m; i++)
  for (let j = i + 1; j < m; j++)
    for (let k = j + 1; k < m; k++)
      for (let l = k + 1; l < m; l++) {
        if (pts[i] + pts[j] + pts[k] + pts[l] === 0) {
          found.add(key(i, j, k, l)); cnt++;
        }
      }
// instance quads as sets (sorted indices)
let bad = 0, missing = 0;
const instSet = new Set();
for (const q of quads) {
  const s = [...q].sort((a, b) => a - b);
  const kk = key(s[0], s[1], s[2], s[3]);
  if (!found.has(kk)) { bad++; }
  instSet.add(kk);
}
for (const kk of found) if (!instSet.has(kk)) missing++;
console.log(JSON.stringify({
  file: instPath.split("/").pop(), m, quads: quads.length,
  zerosum_bruteforce: cnt, quads_not_zerosum_or_bad: bad, brute_not_in_instance: missing,
  complete: bad === 0 && missing === 0
}));
