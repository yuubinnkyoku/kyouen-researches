// k3kernel4-0630z-20261226 — EQ-LOW kernel shapes (q0=4: 4 shapes, q0=6: 1 shape)
// K3329 killed the 8 endpoint shapes; the EQ-LOW open core is now the 5 kernel
// shapes: q0=4 (h=2): (-2,2,0), (-1,2,0), (-1,2,1), (-3,2,0);
//         q0=6 (h=3): (-3,3,0).
//
// Parametrization (hand-derived; `validate` mode checks it on real classes):
// A q0=2h k=3 type d class realizing kernel shape (z, Dx=h, Dy) has its 3
// upper-arc points sorted by x as A, B, C with x-gaps h and g (both multiples
// of h by EQ-GAP2; the gap h is forced: x_p - x_q = X - h must be a pairwise
// x-distance, so one gap equals h). Census p* is the x-max of its pair, so up
// to the mirror x -> -x (class -> mirror class, same (D,z,Dx,Dy), w0x -> q0-w0x)
// take gap order (h, g), p = C, q = B, third point A, y-values (a, b, c):
//   chord AB:  2h*x_A = a^2 - b^2 - h^2 + w0x   (integrality: a^2-b^2 = h^2-w0x mod 2h)
//   chord BC:  g*(a^2-b^2) + h*(c^2-b^2) + h*g*(g+h) = 0            (KEY-EQ)
//   z = g - (b + c);  Dy = 0 <=> a <= min(b,c);  Dy = 1 <=> a = min(b,c)+1
//   q = B: b >= a + h, c - b <= g;  p = C: b - c <= g, a - c <= g + h
// Ties: Dx = h pins the census pair to the x-distance-(X-h) pair, so the
// system is necessary for the census shape regardless of tie-breaks.
//
// Modes:
//   search BMAX    — per shape, enumerate (a,b,c) in [1,BMAX]^3, apply the full
//                   necessary system, list survivors with their M and class k.
//   validate MMAX  — every q0=4 k=3 class with Dx=2 and q0=6 k=3 class with
//                   Dx=3, M <= MMAX: for EVERY (p,q) in argmax(x+y) x argmin(x-y)
//                   with x_p - x_q = X - h, verify the parametrization.
//                   Positive control: M=12325 (q0=6, z=-4, Dx=3, Dy=0).
//   census MMAX    — q0 in {4,6} k=3 classes with D <= 5 (expect only known).
//
// Deterministic, stdlib only. Usage: node k3kernel4.js <mode> <arg>
'use strict';
const fs = require('fs');
const path = require('path');
const OUT = path.resolve(__dirname, '..', 'outputs');

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }

const SHAPES = [
  { id: 'K42a', q0: 4, h: 2, z: -2, Dy: 0 },
  { id: 'K42b', q0: 4, h: 2, z: -1, Dy: 0 },
  { id: 'K42c', q0: 4, h: 2, z: -1, Dy: 1 },
  { id: 'K42d', q0: 4, h: 2, z: -3, Dy: 0 },
  { id: 'K63', q0: 6, h: 3, z: -3, Dy: 0 },
];

// Full necessary system for shape S at (a,b,c). {ok,g,w0x} or {fail}.
function sysCheck(S, a, b, c) {
  const h = S.h;
  const g = b + c + S.z;                       // z = g - (b+c)
  if (g < h || g % h !== 0) return { fail: 'g' };
  const N = a * a - b * b;
  if (g * N + h * (c * c - b * b) + h * g * (g + h) !== 0) return { fail: 'keyeq' };
  let w0xOk = null;                            // a^2-b^2 = h^2-w0x (mod 2h), w0x unit mod 2h
  for (let w = 1; w < 2 * h; w++) {
    if (gcd(w, 2 * h) !== 1) continue;
    if ((((N - (h * h - w)) % (2 * h)) + 2 * h) % (2 * h) === 0) { w0xOk = w; break; }
  }
  if (w0xOk === null) return { fail: 'residue' };
  if (b < a + h) return { fail: 'qB-a' };      // q = B over A
  if (c - b > g) return { fail: 'qB-c' };      // q = B over C
  if (b - c > g) return { fail: 'pC-b' };      // p = C over B
  if (a - c > g + h) return { fail: 'pC-a' };  // p = C over A
  const mn = Math.min(b, c);
  if (S.Dy === 0) { if (a > mn) return { fail: 'dy0' }; }
  else if (a !== mn + 1) return { fail: 'dy1' };
  return { ok: true, g, w0x: w0xOk };
}

// Upper-arc integer points of the class (M, q0, w0x): all (x,y) in Z^2 with
// (q0*x - w0x)^2 + (q0*y)^2 = M, y > 0. (A = q0*x - w0x runs over kx mod q0.)
function classPoints(M, q0, w0x) {
  const kx = (q0 - w0x) % q0;
  const pts = [];
  const r = Math.floor(Math.sqrt(M));
  for (let A = -r; A <= r; A++) {
    if (((A % q0) + q0) % q0 !== kx) continue;
    const rem = M - A * A;
    if (rem <= 0) continue;
    const s = Math.sqrt(rem);
    if (!Number.isInteger(s) || s % q0 !== 0) continue;
    pts.push([(A + w0x) / q0, s / q0]);
  }
  return pts;
}

function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((x, y) => y - x);
  const T = ysort[0] + ysort[1];
  const S2 = Math.max(X, T);
  const bb = xs.map((x, i) => x + ys[i]);
  const aa = xs.map((x, i) => x - ys[i]);
  const Ufull = Math.max(...bb) - Math.min(...aa);
  const D = 2 * S2 - Ufull;
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, D, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]), z: aa[pi] - bb[qi] };
}

function searchMode(BMAX) {
  const shapes = [];
  for (const S of SHAPES) {
    let cand = 0, surv = 0;
    const survDetail = [];
    for (let b = 1; b <= BMAX; b++) {
      for (let c = 1; c <= BMAX; c++) {
        const g = b + c + S.z;
        if (g < S.h || g % S.h !== 0) continue;
        cand++;
        for (let a = 1; a <= BMAX; a++) {
          const r = sysCheck(S, a, b, c);
          if (!r.ok) continue;
          surv++;
          const N = a * a - b * b;
          const M = (N - S.h * S.h) * (N - S.h * S.h) + 4 * S.h * S.h * a * a;
          const pts = classPoints(M, S.q0, r.w0x);
          if (survDetail.length < 40) survDetail.push({ a, b, c, g: r.g, w0x: r.w0x, M,
            k: pts.length, shape: pts.length === 3 ? analyze(pts) : null });
        }
      }
    }
    shapes.push({ id: S.id, shape: [S.z, S.h, S.Dy], q0: S.q0, cand, survivors: surv, survDetail });
  }
  return { mode: 'search', BMAX, shapes };
}

// Verify the parametrization on one real class with a Dx=h reading.
// P: pts sorted by x (gap order (h,g) after mirroring), h, expected (z, Dy).
function checkParam(P, h, zExp, DyExp) {
  const a = P[0][1], b = P[1][1], c = P[2][1];
  const g = P[2][0] - P[1][0];
  const gaps = [P[1][0] - P[0][0], g];
  if (gaps[0] !== h) return { fail: 'gap-order' };
  const zLab = g - (b + c);
  const ysort = [a, b, c].sort((x, y) => y - x);
  const DyLab = ysort[0] + ysort[1] - (b + c);
  if (zLab !== zExp || DyLab !== DyExp) return { fail: 'label', zLab, DyLab };
  const N = a * a - b * b;
  if (g * N + h * (c * c - b * b) + h * g * (g + h) !== 0) return { fail: 'keyeq' };
  return { ok: true, a, b, c, g };
}

function validateMode(MMAX) {
  const res = { mode: 'validate', MMAX, checked: 0, fail: 0, fails: [], positive: null };
  for (let M = 5; M <= MMAX; M += 4) {
    for (const q0 of [4, 6]) {
      const h = q0 / 2;
      for (let w0x = 1; w0x < q0; w0x++) {
        if (gcd(w0x, q0) !== 1) continue;
        const pts = classPoints(M, q0, w0x);
        if (pts.length !== 3) continue;
        const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
        const X = Math.max(...xs) - Math.min(...xs);
        const bb = xs.map((x, i) => x + ys[i]);
        const aa = xs.map((x, i) => x - ys[i]);
        const ysort = ys.slice().sort((x, y) => y - x);
        const T = ysort[0] + ysort[1];
        // all (p,q) in argmax(x+y) x argmin(x-y) with x_p - x_q = X - h
        let any = false;
        for (let p = 0; p < 3; p++) {
          if (bb[p] !== Math.max(...bb)) continue;
          for (let q = 0; q < 3; q++) {
            if (aa[q] !== Math.min(...aa)) continue;
            if (xs[p] - xs[q] !== X - h) continue;
            any = true;
            const zExp = aa[p] - bb[q], DyExp = T - (ys[p] + ys[q]);
            // mirror so that p becomes the x-max (gap order (h,g), p=C, q=B)
            let P = pts.slice().sort((u, v) => u[0] - v[0]);
            if (xs[p] !== Math.max(...xs)) P = P.map(u => [-u[0], u[1]]).sort((u, v) => u[0] - v[0]);
            const r = checkParam(P, h, zExp, DyExp);
            res.checked++;
            if (!r.ok) {
              res.fail++;
              if (res.fails.length < 20) res.fails.push({ M, q0, w0x, zExp, DyExp, ...r });
            } else if (M === 12325 && q0 === 6) {
              res.positive = { M, q0, w0x, zExp, DyExp, ...r };
            }
          }
        }
        void any;
      }
    }
  }
  return res;
}

function censusMode(MMAX) {
  const res = { mode: 'census', MMAX, n: 0, d45: [] };
  for (let M = 5; M <= MMAX; M += 4) {
    for (const q0 of [4, 6]) {
      for (let w0x = 1; w0x < q0; w0x++) {
        if (gcd(w0x, q0) !== 1) continue;
        const pts = classPoints(M, q0, w0x);
        if (pts.length !== 3) continue;
        const an = analyze(pts);
        res.n++;
        if (an.D <= 5) res.d45.push({ M, q0, w0x, D: an.D, z: an.z, Dx: an.Dx, Dy: an.Dy });
      }
    }
  }
  return res;
}

function main() {
  const mode = process.argv[2] || 'search';
  const arg = process.argv[3];
  const t0 = Date.now();
  let res;
  if (mode === 'search') res = searchMode(parseInt(arg || '300', 10));
  else if (mode === 'validate') res = validateMode(parseInt(arg || '2000000', 10));
  else if (mode === 'census') res = censusMode(parseInt(arg || '2000000', 10));
  else { console.error('unknown mode ' + mode); process.exit(1); }
  res.elapsedSec = Math.round((Date.now() - t0) / 1000);
  fs.mkdirSync(OUT, { recursive: true });
  const fname = `${mode}${arg ? '-' + arg : ''}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  const s = JSON.stringify(res);
  console.log(s.length > 1500 ? fname + ' written (' + s.length + 'B)' : s);
}
main();
