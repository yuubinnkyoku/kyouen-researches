#!/usr/bin/env node
// k3d_analysis.js — structure analysis of the K3-RED inequality (k=3 type d classes).
//
// Target inequality (K3318 K3-RED / Lemma CD for the k=3 family):
//   U_full <= 2*max(X, Y1+Y2) - 6      (point coordinates)
// with U_full = max(x+y) - min(x-y), X = range(x), Y1 >= Y2 the two largest y.
// Equivalently D = 2*max(X, Y1+Y2) - U_full >= 6.
//
// Exact identity (proved in session, holds for any argmax p of (x+y) and
// argmin q of (x-y)):
//   D = 2*max(D_y, D_x + z) - z
// where  D_x = X - (x_p - x_q) >= 0        (0 iff p,q are the x-extremes)
//        D_y = (Y1+Y2) - (y_p+y_q) >= 0    (0 iff {y_p,y_q} are the top-2 y)
//        z   = (x_p-y_p) - (x_q+y_q) = a_p - b_q  (even integer)
// This script measures the joint distribution of (z, D_x, D_y) over ALL
// k=3 type d classes in the band, dumps near-tight classes (D <= 10) with
// full geometry, and checks the identity E-D: D == 2*max(D_y,D_x+z)-z.
// Also runs an optional "compatible triples" mode (drop the exactly-3
// condition: any 3 residue-compatible upper reps) to see whether the
// inequality needs k=3-ness.
// Deterministic. Usage: node k3d_analysis.js odd|even [triples]
'use strict';
const fs = require('fs');

const MMAX = parseInt(process.env.MMAX || '4000000', 10);
const Q0MAX = parseInt(process.env.Q0MAX || '49', 10);
const MODE = process.argv[2] || 'odd';
const TRIPLES = process.argv[3] === 'triples';
const OUT = __dirname + '/../outputs';

function gcd3(a, b, c) {
  function g(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
  return g(g(a, b), c);
}
function buildBuckets(mmax) {
  const xs = [], ys = [], ss = [];
  const ymax = Math.floor(Math.sqrt(mmax));
  for (let x = 0; x <= ymax; x++) {
    const x2 = x * x;
    for (let y = x; y <= ymax; y++) {
      const s = x2 + y * y;
      if (s > mmax) break;
      xs.push(x); ys.push(y); ss.push(s);
    }
  }
  const N = ss.length;
  const cnt = new Int32Array(mmax + 1);
  for (let i = 0; i < N; i++) cnt[ss[i]]++;
  const start = new Int32Array(mmax + 2);
  for (let s = 0; s <= mmax; s++) start[s + 1] = start[s] + cnt[s];
  const pos = start.slice(0, mmax + 1);
  const bx = new Int32Array(N), by = new Int32Array(N);
  for (let i = 0; i < N; i++) { const s = ss[i]; const p = pos[s]++; bx[p] = xs[i]; by[p] = ys[i]; }
  return { start, bx, by, mmax };
}
function repsOf(B, M) {
  const out = [];
  for (let i = B.start[M]; i < B.start[M + 1]; i++) {
    const x = B.bx[i], y = B.by[i];
    if (x === 0) { out.push([0, y], [0, -y], [y, 0], [-y, 0]); }
    else if (y === 0) { out.push([x, 0], [-x, 0], [0, x], [0, -x]); }
    else if (x === y) { out.push([x, x], [x, -x], [-x, x], [-x, -x]); }
    else { out.push([x, y], [x, -y], [-x, y], [-x, -y], [y, x], [y, -x], [-y, x], [-y, -x]); }
  }
  return out;
}
// k=3 type d classes: for each odd q0 and residue rho with rho_y==0,
// the class points are reps (R,S) with R=rho_x, S=rho_y (mod q0),
// mapped to ((R+w0x)/q0, S/q0), w0x=(q0-rho_x)%q0. k=3 means exactly
// 3 reps with S>0 in the class (6 points total incl. mirrors).
function k3Classes(B, M) {
  const reps = repsOf(B, M);
  const upper = reps.filter(r => r[1] > 0);
  if (upper.length < 3) return [];
  const res = [];
  for (let q0 = 3; q0 <= Q0MAX; q0 += 2) {
    // group upper reps by (R mod q0, S mod q0)
    const map = new Map();
    for (const r of upper) {
      const kx = ((r[0] % q0) + q0) % q0, ky = ((r[1] % q0) + q0) % q0;
      const key = kx * 1000 + ky;
      if (!map.has(key)) map.set(key, []);
      map.get(key).push(r);
    }
    for (const [key, rs] of map) {
      const kx = Math.floor(key / 1000), ky = key % 1000;
      if (ky !== 0) continue;                       // type d: w0y=0 <=> rho_y=0
      if (gcd3(kx, ky, q0) !== 1) continue;          // primitive
      if (rs.length !== 3) continue;                 // k=3
      const w0x = (q0 - kx) % q0;
      const pts = rs.map(r => [(r[0] + w0x) / q0, r[1] / q0]);
      res.push({ M, q0, w0x, rho: [kx, ky], pts });
    }
  }
  return res;
}
// All residue-compatible triples (no exactly-3 requirement): any 3 upper
// reps sharing (R mod q0, 0) with gcd(rho_x,q0)=1, q0 odd >= 3.
function compatibleTriples(B, M) {
  const reps = repsOf(B, M);
  const upper = reps.filter(r => r[1] > 0);
  if (upper.length < 3) return [];
  const res = [];
  for (let q0 = 3; q0 <= Q0MAX; q0 += 2) {
    const map = new Map();
    for (const r of upper) {
      const kx = ((r[0] % q0) + q0) % q0, ky = ((r[1] % q0) + q0) % q0;
      if (ky !== 0) continue;
      if (gcd3(kx, 0, q0) !== 1) continue;
      const key = kx;
      if (!map.has(key)) map.set(key, []);
      map.get(key).push(r);
    }
    for (const [kx, rs] of map) {
      if (rs.length < 3) continue;
      const w0x = (q0 - kx) % q0;
      const pts = rs.map(r => [(r[0] + w0x) / q0, r[1] / q0]);
      // each combination of 3 (sorted by R for determinism)
      for (let i = 0; i < rs.length; i++)
        for (let j = i + 1; j < rs.length; j++)
          for (let k = j + 1; k < rs.length; k++) {
            const sel = [rs[i], rs[j], rs[k]].sort((a, b) => a[0] - b[0] || a[1] - b[1]);
            const p3 = sel.map(r => [(r[0] + w0x) / q0, r[1] / q0]);
            res.push({ M, q0, w0x, rho: [kx, 0], pts: p3, upperCount: rs.length });
          }
    }
  }
  return res;
}
function analyze(pts) {
  // pts: 3 points [x,y], y>0, integer
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const Y1 = ysort[0], Y2 = ysort[1];
  const T = Y1 + Y2;
  const S = Math.max(X, T);
  const b = xs.map((x, i) => x + ys[i]);
  const a = xs.map((x, i) => x - ys[i]);
  const Ufull = Math.max(...b) - Math.min(...a);
  const D = 2 * S - Ufull;
  // p = argmax b, q = argmin a (deterministic tie-break: first)
  let pi = 0; for (let i = 1; i < 3; i++) if (b[i] > b[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (a[i] < a[qi]) qi = i;
  const Dx = X - (xs[pi] - xs[qi]);
  const Dy = T - (ys[pi] + ys[qi]);
  const z = a[pi] - b[qi];
  const Dpred = 2 * Math.max(Dy, Dx + z) - z;
  return { X, Y1, Y2, T, S, Ufull, D, pi, qi, Dx, Dy, z, Dpred, a, b };
}
function main() {
  const t0 = Date.now();
  const B = buildBuckets(MMAX);
  let nclass = 0, idfail = 0, dviol = 0, mind = Infinity;
  const zdist = new Map();     // z -> count
  const zDdist = new Map();    // "z,Dx,Dy" -> count
  // global sharp-boundary aggregates (over ALL classes, not just near):
  //  per z: min Dy among Dx==0, min Dx among Dy==0, min Dy among Dx<=1
  const bDy0 = new Map(), bDx0 = new Map(), bDy1 = new Map();
  const near = [];             // D <= 10
  const dviolList = [];
  for (let M = MODE === 'odd' ? 5 : 2; M <= MMAX; M += (MODE === 'odd' ? 4 : 2)) {
    const list = TRIPLES ? compatibleTriples(B, M) : k3Classes(B, M);
    for (const cl of list) {
      const r = analyze(cl.pts);
      nclass++;
      if (r.Dpred !== r.D) { idfail++; if (idfail <= 10) console.error('IDFAIL', JSON.stringify({ cl, r })); }
      if (r.D < mind) mind = r.D;
      if (r.D < 6) { dviol++; if (dviolList.length < 50) dviolList.push({ M: cl.M, q0: cl.q0, w0x: cl.w0x, pts: cl.pts, ...r, upperCount: cl.upperCount }); }
      zdist.set(r.z, (zdist.get(r.z) || 0) + 1);
      if (r.Dx === 0) { const c = bDy0.get(r.z); if (c === undefined || r.Dy < c) bDy0.set(r.z, r.Dy); }
      if (r.Dy === 0) { const c = bDx0.get(r.z); if (c === undefined || r.Dx < c) bDx0.set(r.z, r.Dx); }
      if (r.Dx <= 1) { const c = bDy1.get(r.z); if (c === undefined || r.Dy < c) bDy1.set(r.z, r.Dy); }
      const key = r.z + ',' + r.Dx + ',' + r.Dy;
      zDdist.set(key, (zDdist.get(key) || 0) + 1);
      if (r.D <= 10 && near.length < 400) near.push({ M: cl.M, q0: cl.q0, w0x: cl.w0x, pts: cl.pts, X: r.X, Y1: r.Y1, Y2: r.Y2, Ufull: r.Ufull, D: r.D, Dx: r.Dx, Dy: r.Dy, z: r.z, pi: r.pi, qi: r.qi });
    }
  }
  const zs = [...zdist.keys()].sort((x, y) => x - y);
  const zsummary = zs.map(z => z + ':' + zdist.get(z)).join(' ');
  // small-z joint distribution (|z| <= 12), only combos with Dx+Dy small or any
  const zDkeys = [...zDdist.keys()].sort();
  const zDsmall = zDkeys.filter(k => { const [z, dx, dy] = k.split(',').map(Number); return Math.abs(z) <= 14 && dx <= 12 && dy <= 12; });
  const res = {
    mode: MODE, triples: TRIPLES, MMAX, Q0MAX, nclass, idfail, dviol, minD: mind,
    elapsedSec: ((Date.now() - t0) / 1000) | 0,
    zdist: zsummary,
    minDyWithDx0: [...bDy0.entries()].sort((a, b) => a[0] - b[0]).map(([z, v]) => z + ':' + v).join(' '),
    minDxWithDy0: [...bDx0.entries()].sort((a, b) => a[0] - b[0]).map(([z, v]) => z + ':' + v).join(' '),
    minDyWithDxle1: [...bDy1.entries()].sort((a, b) => a[0] - b[0]).map(([z, v]) => z + ':' + v).join(' '),
    zDsmallCounts: zDsmall.map(k => k + ':' + zDdist.get(k)),
  };
  fs.mkdirSync(OUT, { recursive: true });
  const tag = MODE + (TRIPLES ? '-triples' : '');
  fs.writeFileSync(OUT + `/k3d-${tag}.json`, JSON.stringify(res, null, 1));
  if (near.length) fs.writeFileSync(OUT + `/k3d-near-${tag}.jsonl`, near.map(r => JSON.stringify(r)).join('\n') + '\n');
  if (dviolList.length) fs.writeFileSync(OUT + `/k3d-viol-${tag}.jsonl`, dviolList.map(r => JSON.stringify(r)).join('\n') + '\n');
  console.log(JSON.stringify({ ...res, zDsmallCounts: res.zDsmallCounts.length }));
}
main();
