'use strict';
// TAMPER battery for DEF2-D6 law: mutate the law in many ways and verify
// that the combined census (s=8..30, 28,584 rows) DETECTS every mutation.
// Census is regenerated in-process from the raw engine (needs
// node --max-old-space-size=6144; default heap OOMs at this size).
const { H } = require('./engine.js');
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const rows = [];
for (let s = 8; s <= 30; s++) for (const X of partitions(s)) rows.push({ s, arr: X, v: H(s - 2, X, s - 8) });
const parp = s => 2 * (s % 2);
const origLaw = require('./claims_def2d6.js').def2d6claim;

function lawFactory(mod) {
  return function (s, Xarr) {
    const Y = Xarr.filter(x => x !== 1);
    const r = Xarr.length - Y.length;
    const ctx = { Y, r, mu: Y.length ? Y[Y.length - 1] : 0 };
    const m = mod(s, ctx);
    if (m !== undefined) return m;
    return origLaw(s, Xarr);
  };
}
const isOnes = c => c.Y.length === 0;
const isM1 = c => c.Y.length === 1;
const isP2 = c => c.Y.length >= 2 && c.Y.every(y => y === 2);
const isP3 = c => c.Y.length >= 2 && c.Y.every(y => y === 3);
const isMu5 = c => c.Y.length >= 2 && c.mu >= 5;
const isMu4 = c => c.Y.length >= 2 && c.mu === 4;
const isMu3 = c => c.Y.length >= 2 && c.mu === 3;
const isMu2 = c => c.Y.length >= 2 && c.mu === 2 && !c.Y.every(y => y === 2);
const Rof = c => c.Y.filter(y => y !== 2);
const jof = c => c.Y.length - Rof(c).length;

const mutations = {
  'ones->0': (s, c) => isOnes(c) ? 0 : undefined,
  'ones->1': (s, c) => isOnes(c) ? 1 : undefined,
  'm1_r0->parp': (s, c) => isM1(c) && c.r === 0 ? parp(s) : undefined,
  'm1_r0->1': (s, c) => isM1(c) && c.r === 0 ? 1 : undefined,
  'm1_r1->parp': (s, c) => isM1(c) && c.r === 1 ? parp(s) : undefined,
  'm1_r1->0': (s, c) => isM1(c) && c.r === 1 ? 0 : undefined,
  'm1_r2->parp': (s, c) => isM1(c) && c.r === 2 ? parp(s) : undefined,
  'm1_r2->1': (s, c) => isM1(c) && c.r === 2 ? 1 : undefined,
  'm1_m2->parp': (s, c) => isM1(c) && c.r >= 3 && c.Y[0] === 2 ? parp(s) : undefined,
  'm1_m2->1': (s, c) => isM1(c) && c.r >= 3 && c.Y[0] === 2 ? 1 : undefined,
  'm1_else->0': (s, c) => isM1(c) && c.r >= 3 && c.Y[0] !== 2 ? 0 : undefined,
  'm1_else->1': (s, c) => isM1(c) && c.r >= 3 && c.Y[0] !== 2 ? 1 : undefined,
  'p2->par': (s, c) => isP2(c) ? (2 - parp(s)) : undefined,
  'p2->0': (s, c) => isP2(c) ? 0 : undefined,
  'p2->1': (s, c) => isP2(c) ? 1 : undefined,
  'p3_r1->parp': (s, c) => isP3(c) && c.r === 1 ? parp(s) : undefined,
  'p3_r1->0': (s, c) => isP3(c) && c.r === 1 ? 0 : undefined,
  'p3_r2->parp': (s, c) => isP3(c) && c.r === 2 ? parp(s) : undefined,
  'p3_r2->1': (s, c) => isP3(c) && c.r === 2 ? 1 : undefined,
  'p3_else->1': (s, c) => isP3(c) && c.r !== 1 && c.r !== 2 ? 1 : undefined,
  'mu5_r0->parp': (s, c) => isMu5(c) && c.r === 0 ? parp(s) : undefined,
  'mu5_r0->1': (s, c) => isMu5(c) && c.r === 0 ? 1 : undefined,
  'mu5_r1->parp': (s, c) => isMu5(c) && c.r === 1 ? parp(s) : undefined,
  'mu5_r1->0': (s, c) => isMu5(c) && c.r === 1 ? 0 : undefined,
  'mu5_r2->parp': (s, c) => isMu5(c) && c.r === 2 ? parp(s) : undefined,
  'mu5_r2->1': (s, c) => isMu5(c) && c.r === 2 ? 1 : undefined,
  'mu5_rge3->1': (s, c) => isMu5(c) && c.r >= 3 ? 1 : undefined,
  'mu5_rge3->0': (s, c) => isMu5(c) && c.r >= 3 ? 0 : undefined,
  'mu4_r0->parp': (s, c) => isMu4(c) && c.r === 0 ? parp(s) : undefined,
  'mu4_r0->1': (s, c) => isMu4(c) && c.r === 0 ? 1 : undefined,
  'mu4_r1->parp': (s, c) => isMu4(c) && c.r === 1 ? parp(s) : undefined,
  'mu4_r1->0': (s, c) => isMu4(c) && c.r === 1 ? 0 : undefined,
  'mu4_r2->parp': (s, c) => isMu4(c) && c.r === 2 ? parp(s) : undefined,
  'mu4_r2->1': (s, c) => isMu4(c) && c.r === 2 ? 1 : undefined,
  'mu4_rge3->1': (s, c) => isMu4(c) && c.r >= 3 ? 1 : undefined,
  'mu4_rge3->0': (s, c) => isMu4(c) && c.r >= 3 ? 0 : undefined,
  'mu3_r1->parp': (s, c) => isMu3(c) && c.r === 1 ? parp(s) : undefined,
  'mu3_r1->0': (s, c) => isMu3(c) && c.r === 1 ? 0 : undefined,
  'mu3_r2->parp': (s, c) => isMu3(c) && c.r === 2 ? parp(s) : undefined,
  'mu3_r2->1': (s, c) => isMu3(c) && c.r === 2 ? 1 : undefined,
  'mu3_else->1': (s, c) => isMu3(c) && c.r !== 1 && c.r !== 2 ? 1 : undefined,
  'mu2_r0_j1->parp': (s, c) => isMu2(c) && c.r === 0 && jof(c) === 1 ? parp(s) : undefined,
  'mu2_r0_j1->0': (s, c) => isMu2(c) && c.r === 0 && jof(c) === 1 ? 0 : undefined,
  'mu2_r0_jge2_R3->parp': (s, c) => { if (isMu2(c) && c.r === 0 && jof(c) >= 2) { const R = Rof(c); if (R.length === 1 && R[0] === 3) return parp(s); } return undefined; },
  'mu2_r0_jge2_R3->0': (s, c) => { if (isMu2(c) && c.r === 0 && jof(c) >= 2) { const R = Rof(c); if (R.length === 1 && R[0] === 3) return 0; } return undefined; },
  'mu2_r0_jge2_else->1': (s, c) => { if (isMu2(c) && c.r === 0 && jof(c) >= 2) { const R = Rof(c); if (!(R.length === 1 && R[0] === 3)) return 1; } return undefined; },
  'mu2_r0_jge2_else->0': (s, c) => { if (isMu2(c) && c.r === 0 && jof(c) >= 2) { const R = Rof(c); if (!(R.length === 1 && R[0] === 3)) return 0; } return undefined; },
  'mu2_r1->1': (s, c) => isMu2(c) && c.r === 1 ? 1 : undefined,
  'mu2_r1->0': (s, c) => isMu2(c) && c.r === 1 ? 0 : undefined,
  'mu2_r2->parp': (s, c) => isMu2(c) && c.r === 2 ? parp(s) : undefined,
  'mu2_r2->1': (s, c) => isMu2(c) && c.r === 2 ? 1 : undefined,
  'mu2_rge3->1': (s, c) => isMu2(c) && c.r >= 3 ? 1 : undefined,
  'mu2_rge3->0': (s, c) => isMu2(c) && c.r >= 3 ? 0 : undefined,
  'parp->par': (s, c) => parp(s) !== 0 ? (2 - parp(s)) : undefined, // flips 2->0 on odd s where law says parp
};
let pass = 0, fail = 0;
for (const [name, mod] of Object.entries(mutations)) {
  const law = lawFactory(mod);
  let bad = 0;
  for (const { s, arr, v } of rows) if (law(s, arr) !== v) bad++;
  if (bad > 0) { pass++; console.log('DETECTED  ' + name + '  bad=' + bad); }
  else { fail++; console.log('MISSED   ' + name); }
}
console.log('TAMPER: ' + pass + '/' + (pass + fail) + ' detected');
process.exit(fail === 0 ? 0 : 1);
