// k3kernel4b-0700z-20261226 — optimized kernel-shape search + Lemma C1 tests.
// KEY-EQ solved for a^2 per (b,c):  a^2 = b^2 - [h(c^2-b^2) + h*g*(g+h)]/g
// with g = b + c + z. O(BMAX^2). Records survivors, class k, and the
// multiplicative form of M (Lemma C1 prediction: Dx=2 q0=4 k=3 => M in
// {p^5, p^6, p*q^2}; survivors of the geometric system should have k >= 4).
//
// Modes:
//   fast BMAX       — all 5 shapes, survivors with k and form of M.
//   dx2dump MMAX    — all real q0=4 k=3 Dx=2 and q0=6 k=3 Dx=3 classes with
//                     M-factorization (tests Lemma C1 + form prediction).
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
  const D = 2 * S2 - (Math.max(...bb) - Math.min(...aa));
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, D, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]), z: aa[pi] - bb[qi] };
}

// factorize n (trial division + deterministic Miller-Rabin-free; n < 2^53 ok
// for our sizes with trial division to 10^7, then Pollard rho fallback)
function factorize(n) {
  const f = [];
  let m = n;
  for (let p = 2n; p * p * p * p <= m; p += p === 2n ? 1n : 2n) {
    while (m % p === 0n) { f.push(Number(p)); m /= p; }
  }
  if (m > 1n) {
    if (m < 10n ** 14n) { // trial divide remainder
      let mm = m;
      for (let p = 2n; p * p <= mm; p += p === 2n ? 1n : 2n) {
        while (mm % p === 0n) { f.push(Number(p)); mm /= p; }
      }
      if (mm > 1n) f.push(Number(mm));
    } else {
      // Pollard rho
      const rho = (nn) => {
        if (nn % 2n === 0n) return 2n;
        let x = 2n, y = 2n, d = 1n, c = 1n;
        const g = (a, b, n2) => { let r = ((a % n2) + b % n2) % n2; return (r * r) % n2; };
        while (d === 1n) {
          x = (x * x + c) % nn; y = (y * y + c) % nn; y = (y * y + c) % nn;
          d = gcd(x > y ? x - y : y - x, nn);
          if (d === nn) { c++; x = 2n; y = 2n; d = 1n; }
        }
        return d;
      };
      const stack = [m];
      while (stack.length) {
        const v = stack.pop();
        if (v === 1n) continue;
        let isP = true;
        for (let a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
          let d = v - 1n, s = 0n;
          while (d % 2n === 0n) { d /= 2n; s++; }
          let x = 1n;
          let base = a % v;
          let e = d;
          while (e > 0n) { if (e & 1n) x = (x * base) % v; base = (base * base) % v; e /= 2n; }
          if (x === 1n || x === v - 1n) continue;
          let comp = false;
          for (let i = 1n; i < s; i++) { x = (x * x) % v; if (x === v - 1n) { comp = true; break; } }
          if (!comp) { isP = false; break; }
        }
        if (isP) { f.push(Number(v)); continue; }
        const d = rho(v);
        stack.push(d, v / d);
      }
    }
  }
  f.sort((x, y) => x - y);
  return f;
}

// form label for q0=4 Lemma C1: p^5 / p^6 / p*q^2 / other
function formLabel(fac) {
  const cnt = {};
  for (const p of fac) cnt[p] = (cnt[p] || 0) + 1;
  const pr = Object.entries(cnt).map(([p, e]) => [Number(p), e]).sort((x, y) => x[1] - y[1]);
  const allSplit = pr.every(([p]) => p % 4 === 1);
  const prod = pr.reduce((s, [, e]) => s * (e + 1), 1);
  const sq = pr.every(([, e]) => e % 2 === 0) ? 1 : 0;
  const k = (prod - sq) / 2;
  let label = 'other';
  if (allSplit && k === 3) {
    if (pr.length === 1 && pr[0][1] === 5) label = 'p^5';
    else if (pr.length === 1 && pr[0][1] === 6) label = 'p^6';
    else if (pr.length === 2 && pr[0][1] === 1 && pr[1][1] === 2) label = 'p*q^2';
    else label = 'k3-other';
  }
  return { label, k, allSplit, prod, sq, pr };
}

function fastMode(BMAX) {
  const shapes = [];
  for (const S of SHAPES) {
    let pairs = 0, surv = 0;
    const survDetail = [];
    for (let b = 1; b <= BMAX; b++) {
      for (let c = 1; c <= BMAX; c++) {
        const g = b + c + S.z;
        if (g < S.h || g % S.h !== 0) continue;
        pairs++;
        // a^2 = b^2 - [h(c^2-b^2) + h*g*(g+h)]/g
        const num = S.h * (c * c - b * b) + S.h * g * (g + S.h);
        if (num % g !== 0) continue;
        const a2 = b * b - num / g;
        if (a2 < 1) continue;
        const a = Math.sqrt(a2);
        if (!Number.isInteger(a)) continue;
        // residue: a^2-b^2 = h^2-w0x (mod 2h) for some unit w0x
        const N = a2 - b * b;
        let w0x = null;
        for (let w = 1; w < 2 * S.h; w++) {
          if (gcd(w, 2 * S.h) !== 1) continue;
          if ((((N - (S.h * S.h - w)) % (2 * S.h)) + 2 * S.h) % (2 * S.h) === 0) { w0x = w; break; }
        }
        if (w0x === null) continue;
        if (b < a + S.h) continue;
        if (c - b > g || b - c > g) continue;
        if (a - c > g + S.h) continue;
        const mn = Math.min(b, c);
        if (S.Dy === 0) { if (a > mn) continue; }
        else if (a !== mn + 1) continue;
        surv++;
        const M = (N - S.h * S.h) * (N - S.h * S.h) + 4 * S.h * S.h * a2;
        const pts = classPoints(M, S.q0, w0x);
        const kk = pts.length;
        const fl = kk === 3 ? formLabel(factorize(BigInt(M))) : null;
        if (survDetail.length < 60) survDetail.push({ a, b, c, g, w0x, M, k: kk,
          form: fl ? fl.label : null, shape: kk === 3 ? analyze(pts) : null });
      }
    }
    shapes.push({ id: S.id, shape: [S.z, S.h, S.Dy], q0: S.q0, pairs, survivors: surv, survDetail });
  }
  return { mode: 'fast', BMAX, shapes };
}

function dx2dumpMode(MMAX) {
  const res = { mode: 'dx2dump', MMAX, classes: [] };
  for (let M = 5; M <= MMAX; M += 4) {
    for (const q0 of [4, 6]) {
      const h = q0 / 2;
      for (let w0x = 1; w0x < q0; w0x++) {
        if (gcd(w0x, q0) !== 1) continue;
        const pts = classPoints(M, q0, w0x);
        if (pts.length !== 3) continue;
        const an = analyze(pts);
        if (an.Dx !== h) continue;
        const fl = formLabel(factorize(BigInt(M)));
        res.classes.push({ M, q0, w0x, D: an.D, z: an.z, Dy: an.Dy,
          form: fl.label, k: fl.k, allSplit: fl.allSplit, pr: fl.pr });
      }
    }
  }
  return res;
}

function main() {
  const mode = process.argv[2] || 'fast';
  const arg = process.argv[3];
  const t0 = Date.now();
  let res;
  if (mode === 'fast') res = fastMode(parseInt(arg || '3000', 10));
  else if (mode === 'dx2dump') res = dx2dumpMode(parseInt(arg || '2000000', 10));
  else { console.error('unknown mode'); process.exit(1); }
  res.elapsedSec = Math.round((Date.now() - t0) / 1000);
  fs.mkdirSync(OUT, { recursive: true });
  const fname = `${mode}${arg ? '-' + arg : ''}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  const s = JSON.stringify(res);
  console.log(s.length > 1500 ? fname + ' written (' + s.length + 'B)' : s);
}
main();
