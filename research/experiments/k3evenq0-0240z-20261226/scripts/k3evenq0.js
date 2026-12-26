#!/usr/bin/env node
// k3evenq0.js — census of k=3 type d classes at EVEN levels q0 (never covered
// by the K3318/K3320 censuses, whose q0 loop stepped over odd values only).
//
// For even q0: primitive type d means kx odd (gcd(kx,q0)=1), ky=0, and class
// points are reps (R,S) with R = kx, S = 0 (mod q0), mapped to
// ((R+w0x)/q0, S/q0), w0x = (q0-kx) mod q0 in (0,q0) odd => c in (0,1).
// S = 0 (mod even q0) => S even; R odd => M = R^2+S^2 = 1 (mod 4).
//
// Structure lemmas to machine-check:
//  L-Q0-2:  q0=2 classes have k = 2*(#non-axis rep pairs) — always even,
//           so k=3 is IMPOSSIBLE at q0=2.
//  L-Q0-4:  for q0=4, pairs with even member = 0 (mod 4) contribute exactly
//           1 upper rep per class; M = 1 (mod 8) => all pairs qualify =>
//           k = #non-axis pairs for BOTH kx classes; M = 5 (mod 8) => none.
//
// Main question: do even-q0 k=3 classes exist, and do they violate the
// K3-RED inequality D >= 6?  (Hand computation says YES at M=425, q0=4:
// upper points (2,5), (-4,2), (4,4), center (3/4,0), D = 4.)
//
// Deterministic. Usage: node k3evenq0.js [MMAX] [Q0MAX]
'use strict';
const fs = require('fs');
const OUT = __dirname + '/../outputs';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function gcd3(a, b, c) { return gcd(gcd(a, b), c); }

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
function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
  const S = Math.max(X, T);
  const b = xs.map((x, i) => x + ys[i]);
  const a = xs.map((x, i) => x - ys[i]);
  const Ufull = Math.max(...b) - Math.min(...a);
  const D = 2 * S - Ufull;
  let pi = 0; for (let i = 1; i < 3; i++) if (b[i] > b[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (a[i] < a[qi]) qi = i;
  const Dx = X - (xs[pi] - xs[qi]);
  const Dy = T - (ys[pi] + ys[qi]);
  const z = a[pi] - b[qi];
  const Dpred = 2 * Math.max(Dy, Dx + z) - z;
  return { X, T, D, Dx, Dy, z, Dpred, Ufull };
}

function main() {
  const MMAX = parseInt(process.argv[2] || '1000000', 10);
  const Q0MAX = parseInt(process.argv[3] || '48', 10);
  const t0 = Date.now();
  const B = buildBuckets(MMAX);
  const perQ0 = new Map();
  const violators = [];
  const near = [];
  let nclass = 0, idfail = 0, nEven = 0, nOdd = 0, xgapFail = 0, oddZEven = 0;
  let q02LemmaFail = 0, q04LemmaFail = 0;
  for (let M = 5; M <= MMAX; M += 4) {
    const reps = repsOf(B, M);
    const upper = reps.filter(r => r[1] > 0);
    let nonAxisPairs = 0;
    for (let i = B.start[M]; i < B.start[M + 1]; i++) {
      const x = B.bx[i], y = B.by[i];
      if (x !== 0 && y !== 0) nonAxisPairs++;
    }
    for (let q0 = 2; q0 <= Q0MAX; q0++) {
      const map = new Map();
      for (const r of upper) {
        const kx = ((r[0] % q0) + q0) % q0, ky = ((r[1] % q0) + q0) % q0;
        if (ky !== 0) continue;
        if (!map.has(kx)) map.set(kx, []);
        map.get(kx).push(r);
      }
      // lemma checks over ALL class sizes
      if (q0 === 2) {
        for (const [kx, rs] of map) {
          if (gcd3(kx, 0, 2) !== 1) continue;
          if (rs.length !== 2 * nonAxisPairs) q02LemmaFail++;
        }
      }
      if (q0 === 4) {
        for (const [kx, rs] of map) {
          if (gcd3(kx, 0, 4) !== 1) continue;
          if (M % 8 === 1 && rs.length !== nonAxisPairs) q04LemmaFail++;
          if (M % 8 === 5 && rs.length !== 0) q04LemmaFail++;
        }
      }
      for (const [kx, rs] of map) {
        if (gcd3(kx, 0, q0) !== 1) continue;
        if (rs.length !== 3) continue;
        const w0x = (q0 - kx) % q0;
        if (w0x === 0) continue;
        const pts = rs.map(r => [(r[0] + w0x) / q0, r[1] / q0]);
        if (!pts.every(p => Number.isInteger(p[0]) && Number.isInteger(p[1]))) continue;
        const an = analyze(pts);
        nclass++;
        if (q0 % 2 === 0) nEven++; else nOdd++;
        if (an.Dpred !== an.D) idfail++;
        if (q0 % 2 === 1) {
          // XGAP (K3322): every pairwise x-distance must be a multiple of q0
          for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
            const g = Math.abs(pts[i][0] - pts[j][0]);
            if (g % q0 !== 0) xgapFail++;
          }
        } else if (an.z % 2 !== 0) oddZEven++;
        let st = perQ0.get(q0);
        if (!st) { st = { k3: 0, minD: Infinity, viol: 0 }; perQ0.set(q0, st); }
        st.k3++;
        if (an.D < st.minD) st.minD = an.D;
        if (an.D < 6) {
          st.viol++;
          if (violators.length < 200) violators.push({ M, q0, kx, w0x, pts, ...an });
        } else if (an.D <= 10 && near.length < 100) {
          near.push({ M, q0, kx, w0x, D: an.D, Dx: an.Dx, Dy: an.Dy, z: an.z });
        }
      }
    }
  }
  const perQ0Summary = [...perQ0.entries()].sort((a, b) => a[0] - b[0])
    .map(([q0, st]) => `q0=${q0}:k3=${st.k3},minD=${st.minD},viol=${st.viol}`);
  const res = {
    mode: 'evenq0-census', MMAX, Q0MAX, nclass, nEvenQ0: nEven, nOddQ0: nOdd, idfail, xgapFail, oddZEvenQ0: oddZEven,
    q02LemmaFail, q04LemmaFail,
    perQ0: perQ0Summary,
    violators: violators.slice(0, 50),
    nearSample: near.slice(0, 30),
    elapsedSec: ((Date.now() - t0) / 1000) | 0,
  };
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(OUT + '/k3evenq0-census.json', JSON.stringify(res, null, 1));
  console.log(JSON.stringify({ ...res, violators: res.violators.length, nearSample: res.nearSample.length }));
}
main();
