'use strict'; // strict_two_hunt.js — failure hunt, full type, M in (MMIN, MMAX], q0 odd 3..33.
// Records every class (>=5 pts) with ncut5 === ndiagMin+1 ("failure") plus census counts.
const fs = require('fs');
const path = require('path');

const MMIN = parseInt(process.env.MMIN || '1000000', 10);
const MMAX = parseInt(process.env.MMAX || '2000000', 10);
const Q0S = [];
for (let q = 3; q <= 33; q += 2) Q0S.push(q);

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
const W0 = new Map();
function w0List(q0) {
  if (W0.has(q0)) return W0.get(q0);
  const byRes = Array.from({ length: q0 }, () => []);
  for (let a = 0; a < q0; a++) for (let b = 0; b < q0; b++)
    if (gcd3(a, b, q0) === 1) byRes[(a * a + b * b) % q0].push([a, b]);
  W0.set(q0, byRes); return byRes;
}
function modq(v, q) { return ((v % q) + q) % q; }
function typeOf(w0, q0) {
  const a = w0[0], b = w0[1]; const t = [];
  if ((a + b) % q0 === 0) t.push('a');
  if (a === b) t.push('b');
  if (a === 0) t.push('c');
  if (b === 0) t.push('d');
  return t.length ? t[0] : 'asym';
}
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
let classes = 0, byType = {}, sqClasses = 0;
const failures = [];
for (let M = MMIN + 1; M <= MMAX; M++) {
  if (M % 4 === 3) continue; // no reps... actually r2 handles; keep for speed? 4k+3 has no reps? x^2+y^2=4k+3 impossible? x^2+y^2 mod 4 in {0,1,2}: so M≡3 mod4 impossible ✓
  if (r2(M) === 0) continue;
  const R = repsOf(M);
  for (const q0 of Q0S) {
    const res = M % q0;
    const byRes = w0List(q0)[res];
    if (byRes.length === 0) continue;
    const buckets = new Map();
    for (const z of R) { const key = modq(z[0], q0) * q0 + modq(z[1], q0); (buckets.get(key) || buckets.set(key, []).get(key)).push(z); }
    for (const w0 of byRes) {
      const zs = buckets.get(modq(-w0[0], q0) * q0 + modq(-w0[1], q0));
      if (!zs || zs.length < 5) continue;
      const pts = zs.map(z => [(z[0] + w0[0]) / q0, (z[1] + w0[1]) / q0]);
      const n = ncut5Of(pts), d = ndiagMinOf(pts);
      classes++; const t = typeOf(w0, q0); byType[t] = (byType[t] || 0) + 1;
      if (ISQ[M] >= 0) sqClasses++;
      if (n === d + 1) {
        failures.push({ q0, M, w0: w0.slice(), size: pts.length, n, d,
          slack: 2 * n - 4 - d, type: t, isSquare: ISQ[M] >= 0, m: ISQ[M] >= 0 ? ISQ[M] : null });
      }
    }
  }
}
const out = { meta: { script: 'strict_two_hunt.js', MMIN, MMAX, q0s: Q0S, elapsedMs: null },
  classes, byType, sqClasses, failures: failures.length, failureList: failures };
out.meta.elapsedMs = null;
fs.writeFileSync(path.join(__dirname, `outputs-hunt-${MMIN}-${MMAX}.json`), JSON.stringify(out, null, 1));
console.log('classes', classes, 'failures', failures.length, 'elapsed', Date.now() - t0, 'ms');
