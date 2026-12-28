'use strict';
// TAMPER battery for DEF4-D5 law: mutate the law and verify the census
// (s=9..28 rows) DETECTS every mutation. In-process regeneration.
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
for (let s = 9; s <= 28; s++) for (const X of partitions(s)) rows.push({ s, arr: X, v: H(s - 4, X, s - 9) });
const parp = s => 2 * (s % 2);
const origLaw = require('./claims_def4d5.js').def4d5claim;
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
const isM1m3 = c => c.Y.length === 1 && c.Y[0] === 3;
const isM1m2 = c => c.Y.length === 1 && c.Y[0] === 2;
const isP2 = c => c.Y.length >= 2 && c.Y.every(y => y === 2);
const isP2j2 = c => c.Y.length >= 2 && c.Y.every(y => y === 2) && c.Y.length === 2;
const isMu3p = c => c.Y.length >= 2 && c.mu >= 3; // p3 / mu3 / mu4 / mu5 unified
const isMu2 = c => c.Y.length >= 2 && c.mu === 2 && !c.Y.every(y => y === 2);
const mutations = {
  'ones->0': (s, c) => isOnes(c) ? 0 : undefined,
  'ones->2': (s, c) => isOnes(c) ? 2 : undefined,
  'ones->parp': (s, c) => isOnes(c) ? parp(s) : undefined,
  'm1_r0->0': (s, c) => isM1(c) && c.Y[0] !== 3 && c.r === 0 ? 0 : undefined,
  'm1_r0->2': (s, c) => isM1(c) && c.Y[0] !== 3 && c.r === 0 ? 2 : undefined,
  'm1_r1->1': (s, c) => isM1(c) && c.Y[0] !== 3 && c.r === 1 ? 1 : undefined,
  'm1_r1->2': (s, c) => isM1(c) && c.Y[0] !== 3 && c.r === 1 ? 2 : undefined,
  'm1_m3->1': (s, c) => isM1m3(c) ? 1 : undefined,
  'm1_m3->0': (s, c) => isM1m3(c) ? 0 : undefined,
  'm1_m3->par': (s, c) => isM1m3(c) ? 2 * (1 - (s % 2)) : undefined,
  'm1_m2->parp': (s, c) => isM1m2(c) ? parp(s) : undefined,
  'm1_m2->0': (s, c) => isM1m2(c) ? 0 : undefined,
  'm1_r2->0': (s, c) => isM1(c) && c.Y[0] !== 3 && c.r === 2 ? 0 : undefined,
  'm1_r2->2': (s, c) => isM1(c) && c.Y[0] !== 3 && c.r === 2 ? 2 : undefined,
  'm1_r5->0': (s, c) => isM1(c) && c.Y[0] !== 3 && c.r === 5 ? 0 : undefined,
  'p2_r0->1': (s, c) => isP2(c) && c.r === 0 ? 1 : undefined,
  'p2_r0->2': (s, c) => isP2(c) && c.r === 0 ? 2 : undefined,
  'p2_r1->0': (s, c) => isP2(c) && c.r === 1 ? 0 : undefined,
  'p2_r1->1': (s, c) => isP2(c) && c.r === 1 ? 1 : undefined,
  'p2_j2->1': (s, c) => isP2j2(c) && c.r >= 2 ? 1 : undefined,
  'p2_j2->0': (s, c) => isP2j2(c) && c.r >= 2 ? 0 : undefined,
  'p2_j2->par': (s, c) => isP2j2(c) && c.r >= 2 ? 2 * (1 - (s % 2)) : undefined,
  'p2_j3->parp': (s, c) => isP2(c) && c.Y.length === 3 && c.r >= 2 ? parp(s) : undefined,
  'p2_r2->0': (s, c) => isP2(c) && c.Y.length >= 3 && c.r === 2 ? 0 : undefined,
  'p2_r2->2': (s, c) => isP2(c) && c.Y.length >= 3 && c.r === 2 ? 2 : undefined,
  'mu3p_r0->0': (s, c) => isMu3p(c) && c.r === 0 ? 0 : undefined,
  'mu3p_r0->2': (s, c) => isMu3p(c) && c.r === 0 ? 2 : undefined,
  'mu3p_r1->1': (s, c) => isMu3p(c) && c.r === 1 ? 1 : undefined,
  'mu3p_r1->2': (s, c) => isMu3p(c) && c.r === 1 ? 2 : undefined,
  'mu3p_r2->0': (s, c) => isMu3p(c) && c.r === 2 ? 0 : undefined,
  'mu3p_r2->2': (s, c) => isMu3p(c) && c.r === 2 ? 2 : undefined,
  'mu3p_r5->0': (s, c) => isMu3p(c) && c.r === 5 ? 0 : undefined,
  'mu2_r0->0': (s, c) => isMu2(c) && c.r === 0 ? 0 : undefined,
  'mu2_r0->1': (s, c) => isMu2(c) && c.r === 0 ? 1 : undefined,
  'mu2_r1->0': (s, c) => isMu2(c) && c.r === 1 ? 0 : undefined,
  'mu2_r1->1': (s, c) => isMu2(c) && c.r === 1 ? 1 : undefined,
  'mu2_r2->parp': (s, c) => isMu2(c) && c.r >= 2 ? parp(s) : undefined,
  'mu2_r2->0': (s, c) => isMu2(c) && c.r === 2 ? 0 : undefined,
  'mu2_r3->0': (s, c) => isMu2(c) && c.r === 3 ? 0 : undefined,
  'mu2_r3->2': (s, c) => isMu2(c) && c.r === 3 ? 2 : undefined,
  'default1->0': (s, c) => 0,
  'default1->parp': (s, c) => parp(s),
};
let pass = 0, fail = 0;
for (const [name, mod] of Object.entries(mutations)) {
  const law = lawFactory(mod);
  let bad = 0;
  for (const { s, arr, v } of rows) if (law(s, arr) !== v) bad++;
  if (bad > 0) { pass++; console.log('DETECTED  ' + name + '  bad=' + bad); }
  else { fail++; console.log('MISSED   ' + name); }
}
console.log('TAMPER DEF4-D5: ' + pass + '/' + (pass + fail) + ' detected');
process.exit(fail === 0 ? 0 : 1);
