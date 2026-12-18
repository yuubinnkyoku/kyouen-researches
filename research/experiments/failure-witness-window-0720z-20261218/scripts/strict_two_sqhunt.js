'use strict'; // strict_two_sqhunt.js — failure hunt on square M = m^2 <= SMAX, axis classes only
// (type c/d), q0 odd 3..QMAX.  Justified by Lemma 2 (hand proof, machine-checked on all
// known failures): failure => type c or d.  Records failures + census + r-histogram.
const fs = require('fs');
const path = require('path');

const SMAX = parseInt(process.env.SMAX || '10000000', 10);
const QMAX = parseInt(process.env.QMAX || '99', 10);
const Q0S = [];
for (let q = 3; q <= QMAX; q += 2) Q0S.push(q);

const MMAX = SMAX;
const SPF = new Int32Array(MMAX + 1);
for (let i = 2; i <= MMAX; i++) {
  if (SPF[i] === 0) { for (let j = i; j <= MMAX; j += i) if (SPF[j] === 0) SPF[j] = i; }
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function gcd3(a, b, q) { return gcd(gcd(Math.abs(a), Math.abs(b)), q); }
function r2(M) {
  let m = M, prod = 1;
  while (m > 1) {
    const p = SPF[m]; let e = 0;
    while (m % p === 0) { m /= p; e++; }
    if (p % 4 === 3) { if (e % 2 === 1) return 0; }
    else if (p % 4 === 1) prod *= (e + 1);
  }
  return 4 * prod;
}
const ISQ = new Int32Array(MMAX + 1).fill(-1);
for (let i = 0; i * i <= MMAX; i++) ISQ[i * i] = i;
function repsOf(M) {
  const out = [];
  for (let x = 0; x * x <= M; x++) {
    const s = M - x * x; const y = ISQ[s];
    if (y < 0) continue;
    if (x === 0) { if (y === 0) out.push([0, 0]); else out.push([0, y], [0, -y]); }
    else if (y === 0) out.push([x, 0], [-x, 0]);
    else if (x === y) out.push([x, x], [x, -x], [-x, x], [-x, -x]);
    else out.push([x, y], [x, -y], [-x, y], [-x, -y]);
  }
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
  const check = (w) => {
    let j = 0;
    for (let i = 0; i < n; i++) {
      if (j < i) j = i;
      while (j + 1 < n && xs[j + 1] <= xs[i] + w) j++;
      const k = j - i + 1;
      if (k >= 5) {
        let m = 0;
        for (let t = i; t <= j; t++) ys[m++] = px[t][1];
        const s = ys.slice(0, m).sort((x, y) => x - y);
        for (let t = 0; t + 4 < m; t++) if (s[t + 4] - s[t] <= w) return true;
      }
    }
    return false;
  };
  while (lo < hi) { const mid = (lo + hi) >> 1; if (check(mid)) hi = mid; else lo = mid + 1; }
  return lo;
}
function ncut5Of(pts) { const w = minWindow5(pts); return w === null ? null : w + 1; }
function ndiagMinOf(pts) { return minWindow5(pts.map(p => [p[0] - p[1], p[0] + p[1]])); }

const t0 = Date.now();
let classes = 0;
const failures = [];
const rHist = new Map(); // exact reduced fraction d/s for square-M axis classes
for (let m = 2; m * m <= SMAX; m++) {
  const M = m * m;
  if (r2(M) === 0) continue;
  const R = repsOf(M);
  for (const q0 of Q0S) {
    const res = M % q0;
    // axis w0 only: (0,b) and (b,0), gcd(b,q0)=1, b in [1,q0)
    for (let b = 1; b < q0; b++) {
      if ((b * b) % q0 !== res) continue;
      if (gcd(b, q0) !== 1) continue;
      for (const axis of [0, 1]) {
        const w0 = axis === 0 ? [0, b] : [b, 0];
        const zs = R.filter(z => modq(z[0], q0) === modq(-w0[0], q0) && modq(z[1], q0) === modq(-w0[1], q0));
        if (zs.length < 5) continue;
        const pts = zs.map(z => [(z[0] + w0[0]) / q0, (z[1] + w0[1]) / q0]);
        const n = ncut5Of(pts), d = ndiagMinOf(pts);
        classes++;
        const s = n - 1;
        const g = gcd(d, s);
        const key = (d / g) + '/' + (s / g);
        rHist.set(key, (rHist.get(key) || 0) + 1);
        if (n === d + 1) {
          failures.push({ q0, M, m, w0: w0.slice(), size: pts.length, n, d,
            slack: 2 * n - 4 - d, type: axis === 0 ? 'c' : 'd' });
        }
      }
    }
  }
}
const out = { meta: { script: 'strict_two_sqhunt.js', SMAX, QMAX, elapsedMs: null },
  classes, failures: failures.length, failureList: failures,
  rHist: Object.fromEntries([...rHist.entries()].sort((a, b) => parseInt(a[0]) - parseInt(b[0]))) };
fs.writeFileSync(path.join(__dirname, `outputs-sqhunt-${SMAX}-${QMAX}.json`), JSON.stringify(out, null, 1));
console.log('classes', classes, 'failures', failures.length, 'elapsed', Date.now() - t0, 'ms');
