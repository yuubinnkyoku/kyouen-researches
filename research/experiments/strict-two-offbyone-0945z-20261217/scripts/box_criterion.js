'use strict'; // box_criterion.js — verify the size-5 axis-class failure criterion both directions.
// Theorem (hand-derived): a size-5 type c class X = {(0,y0),(+-a,y1),(+-b,y2)} (b = max|x|,
// chord = (+-b,y2)) fails (ncut5 = ndiagMin+1)  <=>  |y0-y2| <= b  &&  |y1-y2| <= b-a
// && y-range <= 2b.  Type d is the transpose.  Also census: size-5 / odd-size axis class
// => M is a perfect square.
const fs = require('fs');
const path = require('path');
const SMAX = parseInt(process.env.SMAX || '10000000', 10);
const QMAX = parseInt(process.env.QMAX || '99', 10);
const Q0S = []; for (let q = 3; q <= QMAX; q += 2) Q0S.push(q);

const SPF = new Int32Array(SMAX + 1);
for (let i = 2; i <= SMAX; i++) { if (SPF[i] === 0) { for (let j = i; j <= SMAX; j += i) if (SPF[j] === 0) SPF[j] = i; } }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function r2(M) {
  let m = M, prod = 1;
  while (m > 1) { const p = SPF[m]; let e = 0; while (m % p === 0) { m /= p; e++; }
    if (p % 4 === 3) { if (e % 2 === 1) return 0; } else if (p % 4 === 1) prod *= (e + 1); }
  return 4 * prod;
}
const ISQ = new Int32Array(SMAX + 1).fill(-1);
for (let i = 0; i * i <= SMAX; i++) ISQ[i * i] = i;
function repsOf(M) {
  const out = [];
  for (let x = 0; x * x <= M; x++) { const s = M - x * x; const y = ISQ[s]; if (y < 0) continue;
    if (x === 0) { if (y === 0) out.push([0, 0]); else out.push([0, y], [0, -y]); }
    else if (y === 0) out.push([x, 0], [-x, 0]);
    else if (x === y) out.push([x, x], [x, -x], [-x, x], [-x, -x]);
    else out.push([x, y], [x, -y], [-x, y], [-x, -y]); }
  return out;
}
function modq(v, q) { return ((v % q) + q) % q; }
function minWindow5(pts) {
  const n = pts.length; if (n < 5) return null;
  const px = pts.slice().sort((p, r) => p[0] - r[0] || p[1] - r[1]);
  const xs = new Array(n); for (let i = 0; i < n; i++) xs[i] = px[i][0];
  let ymin = Infinity, ymax = -Infinity;
  for (const p of pts) { if (p[1] < ymin) ymin = p[1]; if (p[1] > ymax) ymax = p[1]; }
  let lo = 0, hi = Math.max(xs[n - 1] - xs[0], ymax - ymin);
  const ys = new Array(n);
  const check = (w) => { let j = 0;
    for (let i = 0; i < n; i++) { if (j < i) j = i;
      while (j + 1 < n && xs[j + 1] <= xs[i] + w) j++;
      const k = j - i + 1;
      if (k >= 5) { let m = 0; for (let t = i; t <= j; t++) ys[m++] = px[t][1];
        const s = ys.slice(0, m).sort((x, y) => x - y);
        for (let t = 0; t + 4 < m; t++) if (s[t + 4] - s[t] <= w) return true; } }
    return false; };
  while (lo < hi) { const mid = (lo + hi) >> 1; if (check(mid)) hi = mid; else lo = mid + 1; }
  return lo;
}
function ncut5Of(pts) { const w = minWindow5(pts); return w === null ? null : w + 1; }
function ndiagMinOf(pts) { return minWindow5(pts.map(p => [p[0] - p[1], p[0] + p[1]])); }

let size5 = 0, size5Fails = 0, size5CritTrue = 0, mismatches = 0, oddSize = 0, oddSizeNonSquare = 0, size5NonSquare = 0;
const mismatchList = [];
for (let m = 2; m * m <= SMAX; m++) {
  const M = m * m;
  if (r2(M) === 0) continue;
  const R = repsOf(M);
  for (const q0 of Q0S) {
    const res = M % q0;
    for (let b = 1; b < q0; b++) {
      if ((b * b) % q0 !== res || gcd(b, q0) !== 1) continue;
      for (const axis of [0, 1]) {
        const w0 = axis === 0 ? [0, b] : [b, 0];
        const zs = R.filter(z => modq(z[0], q0) === modq(-w0[0], q0) && modq(z[1], q0) === modq(-w0[1], q0));
        if (zs.length < 5) continue;
        const pts = zs.map(z => [(z[0] + w0[0]) / q0, (z[1] + w0[1]) / q0]);
        if (pts.length % 2 === 1) { oddSize++; if (ISQ[M] < 0) oddSizeNonSquare++; }
        if (pts.length !== 5) continue;
        size5++; if (ISQ[M] < 0) size5NonSquare++;
        // type c: x-symmetric.  work in the symmetric coordinate: for type d transpose.
        const P = axis === 0 ? pts : pts.map(p => [p[1], p[0]]);
        // structure: one x=0 point, two +-pairs
        const zero = P.filter(p => p[0] === 0);
        const pos = P.filter(p => p[0] > 0).sort((r, s) => r[0] - s[0]);
        if (zero.length !== 1 || pos.length !== 2) { mismatches++; mismatchList.push({ M, q0, w0, why: 'structure' }); continue; }
        const y0 = zero[0][1];
        const [p1, p2] = pos; // a < b
        const a = p1[0], y1 = p1[1], bb = p2[0], y2 = p2[1];
        // verify pair symmetry
        const neg = P.filter(p => p[0] < 0);
        if (neg.length !== 2 || !neg.some(p => p[0] === -a && p[1] === y1) || !neg.some(p => p[0] === -bb && p[1] === y2)) {
          mismatches++; mismatchList.push({ M, q0, w0, why: 'symmetry' }); continue;
        }
        const yr = Math.max(y0, y1, y2) - Math.min(y0, y1, y2);
        const crit = Math.abs(y0 - y2) <= bb && Math.abs(y1 - y2) <= bb - a && yr <= 2 * bb;
        const n = ncut5Of(pts), d = ndiagMinOf(pts);
        const fails = n === d + 1;
        if (fails) size5Fails++;
        if (crit) size5CritTrue++;
        if (crit !== fails) { mismatches++; mismatchList.push({ M, q0, w0, axis, pts: P, n, d, crit, fails }); }
      }
    }
  }
}
const out = { meta: { script: 'box_criterion.js', SMAX, QMAX },
  size5Classes: size5, size5NonSquare, size5Fails, size5CritTrue, mismatches, mismatchList,
  oddSizeAxisClasses: oddSize, oddSizeNonSquare };
fs.writeFileSync(path.join(__dirname, `outputs-boxcriterion-${SMAX}-${QMAX}.json`), JSON.stringify(out, null, 1));
console.log(JSON.stringify({ size5, size5NonSquare, size5Fails, size5CritTrue, mismatches, oddSize, oddSizeNonSquare }));
