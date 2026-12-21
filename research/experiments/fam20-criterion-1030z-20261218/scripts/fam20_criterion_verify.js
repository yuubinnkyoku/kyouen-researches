'use strict';
// fam20_criterion_verify.js — verify: W(X) = min(2B, max(T,B), T+S); failure ⟺ p >= 4a
// brute-force C(20,5) validation on all p<=3000 (published) + random sample up to PMAX.
const fs = require('fs');
function isqrt(n){ n = BigInt(n); let r = BigInt(Math.floor(Math.sqrt(Number(n)))); while (r*r > n) r--; while ((r+1n)*(r+1n) <= n) r++; return r; }
function isPrime(n){ for (let d = 2n; d*d <= n; d++) if (n % d === 0n) return false; return n > 1n; }
function gauss(p){ for (let v = 1n; v*v < p; v++){ const u = isqrt(p - v*v); if (u > v && u*u + v*v === p) return [u, v]; } return null; }
// 20 points from (u,v): units x {pi^4, p*pi^2, m, p*conj(pi)^2, conj(pi)^4}
function points20(p, u, v) {
  const m = p * p;
  // pi^2 = (u^2-v^2) + i(2uv); p*pi^2 ; pi^4 = (pi^2)^2
  const q = u*u - v*v, r = 2n*u*v;
  const bases = [];
  // p*pi^2: (p*q, p*r); pi^4: (q*q - r*r, 2*q*r); m: (m, 0); conj variants give (x,-y) which are covered by units
  const bx = [p*q, p*r];           // p*pi^2
  const cx = [q*q - r*r, 2n*q*r];   // pi^4
  bases.push([m, 0n], bx, [bx[0], -bx[1]], cx, [cx[0], -cx[1]]);
  const pts = [];
  for (const [x, y] of bases) {
    pts.push([x, y], [-y, x], [-x, -y], [y, -x]);
  }
  return pts.map(([x, y]) => [Number(x), Number(y)]); // 20 points (exact: values < 2^53)
}
function bruteWD(pts) {
  const n = pts.length;
  let W = Infinity, D = Infinity;
  const tp = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const rec = (start, cur) => {
    if (cur.length === 5) {
      let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
      for (const i of cur) { const p = pts[i]; if (p[0] < x0) x0 = p[0]; if (p[0] > x1) x1 = p[0]; if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; }
      const w = Math.max(x1 - x0, y1 - y0);
      if (w < W) W = w;
      let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity;
      for (const i of cur) { const p = tp[i]; if (p[0] < u0) u0 = p[0]; if (p[0] > u1) u1 = p[0]; if (p[1] < v0) v0 = p[1]; if (p[1] > v1) v1 = p[1]; }
      const d = Math.max(u1 - u0, v1 - v0);
      if (d < D) D = d;
      return;
    }
    for (let i = start; i < n; i++) { cur.push(i); rec(i + 1, cur); cur.pop(); }
  };
  rec(0, []);
  return { W: Number(W), D: Number(D) };
}
// candidate formulas (Number arithmetic OK up to 2^53; p<=1e6: m=p^2<=1e12, B=2ab<=p^2... values < 2^53 ✓)
function candWD(p, u, v) {
  const qq = Math.abs(Number(u*u - v*v)), rr = Number(2n*u*v);
  const a = Math.min(qq, rr), b = Math.max(qq, rr);
  const P = Number(p);
  const m = P * P, A = P * a, T = P * b, B = 2 * a * b, S = b * b - a * a;
  const W = Math.min(2 * B, Math.max(T, B), T + S);
  // D candidates: F, VTB, St3, D1
  const wd = (pts) => {
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity;
    for (const [x, y] of pts) {
      if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
      const uu = x - y, vv = x + y;
      if (uu < u0) u0 = uu; if (uu > u1) u1 = uu; if (vv < v0) v0 = vv; if (vv > v1) v1 = vv;
    }
    return { W: Math.max(x1 - x0, y1 - y0), D: Math.max(u1 - u0, v1 - v0) };
  };
  const F = [[m, 0], [T, -A], [T, A], [S, -B], [S, B]];
  const VTB = [[m, 0], [T, -A], [T, A], [B, S], [B, -S]];
  const St3 = [[m, 0], [A, T], [T, A], [B, S], [B, -S]];
  const D1 = [[m, 0], [T, -A], [T, A], [B, S], [S, B]];
  const D = Math.min(wd(F).D, wd(VTB).D, wd(St3).D, wd(D1).D);
  return { a, b, W, D, fail: W === D, pred: P >= 4 * a };
}
// ---- Part 1: all published primes p<=3000, brute vs candidates vs criterion
const rows = JSON.parse(fs.readFileSync('/home/user/work/fam20-pmax3000.json', 'utf8'));
let bad = 0, badCrit = 0, n1 = 0;
for (const r of rows) {
  if (r.W === undefined) continue;
  n1++;
  const p = BigInt(r.p), [u, v] = gauss(p);
  const c = candWD(p, u, v);
  if (c.W !== r.W || c.D !== r.D) { bad++; console.log('CAND MISMATCH p=' + r.p, JSON.stringify(c), 'vs', r.W, r.D); }
  if (c.fail !== r.fail || c.fail !== c.pred) { badCrit++; console.log('CRIT MISMATCH p=' + r.p, JSON.stringify(c)); }
}
console.log('published 211: cand mismatches=' + bad + ' criterion mismatches=' + badCrit);
// ---- Part 2: extend to PMAX with candidates only; brute-validate sample
const PMAX = BigInt(process.env.PMAX || '1000000');
const primes = [];
for (let p = 5n; p <= PMAX; p += 4n) if (isPrime(p)) primes.push(p);
console.log('primes 1 mod 4 up to ' + PMAX + ':', primes.length);
let fails = 0, critBad = 0, tMin = Infinity, tMaxNear = 0;
const failList = [], critOnly = [];
for (const p of primes) {
  const [u, v] = gauss(p);
  const c = candWD(p, u, v);
  if (c.fail !== c.pred) critBad++;
  if (c.fail) { fails++; failList.push({ p: Number(p), t: c.b / c.a }); }
}
console.log('candidate-based: failures=' + fails + ' criterion mismatches=' + critBad);
// closest failures to the boundary t=sqrt(15)~3.7320508:
failList.sort((x, y) => x.t - y.t);
console.log('smallest-t failures (near boundary sqrt(15)=3.87298):');
for (const f of failList.slice(0, 8)) console.log('  p=' + f.p + ' t=' + f.t.toFixed(6));
// largest non-failure t: scan
let nfMax = 0, nfMaxP = 0;
for (const p of primes) {
  const [u, v] = gauss(p);
  const qq = Math.abs(Number(u*u - v*v)), rr = Number(2n*u*v);
  const a = Math.min(qq, rr), b = Math.max(qq, rr);
  const t = b / a;
  if (!(Number(p) >= 4 * a) && t > nfMax) { nfMax = t; nfMaxP = Number(p); }
}
console.log('largest non-failure t=' + nfMax.toFixed(6) + ' at p=' + nfMaxP + ' (boundary 3.8729833)');
// brute-force validation: all primes with t in (3.0, 5.0) up to PMAX (boundary region) + 300 random
const toBrute = [];
for (const p of primes) {
  const [u, v] = gauss(p);
  const qq = Math.abs(Number(u*u - v*v)), rr = Number(2n*u*v);
  const t = Math.max(qq, rr) / Math.min(qq, rr);
  if (t > 3.0 && t < 5.0) toBrute.push(p);
}
const rnd = [];
for (let i = 0; i < 300; i++) rnd.push(primes[Math.floor(Math.random() * primes.length)]);
const sample = [...new Set([...toBrute.slice(0, 400), ...rnd])];
console.log('brute validation sample:', sample.length, '(boundary-region:', toBrute.length + ')');
let bruteBad = 0;
for (const p of sample) {
  const [u, v] = gauss(p);
  const pts = points20(p, u, v);
  if (pts.length !== 20) { console.log('SIZE!=20 p=' + p); continue; }
  const { W, D } = bruteWD(pts);
  const c = candWD(p, u, v);
  if (W !== c.W || D !== c.D || (W === D) !== c.fail) { bruteBad++; console.log('BRUTE MISMATCH p=' + p, W, D, JSON.stringify(c)); }
}
console.log('brute validation mismatches:', bruteBad);
fs.writeFileSync('/home/user/work/fam20-extend-' + PMAX + '.json', JSON.stringify({ PMAX: Number(PMAX), nPrimes: primes.length, nFail: fails, critBad, bruteSample: sample.length, bruteBad, failList: failList.map(f => f.p) }));
