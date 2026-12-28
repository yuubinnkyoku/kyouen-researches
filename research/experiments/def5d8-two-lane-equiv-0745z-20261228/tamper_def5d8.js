'use strict';
// TAMPER battery for DEF5-D8 law: mutate the law and verify the census
// (s=13..30 rows) DETECTS every mutation. In-process regeneration.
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
for (let s = 13; s <= 30; s++) for (const X of partitions(s)) rows.push({ s, arr: X, v: H(s - 5, X, s - 13) });
const par = s => 2 * (1 - (s % 2));
const parp = s => 2 * (s % 2);
const origLaw = require('./claims_def5d8.js').def5d8claim;
function lawFactory(mod) {
  return function (s, Xarr) {
    const Y = Xarr.filter(x => x !== 1);
    const r = Xarr.length - Y.length;
    const R = Y.filter(y => y !== 2);
    const j = Y.length - R.length;
    const ctx = { Y, r, R, j, mu: Y.length ? Y[Y.length - 1] : 0 };
    const m = mod(s, ctx);
    if (m !== undefined) return m;
    return origLaw(s, Xarr);
  };
}
const isOnes = c => c.Y.length === 0;
const isM1 = c => c.Y.length === 1;
const isM1m2 = c => c.Y.length === 1 && c.Y[0] === 2;
const isP2 = c => c.Y.length >= 2 && c.Y.every(y => y === 2);
const isP3 = c => c.Y.length >= 2 && c.Y.every(y => y === 3);
const isMu5 = c => c.Y.length >= 2 && c.mu >= 5;
const isMu4 = c => c.Y.length >= 2 && c.mu === 4 && !c.Y.every(y => y === 3);
const isMu3 = c => c.Y.length >= 2 && c.mu === 3 && !c.Y.every(y => y === 3) && !c.Y.every(y => y === 2);
const isMu2 = c => c.Y.length >= 2 && c.mu === 2 && !c.Y.every(y => y === 2);
const mutations = {
  'ones->0': (s, c) => isOnes(c) ? 0 : undefined,
  'ones->1': (s, c) => isOnes(c) ? 1 : undefined,
  'ones->parp': (s, c) => isOnes(c) ? parp(s) : undefined,
  'm1_m2->par': (s, c) => isM1m2(c) ? par(s) : undefined,
  'm1_m2->0': (s, c) => isM1m2(c) ? 0 : undefined,
  'm1_r0->1': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 0 ? 1 : undefined,
  'm1_r0->par': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 0 ? par(s) : undefined,
  'm1_r1->0': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 1 ? 0 : undefined,
  'm1_r1->par': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 1 ? par(s) : undefined,
  'm1_r2->1': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 2 ? 1 : undefined,
  'm1_r2->par': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 2 ? par(s) : undefined,
  'm1_r3->0': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 3 ? 0 : undefined,
  'm1_r3->par': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 3 ? par(s) : undefined,
  'm1_r4->0': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 4 ? 0 : undefined,
  'm1_r4->1': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 4 ? 1 : undefined,
  'p2_r0->par': (s, c) => isP2(c) && c.r === 0 ? par(s) : undefined,
  'p2_r0->1': (s, c) => isP2(c) && c.r === 0 ? 1 : undefined,
  'p2_r1->2': (s, c) => isP2(c) && c.r === 1 ? 2 : undefined,  // par(s) is vacuous here (r=1 forces s odd, par=0)
  'p2_r1->1': (s, c) => isP2(c) && c.r === 1 ? 1 : undefined,
  'p2_r2->0': (s, c) => isP2(c) && c.r === 2 ? 0 : undefined,
  'p2_r3->0': (s, c) => isP2(c) && c.r === 3 ? 0 : undefined,
  'p2_r3->par': (s, c) => isP2(c) && c.r === 3 ? par(s) : undefined,
  'p3_r2->par': (s, c) => isP3(c) && c.r === 2 ? par(s) : undefined,
  'p3_r2->1': (s, c) => isP3(c) && c.r === 2 ? 1 : undefined,
  'p3_r3->0': (s, c) => isP3(c) && c.r === 3 ? 0 : undefined,
  'p3_r3->par': (s, c) => isP3(c) && c.r === 3 ? par(s) : undefined,
  'mu5_r0->par': (s, c) => isMu5(c) && c.r === 0 ? par(s) : undefined,
  'mu5_r0->1': (s, c) => isMu5(c) && c.r === 0 ? 1 : undefined,
  'mu5_r1->0': (s, c) => isMu5(c) && c.r === 1 ? 0 : undefined,
  'mu5_r1->par': (s, c) => isMu5(c) && c.r === 1 ? par(s) : undefined,
  'mu5_r2->1': (s, c) => isMu5(c) && c.r === 2 ? 1 : undefined,
  'mu5_r2->par': (s, c) => isMu5(c) && c.r === 2 ? par(s) : undefined,
  'mu5_r3->0': (s, c) => isMu5(c) && c.r === 3 ? 0 : undefined,
  'mu5_r3->par': (s, c) => isMu5(c) && c.r === 3 ? par(s) : undefined,
  'mu4_r0->0': (s, c) => isMu4(c) && c.r === 0 ? 0 : undefined,
  'mu4_r0->1': (s, c) => isMu4(c) && c.r === 0 ? 1 : undefined,
  'mu4_r1->0': (s, c) => isMu4(c) && c.r === 1 ? 0 : undefined,
  'mu4_r1->par': (s, c) => isMu4(c) && c.r === 1 ? par(s) : undefined,
  'mu4_r2->1': (s, c) => isMu4(c) && c.r === 2 ? 1 : undefined,
  'mu4_r2->par': (s, c) => isMu4(c) && c.r === 2 ? par(s) : undefined,
  'mu3n1_r0->0': (s, c) => isMu3(c) && c.r === 0 && c.Y.filter(y => y === 3).length === 1 ? 0 : undefined,
  'mu3n1_r0->par': (s, c) => isMu3(c) && c.r === 0 && c.Y.filter(y => y === 3).length === 1 ? par(s) : undefined,
  'mu3n1_r0->2': (s, c) => isMu3(c) && c.r === 0 && c.Y.filter(y => y === 3).length === 1 ? 2 : undefined,
  'mu3R_r0R4->0': (s, c) => isMu3(c) && c.r === 0 && c.R.filter(y => y !== 3).length === 1 && c.R.filter(y => y !== 3)[0] === 4 ? 0 : undefined,
  'mu3R_r0R4->par': (s, c) => isMu3(c) && c.r === 0 && c.R.filter(y => y !== 3).length === 1 && c.R.filter(y => y !== 3)[0] === 4 ? par(s) : undefined,
  'mu3R_r0R4->2': (s, c) => isMu3(c) && c.r === 0 && c.R.filter(y => y !== 3).length === 1 && c.R.filter(y => y !== 3)[0] === 4 ? 2 : undefined,
  'mu3R_r0R5->1': (s, c) => isMu3(c) && c.r === 0 && c.R.filter(y => y !== 3).length === 1 && c.R.filter(y => y !== 3)[0] === 5 ? 1 : undefined,
  'mu3R_r0R4x->1': (s, c) => isMu3(c) && c.r === 0 && c.R.filter(y => y !== 3).length === 2 && c.R.filter(y => y !== 3)[0] === 4 ? 1 : undefined,
  'mu3_r2->par': (s, c) => isMu3(c) && c.r === 2 ? par(s) : undefined,
  'mu3_r2->1': (s, c) => isMu3(c) && c.r === 2 ? 1 : undefined,
  'mu3_r3->0': (s, c) => isMu3(c) && c.r === 3 ? 0 : undefined,
  'mu3_r3->par': (s, c) => isMu3(c) && c.r === 3 ? par(s) : undefined,
  'mu2_r0j1mn3->1': (s, c) => isMu2(c) && c.r === 0 && c.j === 1 && Math.min(...c.R) === 3 ? 1 : undefined,
  'mu2_r0j1mn3->0': (s, c) => isMu2(c) && c.r === 0 && c.j === 1 && Math.min(...c.R) === 3 ? 0 : undefined,
  'mu2_r0j1mn4->par': (s, c) => isMu2(c) && c.r === 0 && c.j === 1 && Math.min(...c.R) >= 4 ? par(s) : undefined,
  'mu2_r0j1mn4->0': (s, c) => isMu2(c) && c.r === 0 && c.j === 1 && Math.min(...c.R) >= 4 ? 0 : undefined,
  'mu2_r0j2->par': (s, c) => isMu2(c) && c.r === 0 && c.j >= 2 ? par(s) : undefined,
  'mu2_r0j2->1': (s, c) => isMu2(c) && c.r === 0 && c.j >= 2 ? 1 : undefined,
  'mu2_r1j1->par': (s, c) => isMu2(c) && c.r === 1 && c.j === 1 ? par(s) : undefined,
  'mu2_r1j1->1': (s, c) => isMu2(c) && c.r === 1 && c.j === 1 ? 1 : undefined,
  'mu2_r1R3->par': (s, c) => isMu2(c) && c.r === 1 && c.R.length === 1 && c.R[0] === 3 ? par(s) : undefined,
  'mu2_r1R3->1': (s, c) => isMu2(c) && c.r === 1 && c.R.length === 1 && c.R[0] === 3 ? 1 : undefined,
  'mu2_r1R3->2': (s, c) => isMu2(c) && c.r === 1 && c.R.length === 1 && c.R[0] === 3 ? 2 : undefined,
  'mu2_r2->0': (s, c) => isMu2(c) && c.r === 2 ? 0 : undefined,
  'mu2_r2->1': (s, c) => isMu2(c) && c.r === 2 ? 1 : undefined,
  'mu2_r3->0': (s, c) => isMu2(c) && c.r === 3 ? 0 : undefined,
  'mu2_r3->par': (s, c) => isMu2(c) && c.r === 3 ? par(s) : undefined,
  'par->parp': (s, c) => par(s) !== 0 ? (2 - par(s)) : undefined,
};
let pass = 0, fail = 0;
for (const [name, mod] of Object.entries(mutations)) {
  const law = lawFactory(mod);
  let bad = 0;
  for (const { s, arr, v } of rows) if (law(s, arr) !== v) bad++;
  if (bad > 0) { pass++; console.log('DETECTED  ' + name + '  bad=' + bad); }
  else { fail++; console.log('MISSED   ' + name); }
}
console.log('TAMPER DEF5-D8: ' + pass + '/' + (pass + fail) + ' detected');
process.exit(fail === 0 ? 0 : 1);
