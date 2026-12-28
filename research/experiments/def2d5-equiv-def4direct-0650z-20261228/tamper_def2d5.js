'use strict';
// TAMPER battery for DEF2-D5 law: mutate the law and verify the census
// (s=7..30, 28,619 rows) DETECTS every mutation. In-process regeneration.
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
for (let s = 7; s <= 30; s++) for (const X of partitions(s)) rows.push({ s, arr: X, v: H(s - 2, X, s - 7) });
const parp = s => 2 * (s % 2);
const origLaw = require('./claims_def2d5.js').def2d5claim;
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
const isMu3p = c => c.Y.length >= 2 && c.mu >= 3 && !isP3(c);
const isMu2 = c => c.Y.length >= 2 && c.mu === 2 && !c.Y.every(y => y === 2);
const jof = c => c.Y.filter(y => y === 2).length;
const mutations = {
  'ones->0': (s, c) => isOnes(c) ? 0 : undefined,
  'ones->2': (s, c) => isOnes(c) ? 2 : undefined,
  'ones->parp': (s, c) => isOnes(c) ? parp(s) : undefined,
  'm1_r1->1': (s, c) => isM1(c) && c.r === 1 ? 1 : undefined,
  'm1_r1->parp': (s, c) => isM1(c) && c.r === 1 ? parp(s) : undefined,
  'm1_m3->1': (s, c) => isM1(c) && c.Y[0] === 3 ? 1 : undefined,
  'm1_m3->0': (s, c) => isM1(c) && c.Y[0] === 3 ? 0 : undefined,
  'm1_else->0': (s, c) => isM1(c) && !(c.r === 1) && c.Y[0] !== 3 ? 0 : undefined,
  'm1_else->parp': (s, c) => isM1(c) && !(c.r === 1) && c.Y[0] !== 3 ? parp(s) : undefined,
  'p2_j2->1': (s, c) => isP2(c) && jof(c) === 2 ? 1 : undefined,
  'p2_j2->0': (s, c) => isP2(c) && jof(c) === 2 ? 0 : undefined,
  'p2_rle1->1': (s, c) => isP2(c) && jof(c) >= 3 && c.r <= 1 ? 1 : undefined,
  'p2_rle1->0': (s, c) => isP2(c) && jof(c) >= 3 && c.r <= 1 ? 0 : undefined,
  'p2_else->0': (s, c) => isP2(c) && jof(c) >= 3 && c.r >= 2 ? 0 : undefined,
  'p2_else->parp': (s, c) => isP2(c) && jof(c) >= 3 && c.r >= 2 ? parp(s) : undefined,
  'p3_r1->1': (s, c) => isP3(c) && c.r === 1 ? 1 : undefined,
  'p3_r1->parp': (s, c) => isP3(c) && c.r === 1 ? parp(s) : undefined,
  'p3_else->0': (s, c) => isP3(c) && c.r !== 1 ? 0 : undefined,
  'p3_else->parp': (s, c) => isP3(c) && c.r !== 1 ? parp(s) : undefined,
  'mu3p_r1->1': (s, c) => isMu3p(c) && c.r === 1 ? 1 : undefined,
  'mu3p_r1->parp': (s, c) => isMu3p(c) && c.r === 1 ? parp(s) : undefined,
  'mu3p_else->0': (s, c) => isMu3p(c) && c.r !== 1 ? 0 : undefined,
  'mu3p_else->parp': (s, c) => isMu3p(c) && c.r !== 1 ? parp(s) : undefined,
  'mu2_rle1->1': (s, c) => isMu2(c) && c.r <= 1 ? 1 : undefined,
  'mu2_rle1->0': (s, c) => isMu2(c) && c.r <= 1 ? 0 : undefined,
  'mu2_rge2->0': (s, c) => isMu2(c) && c.r >= 2 ? 0 : undefined,
  'mu2_rge2->parp': (s, c) => isMu2(c) && c.r >= 2 ? parp(s) : undefined,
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
console.log('TAMPER DEF2-D5: ' + pass + '/' + (pass + fail) + ' detected');
process.exit(fail === 0 ? 0 : 1);
