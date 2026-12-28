'use strict';
// Derive the merged mu2 (r in {0,1,2}) table for S10.
// For each slot (sig,j,mn,r): use engine values at k=2 and k=3 (shared families s>=13),
// k=1+k=2 for s=12, k=1 alone for s=11. Decide P / CONST / per-rk split.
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
// slot key -> r -> rk -> list of {s, v1,v2,v3}
const slots = new Map();
for (let s = 11; s <= 27; s++) {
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
    if (!slots.get(key).has(r)) slots.get(key).set(r, new Map());
    const byRk = slots.get(key).get(r);
    if (!byRk.has(rk)) byRk.set(rk, []);
    byRk.get(rk).push({
      s,
      v1: s >= 11 ? H(s - 1, X, s - 11) : null,
      v2: s >= 12 ? H(s - 2, X, s - 12) : null,
      v3: s >= 13 ? H(s - 3, X, s - 13) : null,
    });
  }
}
// Decide per (slot, r): gather evidence
const table = []; // {sig,j,mn,r, decision, value, exceptions: [{rk, decision, value}], conflict}
for (const [key, byR] of slots) {
  const [sig, j, mn] = key.split('|').map(Number);
  for (const [r, byRk] of byR) {
    // first: decide per rk
    const rkDecisions = [];
    for (const [rk, recs] of byRk) {
      let dec = null;
      for (const rec of recs) {
        if (rec.v2 !== null && rec.v3 !== null) {
          if (rec.v2 === rec.v3) dec = { t: 'CONST', v: rec.v2 };
          else if (rec.v2 === parp(rec.s) && rec.v3 === par(rec.s)) dec = { t: 'P' };
          else dec = { t: 'CONFLICT', v: `s=${rec.s} v2=${rec.v2} v3=${rec.v3}` };
          break;
        }
      }
      if (!dec) for (const rec of recs) {
        if (rec.v1 !== null && rec.v2 !== null) {
          if (rec.v1 === rec.v2) dec = { t: 'CONST', v: rec.v1 };
          else if (rec.v1 === par(rec.s) && rec.v2 === parp(rec.s)) dec = { t: 'P' };
          else dec = { t: 'CONFLICT', v: `s=${rec.s} v1=${rec.v1} v2=${rec.v2}` };
          break;
        }
      }
      if (!dec) { const rec = recs[0]; dec = { t: rec.v1 === par(rec.s) ? 'P?' : 'CONST', v: rec.v1 }; }
      rkDecisions.push({ rk, dec, n: recs.length });
    }
    // try to unify across rks
    const types = new Set(rkDecisions.map(d => d.dec.t === 'P' ? 'P' : d.dec.t === 'P?' ? 'P?' : d.dec.t === 'CONST' ? 'C' + d.dec.v : d.dec.t));
    // unify P and P? (P? only from s=11-only)
    const norm = (t) => t === 'P?' ? 'P' : t;
    const ntypes = new Set(rkDecisions.map(d => norm(d.dec.t === 'CONST' ? 'C' + d.dec.v : d.dec.t === 'P' ? 'P' : d.dec.t)));
    if (ntypes.size === 1) {
      const t = [...ntypes][0];
      table.push({ sig, j, mn, r, decision: t.startsWith('C') ? `CONST ${t.slice(1)}` : 'P', exceptions: [] });
    } else {
      table.push({ sig, j, mn, r, decision: 'MIXED', exceptions: rkDecisions.map(d => ({ rk: d.rk, t: d.dec.t === 'CONST' ? 'C' + d.dec.v : d.dec.t, n: d.n })) });
    }
  }
}
// print sorted
table.sort((a, b) => a.r - b.r || a.sig - b.sig || a.j - b.j || a.mn - b.mn);
for (const t of table) {
  if (t.decision === 'MIXED') {
    console.log(`r=${t.r} sig=${t.sig} j=${t.j} mn=${t.mn}: MIXED ${t.exceptions.map(e => `${e.rk}:${e.t}`).join(' ')}`);
  } else {
    console.log(`r=${t.r} sig=${t.sig} j=${t.j} mn=${t.mn}: ${t.decision}`);
  }
}
