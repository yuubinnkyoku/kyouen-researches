'use strict';
// Derive merged mu2 (r in {0,1,2}) table for S10. P? (s=11-only, ambiguous) is treated
// as compatible with CONST when values match. Output: full decision table.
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
const out = [];
for (const [key, byR] of slots) {
  const [sig, j, mn] = key.split('|').map(Number);
  for (const [r, byRk] of byR) {
    // per-rk decision: 'P', 'C<v>', 'P?(v)' (ambiguous, k=1-only), 'CONFLICT'
    const rkDec = [];
    for (const [rk, recs] of byRk) {
      let dec = null;
      for (const rec of recs) {
        if (rec.v2 !== null && rec.v3 !== null) {
          if (rec.v2 === rec.v3) dec = { t: 'C', v: rec.v2 };
          else if (rec.v2 === parp(rec.s) && rec.v3 === par(rec.s)) dec = { t: 'P' };
          else dec = { t: 'X', v: `s=${rec.s} v2=${rec.v2} v3=${rec.v3}` };
          break;
        }
      }
      if (!dec) for (const rec of recs) {
        if (rec.v1 !== null && rec.v2 !== null) {
          if (rec.v1 === rec.v2) dec = { t: 'C', v: rec.v1 };
          else if (rec.v1 === par(rec.s) && rec.v2 === parp(rec.s)) dec = { t: 'P' };
          else dec = { t: 'X', v: `s=${rec.s} v1=${rec.v1} v2=${rec.v2}` };
          break;
        }
      }
      if (!dec) { const rec = recs[0]; dec = rec.v1 === par(rec.s) ? { t: 'Q', v: rec.v1 } : { t: 'C', v: rec.v1 }; }
      rkDec.push({ rk, dec });
    }
    // unify: candidates P and C v; Q(v) compatible with both P and C v (v = par(11)=0 always here)
    const hasP = rkDec.some(d => d.dec.t === 'P');
    const hasX = rkDec.some(d => d.dec.t === 'X');
    const cvals = new Set(rkDec.filter(d => d.dec.t === 'C').map(d => d.dec.v));
    const qvals = new Set(rkDec.filter(d => d.dec.t === 'Q').map(d => d.dec.v));
    let decision, exceptions = [];
    if (hasX) { decision = 'CONFLICT'; exceptions = rkDec.filter(d => d.dec.t === 'X').map(d => `${d.rk}:${d.dec.v}`); }
    else if (hasP && cvals.size === 0) decision = 'P';
    else if (hasP && cvals.size === 1) {
      const c = [...cvals][0];
      // Q compatible with c?
      if (qvals.size <= 1 && (qvals.size === 0 || [...qvals][0] === c)) {
        decision = 'P-default'; exceptions = rkDec.filter(d => d.dec.t === 'C').map(d => `${d.rk}:C${d.dec.v}`);
      } else { decision = 'CONFLICT-Q'; exceptions = rkDec.map(d => `${d.rk}:${d.dec.t}${d.dec.v ?? ''}`); }
    }
    else if (!hasP && cvals.size === 1) decision = 'C' + [...cvals][0];
    else if (!hasP && cvals.size === 0) decision = 'Q-only'; // all Q
    else { decision = 'CONFLICT-multi'; exceptions = rkDec.map(d => `${d.rk}:${d.dec.t}${d.dec.v ?? ''}`).slice(0, 10); }
    out.push({ r, sig, j, mn, decision, exceptions, nrk: rkDec.length });
  }
}
out.sort((a, b) => a.r - b.r || a.sig - b.sig || a.j - b.j || a.mn - b.mn);
for (const t of out) {
  console.log(`r=${t.r} sig=${t.sig} j=${t.j} mn=${t.mn}: ${t.decision}${t.exceptions.length ? ' EXC[' + t.exceptions.join(' ') + ']' : ''} (nrk=${t.nrk})`);
}
