'use strict';
// Derive merged mu2 r in {0,1,2} table for S10 from engine at kappa=1,2,3.
// P-normalized: norm_k = 'P' if v == P_k(s) else constant v. Slot = (sig,j,mn,r).
const { H } = require('./engine.js');
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const par = (s) => (s % 2 === 0 ? 2 : 0);
const parp = (s) => 2 * (s % 2);
const P = [null, par, parp, par];
// slots: key (sig,j,mn) -> r -> list of {rk, s, norms: {k: norm}}
const slots = new Map();
for (let s = 11; s <= 28; s++) {
  for (const X of partitions(s)) {
    const r = X.filter(x => x === 1).length;
    if (r > 2) continue;
    const Y = X.filter(x => x !== 1);
    if (Y.length <= 1) continue;
    if (Y.every(y => y === 2)) continue;
    if (Y[Y.length - 1] !== 2) continue;
    const R = Y.filter(y => y !== 2);
    const j = Y.length - R.length;
    const sig = R.reduce((a, b) => a + b, 0) % 2;
    const mn = R[R.length - 1];
    const rk = R.join(',');
    const key = `${sig}|${j}|${mn}`;
    if (!slots.has(key)) slots.set(key, new Map());
    const slot = slots.get(key);
    if (!slot.has(r)) slot.set(r, []);
    const norms = {};
    for (const k of [1, 2, 3]) {
      if (s < 10 + k) continue;
      const v = H(s - k, X, s - k - 10);
      norms[k] = (v === P[k](s)) ? 'P' : v;
    }
    slot.get(r).push({ rk, s, norms });
  }
}
let clean = 0, dirty = 0;
const report = [];
for (const [key, slot] of slots) {
  for (const [r, entries] of slot) {
    // per-r: collect normalized value sets per kappa
    const perK = {};
    for (const e of entries) for (const k of Object.keys(e.norms)) {
      if (!perK[k]) perK[k] = new Map();
      const nm = e.norms[k];
      if (!perK[k].has(nm)) perK[k].set(nm, []);
      perK[k].get(nm).push(e);
    }
    // merged decision: intersect across kappas
    // candidate values: for each kappa, set of norms. Decision valid if some value in intersection.
    const kappas = Object.keys(perK).map(Number);
    let sets = kappas.map(k => new Set(perK[k].keys()));
    let inter = sets.length ? [...sets[0]].filter(v => sets.every(st => st.has(v))) : [];
    if (inter.length === 1) {
      clean++;
      report.push(`OK slot(${key}) r=${r}: ${inter[0] === 'P' ? 'P(s)' : 'CONST ' + inter[0]}`);
    } else if (inter.length === 0) {
      dirty++;
      const detail = kappas.map(k => `k${k}:{${[...perK[k].keys()].join(',')}}`).join(' ');
      const exs = entries.slice(0, 4).map(e => `rk=${e.rk} s=${e.s} {${Object.entries(e.norms).map(([k, v]) => k + ':' + v).join(',')}}`).join(' | ');
      report.push(`DIRTY slot(${key}) r=${r}: ${detail} || ${exs}`);
    } else {
      dirty++;
      report.push(`AMBIG slot(${key}) r=${r}: inter={${inter.join(',')}}`);
    }
  }
}
console.log(report.sort().join('\n'));
console.log(`\nclean=${clean} dirty=${dirty}`);
