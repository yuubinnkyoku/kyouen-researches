'use strict';
// TAMPER battery for DEF3-D6 law: mutate the law and verify the census
// (s=9..30, 28,562 rows) DETECTS every mutation. In-process regeneration.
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
for (let s = 9; s <= 30; s++) for (const X of partitions(s)) rows.push({ s, arr: X, v: H(s - 3, X, s - 9) });
const par = s => 2 * (1 - (s % 2));
const origLaw = require('./claims_def3d6.js').def3d6claim;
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
const isP3 = c => c.Y.length >= 2 && c.mu === 3; // p3 and mu3 unified in the law
const isMu5 = c => c.Y.length >= 2 && c.mu >= 5;
const isMu4 = c => c.Y.length >= 2 && c.mu === 4;
const isMu2 = c => c.Y.length >= 2 && c.mu === 2 && !c.Y.every(y => y === 2);
const jof = c => c.Y.filter(y => y === 2).length;
const Rof = c => c.Y.filter(y => y !== 2);
const mutations = {
  'ones->0': (s, c) => isOnes(c) ? 0 : undefined,
  'ones->1': (s, c) => isOnes(c) ? 1 : undefined,
  'ones->parp': (s, c) => isOnes(c) ? 2 * (s % 2) : undefined,
  'm1_m2->par': (s, c) => isM1(c) && c.Y[0] === 2 ? par(s) : undefined,
  'm1_m2->1': (s, c) => isM1(c) && c.Y[0] === 2 ? 1 : undefined,
  'm1_r1->0': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 1 ? 0 : undefined,
  'm1_r1->par': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 1 ? par(s) : undefined,
  'm1_r2->par': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 2 ? par(s) : undefined,
  'm1_r0->par': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 0 ? par(s) : undefined,
  'm1_r0->1': (s, c) => isM1(c) && c.Y[0] !== 2 && c.r === 0 ? 1 : undefined,
  'p2_r2->par': (s, c) => isP2(c) && c.r === 2 ? par(s) : undefined,
  'p2_r2->1': (s, c) => isP2(c) && c.r === 2 ? 1 : undefined,
  'p2_else->0': (s, c) => isP2(c) && c.r !== 2 ? 0 : undefined,
  'p3_r1->0': (s, c) => isP3(c) && c.r === 1 ? 0 : undefined,
  'p3_r1->par': (s, c) => isP3(c) && c.r === 1 ? par(s) : undefined,
  'p3_r2->par': (s, c) => isP3(c) && c.r === 2 ? par(s) : undefined,
  'p3_r0->0': (s, c) => isP3(c) && c.r === 0 ? 0 : undefined,
  'p3_else->1': (s, c) => isP3(c) && c.r >= 3 ? 1 : undefined,
  'mu5_r0->par': (s, c) => isMu5(c) && c.r === 0 ? par(s) : undefined,
  'mu5_r0->1': (s, c) => isMu5(c) && c.r === 0 ? 1 : undefined,
  'mu5_r1->0': (s, c) => isMu5(c) && c.r === 1 ? 0 : undefined,
  'mu4_r0->par': (s, c) => isMu4(c) && c.r === 0 ? par(s) : undefined,
  'mu4_r2->par': (s, c) => isMu4(c) && c.r === 2 ? par(s) : undefined,
  'mu2_r0_j1->0': (s, c) => isMu2(c) && c.r === 0 && jof(c) === 1 ? 0 : undefined,
  'mu2_r0_j1->par': (s, c) => isMu2(c) && c.r === 0 && jof(c) === 1 ? par(s) : undefined,
  'mu2_r0_R3->0': (s, c) => isMu2(c) && c.r === 0 && jof(c) >= 2 && Rof(c).length === 1 && Rof(c)[0] === 3 ? 0 : undefined,
  'mu2_r0_R3->par': (s, c) => isMu2(c) && c.r === 0 && jof(c) >= 2 && Rof(c).length === 1 && Rof(c)[0] === 3 ? par(s) : undefined,
  'mu2_r0_else->1': (s, c) => isMu2(c) && c.r === 0 && jof(c) >= 2 && !(Rof(c).length === 1 && Rof(c)[0] === 3) ? 1 : undefined,
  'mu2_r1->0': (s, c) => isMu2(c) && c.r === 1 ? 0 : undefined,
  'mu2_r1->1': (s, c) => isMu2(c) && c.r === 1 ? 1 : undefined,
  'mu2_r2->par': (s, c) => isMu2(c) && c.r === 2 ? par(s) : undefined,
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
console.log('TAMPER DEF3-D6: ' + pass + '/' + (pass + fail) + ' detected');
process.exit(fail === 0 ? 0 : 1);
