#!/usr/bin/env node
// rigidity_lemma.js — localizes the (2,2)@8 mod-4 unused-sum rigidity (K2157 R1)
// to a crisp combinatorial statement about the reduced space.
//
// Space: 4 columns (unit-square vertices), each 3 distinct heights from [0,m-1],
// with ALL 12 within-column pair sums distinct (P1 injectivity; the reduction
// lemma of K2157 reduces column-full witnesses to P1 + C1 + C2).
//   C1: (A∩B = ∅) ∨ (C∩D = ∅)   (edge-parallel pair shares no height)
//   C2: (A∩C = ∅) ∨ (B∩D = ∅)
// For m=8 (slack-1): unused sum u = 91 - 2*zsum, so u ≡ 1 (mod 4) iff zsum odd.
//
// Lemma L1 (paper, see K2157 amend): u is odd and exactly one column is
// parity-monochromatic (all-even or all-odd heights).
// Lemma L2 (this script, complete finite verification): zsum even implies
// NOT(C1 AND C2).  Hence P1 + C1 + C2 => zsum odd => u ≡ 1 (mod 4).
//
// Output: rigidity_lemma.json with the full cross-tabulation
//   zsumParity x (C1, C2) -> count, plus per-u witness mono-type counts.
'use strict';
const fs = require('fs');
const m = 8;
const opts = [];
for (let z1 = 0; z1 < m; z1++)
  for (let z2 = z1 + 1; z2 < m; z2++)
    for (let z3 = z2 + 1; z3 < m; z3++)
      opts.push({ mask: (1 << z1) | (1 << z2) | (1 << z3), sums: [z1 + z2, z1 + z3, z2 + z3], zsum: z1 + z2 + z3 });
const bits = opts.map(o => o.sums.reduce((b, s) => b | (1 << s), 0));
const disjoint = (x, y) => (x & y) === 0;
const W = 2 * m - 3;
const table = {};
let total = 0;
const witnessRows = {}; // u -> {000: n, 111: n}
for (let a = 0; a < opts.length; a++)
  for (let b = 0; b < opts.length; b++) {
    if (bits[a] & bits[b]) continue;
    for (let c = 0; c < opts.length; c++) {
      if ((bits[a] | bits[b]) & bits[c]) continue;
      for (let d = 0; d < opts.length; d++) {
        if ((bits[a] | bits[b] | bits[c]) & bits[d]) continue;
        total++;
        const z = opts[a].zsum + opts[b].zsum + opts[c].zsum + opts[d].zsum;
        const c1 = disjoint(opts[a].mask, opts[b].mask) || disjoint(opts[c].mask, opts[d].mask);
        const c2 = disjoint(opts[a].mask, opts[c].mask) || disjoint(opts[b].mask, opts[d].mask);
        const key = `z${z % 2} C1=${c1 ? 1 : 0} C2=${c2 ? 1 : 0}`;
        table[key] = (table[key] || 0) + 1;
        if (c1 && c2) {
          // witness of the reduced space: record u and mono type
          let u = 0;
          const used = bits[a] | bits[b] | bits[c] | bits[d];
          for (let s = 1; s <= W; s++) if (!(used & (1 << s))) u = s;
          let mono = 0;
          for (const o of [opts[a], opts[b], opts[c], opts[d]]) {
            let odd = 0;
            for (let h = 0; h < m; h++) if ((o.mask >>> h) & 1) odd += h % 2;
            if (odd === 0) mono++;
            if (odd === 3) mono += 2;
          }
          // mono: 1 = exactly one EEE column, 2 = exactly one OOO column
          const mk = mono === 1 ? '000' : (mono === 2 ? '111' : 'other');
          witnessRows[u] = witnessRows[u] || { '000': 0, '111': 0, other: 0 };
          witnessRows[u][mk]++;
        }
      }
    }
  }
const out = {
  m, W, slack: 1,
  spaceSize: total,
  crossTab: table,
  lemmaL2: { statement: 'zsum even => NOT(C1 AND C2) over the complete distinct-sums space',
    evenAndC1C2: table['z0 C1=1 C2=1'] || 0,
    verified: (table['z0 C1=1 C2=1'] || 0) === 0 },
  witnessesByU: witnessRows,
  witnessTotal: Object.values(witnessRows).reduce((s, r) => s + r['000'] + r['111'] + r.other, 0),
};
console.log(JSON.stringify(out, null, 1));
