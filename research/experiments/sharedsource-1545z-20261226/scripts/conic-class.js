#!/usr/bin/env node
// conic-class.js — CLASS-CONIC oracle (Family A, j=1, h === 3 mod 4 bands).
//
// THEOREM (CLASS-CONIC, hand proof in the K item): for a pre-ladder candidate
// (h,t,b) with primitivity gcd(A1,2h)=1, the class elements (good pairs
// (o,y): o odd >=1, y>=1, o^2+(2hy)^2=M, o === ±kx mod 2h) are in bijection
// with the integer points (c,y), y>=1, of the conic
//
//     y^2 = y1^2 + c*A1 - c^2*h^2 ,     o = |A1 - 2*c*h^2|,
//
// via c = (A1 -/+ o)/(2h^2). The three standard elements sit at c=0 (Z1),
// c=1 (Z2), c=k=h+1 (Z3). Ray split: '+' ray iff A1-2ch^2 > 0 (c < A1/(2h^2)).
//
// This gives a class-size oracle that needs NO factorization of
// M=(t^2+h^2)(b^2+h^2) and NO Gaussian roster: cost O(tb/h^2) with a
// quadratic-residue sieve prefilter.
//
// Candidate generation (famBand) is copied verbatim from the published
// ladder-reduce-survey.js (K3467 kit): F >= 2A, F^2 < N, 1 <= v2(F) <= v2(A)-1,
// gcd(F-1,h)=1.
'use strict';
const { isqrtN, gcd } = require('./ksmall-lib.js');
const { factorBig, gcdBig } = require('./lib-extra.js');

// ---- candidate generation (published famBand, verbatim logic) ---------------
function famBand(h) {
  const A = BigInt(h + 1);
  const Q = 2n * BigInt(h) * BigInt(h) + 2n * BigInt(h) + 1n;
  const N = A * Q;
  const fac = factorBig(N);
  const ps = [...fac.entries()];
  const divs = [];
  (function rec(i, d) {
    if (i === ps.length) { divs.push(d); return; }
    const [p, e] = ps[i];
    for (let k = 0; k <= e; k++) rec(i + 1, d * p ** BigInt(k));
  })(0, 1n);
  let v2A = 0n, aa = A;
  while (aa % 2n === 0n) { aa /= 2n; v2A++; }
  const out = [];
  for (const F of divs) {
    if (F < 2n * A) continue;
    if (F * F >= N) continue;
    let v2F = 0n, ff = F;
    while (ff % 2n === 0n) { v2F++; ff /= 2n; }
    if (v2F < 1n || v2F > v2A - 1n) continue;
    if (gcdBig(F - 1n, BigInt(h)) !== 1n) continue;
    const G = N / F;
    const t = Number(F - A), b = Number(G - A);
    out.push({ F: F.toString(), t, b });
  }
  return out;
}

// ---- raw pre-ladder pipeline (ladder-census.js style, for equivalence check) -
function rawBand(h) {
  const A = h + 1, k = A;
  const N = k * (k * k + (k - 1) * (k - 1));
  const out = [];
  for (let F = 2; F * F < N; F++) {
    if (N % F !== 0) continue;
    const G = N / F;
    if (G <= F) continue;
    const t = F - A, b = G - A;
    if (t <= h || b <= t) continue;
    if ((t - b) % 2 !== 0) continue;
    const A1 = t * b + h * h;
    if (A1 % 2 !== 1) continue;
    const q0 = 2 * h, kx = A1 % q0;
    if (kx === 0 || gcd(kx, q0) !== 1) continue;
    if ((t * b) % k !== 0) continue;
    const m = (t * b) / k, n = 2 * k * h * h, U = (t + h) * (b + h);
    if (m + n !== U || m < 1) continue;
    out.push({ F: String(F), t, b });
  }
  return out;
}

// ---- QR sieve tables ---------------------------------------------------------
const SIEVE_PRIMES = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41];
const QR = new Map();
for (const p of SIEVE_PRIMES) {
  const t = new Uint8Array(p);
  t[0] = 1;
  for (let x = 1; x < p; x++) t[(x * x) % p] = 1;
  QR.set(p, t);
}

function floorDivBig(a, b) {
  const q = a / b;
  return (a % b !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q;
}
function ceilDivBig(a, b) { return -floorDivBig(-a, b); }

// ---- CLASS-CONIC oracle ------------------------------------------------------
// Returns { pts: [{c, y, o, ray}], cLo, cHi, A1 } — all integer points of the
// conic with y >= 1, in c order. o is a BigInt (>=1), ray '+'|'-'.
function classPointsConic(h, t, b) {
  const y1 = (b - t) / 2;
  const A1 = BigInt(t) * BigInt(b) + BigInt(h * h);
  const h2 = BigInt(h * h);
  const twoH2 = 2n * h2;
  const y1sq = BigInt(y1) * BigInt(y1);
  // c-range: y1sq + c*A1 - c^2*h2 >= 1  (concave in c)
  const D = A1 * A1 + 4n * h2 * (y1sq - 1n);
  const rD = isqrtN(D);
  let cLo = ceilDivBig(A1 - rD, twoH2);
  let cHi = floorDivBig(A1 + rD, twoH2);
  while (cLo <= cHi && y1sq + cLo * A1 - cLo * cLo * h2 < 1n) cLo++;
  while (cLo <= cHi && y1sq + cHi * A1 - cHi * cHi * h2 < 1n) cHi--;
  while (y1sq + (cLo - 1n) * A1 - (cLo - 1n) * (cLo - 1n) * h2 >= 1n) cLo--;
  while (y1sq + (cHi + 1n) * A1 - (cHi + 1n) * (cHi + 1n) * h2 >= 1n) cHi++;
  const R = Number(cHi - cLo) + 1;
  const pts = [];
  if (R <= 0) return { pts, cLo, cHi, A1 };
  if (R > 5e8) throw new Error('conic range too large R=' + R);
  const bad = new Uint8Array(R);
  for (const p of SIEVE_PRIMES) {
    const qr = QR.get(p);
    const A1p = Number(A1 % BigInt(p)), h2p = Number(h2 % BigInt(p)), y1p = Number(y1sq % BigInt(p));
    const cLoP = Number(((cLo % BigInt(p)) + BigInt(p)) % BigInt(p));
    for (let rc = 0; rc < p; rc++) {
      const v = (((y1p + rc * A1p - ((rc * rc) % p) * h2p) % p) + p) % p;
      if (!qr[v]) {
        let idx = (rc - cLoP + 2 * p) % p;
        for (; idx < R; idx += p) bad[idx] = 1;
      }
    }
  }
  for (let idx = 0; idx < R; idx++) {
    if (bad[idx]) continue;
    const c = cLo + BigInt(idx);
    const val = y1sq + c * A1 - c * c * h2;
    if (val < 1n) continue;
    const s = isqrtN(val);
    if (s * s !== val) continue;
    const o = A1 - twoH2 * c;
    pts.push({ c: idx + Number(cLo), y: Number(s), o: o < 0n ? -o : o, ray: o > 0n ? '+' : '-' });
  }
  return { pts, cLo, cHi, A1 };
}

// ---- standard elements + cheap universal assertions ---------------------------
// Returns null if an assertion that should be automatic (KDIV-AUTO-J, MN-AUTO-J,
// disc-square, Y3-CLOSED, ORDER-AUTO, A3-NEG) fails; otherwise the standard
// element list [{c:0,o:A1,y:y1},{c:1,o:A2,y:y2},{c:k,o:|A3|,y:y3}].
function standardAndAssert(h, t, b) {
  const k = h + 1;
  const y1 = (b - t) / 2, y2 = (t + b) / 2;
  const P = BigInt(t) * BigInt(b);
  const A1 = P + BigInt(h * h);
  const A2 = P - BigInt(h * h);
  // kdiv + mn (KDIV-AUTO-J / MN-AUTO-J)
  if (P % BigInt(k) !== 0n) return { viol: 'kdiv' };
  const m = P / BigInt(k), n = 2n * BigInt(k) * BigInt(h * h);
  const U = BigInt(t + h) * BigInt(b + h);
  if (m + n !== U) return { viol: 'mn' };
  // disc square + s = |n-m| (auto)
  const disc = U * U - 8n * BigInt(h * h) * P;
  const s = isqrtN(disc);
  if (s * s !== disc || s !== (n > m ? n - m : m - n)) return { viol: 'disc' };
  // Y3-CLOSED: num+/(4h) === kh - y2, num- never integral (Y3-MINUS-NEVER)
  const base = A1 - BigInt(h) * BigInt(t + b);
  const numP = base + s, numM = base - s;
  const y3closed = BigInt(k) * BigInt(h) - BigInt(y2);
  if (numP % BigInt(4 * h) !== 0n || numP / BigInt(4 * h) !== y3closed) return { viol: 'y3closed' };
  if (numM % BigInt(4 * h) === 0n) return { viol: 'y3minus' };
  // ORDER-AUTO: y3 > y1, y3 != y2, A3 < A2 ; A3-NEG (j=1)
  const A3 = A1 - 2n * BigInt(k) * BigInt(h * h);
  if (!(y3closed > BigInt(y1))) return { viol: 'y3>y1' };
  if (y3closed === BigInt(y2)) return { viol: 'y3!=y2' };
  if (!(A3 < A2)) return { viol: 'A3<A2' };
  if (A3 >= 0n) return { viol: 'A3-NEG' };
  return {
    std: [
      { c: 0, o: A1, y: y1 },
      { c: 1, o: A2, y: y2 },
      { c: k, o: -A3, y: Number(y3closed) },
    ],
    y3: Number(y3closed), A3,
  };
}

module.exports = { famBand, rawBand, classPointsConic, standardAndAssert, SIEVE_PRIMES };
