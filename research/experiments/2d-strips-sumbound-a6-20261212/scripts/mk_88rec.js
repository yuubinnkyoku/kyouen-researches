// mk_88rec.js — verify the ext88 (8,8)@15 witness with both predicates and
// emit the run record JSON (stdout). One-off generator for output/ext88_8x8_15.json.
'use strict';
const { forbidden4, forbidden4_rat } = require('./ablib.js');
const idxs = [0, 1, 5, 9, 10, 21, 22, 23, 27, 29, 32, 43, 44, 48, 60];
const b = 8;
const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
let bad = 0, quads = 0;
const n = W.length;
for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
  quads++;
  if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) { bad++; console.error('BAD', [i, j, k, l]); }
}
const cols = new Map();
for (const i of idxs) { const c = Math.floor(i / b); if (!cols.has(c)) cols.set(c, []); cols.get(c).push(i % b); }
const rec = {
  a: 8, b: 8, T: 15, status: 'SAT',
  method: 'ext88 phase2 (-1+2) from published (7,7)@14 witness; base 0 (identity), removed 42, added 32,60; phase1 (+1) exhausted with no witness',
  witness: idxs,
  witnessVerified: bad === 0,
  quadsScanned: quads,
  colProfile: [...cols.entries()].map(([c, z]) => c + ':' + z.length).join(','),
};
console.log(JSON.stringify(rec, null, 1));
