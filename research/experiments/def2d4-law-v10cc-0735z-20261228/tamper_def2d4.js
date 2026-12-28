'use strict';
// TAMPER battery for DEF2-D4 law: mutate the law and verify the census
// (s=6..30, 28,610 rows) DETECTS every mutation. In-process regeneration.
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
for (let s = 6; s <= 30; s++) for (const X of partitions(s)) rows.push({ s, arr: X, v: H(s - 2, X, s - 6) });
const parp = s => 2 * (s % 2);
const origLaw = require('./claims_def2d4.js').def2d4claim;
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
const isMu3p = c => c.Y.length >= 2 && c.mu >= 3; // p3 / mu3 / mu4 / mu5 unified in the law
const isMu2 = c => c.Y.length >= 2 && c.mu === 2 && !c.Y.every(y => y === 2);
const mutations = {
  'ones->0': (s, c) => isOnes(c) ? 0 : undefined,
  'ones->1': (s, c) => isOnes(c) ? 1 : undefined,
  'ones->par': (s, c) => isOnes(c) ? 2 * (1 - (s % 2)) : undefined,
  'm1_m2->parp': (s, c) => isM1(c) && c.Y[0] === 2 ? parp(s) : undefined,
  'm1_m2->0': (s, c) => isM1(c) && c.Y[0] === 2 ? 0 : undefined,
  'm1_r0->parp': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 0 ? parp(s) : undefined,
  'm1_r0->1': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 0 ? 1 : undefined,
  'm1_r1->0': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 1 ? 0 : undefined,
  'm1_r1->parp': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 1 ? parp(s) : undefined,
  'm1_r2->0': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 2 ? 0 : undefined,
  'm1_r2->1': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 2 ? 1 : undefined,
  'p2_r1->parp': (s, c) => isP2(c) && c.r === 1 ? parp(s) : undefined,
  'p2_r1->0': (s, c) => isP2(c) && c.r === 1 ? 0 : undefined,
  'p2_else->0': (s, c) => isP2(c) && c.r !== 1 ? 0 : undefined,
  'p2_else->1': (s, c) => isP2(c) && c.r !== 1 ? 1 : undefined,
  'mu3p_r0->parp': (s, c) => isMu3p(c) && c.r === 0 ? parp(s) : undefined,
  'mu3p_r0->1': (s, c) => isMu3p(c) && c.r === 0 ? 1 : undefined,
  'mu3p_r1->0': (s, c) => isMu3p(c) && c.r === 1 ? 0 : undefined,
  'mu3p_r1->parp': (s, c) => isMu3p(c) && c.r === 1 ? parp(s) : undefined,
  'mu3p_r2->0': (s, c) => isMu3p(c) && c.r === 2 ? 0 : undefined,
  'mu3p_r2->1': (s, c) => isMu3p(c) && c.r === 2 ? 1 : undefined,
  'mu2_r0->0': (s, c) => isMu2(c) && c.r === 0 ? 0 : undefined,
  'mu2_r0->1': (s, c) => isMu2(c) && c.r === 0 ? 1 : undefined,
  'mu2_r1->0': (s, c) => isMu2(c) && c.r === 1 ? 0 : undefined,
  'mu2_r1->parp': (s, c) => isMu2(c) && c.r === 1 ? parp(s) : undefined,
  'mu2_r2->0': (s, c) => isMu2(c) && c.r === 2 ? 0 : undefined,
  'mu2_r2->1': (s, c) => isMu2(c) && c.r === 2 ? 1 : undefined,
  'parp->par': (s, c) => parp(s) !== 0 ? (2 - parp(s)) : undefined,
};
let pass = 0, fail = 0;
for (const [name, mod] of Object.entries(mutations)) {
  const law = lawFactory(mod);
  let bad = 0;
  for (const { s, arr, v } of rows) if (law(s, arr) !== v) bad++;
  if (bad > 0) { pass++; console.log('DETECTED  ' + name + '  bad=' + bad); }
  else { fail++; console.log('MISSED   ' + name); }
}
console.log('TAMPER DEF2-D4: ' + pass + '/' + (pass + fail) + ' detected');
process.exit(fail === 0 ? 0 : 1);
