'use strict'; // witness_window.js — machine-verify the witness-window failure criterion (Prop 2').
// Theorem (hand proof in proof.md of this kit): for any finite X of >=5 integer points on a
// common circle, with W(X) = min over 5-subsets of max(range_x, range_y) and D(X) = the same
// in rotated coords (x-y, x+y), X fails (W = D)  <=>  X has a "witness chord": a pair of
// points of X at equal y (horizontal chord) or equal x (vertical chord) with separation
// 2b = W(X), such that >=5 points of X lie in the L1 ball of radius b around the chord
// midpoint.  Generalizes the size-5 box criterion (K2573) to all class sizes, both
// orientations, and all types.  MODE=full: all types, M in (MMIN, MMAX], q0 odd 3..33
// (strict_two_hunt.js enumeration).  MODE=axis: M = m^2 <= SMAX, axis w0, q0 odd 3..QMAX
// (strict_two_sqhunt.js enumeration).  Verifies criterion === (ncut5 === ndiagMin+1) on
// every class; records witness chords for failures.
const fs = require('fs');
const path = require('path');

const MODE = process.env.MODE || 'full';
const MMIN = parseInt(process.env.MMIN || '1000000', 10);
const MMAX = parseInt(process.env.MMAX || '2000000', 10);
const SMAX = parseInt(process.env.SMAX || '10000000', 10);
const QMAX = parseInt(process.env.QMAX || '99', 10);
const Q0S = [];
if (MODE === 'full') { for (let q = 3; q <= 33; q += 2) Q0S.push(q); }
else { for (let q = 3; q <= QMAX; q += 2) Q0S.push(q); }
const LIM = MODE === 'full' ? MMAX : SMAX;

const SPF = new Int32Array(LIM + 1);
for (let i = 2; i <= LIM; i++) { if (SPF[i] === 0) { for (let j = i; j <= LIM; j += i) if (SPF[j] === 0) SPF[j] = i; } }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function gcd3(a, b, q) { return gcd(gcd(Math.abs(a), Math.abs(b)), q); }
function r2(M) {
  let m = M, prod = 1;
  while (m > 1) { const p = SPF[m]; let e = 0; while (m % p === 0) { m /= p; e++; }
    if (p % 4 === 3) { if (e % 2 === 1) return 0; } else if (p % 4 === 1) prod *= (e + 1); }
  return 4 * prod;
}
const ISQ = new Int32Array(LIM + 1).fill(-1);
for (let i = 0; i * i <= LIM; i++) ISQ[i * i] = i;
function repsOf(M) {
  const out = [];
  for (let x = 0; x * x <= M; x++) { const s = M - x * x; const y = ISQ[s]; if (y < 0) continue;
    if (x === 0) { if (y === 0) out.push([0, 0]); else out.push([0, y], [0, -y]); }
    else if (y === 0) out.push([x, 0], [-x, 0]);
    else if (x === y) out.push([x, x], [x, -x], [-x, x], [-x, -x]);
    else out.push([x, y], [x, -y], [-x, y], [-x, -y]); }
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

// Witness chords: pairs at equal y (orient 'h') or equal x (orient 'v') with separation
// 2b === W whose L1 window (radius b around the chord midpoint) holds >= 5 points of X.
// Integer-exact: window test doubled -> |2x - sx| + 2|y - y0| <= 2b (h), 2|x - x0| + |2y - sy| <= 2b (v).
function witnessChords(pts, W) {
  const n = pts.length, chords = [];
  const byY = new Map();
  for (let i = 0; i < n; i++) { const y = pts[i][1]; if (!byY.has(y)) byY.set(y, []); byY.get(y).push(i); }
  for (const [y, idxs] of byY) {
    for (let a = 0; a < idxs.length; a++) for (let b = a + 1; b < idxs.length; b++) {
      const i = idxs[a], j = idxs[b];
      const w2 = Math.abs(pts[i][0] - pts[j][0]); // = 2b
      if (w2 === 0 || w2 !== W) continue;
      const sx = pts[i][0] + pts[j][0];
      let cnt = 0;
      for (let k = 0; k < n; k++)
        if (Math.abs(2 * pts[k][0] - sx) + 2 * Math.abs(pts[k][1] - y) <= w2) cnt++;
      if (cnt >= 5) chords.push({ orient: 'h', x1: pts[i][0], x2: pts[j][0], y, b: w2 / 2, cnt });
    }
  }
  const byX = new Map();
  for (let i = 0; i < n; i++) { const x = pts[i][0]; if (!byX.has(x)) byX.set(x, []); byX.get(x).push(i); }
  for (const [x, idxs] of byX) {
    for (let a = 0; a < idxs.length; a++) for (let b = a + 1; b < idxs.length; b++) {
      const i = idxs[a], j = idxs[b];
      const w2 = Math.abs(pts[i][1] - pts[j][1]); // = 2b
      if (w2 === 0 || w2 !== W) continue;
      const sy = pts[i][1] + pts[j][1];
      let cnt = 0;
      for (let k = 0; k < n; k++)
        if (2 * Math.abs(pts[k][0] - x) + Math.abs(2 * pts[k][1] - sy) <= w2) cnt++;
      if (cnt >= 5) chords.push({ orient: 'v', x, y1: pts[i][1], y2: pts[j][1], b: w2 / 2, cnt });
    }
  }
  return chords;
}

const t0 = Date.now();
let classes = 0, fails = 0, critTrue = 0, mismatches = 0;
const mismatchList = [];
const witnesses = []; // capped
const WITCAP = 500;
function consider(pts, meta) {
  const n = ncut5Of(pts), d = ndiagMinOf(pts);
  classes++;
  const f = n === d + 1;
  if (f) fails++;
  const W = n - 1;
  const chords = witnessChords(pts, W);
  const crit = chords.length > 0;
  if (crit) critTrue++;
  if (crit !== f) { mismatches++; if (mismatchList.length < 50) mismatchList.push({ meta, pts, n, d, W, chords }); }
  if (f && witnesses.length < WITCAP) witnesses.push({ meta, size: pts.length, n, d, W, chords });
}

if (MODE === 'full') {
  for (let M = MMIN + 1; M <= MMAX; M++) {
    if (M % 4 === 3) continue;
    if (r2(M) === 0) continue;
    const R = repsOf(M);
    for (const q0 of Q0S) {
      const res = M % q0;
      const byRes = w0List(q0)[res];
      if (byRes.length === 0) continue;
      const buckets = new Map();
      for (const z of R) { const key = modq(z[0], q0) * q0 + modq(z[1], q0); if (!buckets.has(key)) buckets.set(key, []); buckets.get(key).push(z); }
      for (const w0 of byRes) {
        const zs = buckets.get(modq(-w0[0], q0) * q0 + modq(-w0[1], q0));
        if (!zs || zs.length < 5) continue;
        const pts = zs.map(z => [(z[0] + w0[0]) / q0, (z[1] + w0[1]) / q0]);
        consider(pts, { q0, M, w0: w0.slice() });
      }
    }
  }
} else {
  for (let m = 2; m * m <= SMAX; m++) {
    const M = m * m;
    if (r2(M) === 0) continue;
    const R = repsOf(M);
    for (const q0 of Q0S) {
      const res = M % q0;
      for (let b = 1; b < q0; b++) {
        if ((b * b) % q0 !== res) continue;
        if (gcd(b, q0) !== 1) continue;
        for (const axis of [0, 1]) {
          const w0 = axis === 0 ? [0, b] : [b, 0];
          const zs = R.filter(z => modq(z[0], q0) === modq(-w0[0], q0) && modq(z[1], q0) === modq(-w0[1], q0));
          if (zs.length < 5) continue;
          const pts = zs.map(z => [(z[0] + w0[0]) / q0, (z[1] + w0[1]) / q0]);
          consider(pts, { q0, M, m, w0: w0.slice(), axis });
        }
      }
    }
  }
}
const tag = MODE === 'full' ? `full-${MMIN}-${MMAX}` : `axis-${SMAX}-${QMAX}`;
const out = { meta: { script: 'witness_window.js', mode: MODE, MMIN, MMAX, SMAX, QMAX, elapsedMs: null },
  classes, failures: fails, criterionTrue: critTrue, mismatches, mismatchList, witnessCount: witnesses.length, witnesses };
fs.writeFileSync(path.join(__dirname, `outputs-wit-${tag}.json`), JSON.stringify(out, null, 1));
console.log('classes', classes, 'failures', fails, 'critTrue', critTrue, 'mismatches', mismatches, 'elapsed', Date.now() - t0, 'ms');
