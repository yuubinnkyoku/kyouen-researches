// kc2_fine_tau.js — fine-label (D/1/2/n x D/1/2/n) enumeration + tau-identity verification.
// Kit: research/experiments/three-row-q4-template-equation-20261210/
// Claim 43 support (amend 61). Refines the coarse (Zc,Sc) classification:
//   z-label: D = (a1=0 AND b1=0), 1 = (a1=0 AND b1>0), 2 = (a1>0 AND b1=0), n = (a1>0 AND b1>0)
//   s-label: D = (a3=s AND b3=s), 1 = (a3=s AND b3<s), 2 = (a3<s AND b3=s), n = (a3<s AND b3<s)
// Coarse pieces recover as Z1 = D + 1, Z2 = 2, nZ = n; S1 = D + 1, S2 = 2, nS = n.
//
// tau (A<->B swap) acts on configs; on fine labels: (g;j,z,s) -> (j;g,zbar,sbar),
//   zbar: 1<->2, D->D, n->n ; sbar: 1<->2, D->D, n->n
// and preserves per-config v112 = val(C1)+val(C2) (common sums {X,Y} preserved, (Z,S) case
// preserved). Hence v112(g;j,z,s) = v112(j;g,zbar,sbar) for ALL s — verified here.
// v102 = val(tA) maps to val(X+Y-2t) — not preserved in general; matches reported.
'use strict';
const fs = require('fs');
const fl = Math.floor;
const SMAX = Number(process.env.SMAX || 150);

// definitional slow enumeration (adapted from kc2_period12_derive.js, fine labels)
function enumSlow(s) {
  const W = (sum) => fl((sum - 1) / 2) - Math.max(0, sum - s) + 1;
  const G = {
    '12': { tA: a => a[1] + a[2], c: a => [a[0] + a[1], a[0] + a[2]], subs: {
      '12': { b: (t, X, Y) => [t, X - t, Y - t], lo: (X, Y) => Math.max(0, Y - s), hi: (X, Y) => fl((X - 1) / 2), ex: (a, t) => t === a[0] },
      '13': { b: (t, X, Y) => [X - t, t, Y - t], lo: (X, Y) => Math.max(fl(X / 2) + 1, Y - s), hi: (X, Y) => Math.min(fl((Y - 1) / 2), X), ex: () => false },
      '23': { b: (t, X, Y) => [X - t, Y - t, t], lo: (X, Y) => Math.max(fl(Y / 2) + 1, Y - s), hi: (X, Y) => Math.min(s, X), ex: (a, t) => t === a[0] },
    }},
    '13': { tA: a => a[0] + a[2], c: a => [a[0] + a[1], a[1] + a[2]], subs: {
      '12': { b: (t, X, Y) => [t, X - t, Y - t], lo: (X, Y) => Math.max(0, Y - s), hi: (X, Y) => fl((X - 1) / 2), ex: () => false },
      '13': { b: (t, X, Y) => [X - t, t, Y - t], lo: (X, Y) => Math.max(fl(X / 2) + 1, Y - s), hi: (X, Y) => Math.min(fl((Y - 1) / 2), X), ex: (a, t) => t === a[1] },
      '23': { b: (t, X, Y) => [X - t, Y - t, t], lo: (X, Y) => Math.max(fl(Y / 2) + 1, Y - s), hi: (X, Y) => Math.min(s, X), ex: (a, t) => t === a[1] },
    }},
    '23': { tA: a => a[0] + a[1], c: a => [a[0] + a[2], a[1] + a[2]], subs: {
      '12': { b: (t, X, Y) => [t, X - t, Y - t], lo: (X, Y) => Math.max(0, Y - s), hi: (X, Y) => fl((X - 1) / 2), ex: () => false },
      '13': { b: (t, X, Y) => [X - t, t, Y - t], lo: (X, Y) => Math.max(fl(X / 2) + 1, Y - s), hi: (X, Y) => Math.min(fl((Y - 1) / 2), X), ex: () => false },
      '23': { b: (t, X, Y) => [X - t, Y - t, t], lo: (X, Y) => Math.max(fl(Y / 2) + 1, Y - s), hi: (X, Y) => Math.min(s, X), ex: (a, t) => t === a[2] },
    }},
  };
  const pieces = {};
  let n102 = 0, n112 = 0;
  for (let a1 = 0; a1 <= s; a1++) for (let a2 = a1 + 1; a2 <= s; a2++) for (let a3 = a2 + 1; a3 <= s; a3++) {
    const a = [a1, a2, a3];
    for (const g in G) {
      const tA = G[g].tA(a); const [C1, C2] = G[g].c(a);
      for (const j in G[g].subs) {
        const sub = G[g].subs[j];
        const lo = sub.lo(C1, C2), hi = sub.hi(C1, C2);
        for (let t = lo; t <= hi; t++) {
          if (sub.ex(a, t)) continue;
          const b = sub.b(t, C1, C2);
          if (!(b[0] >= 0 && b[1] > b[0] && b[2] > b[1] && b[2] <= s)) continue;
          const Z = (a1 === 0 || b[0] === 0), S = (a3 === s || b[2] === s);
          const val = (sum) => (Z && S) ? W(sum) : ((Z && !S) ? ((sum >= s && sum <= 2*s-1) ? 1 : 0) : ((!Z && S) ? ((sum <= s) ? 1 : 0) : ((sum === s) ? 1 : 0)));
          n102 += val(tA); n112 += val(C1) + val(C2);
          // fine labels
          const z = (a1 === 0) ? (b[0] === 0 ? 'D' : '1') : (b[0] === 0 ? '2' : 'n');
          const w = (a3 === s) ? (b[2] === s ? 'D' : '1') : (b[2] === s ? '2' : 'n');
          const k = g + ';' + j + ',' + z + ',' + w;
          const e = pieces[k] || (pieces[k] = { v102: 0, v112: 0 });
          e.v102 += val(tA); e.v112 += val(C1) + val(C2);
        }
      }
    }
  }
  return { n102, n112, pieces };
}

// fast enumeration (adapted from kc2_period12_derive.js enumFast, fine labels)
function enumFast(s) {
  const W = (sum) => fl((sum - 1) / 2) - Math.max(0, sum - s) + 1;
  const c102 = (sum, Z, S) => (Z && S) ? W(sum) : ((Z && !S) ? ((sum >= s && sum <= 2*s-1) ? 1 : 0) : ((!Z && S) ? ((sum <= s) ? 1 : 0) : ((sum === s) ? 1 : 0)));
  const c112 = (C1, C2, Z, S) => c102(C1, Z, S) + c102(C2, Z, S);
  let n102 = 0, n112 = 0;
  const pieces = {};
  const addPiece = (k, v102, v112) => { const e = pieces[k] || (pieces[k] = { v102: 0, v112: 0 }); e.v102 += v102; e.v112 += v112; };
  const SUBS = {
    '12': { lo: (X, Y) => Math.max(0, Y - s), hi: (X, Y) => fl((X - 1) / 2), bp: (X, Y) => [0, Y - s] },
    '13': { lo: (X, Y) => Math.max(fl(X / 2) + 1, Y - s), hi: (X, Y) => Math.min(fl((Y - 1) / 2), X), bp: (X, Y) => [X, Y - s] },
    '23': { lo: (X, Y) => Math.max(fl(Y / 2) + 1, Y - s), hi: (X, Y) => Math.min(s, X), bp: (X, Y) => [X, s] },
  };
  const EX = { '12': { '12': 0, '13': -1, '23': 0 }, '13': { '12': -1, '13': 1, '23': 1 }, '23': { '12': -1, '13': -1, '23': 2 } };
  const GROUPS = { '12': a => [a[1] + a[2], [a[0] + a[1], a[0] + a[2]]], '13': a => [a[0] + a[2], [a[0] + a[1], a[1] + a[2]]], '23': a => [a[0] + a[1], [a[0] + a[2], a[1] + a[2]]] };
  for (let a1 = 0; a1 <= s; a1++) for (let a2 = a1 + 1; a2 <= s; a2++) for (let a3 = a2 + 1; a3 <= s; a3++) {
    const a = [a1, a2, a3];
    for (const g in GROUPS) {
      const [tA, [C1, C2]] = GROUPS[g](a);
      for (const j in SUBS) {
        const sub = SUBS[j];
        const lo = sub.lo(C1, C2), hi = sub.hi(C1, C2);
        if (hi < lo) continue;
        let [bp1, bp3] = sub.bp(C1, C2);
        const cuts = [lo - 1];
        for (const bp of [bp1, bp3]) if (bp >= lo && bp <= hi) { cuts.push(bp - 1, bp); }
        cuts.sort((x, y) => x - y);
        cuts.push(hi);
        const exI = EX[g][j];
        const exVal = exI >= 0 ? a[exI] : -1;
        for (let ci = 0; ci + 1 < cuts.length; ci++) {
          const L = cuts[ci] + 1, R = cuts[ci + 1];
          if (R < L) continue;
          const t0 = L;
          const b1 = (j === '12') ? t0 : C1 - t0;
          const b3 = (j === '12' || j === '13') ? C2 - t0 : t0;
          const Z = (a1 === 0 || b1 === 0), S = (a3 === s || b3 === s);
          let len = R - L + 1;
          if (exVal >= L && exVal <= R) len--;
          if (len <= 0) continue;
          const v102 = len * c102(tA, Z, S);
          const v112 = len * c112(C1, C2, Z, S);
          n102 += v102; n112 += v112;
          // fine labels from the segment representative (constant on the segment)
          const b0 = (j === '12') ? t0 : C1 - t0;
          const b2 = (j === '12' || j === '13') ? C2 - t0 : t0;
          const z = (a1 === 0) ? (b0 === 0 ? 'D' : '1') : (b0 === 0 ? '2' : 'n');
          const w = (a3 === s) ? (b2 === s ? 'D' : '1') : (b2 === s ? '2' : 'n');
          addPiece(g + ';' + j + ',' + z + ',' + w, v102, v112);
        }
      }
    }
  }
  return { n102, n112, pieces };
}

// ================= main =================
console.log('# kc2_fine_tau — SMAX=' + SMAX + ' — ' + new Date().toISOString());
console.log('# claim 43 support: fine-label (D/1/2/n)^2 tau-identity v112, universal-in-s paper theorem');

// [0] fast vs slow, fine labels, s=2..24
let ok = true;
for (let s = 2; s <= 24; s++) {
  const f = enumFast(s), sl = enumSlow(s);
  if (f.n102 !== sl.n102 || f.n112 !== sl.n112) { ok = false; console.log('TOTAL MISMATCH s=' + s); }
  const fk = Object.keys(f.pieces).sort(), sk = Object.keys(sl.pieces).sort();
  if (JSON.stringify(fk) !== JSON.stringify(sk)) { ok = false; console.log('KEYSET MISMATCH s=' + s); }
  for (const k of sk) if (f.pieces[k].v102 !== sl.pieces[k].v102 || f.pieces[k].v112 !== sl.pieces[k].v112) { ok = false; console.log('PIECE MISMATCH ' + k + ' s=' + s); }
}
console.log('[0] fast vs definitional slow, fine labels, s=2..24: ' + (ok ? 'ALL MATCH' : 'FAIL'));

// [1] full fine enumeration s=2..SMAX (fast engine), coarse cross-check vs claim-41 cache
const cache = JSON.parse(fs.readFileSync(__dirname + '/kc2_data_150.json', 'utf8'));
const fine = [];
for (let s = 2; s <= SMAX; s++) fine.push(enumFast(s));
let okc = true;
for (let s = 2; s <= SMAX; s++) {
  const rec = cache[s - 2];
  const coarse = {};
  for (const k in fine[s - 2].pieces) {
    const m = /^(\d\d);(\d\d),(.),(.)$/.exec(k);
    const zc = (m[3] === 'D' || m[3] === '1') ? 'Z1' : (m[3] === '2' ? 'Z2' : 'nZ');
    const sc = (m[4] === 'D' || m[4] === '1') ? 'S1' : (m[4] === '2' ? 'S2' : 'nS');
    const ck = m[1] + ';' + m[2] + ',' + zc + ',' + sc;
    const e = coarse[ck] || (coarse[ck] = { v102: 0, v112: 0 });
    e.v102 += fine[s - 2].pieces[k].v102; e.v112 += fine[s - 2].pieces[k].v112;
  }
  for (const k in rec.pieces) {
    const c = coarse[k] || { v102: 0, v112: 0 };
    if (c.v102 !== rec.pieces[k].v102 || c.v112 !== rec.pieces[k].v112) { okc = false; console.log('COARSE CROSSCHECK MISMATCH ' + k + ' s=' + s); }
  }
  for (const k in coarse) if (!rec.pieces[k]) { okc = false; console.log('COARSE EXTRA LABEL ' + k + ' s=' + s); }
}
console.log('[1] fine->coarse == claim-41 cache, s=2..' + SMAX + ': ' + (okc ? 'ALL MATCH' : 'FAIL'));

// [2] tau-identity at fine level: v112(g;j,z,w) == v112(j;g,zbar,wbar)
const zb = z => z === '1' ? '2' : (z === '2' ? '1' : z);
const allFine = new Set();
for (const f of fine) for (const k in f.pieces) allFine.add(k);
const fineLabels = [...allFine].sort();
console.log('[2] fine labels: ' + fineLabels.length);
let ok2 = true, tests = 0, missing = [], v102full = [];
for (const lab of fineLabels) {
  const m = /^(\d\d);(\d\d),(.),(.)$/.exec(lab);
  const t = m[2] + ';' + m[1] + ',' + zb(m[3]) + ',' + zb(m[4]);
  if (!allFine.has(t)) { missing.push(lab + ' -> ' + t); continue; }
  let same102 = true;
  for (let s = 2; s <= SMAX; s++) {
    const a = fine[s - 2].pieces[lab] || { v102: 0, v112: 0 };
    const b = fine[s - 2].pieces[t] || { v102: 0, v112: 0 };
    tests++;
    if (a.v112 !== b.v112) { ok2 = false; console.log('TAU v112 MISMATCH ' + lab + ' s=' + s + ' ' + a.v112 + ' vs ' + b.v112); }
    if (a.v102 !== b.v102) same102 = false;
  }
  if (same102) v102full.push(lab + ' <-> ' + t);
}
console.log('[2] tau fine v112 identity (' + tests + ' label-pair-s tests): ' + (ok2 ? 'ALL MATCH' : 'FAIL'));
console.log('[2] tau-images missing (empty strata): ' + missing.length + (missing.length ? ' ' + missing.join(' ') : ''));
console.log('[2] tau-full pairs (v102 ALSO equal): ' + v102full.length);
for (const p of v102full) console.log('    FULL ' + p);

// [3] fine value-classes (both components) — the finest full-vector collapse
const sig = (lab) => {
  const parts = [];
  for (let s = 2; s <= SMAX; s++) { const p = fine[s - 2].pieces[lab]; parts.push(p ? p.v102 + ',' + p.v112 : '0,0'); }
  return parts.join(';');
};
const bySig = new Map();
for (const lab of fineLabels) { const g = sig(lab); if (!bySig.has(g)) bySig.set(g, []); bySig.get(g).push(lab); }
const vClasses = [...bySig.values()].map(v => v.slice().sort()).sort((a, b) => (a[0] < b[0] ? -1 : 1));
console.log('[3] fine value-classes (full-vector, s=2..' + SMAX + '): ' + vClasses.length);
for (const c of vClasses) console.log('    CLASS ' + c.join(' == '));
console.log('# done');
