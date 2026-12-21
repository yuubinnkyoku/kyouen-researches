// crosscheck_counter_logs.js — closed-form chain (predict_m38.js machinery)
// vs published independent direct enumerations:
//   counter_31_60.log  (m=31..54, three-row-q4-template-equation-20261210)
//   counter_77_79.log  (m=77..79, same experiment)
// Fields checked per m: C, fp, T(1,2,2), T(2,1,2), comp0/comp1/comp2 of (2,2,2)
// template channels. All closed forms here are the published ones (kit claims
// 1,4,8,9; amend 62 G2 is NOT needed — the counter does not measure full
// comp3). solutions() range extended to k<=100 so C(m) is exact through
// m=101; surface UMAX=200 covers spans for m<=201.
'use strict';
const fs = require('fs');

// ---- template equation (published, exact enumeration) ----
function solutions(K) {
  const out = [];
  for (let k = 3; k <= K; k++) {
    const umin0 = Math.ceil(Math.sqrt((k * k + 8) / 2));
    const umin = (umin0 + k) % 2 !== 0 ? umin0 + 1 : umin0;
    for (let u = umin; u <= k; u += 2) {
      const a = (k - u) / 2;
      if (a < 0) break;
      const D = 2 * u * u - k * k - 8;
      if (D < 0) continue;
      const w = Math.round(Math.sqrt(D));
      if (w * w !== D) continue;
      if ((k - w) % 2 !== 0) continue;
      const b = (k - w) / 2;
      if (b < 0 || 2 * b > k) continue;
      if (w === 0) continue;
      out.push({ k, a, b, u, w });
    }
  }
  return out;
}
const sols = solutions(100);
const sK = new Map();
for (const s of sols) sK.set(s.k, (sK.get(s.k) || 0) + 1);
function C(m) { let t = 0; for (const [k, n] of sK) if (k <= m - 1) t += n * (m - k); return 2 * t; }

// ---- (1,2,2) surface classes (surface_unify.js, published) ----
const UMAX = 200;
const cls122 = new Map();
for (let u = 1; u <= UMAX; u++) {
  for (let K = 0; K <= 2 * UMAX; K++) {
    if ((K - u) % 2 !== 0) continue;
    const W2 = 2 * u * u - 8 - K * K;
    if (W2 <= 0) continue;
    const W = Math.round(Math.sqrt(W2));
    if (W * W !== W2 || (W - u) % 2 !== 0 || W === 0) continue;
    const Mp = Math.max(K, u, W), Mm = Math.max(-K, u, W);
    const sp = (Mp + Mm) / 2;
    if (!Number.isInteger(sp)) continue;
    cls122.set(sp, (cls122.get(sp) || 0) + (K === 0 ? 1 : 2));
  }
}
function T122(m) { let t = 0; for (const [s, n] of cls122) if (s <= m - 1) t += n * (m - s); return 10 * t; }

// ---- f' surfaces (fprime_enumerate2.js, published) ----
const clsM = new Map();
for (let u = 1; u <= UMAX; u++) {
  for (let K = -2 * UMAX; K <= 2 * UMAX; K++) {
    if (Math.abs(K - u) % 2 !== 0) continue;
    const W2 = 2 * u * u - 8 - K * K;
    if (W2 < 0) continue;
    const W0 = Math.round(Math.sqrt(W2));
    if (W0 * W0 !== W2) continue;
    for (const W of (W0 === 0 ? [0] : [W0, -W0])) {
      if ((W - u) % 2 !== 0) continue;
      if (K === W || K + W === 0) continue;
      const Mp = Math.max(K, W, u), Mm = Math.max(-K, -W, u);
      const sp = (Mp + Mm) / 2;
      if (!Number.isInteger(sp)) continue;
      if (K > W) continue;
      clsM.set(sp, (clsM.get(sp) || 0) + 1);
    }
  }
}
const clsO = new Map();
for (let d = 1; d <= UMAX; d++) {
  for (let u = 1; u <= 2 * UMAX; u++) {
    const D2 = u * u + 8 * d * d + 8;
    const D = Math.round(Math.sqrt(D2));
    if (D * D !== D2) continue;
    for (const Ds of [D, -D]) {
      if ((Ds + u) % 2 !== 0) continue;
      const g = (4 * d - Ds - u) / 2;
      if (!Number.isInteger(g)) continue;
      const span = Math.max(4 * d, g + u) - Math.min(0, g);
      clsO.set(span, (clsO.get(span) || 0) + 1);
    }
  }
}
function fprime(m) {
  let t = 0;
  for (const [s, n] of clsM) if (s <= m - 1) t += n * (m - s);
  for (const [s, n] of clsO) if (s <= m - 1) t += 2 * n * (m - s);
  return t;
}

// ---- load counter logs ----
function loadLog(p) {
  const rows = [];
  for (const line of fs.readFileSync(p, 'utf8').trim().split('\n')) {
    try { rows.push(JSON.parse(line)); } catch { /* skip */ }
  }
  return rows;
}
const BASE = '/home/user/knowledge/kyouen-research/_delta3-m38-v64-lane';
const rows = [...loadLog(BASE + '/runs/counter_31_60.fetched.log'), ...loadLog(BASE + '/runs/counter_77_79.fetched.log')];

let viol = 0, nchk = 0;
console.log('== closed-form chain vs published counter (independent direct enumeration) ==');
console.log('fields: C fp T122 T212 comp0 comp1 comp2  (comp0=196C+2(m-2), comp1=162C+f\', comp2=36C, T212=20C)');
for (const row of rows) {
  const m = row.m;
  const c = C(m), fp = fprime(m), t122 = T122(m), t212 = 20 * c;
  const comp0 = 196 * c + 2 * (m - 2), comp1 = 162 * c + fp, comp2 = 36 * c;
  const id = row.identities;
  const exp = {
    C: id.C, fp: id.fp, T122: id['1,2,2'].t, T212: id['2,1,2'].t,
    comp0: row.profiles['2,2,2'][0], comp1: row.profiles['2,2,2'][1], comp2: row.profiles['2,2,2'][2],
  };
  const got = { C: c, fp, T122: t122, T212: t212, comp0, comp1, comp2 };
  const bad = Object.keys(exp).filter(kk => exp[kk] !== got[kk]);
  nchk += 7;
  if (bad.length) viol++;
  console.log(`m=${m}: ${bad.length === 0 ? 'ALL 7 EXACT' : 'MISMATCH ' + bad.map(kk => kk + ' ' + got[kk] + ' vs ' + exp[kk]).join('; ')}`);
}
console.log(`checked ${nchk} field-comparisons over ${rows.length} m-values, violations=${viol}`);
console.log(viol === 0 ? 'COUNTER-CROSSCHECK ALL PASS' : 'COUNTER-CROSSCHECK FAIL');
process.exit(viol === 0 ? 0 : 1);
