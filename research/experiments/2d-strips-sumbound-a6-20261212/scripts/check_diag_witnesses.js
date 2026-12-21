// check_diag_witnesses.js — re-verify the diagonal capacity witnesses found by
// the extdiag constructive chain ((8,8)@15 published separately as
// ext88_8x8_15.json; here (9,9)@16 .. (17,17)@24) with BOTH ablib predicates,
// full C(n,4) scan, and emit run-record JSONs.
// Usage: node check_diag_witnesses.js <outdir>
'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const witnesses = [
  { a: 9, b: 9, T: 16, method: 'extdiag phase2 (-1+2) from (8,8)@15 witness; base 0, rem 5', idxs: [0,1,5,10,11,24,25,30,32,36,48,49,53,54,67,75] },
  { a: 10, b: 10, T: 17, method: 'extdiag phase2 (-1+2) from (9,9)@16 witness; base 0, rem 5', idxs: [0,1,5,11,12,27,33,35,40,53,54,58,60,69,74,76,83] },
  { a: 11, b: 11, T: 18, method: 'extdiag phase1 (+1, add 87) from (10,10)@17 witness; base 0', idxs: [0,1,5,12,13,29,36,38,44,58,59,63,66,75,81,83,87,91] },
  { a: 12, b: 12, T: 19, method: 'extdiag phase1 (+1, add 35) from (11,11)@18 witness; base 0', idxs: [0,1,5,13,14,31,35,39,41,48,63,64,68,72,81,88,90,94,99] },
  { a: 13, b: 13, T: 20, method: 'extdiag phase2 (-1+2) from (12,12)@19 witness; base 0, rem 5', idxs: [0,1,5,14,15,37,38,42,44,52,68,69,73,78,87,95,97,101,107,136] },
  { a: 14, b: 14, T: 21, method: 'extdiag phase1 (+1, add 97) from (13,13)@20 witness; base 0', idxs: [0,1,5,15,16,39,40,45,47,56,73,74,78,84,93,97,102,104,108,115,146] },
  { a: 15, b: 15, T: 22, method: 'extdiag phase1 (+1, add 164) from (14,14)@21 witness; base 0', idxs: [0,1,5,16,17,41,42,48,50,60,78,79,83,90,99,103,109,111,115,123,156,164] },
  { a: 16, b: 16, T: 23, method: 'extdiag phase1 (+1, add 47) from (15,15)@22 witness; base 0', idxs: [0,1,5,17,18,43,44,47,51,53,64,83,84,88,96,105,109,116,118,122,131,166,174] },
  { a: 17, b: 17, T: 24, method: 'extdiag phase1 (+1, add 218) from (16,16)@23 witness; base 0', idxs: [0,1,5,18,19,45,46,49,54,56,68,88,89,93,102,111,115,123,125,129,139,176,184,218] },
];

const outdir = process.argv[2] || '.';
for (const w of witnesses) {
  const { a, b } = w;
  const W = w.idxs.map(i => [Math.floor(i / b), i % b, 0]);
  let bad = 0, quads = 0;
  const n = W.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    quads++;
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) { bad++; console.error(`BAD quad in (${a},${b}):`, [i, j, k, l]); }
  }
  const cols = new Map();
  for (const i of w.idxs) { const c = Math.floor(i / b); if (!cols.has(c)) cols.set(c, []); cols.get(c).push(i % b); }
  const rec = {
    a, b, T: w.T, status: 'SAT',
    method: w.method + ' (dihedral 8 x translations, both predicates full scan)',
    witness: w.idxs,
    witnessVerified: bad === 0,
    quadsScanned: quads,
    colProfile: [...cols.entries()].map(([c, z]) => c + ':' + z.length).join(','),
  };
  const fn = `${outdir}/extdiag_${a}x${b}_${w.T}.json`;
  fs.writeFileSync(fn, JSON.stringify(rec, null, 1));
  console.log(`(${a},${b}) T=${w.T}: bad=${bad} quads=${quads} verified=${bad === 0} -> ${fn}`);
  if (bad > 0) process.exitCode = 1;
}
