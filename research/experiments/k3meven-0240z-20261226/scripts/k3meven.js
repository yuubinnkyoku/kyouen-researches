#!/usr/bin/env node
// k3meven.js — K3-RED on the M-EVEN band (regime iii: M even & q0 odd).
//
// L-ODDGAP (hand proof, machine-checked here): M = 2 (mod 4) => every
// representation (A,S) of M has A,S both odd => any two class points have
// A_i - A_j = q0*(x_i - x_j) even => every pairwise x-distance is EVEN
// (q0 odd, forced by EQ-0's contrapositive: even q0 => M = 1 mod 4).
// A bad config with D_x = 3 forces a pair at x-distance 1 or 3 (odd) —
// impossible. D_x in {1,2,4} die by XGAP (q0 | 2,4,8). Endpoint shapes
// die by ENDPT (K3325, q0-odd universal). (0,0) dies by L-CONC.
// => D >= 6 for every M = 2 (mod 4) k=3 type d class.
//
// EVEN-REDUCE (hand proof, machine-checked here): M = 0 (mod 4) => all reps
// even => class points are 2*(M/4-class points) + uniform x-shift, with
// (D, z, D_x, D_y) all doubling and k preserved; stripping all factors of 4
// lands in M = 1 (mod 4) [odd band, D >= 6 by K3325] or M = 2 (mod 4).
// => D >= 6 for every M-even k=3 type d class (K3-RED-EVEN).
//
// Modes:
//   meven [MMAX] [Q0MAX]   census over M = 2 (mod 4): identity, L-ODDGAP
//                          (all pairwise x-distances even), D >= 6, per-q0
//                          stats, near-boundary shapes.
//   m4reduce [MMAX] [Q0MAX] census over M = 0 (mod 4): verify the doubling
//                          reduction against the M/4 class exactly.
// Deterministic. Usage: node k3meven.js <mode> [MMAX] [Q0MAX]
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
// classes of M at level q0 (odd), as {kx, w0x, pts}
function classesAt(B, M, q0) {
  const reps = repsOf(B, M);
  const upper = reps.filter(r => r[1] > 0);
  const map = new Map();
  for (const r of upper) {
    const kx = ((r[0] % q0) + q0) % q0, ky = ((r[1] % q0) + q0) % q0;
    if (ky !== 0) continue;
    if (!map.has(kx)) map.set(kx, []);
    map.get(kx).push(r);
  }
  const out = [];
  for (const [kx, rs] of map) {
    if (gcd3(kx, 0, q0) !== 1) continue;
    if (rs.length !== 3) continue;
    const w0x = (q0 - kx) % q0;
    if (w0x === 0) continue;
    const pts = rs.map(r => [(r[0] + w0x) / q0, r[1] / q0]);
    if (!pts.every(p => Number.isInteger(p[0]) && Number.isInteger(p[1]))) continue;
    out.push({ kx, w0x, pts });
  }
  return out;
}

function main() {
  const mode = process.argv[2] || 'meven';
  const MMAX = parseInt(process.argv[3] || '10000000', 10);
  const Q0MAX = parseInt(process.argv[4] || '49', 10);
  const t0 = Date.now();
  const B = buildBuckets(MMAX);
  const res = { mode, MMAX, Q0MAX };
  if (mode === 'meven') {
    let nclass = 0, idfail = 0, oddgapFail = 0, viol = 0, minD = Infinity;
    const perQ0 = new Map();
    const near = [];
    for (let M = 6; M <= MMAX; M += 4) {
      if (B.start[M] === B.start[M + 1]) continue;
      for (let q0 = 3; q0 <= Q0MAX; q0 += 2) {
        for (const cl of classesAt(B, M, q0)) {
          const an = analyze(cl.pts);
          nclass++;
          if (an.Dpred !== an.D) idfail++;
          // L-ODDGAP: all pairwise x-distances even
          for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
            if (Math.abs(cl.pts[i][0] - cl.pts[j][0]) % 2 !== 0) oddgapFail++;
          }
          let st = perQ0.get(q0);
          if (!st) { st = { k3: 0, minD: Infinity, viol: 0 }; perQ0.set(q0, st); }
          st.k3++;
          if (an.D < st.minD) st.minD = an.D;
          if (an.D < minD) minD = an.D;
          if (an.D < 6) { viol++; st.viol++; }
          else if (an.D <= 12 && near.length < 60) {
            near.push({ M, q0, kx: cl.kx, D: an.D, Dx: an.Dx, Dy: an.Dy, z: an.z });
          }
        }
      }
    }
    res.nclass = nclass; res.idfail = idfail; res.oddgapFail = oddgapFail;
    res.viol = viol; res.minD = isFinite(minD) ? minD : null;
    res.perQ0 = [...perQ0.entries()].sort((a, b) => a[0] - b[0])
      .map(([q0, st]) => `q0=${q0}:k3=${st.k3},minD=${st.minD},viol=${st.viol}`);
    res.nearSample = near;
  } else if (mode === 'm4reduce') {
    let nclass = 0, reduceFail = 0, checked = 0;
    const samples = [];
    for (let M = 4; M <= MMAX; M += 4) {
      if (B.start[M] === B.start[M + 1]) continue;
      for (let q0 = 3; q0 <= Q0MAX; q0 += 2) {
        // modular inverse of 2 mod q0
        let inv2 = 1;
        for (let i = 1; i < q0; i++) if ((2 * i) % q0 === 1) { inv2 = i; break; }
        for (const cl of classesAt(B, M, q0)) {
          nclass++;
          const an = analyze(cl.pts);
          // the M/4 class: w0x' = w0x * inv2 mod q0
          const w0xp = (cl.w0x * inv2) % q0;
          const cl4 = classesAt(B, M / 4, q0).find(c => c.w0x === w0xp && c.pts.length === 3);
          if (!cl4) { reduceFail++; continue; }
          const an4 = analyze(cl4.pts);
          checked++;
          // exact check: multiset {x_i} = {2x'_j + d} (uniform shift d in {0,1})
          // and {y_i} = {2y'_j}, and (D, z, Dx, Dy) all double
          const xs = cl.pts.map(p => p[0]).sort((a, b) => a - b);
          const ys = cl.pts.map(p => p[1]).sort((a, b) => a - b);
          const xs4 = cl4.pts.map(p => p[0]).sort((a, b) => a - b);
          const ys4 = cl4.pts.map(p => p[1]).sort((a, b) => a - b);
          const yOK = ys.every((v, i) => v === 2 * ys4[i]);
          const d = xs[0] - 2 * xs4[0];
          const xOK = xs.every((v, i) => v === 2 * xs4[i] + d) && d >= -1 && d <= 0;
          const dbl = an.D === 2 * an4.D && an.z === 2 * an4.z &&
            an.Dx === 2 * an4.Dx && an.Dy === 2 * an4.Dy;
          if (!yOK || !xOK || !dbl) {
            reduceFail++;
            if (samples.length < 5) samples.push({ M, q0, kx: cl.kx, an, an4, yOK, xOK, dbl, d });
          } else if (samples.length < 8) {
            samples.push({ M, q0, kx: cl.kx, D: an.D, D4: an4.D, d, OK: true });
          }
        }
      }
    }
    res.nclass = nclass; res.reduceFail = reduceFail; res.checked = checked;
    res.samples = samples;
  } else {
    console.error('unknown mode'); process.exit(1);
  }
  res.elapsedSec = ((Date.now() - t0) / 1000) | 0;
  fs.mkdirSync(OUT, { recursive: true });
  const fname = mode === 'meven' ? '/k3meven-census.json' : '/k3meven-m4reduce.json';
  fs.writeFileSync(OUT + fname, JSON.stringify(res, null, 1));
  console.log(JSON.stringify(res));
}
main();
