'use strict';
// TAMPER battery for DEF3-D7 law: mutate the law in many ways and verify
// that the combined census (s=10..30, 28,532+... rows) DETECTS every mutation.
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
for (let s = 10; s <= 30; s++) for (const X of partitions(s)) rows.push({ s, arr: X, v: H(s - 3, X, s - 10) });
const par = s => (s % 2 === 0 ? 2 : 0);
const parp = s => 2 * (s % 2);
const origLaw = require('./claims_def3d7.js').def3d7claim;

function lawFactory(mod) {
  return function (s, Xarr) {
    const Y = Xarr.filter(x => x !== 1);
    const r = Xarr.length - Y.length;
    const mu = Y.length ? Y[Y.length - 1] : 0;
    const R = Y.filter(y => y !== 2);
    const j2 = Y.length - R.length;
    const ctx = { Y, r, mu, R, j: j2 };
    const m = mod(s, ctx);
    if (m !== undefined) return m;
    return origLaw(s, Xarr);
  };
}
const isOnes = c => c.Y.length === 0;
const isM1 = c => c.Y.length === 1;
const isP2 = c => c.Y.length >= 2 && c.Y.every(y => y === 2);
const isP3 = c => c.Y.length >= 2 && c.Y.every(y => y === 3);
const isMu45 = c => c.Y.length >= 2 && c.mu >= 4;
const isMu3 = c => c.Y.length >= 2 && c.mu === 3 && !c.P3;
const isMu2 = c => c.Y.length >= 2 && c.mu === 2 && !c.Y.every(y => y === 2);
const isR33 = c => c.R.length === 2 && c.R[0] === 3 && c.R[1] === 3;
const isR4 = c => c.R.length === 1 && c.R[0] === 4;

const mutations = {
  'ones->1': (s, c) => isOnes(c) ? 1 : undefined,
  'ones->par': (s, c) => isOnes(c) ? par(s) : undefined,
  'm1_m2->1': (s, c) => isM1(c) && c.Y[0] === 2 ? 1 : undefined,
  'm1_m3->0': (s, c) => isM1(c) && c.Y[0] === 3 ? 0 : undefined,
  'm1_m3->par': (s, c) => isM1(c) && c.Y[0] === 3 ? par(s) : undefined,
  'm1_r0->0': (s, c) => isM1(c) && c.Y[0] >= 4 && c.r === 0 ? 0 : undefined,
  'm1_r1->1': (s, c) => isM1(c) && c.Y[0] >= 4 && c.r === 1 ? 1 : undefined,
  'm1_r2->0': (s, c) => isM1(c) && c.Y[0] >= 4 && c.r === 2 ? 0 : undefined,
  'm1_rge3->1': (s, c) => isM1(c) && c.Y[0] >= 4 && c.r >= 3 ? 1 : undefined,
  'm1_rge3->parp': (s, c) => isM1(c) && c.Y[0] >= 4 && c.r >= 3 ? parp(s) : undefined,
  'p2_j2->0': (s, c) => isP2(c) && c.Y.length === 2 ? 0 : undefined,
  'p2_j2->par': (s, c) => isP2(c) && c.Y.length === 2 ? par(s) : undefined,
  'p2_jge3_rle2->0': (s, c) => isP2(c) && c.Y.length >= 3 && c.r <= 2 ? 0 : undefined,
  'p2_jge3_rle2->par': (s, c) => isP2(c) && c.Y.length >= 3 && c.r <= 2 ? par(s) : undefined,
  'p2_jge3_rge3->1': (s, c) => isP2(c) && c.Y.length >= 3 && c.r >= 3 ? 1 : undefined,
  'p3_r0->1': (s, c) => isP3(c) && c.r === 0 ? 1 : undefined,
  'p3_r0->par': (s, c) => isP3(c) && c.r === 0 ? par(s) : undefined,
  'p3_r1->1': (s, c) => isP3(c) && c.r === 1 ? 1 : undefined,
  'p3_r2->0': (s, c) => isP3(c) && c.r === 2 ? 0 : undefined,
  'p3_r2->par': (s, c) => isP3(c) && c.r === 2 ? par(s) : undefined,
  'p3_rge3->1': (s, c) => isP3(c) && c.r >= 3 ? 1 : undefined,
  'mu45_r0->0': (s, c) => isMu45(c) && c.r === 0 ? 0 : undefined,
  'mu45_r1->1': (s, c) => isMu45(c) && c.r === 1 ? 1 : undefined,
  'mu45_r2->0': (s, c) => isMu45(c) && c.r === 2 ? 0 : undefined,
  'mu45_rge3->1': (s, c) => isMu45(c) && c.r >= 3 ? 1 : undefined,
  'mu45_rge3->parp': (s, c) => isMu45(c) && c.r >= 3 ? parp(s) : undefined,
  'mu3_r2->0': (s, c) => isMu3(c) && c.r === 2 ? 0 : undefined,
  'mu3_r2->par': (s, c) => isMu3(c) && c.r === 2 ? par(s) : undefined,
  'mu3_else->1': (s, c) => isMu3(c) && c.r !== 2 ? 1 : undefined,
  'mu2_r1->0': (s, c) => isMu2(c) && c.r === 1 ? 0 : undefined,
  'mu2_r2->0': (s, c) => isMu2(c) && c.r === 2 ? 0 : undefined,
  'mu2_rge3->1': (s, c) => isMu2(c) && c.r >= 3 ? 1 : undefined,
  'mu2_rge3->parp': (s, c) => isMu2(c) && c.r >= 3 ? parp(s) : undefined,
  'mu2_r0_j1_mn3even->1': (s, c) => isMu2(c) && c.r === 0 && c.j === 1 && c.R[c.R.length - 1] === 3 && s % 2 === 0 ? 1 : undefined,
  'mu2_r0_j1_mn3even->0': (s, c) => isMu2(c) && c.r === 0 && c.j === 1 && c.R[c.R.length - 1] === 3 && s % 2 === 0 ? 0 : undefined,
  'mu2_r0_j1_else->1': (s, c) => isMu2(c) && c.r === 0 && c.j === 1 && !(c.R[c.R.length - 1] === 3 && s % 2 === 0) ? 1 : undefined,
  'mu2_r0_j2_R33->1': (s, c) => isMu2(c) && c.r === 0 && c.j >= 2 && isR33(c) ? 1 : undefined,
  'mu2_r0_j2_R4->1': (s, c) => isMu2(c) && c.r === 0 && c.j >= 2 && isR4(c) ? 1 : undefined,
  'mu2_r0_j2_else->2': (s, c) => isMu2(c) && c.r === 0 && c.j >= 2 && !isR33(c) && !isR4(c) ? 2 : undefined,
  'mu2_r0_j2_else->0': (s, c) => isMu2(c) && c.r === 0 && c.j >= 2 && !isR33(c) && !isR4(c) ? 0 : undefined,
  'par->parp': (s, c) => par(s) !== 0 ? (2 - par(s)) : undefined, // flips 2->0 on even s where law says par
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
