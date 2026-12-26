#!/usr/bin/env node
// k3eqlow.js — the TRUE lower bound on the even-q0 band (EQ-LOW program, K3328).
//
// New identity L-ABSID (universal, any q0, hand proof + machine check here):
//   U_full = v_p - u_q = (x_p - x_q) + (y_p + y_q) = (X - Dx) + (T - Dy)
//   with T = Y1 + Y2, hence
//   D = 2*max(X, T) - U_full = |X - T| + Dx + Dy.
//   Consequences: Dx <= D, Dy <= D always; D <= 3 forces Dx, Dy <= 3.
//
// L-AUTO (K3320, universal): z >= 6 => D >= 2Dx + z >= 6; z <= -6 =>
//   D >= -z >= 6. So D <= 3 forces |z| <= 5.
//
// Q3-C chord equation (K3320, universal): any two upper-arc integer points at
//   x-distance g force q0 | 2g. On even q0 >= 4: (q0/2) | g for EVERY pairwise
//   x-distance, so the sorted gaps a, b >= q0/2 >= 2 and X = a+b >= q0 >= 4.
//   x_p - x_q in {X, a, b, 0, -a, -b, -X} (3 distinct x on the upper arc),
//   so Dx = X - (x_p - x_q) in {0, b, a, X, X+a, X+b, 2X}; Dx <= 3 < X kills
//   the last four except Dx in {a, b}:
//     Dx = 1  impossible (would force a gap 1 < q0/2);
//     Dx = 2 forces a gap-2 pair => q0 | 4 => q0 = 4 (q0=2 impossible, EQ-2);
//     Dx = 3 forces a gap-3 pair => q0 | 6 => q0 = 6.
//
// Modes:
//   shape            verify the D <= 3 shape table (pure arithmetic):
//                    enumerate z in [-6,6], Dx, Dy in [0,6], keep D <= 3,
//                    expect EXACTLY the 19 shapes listed below.
//   census [MMAX] [Q0MAX]
//                    k=3 type d census over M = 1 (mod 4), all q0 in 2..Q0MAX:
//                    both identities, the q0|2g x-gap law on every class,
//                    D >= 4 on the even-q0 band (EQ-LOW conjecture), full
//                    enumeration of D in {4,5} violators, D >= 6 re-check on
//                    the odd band (K3-RED-FINAL correlation).
// Deterministic. Usage: node k3eqlow.js <mode> [MMAX] [Q0MAX]
'use strict';
const fs = require('fs');
const OUT = __dirname + '/../outputs';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function gcd3(a, b, c) { return gcd(gcd(a, b), c); }

// The 20 expected D <= 3 shapes (z, Dx, Dy) AFTER the L-CONC exclusion
// (Dx,Dy) != (0,0) (strict concavity of the upper arc: Dx = 0 forces
// Dy >= 1), hand-derived via L-ABSID + L-AUTO + L-CONC + the K3320
// identity D = 2*max(Dy, Dx+z) - z. The raw enumeration (without L-CONC)
// finds 26; the 6 extra are exactly the (Dx,Dy)=(0,0) shapes.
const EXPECTED_SHAPES = [
  [1, 0, 1], [1, 0, 2], [1, 1, 0], [1, 1, 1], [1, 1, 2],
  [2, 0, 1], [2, 0, 2],
  [3, 0, 1], [3, 0, 2], [3, 0, 3],
  [-1, 0, 1], [-1, 1, 0], [-1, 1, 1], [-1, 2, 0], [-1, 2, 1],
  [-2, 1, 0], [-2, 2, 0],
  [-3, 1, 0], [-3, 2, 0], [-3, 3, 0],
];

function shapeMode() {
  const found = [];
  const lconcKilled = [];
  let maxZ = 0, maxDx = 0, maxDy = 0;
  for (let z = -6; z <= 6; z++) {
    if (z === 0) continue;
    for (let Dx = 0; Dx <= 6; Dx++) {
      for (let Dy = 0; Dy <= 6; Dy++) {
        const D = 2 * Math.max(Dy, Dx + z) - z;
        if (D <= 3) {
          if (Dx === 0 && Dy === 0) { lconcKilled.push([z, 0, 0, D]); continue; }
          found.push([z, Dx, Dy, D]);
          if (Math.abs(z) > maxZ) maxZ = Math.abs(z);
          if (Dx > maxDx) maxDx = Dx;
          if (Dy > maxDy) maxDy = Dy;
        }
      }
    }
  }
  const key = (s) => s.join(',');
  const expSet = new Set(EXPECTED_SHAPES.map(key));
  const gotSet = new Set(found.map((s) => s.slice(0, 3).join(',')));
  const missing = [...expSet].filter((k) => !gotSet.has(k));
  const extra = [...gotSet].filter((k) => !expSet.has(k));
  // group by Dx for the reduction report
  const byDx = new Map();
  for (const k of gotSet) {
    const Dx = parseInt(k.split(',')[1], 10);
    if (!byDx.has(Dx)) byDx.set(Dx, []);
    byDx.get(Dx).push(k);
  }
  const res = {
    mode: 'shape', nFound: found.length, nExpected: EXPECTED_SHAPES.length,
    nRaw: found.length + lconcKilled.length, lconcKilled,
    missing, extra, maxAbsZ: maxZ, maxDx: maxDx, maxDy: maxDy,
    byDx: [...byDx.entries()].sort((a, b) => a[0] - b[0])
      .map(([Dx, l]) => `Dx=${Dx}:${l.length}:[${l.join('][')}]`),
    shapes: found,
  };
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(OUT + '/k3eqlow-shape.json', JSON.stringify(res, null, 1));
  console.log(JSON.stringify({ ...res, shapes: res.shapes.length }));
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
  const Dabs = Math.abs(X - T) + Dx + Dy;
  return { X, T, D, Dx, Dy, z, Dpred, Dabs, Ufull };
}

function censusMode(MMAX, Q0MAX) {
  const t0 = Date.now();
  const B = buildBuckets(MMAX);
  const perQ0 = new Map();
  const violators = [];
  let nclass = 0, nEven = 0, nOdd = 0, idfail = 0, absidfail = 0, xgap2Fail = 0;
  let evenLowViol = 0, oddViol = 0, d45 = 0, dxConfFail = 0;
  for (let M = 5; M <= MMAX; M += 4) {
    if (B.start[M] === B.start[M + 1]) continue;
    const reps = repsOf(B, M);
    const upper = reps.filter(r => r[1] > 0);
    for (let q0 = 2; q0 <= Q0MAX; q0++) {
      const map = new Map();
      for (const r of upper) {
        const kx = ((r[0] % q0) + q0) % q0, ky = ((r[1] % q0) + q0) % q0;
        if (ky !== 0) continue;
        if (!map.has(kx)) map.set(kx, []);
        map.get(kx).push(r);
      }
      const half = q0 / gcd(q0, 2); // q0 odd => q0; even => q0/2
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
        if (an.Dabs !== an.D) absidfail++;
        // Q3-C: every pairwise x-distance is a multiple of q0/gcd(q0,2)
        for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
          const g = Math.abs(pts[i][0] - pts[j][0]);
          if (g % half !== 0) xgap2Fail++;
        }
        // confinement (UNIVERSAL on even q0, not only for small D):
        //   x_p - x_q in {X, a, b, 0, -a, -b, -X} with a, b >= q0/2 >= 2,
        //   X >= 4, so Dx = X - (x_p - x_q) = 1 is impossible; Dx = 2
        //   forces a gap-2 pair => q0 | 4 => q0 = 4; Dx = 3 forces a
        //   gap-3 pair => q0 | 6 => q0 = 6 (q0 = 2 impossible by EQ-2).
        if (q0 % 2 === 0) {
          if (an.Dx === 1) dxConfFail++;
          if (an.Dx === 2 && q0 !== 4) dxConfFail++;
          if (an.Dx === 3 && q0 !== 6) dxConfFail++;
        }
        let st = perQ0.get(q0);
        if (!st) { st = { k3: 0, minD: Infinity, viol: 0, d45: 0 }; perQ0.set(q0, st); }
        st.k3++;
        if (an.D < st.minD) st.minD = an.D;
        if (q0 % 2 === 0) {
          if (an.D <= 3) { evenLowViol++; st.viol++; }
          if (an.D <= 5) {
            d45++; st.d45++;
            if (violators.length < 200) violators.push({ M, q0, kx, w0x, pts, ...an });
          }
        } else {
          if (an.D < 6) oddViol++;
        }
      }
    }
  }
  const perQ0Summary = [...perQ0.entries()].sort((a, b) => a[0] - b[0])
    .map(([q0, st]) => `q0=${q0}:k3=${st.k3},minD=${st.minD},lowViol=${st.viol},d45=${st.d45}`);
  const res = {
    mode: 'census', MMAX, Q0MAX, nclass, nEvenQ0: nEven, nOddQ0: nOdd,
    idfail, absidfail, xgap2Fail, evenLowViol, d45, oddViol, dxConfFail,
    perQ0: perQ0Summary,
    violators: violators.slice(0, 50),
    elapsedSec: ((Date.now() - t0) / 1000) | 0,
  };
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(OUT + '/k3eqlow-census.json', JSON.stringify(res, null, 1));
  console.log(JSON.stringify({ ...res, violators: res.violators.length }));
}

function main() {
  const mode = process.argv[2] || 'shape';
  if (mode === 'shape') { shapeMode(); return; }
  if (mode === 'census') {
    const MMAX = parseInt(process.argv[3] || '20000000', 10);
    const Q0MAX = parseInt(process.argv[4] || '48', 10);
    censusMode(MMAX, Q0MAX);
    return;
  }
  console.error('unknown mode'); process.exit(1);
}
main();
