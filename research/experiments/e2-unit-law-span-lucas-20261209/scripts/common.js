// common.js: shared utilities for E2 branch analysis (s11 lane session 2026-12-09, unit law + span Lucas)
'use strict';
const fs = require('fs');
const B = BigInt;

function isqrtB(n) {
  if (n < 0n) throw new Error('isqrt neg');
  if (n < 2n) return n;
  const bits = BigInt(n.toString(2).length);
  let x = 1n << (bits / 2n + 1n);
  let y = (x + n / x) >> 1n;
  while (y < x) { x = y; y = (x + n / x) >> 1n; }
  if (x * x > n) throw new Error('isqrt bug');
  return x;
}
const isSquareB = n => { if (n < 0n) return null; const s = isqrtB(n); return s * s === n ? s : null; };
const absB = x => x < 0n ? -x : x;
const gcdB = (x, y) => { x = absB(x); y = absB(y); while (y) { const t = x % y; x = y; y = t; } return x; };
const gcd3 = (x, y, z) => gcdB(gcdB(x, y), z);
function frac(n, d) { if (d < 0n) { n = -n; d = -d; } const g = gcdB(n, d) || 1n; return [n / g, d / g]; }
const fMul = (f, g) => frac(f[0] * g[0], f[1] * g[1]);
const fDiv = (f, g) => frac(f[0] * g[1], f[1] * g[0]);
const fEq = (f, g) => f[0] === g[0] && f[1] === g[1];
const fStr = f => f[1] === 1n ? `${f[0]}` : `${f[0]}/${f[1]}`;

// CF fundamental unit of x^2 - D y^2 = 1. Returns [u,v] | 'DEADLINE' | null (cap hit).
// Guards: iteration cap + bit-growth cap (convergents grow ~ log(a0) bits/iter) + deadline ms.
function fundamentalUnit(D, deadline, capIters, bitCap) {
  if (isSquareB(D)) return null;
  const a0 = isqrtB(D);
  const cap = BigInt(capIters || 4000);
  const bcap = BigInt(bitCap || 6000);
  let m = 0n, d = 1n, a = a0;
  let p2 = 0n, p1 = 1n, q2 = 1n, q1 = 0n;
  for (let i = 0n; i < cap; i++) {
    const p = a * p1 + p2, q = a * q1 + q2;
    p2 = p1; p1 = p; q2 = q1; q1 = q;
    if (p1 >> bcap !== 0n) return null; // convergent bit growth beyond sane unit size
    const m2 = d * a - m;
    if ((D - m2 * m2) % d !== 0n) throw new Error('CF inexact (m2)');
    const d2 = (D - m2 * m2) / d;
    if (d2 <= 0n) throw new Error('CF d2 nonpositive');
    const a2 = (a0 + m2) / d2; // floor division (standard CF)
    m = m2; d = d2; a = a2;
    if (d === 1n && p * p - D * q * q === 1n) return [p, q];
    if ((i & 1023n) === 0n && Date.now() > deadline) return 'DEADLINE';
  }
  return null;
}

// branch raw equations (p,q positive ints, order-free):
//   pos: A = 9pq + 2(p-q)^2, B = pq,      C = -2(p-q)^2
//   neg: A = 9pq - 2(p+q)^2, B = pq,      C = +2(p+q)^2
// primitive triple (a,b,c): divide by gcd(A,B,C) (a>0 in census range).
function rawBranch(type, p, q) {
  const pq = p * q;
  if (type === 'pos') { const d = p - q; return [9n * pq + 2n * d * d, pq, -2n * d * d]; }
  if (type === 'neg') { const s = p + q; return [9n * pq - 2n * s * s, pq, 2n * s * s]; }
  throw new Error('type');
}
function primitive(A, Bc, C) {
  let a = A, b = Bc, c = C;
  if (a < 0n) { a = -a; b = -b; c = -c; }
  const g = gcd3(a, b, c) || 1n;
  return [a / g, b / g, c / g];
}
// tau with p>=q convention: sigma0 = 2(p^2-q^2)/(pq), mu = (a-9b)/b, tau = sigma0/mu
function tauOf(a, b, p, q) {
  const sigma0 = frac(2n * (p * p - q * q), p * q);
  const mu = frac(a - 9n * b, b);
  return fDiv(sigma0, mu);
}
const Dfun = (d1, d2, r) => (d1 * d1 + 1n) * (2n * r - 3n * d2) + (d2 * d2 + 4n) * (3n * d1 - r) + (r * r + 9n) * (d2 - 2n * d1);
function spanOf(pt) { let mx = 0n, mn = 0n; for (const v of pt) { if (v > mx) mx = v; if (v < mn) mn = v; } return mx - mn; }
// branch automorphism act^s: (w,r) -> (u w + s b v r, s a v w + u r), s=+1 forward
function actOf(a, b, u, v, w, r, s) {
  return s > 0 ? [u * w + b * v * r, a * v * w + u * r] : [u * w - b * v * r, u * r - a * v * w];
}
function parseBranchTable(path) {
  const out = [];
  for (const line of fs.readFileSync(path, 'utf8').split('\n')) {
    if (!line || line.startsWith('#')) continue;
    const parts = line.split('|').map(s => s.trim());
    const span = Number(parts[0]);
    const wr = parts[1].replace(/[() ]/g, '').split(',').map(B);
    const nm = parts[3].match(/^(pos|neg)\((\d+),(\d+)\)$/);
    if (!nm) throw new Error('name parse: ' + parts[3]);
    out.push({ span, w: wr[0], r: wr[1], type: nm[1], p: B(nm[2]), q: B(nm[3]), name: parts[3], npts: Number(parts[4]) });
  }
  return out;
}
module.exports = { isqrtB, isSquareB, absB, gcdB, gcd3, frac, fMul, fDiv, fEq, fStr, fundamentalUnit, rawBranch, primitive, tauOf, Dfun, spanOf, actOf, parseBranchTable };
