#!/usr/bin/env node
// tmpl_sumcase.js — independent sum-side + geometric check of rung-1
// (template = 11 m=23-legal columns of the published (2,7)@24 witness,
//  free positions {1,10,12}).
//
// Logic (no DFS, pure enumeration — a different code path than absearch_t.js):
//   1. The 11 fixed columns contribute 33 pair sums; by the K2151 quad
//      classification lemma (2+2 <=> equal pair sums), any valid completion's
//      9 new pair sums must avoid those 33 (else a forbidden quad exists).
//      Usable window at m=23 is 1..43, so new sums lie in
//      AVAIL = {1..43} \ fixed33 (10 values), and by the slack-1 parity
//      theorem u (the single unused value in 1..43) must be EVEN.
//   2. Enumerate ALL triples 0<=z1<z2<z3<=22 whose 3 pair sums all lie in
//      AVAIL; find all ways to pick 3 such triples with pairwise disjoint
//      sum sets covering 9 of the 10 AVAIL values with the leftover u even.
//   3. For every completion and EVERY assignment of the 3 triples to the
//      3 free positions (all 6 permutations), build the full 14-column
//      configuration and run the full C(42,4) geometric check with BOTH
//      predicates (forbidden4 + forbidden4_rat). A valid witness would have
//      badPtolemy=badRational=disagree=0 and distinct sums.
// Output: JSON to stdout (or file given as argv[1]).

'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const a = 2, b = 7, m = 23, ab = a * b;

// published (2,7)@24 witness, columns as height masks
const w24 = [2320, 8392708, 1048705, 4194818, 1179664, 97, 2621952,
  688128, 529, 49160, 11534336, 7, 12648448, 66624];
const FREE = [1, 10, 12];  // positions containing height 23

// sanity: FREE positions are exactly those containing bit 23
for (let c = 0; c < ab; c++) {
  const has23 = ((w24[c] >>> 23) & 1) === 1;
  if (has23 !== FREE.includes(c)) { console.error('anchor sanity FAIL at col ' + c); process.exit(1); }
}

const fixedCols = w24.filter((_, i) => !FREE.includes(i));  // 11 columns, all m=23-legal
if (fixedCols.length !== 11) { console.error('fixed count != 11'); process.exit(1); }
for (const c of fixedCols) if (c >>> 23) { console.error('fixed col contains height 23'); process.exit(1); }

const fixedSums = new Set();
for (const c of fixedCols) {
  const hs = []; for (let h = 0; h < m; h++) if ((c >>> h) & 1) hs.push(h);
  fixedSums.add(hs[0] + hs[1]); fixedSums.add(hs[0] + hs[2]); fixedSums.add(hs[1] + hs[2]);
}
if (fixedSums.size !== 33) { console.error('fixed sums not distinct: ' + fixedSums.size); process.exit(1); }

const AVAIL = [];
for (let s = 1; s <= 2 * m - 3; s++) if (!fixedSums.has(s)) AVAIL.push(s);  // window 1..43
// note: 2(m-1)=44, but the budget window for 42 sums is 1..43 (max z2+z3=43)

// step 2: all triples with pair sums inside AVAIL
const triples = [];
for (let z1 = 0; z1 < m; z1++)
  for (let z2 = z1 + 1; z2 < m; z2++)
    for (let z3 = z2 + 1; z3 < m; z3++) {
      const s = [z1 + z2, z1 + z3, z2 + z3];
      if (s.every(x => AVAIL.includes(x))) triples.push([z1, z2, z3]);
    }

// step 2b: pick 3 triples, disjoint sums, covering 9 of 10 AVAIL, u even
const completions = [];
for (let i = 0; i < triples.length; i++)
  for (let j = i + 1; j < triples.length; j++)
    for (let k = j + 1; k < triples.length; k++) {
      const sums = [];
      for (const t of [triples[i], triples[j], triples[k]])
        sums.push(t[0] + t[1], t[0] + t[2], t[1] + t[2]);
      if (new Set(sums).size !== 9) continue;
      const unused = AVAIL.filter(s => !sums.includes(s));
      if (unused.length !== 1) continue;
      const u = unused[0];
      if (u % 2 !== 0) continue;  // slack-1 parity: u even for (2,7)
      completions.push({ triples: [triples[i], triples[j], triples[k]], u });
    }

// step 3: geometric full check over all 6 permutations per completion
function permute(arr) {  // all permutations
  if (arr.length <= 1) return [arr];
  const out = [];
  for (let i = 0; i < arr.length; i++)
    for (const p of permute(arr.slice(0, i).concat(arr.slice(i + 1))))
      out.push([arr[i]].concat(p));
  return out;
}
function maskOf(t) { return (1 << t[0]) | (1 << t[1]) | (1 << t[2]); }

const trials = [];
for (const comp of completions) {
  const masks = comp.triples.map(maskOf);
  for (const pm of permute([0, 1, 2])) {
    const cols = w24.slice();
    for (let idx = 0; idx < 3; idx++) cols[FREE[pm.indexOf(idx)]] = masks[idx];
    // ^ interpretation: pm is the permutation applied to FREE slots:
    //   slot FREE[0] gets masks[pm[0]], etc. We iterate all 6 assignments.
    const cols2 = w24.slice();
    cols2[FREE[0]] = masks[pm[0]];
    cols2[FREE[1]] = masks[pm[1]];
    cols2[FREE[2]] = masks[pm[2]];
    // build points
    const pts = [];
    for (let c = 0; c < ab; c++) {
      const x = (c / b) | 0, y = c % b;
      for (let h = 0; h < m; h++) if ((cols2[c] >>> h) & 1) pts.push([x, y, h]);
    }
    let badP = 0, badR = 0, disagree = 0, checked = 0;
    for (let p1 = 0; p1 < pts.length; p1++)
      for (let p2 = p1 + 1; p2 < pts.length; p2++)
        for (let p3 = p2 + 1; p3 < pts.length; p3++)
          for (let p4 = p3 + 1; p4 < pts.length; p4++) {
            checked++;
            const f = forbidden4(pts[p1], pts[p2], pts[p3], pts[p4]);
            const r = forbidden4_rat(pts[p1], pts[p2], pts[p3], pts[p4]);
            if (f) badP++; if (r) badR++; if (f !== r) disagree++;
          }
    trials.push({
      assignment: pm.map(i => comp.triples[i].join('/')),
      u: comp.u, checked, badPtolemy: badP, badRational: badR, disagree,
      valid: badP === 0 && badR === 0 && disagree === 0,
    });
  }
}

const result = {
  a, b, m,
  fixedSumsCount: fixedSums.size,
  avail: AVAIL,
  triplesInAvail: triples.length,
  completionsCount: completions.length,
  completions: completions.map(c => ({ triples: c.triples.map(t => t.join('/')), u: c.u })),
  trials,
  allInvalid: trials.every(t => !t.valid),
};
const out = process.argv[2] ? JSON.stringify(result, null, 1) : JSON.stringify(result, null, 1);
if (process.argv[2]) fs.writeFileSync(process.argv[2], out);
console.log(out);
