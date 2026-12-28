'use strict';
// TAMPER battery for DEF2-D7 law: mutate the law in many ways and verify
// that the combined census (s=9..30, 28,562 rows) DETECTS every mutation.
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
for (let s = 9; s <= 30; s++) for (const X of partitions(s)) rows.push({ s, arr: X, v: H(s - 2, X, s - 9) });
const parp = s => 2 * (s % 2);
const origLaw = require('./claims_def2d7.js').def2d7claim;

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
  'ones->parp': (s, c) => isOnes(c) ? parp(s) : undefined,
  'ones->1': (s, c) => isOnes(c) ? 1 : undefined,
  'm1_r0->0': (s, c) => isM1(c) && c.r === 0 ? 0 : undefined,
  'm1_r0->parp': (s, c) => isM1(c) && c.r === 0 ? parp(s) : undefined,
  'm1_r1->1': (s, c) => isM1(c) && c.r === 1 ? 1 : undefined,
  'm1_r2->parp': (s, c) => isM1(c) && c.r === 2 ? parp(s) : undefined,
  'm1_m3->parp': (s, c) => isM1(c) && c.r >= 3 && c.Y[0] === 3 ? parp(s) : undefined,
  'm1_else->1': (s, c) => isM1(c) && c.r >= 3 && c.Y[0] !== 3 ? 1 : undefined,
  'p2_j2->parp': (s, c) => isP2(c) && c.Y.length === 2 ? parp(s) : undefined,
  'p2_r012->parp': (s, c) => isP2(c) && c.Y.length >= 3 && c.r <= 2 ? parp(s) : undefined,
  'p2_rge3->1': (s, c) => isP2(c) && c.Y.length >= 3 && c.r >= 3 ? 1 : undefined,
  'p3_r0->parp': (s, c) => isP3(c) && c.r === 0 ? parp(s) : undefined,
  'p3_r0->1': (s, c) => isP3(c) && c.r === 0 ? 1 : undefined,
  'p3_r2->parp': (s, c) => isP3(c) && c.r === 2 ? parp(s) : undefined,
  'p3_else->1': (s, c) => isP3(c) && c.r !== 0 && c.r !== 2 ? 1 : undefined,
  'mu5_r0->parp': (s, c) => isMu5(c) && c.r === 0 ? parp(s) : undefined,
  'mu5_r1->1': (s, c) => isMu5(c) && c.r === 1 ? 1 : undefined,
  'mu5_r2->parp': (s, c) => isMu5(c) && c.r === 2 ? parp(s) : undefined,
  'mu5_rge3->1': (s, c) => isMu5(c) && c.r >= 3 ? 1 : undefined,
  'mu4_r0->parp': (s, c) => isMu4(c) && c.r === 0 ? parp(s) : undefined,
  'mu4_r1->1': (s, c) => isMu4(c) && c.r === 1 ? 1 : undefined,
  'mu4_r2->parp': (s, c) => isMu4(c) && c.r === 2 ? parp(s) : undefined,
  'mu4_rge3->1': (s, c) => isMu4(c) && c.r >= 3 ? 1 : undefined,
  'mu3_r2->parp': (s, c) => isMu3(c) && c.r === 2 ? parp(s) : undefined,
  'mu3_else->1': (s, c) => isMu3(c) && c.r !== 2 ? 1 : undefined,
  'mu2_r1->parp': (s, c) => isMu2(c) && c.r === 1 ? parp(s) : undefined,
  'mu2_r2->parp': (s, c) => isMu2(c) && c.r === 2 ? parp(s) : undefined,
  'mu2_rge3->1': (s, c) => isMu2(c) && c.r >= 3 ? 1 : undefined,
  'mu2_r0_j1_mn3sigodd->0': (s, c) => { if (isMu2(c) && c.r === 0 && jof(c) === 1) { const R = Rof(c); const sig = R.reduce((a,b)=>a+b,0); if (R[R.length-1] === 3 && sig % 2 === 1) return 0; } return undefined; },
  'mu2_r0_j1_else->2': (s, c) => { if (isMu2(c) && c.r === 0 && jof(c) === 1) { const R = Rof(c); const sig = R.reduce((a,b)=>a+b,0); if (!(R[R.length-1] === 3 && sig % 2 === 1)) return 2; } return undefined; },
  'mu2_r0_jge2_33->1': (s, c) => { if (isMu2(c) && c.r === 0 && jof(c) >= 2 && Rof(c).join(',') === '3,3') return 1; return undefined; },
  'mu2_r0_jge2_4->1': (s, c) => { if (isMu2(c) && c.r === 0 && jof(c) >= 2 && Rof(c).join(',') === '4') return 1; return undefined; },
  'mu2_r0_jge2_else->0': (s, c) => { if (isMu2(c) && c.r === 0 && jof(c) >= 2 && Rof(c).join(',') !== '3,3' && Rof(c).join(',') !== '4') return 0; return undefined; },
  'parp->par': (s, c) => parp(s) !== 0 ? (2 - parp(s)) : undefined, // flip 2<->0 where parp!=0... careful: only flips odd s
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
