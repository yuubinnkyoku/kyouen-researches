#!/usr/bin/env node
'use strict';
// q0=2 type c/d coset failure census + witness orientation dichotomy analysis
// Definitions follow K2572/K2615/K2622 (proof.md of eps1-axis-lemma-1245z):
//   C_m = {(x,y) in Z^2 : x^2+y^2 = m^2}, m odd
//   A = {p in C_m : x odd} (type d), B = {p in C_m : x even} (type c)
//   W(X) = min over 5-subsets Q of max(range_x(Q), range_y(Q))
//   D(X) = W(T(X)), T(x,y) = (x-y, x+y)
//   failure(X) iff W(X) === D(X)
// Witness chord (K2615): failure => exists mirror-pair chord (equal y or equal x,
// coordinate diff = W(X)) whose closed L1 window (center = chord midpoint,
// radius W/2) contains >= 5 points of X.
// Dichotomy under test (this session): for B (x even), a horizontal chord
// (Â±b,t2) in B requires b even => W/2 even => W â¡ 0 mod 4; a vertical chord
// (t1,Â±c) in B requires c odd => W/2 odd => W â¡ 2 mod 4. Exactly one
// orientation is parity-possible for a given W. Same for A with roles swapped.
// Usage: node q02_orientation.js MLO MHI OUT.json

const MLO = parseInt(process.argv[2] || '1', 10);
const MHI = parseInt(process.argv[3] || '2000', 10);
const OUT = process.argv[4] || 'out.json';

function isqrt(n) {
  let r = Math.round(Math.sqrt(n));
  while (r > 0 && r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}

function circlePoints(m) {
  const m2 = m * m, pts = [];
  for (let x = 0; x <= m; x++) {
    const r = m2 - x * x;
    const y = isqrt(r);
    if (y * y === r) {
      pts.push([x, y]);
      if (y > 0) pts.push([x, -y]);
      if (x > 0) { pts.push([-x, y]); if (y > 0) pts.push([-x, -y]); }
    }
  }
  return pts;
}

// sieve: odd m that have at least one prime factor â¡ 1 mod 4
// (otherwise r2(m^2) = 4 and both cosets have size 2 < 5)
const split = new Uint8Array(MHI + 1);
for (let p = 5; p <= MHI; p += 4) {
  // p odd, p â¡ 1 mod 4; test primality by trial division (cheap enough once)
  let isP = true;
  for (let d = 3; d * d <= p; d += 2) if (p % d === 0) { isP = false; break; }
  if (!isP) continue;
  for (let k = p; k <= MHI; k += p) split[k] = 1;
}

// exact W(X) for integer point set: min over 5-subsets of max(range_x, range_y)
// = minimal side w of an axis-aligned square containing >= 5 points of X.
function spanW(pts) {
  const n = pts.length;
  if (n < 5) return -1;
  const byY = pts.slice().sort((a, b) => a[1] - b[1] || a[0] - b[0]);
  const ys = new Int32Array(n), yx = new Int32Array(n);
  for (let j = 0; j < n; j++) { ys[j] = byY[j][1]; yx[j] = byY[j][0]; }
  const xs = new Int32Array(n);
  for (let i = 0; i < n; i++) xs[i] = pts[i][0];
  let maxR = 0;
  for (let i = 0; i < n; i++) {
    if (pts[i][0] > maxR) maxR = pts[i][0];
    if (-pts[i][0] > maxR) maxR = -pts[i][0];
    if (pts[i][1] > maxR) maxR = pts[i][1];
    if (-pts[i][1] > maxR) maxR = -pts[i][1];
  }
  const col = new Int32Array(n);
  function check(w) {
    for (let i = 0; i < n; i++) {
      const x0 = xs[i], x1 = x0 + w;
      let k = 0;
      for (let j = 0; j < n; j++) { const xx = yx[j]; if (xx >= x0 && xx <= x1) col[k++] = ys[j]; }
      if (k < 5) continue;
      let lo = 0;
      for (let hi = 0; hi < k; hi++) {
        while (col[hi] - col[lo] > w) lo++;
        if (hi - lo + 1 >= 5) return true;
      }
    }
    return false;
  }
  let lo = 0, hi = 2 * maxR; // check(hi) true: all points fit
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (check(mid)) hi = mid; else lo = mid + 1;
  }
  return lo;
}

function windowCount(S, cx, cy, r) {
  let c = 0;
  for (const p of S) if (Math.abs(p[0] - cx) + Math.abs(p[1] - cy) <= r) c++;
  return c;
}

function inSet(S, x, y) {
  for (const p of S) if (p[0] === x && p[1] === y) return true;
  return false;
}

// enumerate ALL mirror-pair chords of S (horizontal: equal y pair; vertical: equal x pair)
// returns list of {orient:'h'|'v', diff, cx, cy, count}
function allChords(S) {
  const out = [];
  const seen = new Set();
  for (const p of S) {
    // horizontal partner
    if (p[0] > 0 && inSet(S, -p[0], p[1])) {
      const key = 'h' + p[1];
      if (!seen.has(key)) {
        seen.add(key);
        const b = p[0], t2 = p[1];
        out.push({ orient: 'h', diff: 2 * b, cx: 0, cy: t2, r: b, count: windowCount(S, 0, t2, b), pts: [[b, t2], [-b, t2]] });
      }
    }
    if (p[1] > 0 && inSet(S, p[0], -p[1])) {
      const key = 'v' + p[0];
      if (!seen.has(key)) {
        seen.add(key);
        const c = p[1], t1 = p[0];
        out.push({ orient: 'v', diff: 2 * c, cx: t1, cy: 0, r: c, count: windowCount(S, t1, 0, c), pts: [[t1, c], [t1, -c]] });
      }
    }
  }
  return out;
}

function witnessAnalysis(S, m, w, xParity) {
  // xParity: 'even' (type c / B) or 'odd' (type d / A)
  const res = { w, half: w / 2, chordSquare: null, orientation: null, horizontal: null, vertical: null, allBigChords: null, k2615OK: null };
  if (w % 2 !== 0) { res.error = 'W odd'; return res; }
  const half = w / 2;
  const rem = m * m - half * half;
  const t = isqrt(rem);
  res.chordSquare = (t * t === rem);
  if (t * t === rem && t > 0) {
    // horizontal candidate (Â±half, Â±t): x = half must match xParity
    const hOK = (xParity === 'even' ? half % 2 === 0 : half % 2 === 1);
    // vertical candidate (Â±t, Â±half): x = t must match xParity
    const vOK = (xParity === 'even' ? t % 2 === 0 : t % 2 === 1);
    if (hOK) {
      const cpos = windowCount(S, 0, t, half);
      const cneg = windowCount(S, 0, -t, half);
      const chordIn = inSet(S, half, t) && inSet(S, -half, t);
      res.horizontal = { t2: t, countPos: cpos, countNeg: cneg, chordInS: chordIn };
    }
    if (vOK) {
      const cpos = windowCount(S, t, 0, half);
      const cneg = windowCount(S, -t, 0, half);
      const chordIn = inSet(S, t, half) && inSet(S, t, -half);
      res.vertical = { t1: t, countPos: cpos, countNeg: cneg, chordInS: chordIn };
    }
    // orientation forced by parity of half:
    res.orientation = (xParity === 'even' ? (half % 2 === 0 ? 'h' : 'v') : (half % 2 === 1 ? 'h' : 'v'));
  }
  // full chord enumeration and K2615 verification
  const chords = allChords(S);
  const big = chords.filter(c => c.count >= 5);
  res.allBigChords = big.map(c => ({ orient: c.orient, diff: c.diff, count: c.count }));
  const witness = big.filter(c => c.diff === w);
  res.k2615OK = witness.length > 0;
  res.minBigDiff = big.length ? Math.min(...big.map(c => c.diff)) : null;
  return res;
}

// ---- main ----
const t0 = Date.now();
const failures = [];
const wmod2Classes = [];
const allClasses = [];
const stats = {
  mLo: MLO, mHi: MHI, classesChecked: 0, pairsChecked: 0,
  failPairs: 0, failClasses: 0,
  transposeMismatch: 0, // W(A)!=W(B) or D(A)!=D(B) or failA!=failB
  wmod4_B: { '0': 0, '2': 0 }, // distribution of W(B) mod 4 over all checked B
  wmod4_B_nonfail: { '0': 0, '2': 0 },
  wmod4_B_fail: { '0': 0, '2': 0 },
  wOdd: 0, k2615Violation: 0, chordSquareMissing: 0, minBigDiffMismatch: 0,
  failSizes: {}, sizeHist: {}, anchorChecks: {}
};

for (let m = MLO | 1; m <= MHI; m += 2) {
  if (!split[m]) continue;
  const pts = circlePoints(m);
  if (pts.length < 10) continue;
  const A = pts.filter(p => (p[0] & 1) === 1);
  const B = pts.filter(p => (p[0] & 1) === 0);
  if (A.length !== B.length || A.length * 2 !== pts.length) { stats.transposeMismatch++; continue; }
  stats.pairsChecked++;
  const WA = spanW(A), WB = spanW(B);
  const DA = spanW(A.map(p => [p[0] - p[1], p[0] + p[1]]));
  const DB = spanW(B.map(p => [p[0] - p[1], p[0] + p[1]]));
  stats.classesChecked += 2;
  const failA = WA === DA, failB = WB === DB;
  if (WA !== WB || DA !== DB || failA !== failB) stats.transposeMismatch++;
  if (WB % 2 !== 0 || WA % 2 !== 0) stats.wOdd++;
  const sz = B.length;
  stats.sizeHist[sz] = (stats.sizeHist[sz] || 0) + 1;
  const wb4 = WB % 4;
  stats.wmod4_B[wb4] = (stats.wmod4_B[wb4] || 0) + 1;
  if (!failB) {
    stats.wmod4_B_nonfail[wb4] = (stats.wmod4_B_nonfail[wb4] || 0) + 1;
    if (wb4 === 2) wmod2Classes.push({ m, size: sz, W: WB, D: DB, gap: DB - WB });
    allClasses.push([m, sz, WB, DB]);
  }
  if (failA || failB) {
    if (!(failA && failB)) { stats.transposeMismatch++; }
    stats.failPairs++;
    stats.failClasses += (failA ? 1 : 0) + (failB ? 1 : 0);
    stats.failSizes[sz] = (stats.failSizes[sz] || 0) + 1;
    stats.wmod4_B_fail[wb4] = (stats.wmod4_B_fail[wb4] || 0) + 1;
    const anaB = witnessAnalysis(B, m, WB, 'even');
    const anaA = witnessAnalysis(A, m, WA, 'odd');
    if (!anaB.k2615OK || !anaA.k2615OK) stats.k2615Violation++;
    if (!anaB.chordSquare || !anaA.chordSquare) stats.chordSquareMissing++;
    if (anaB.minBigDiff !== WB || anaA.minBigDiff !== WA) stats.minBigDiffMismatch++;
    failures.push({
      m, size: sz, WB, DB, WA, DA,
      wMod4: WB % 4,
      B: anaB, A: anaA
    });
  }
}

stats.elapsedMs = Date.now() - t0;
const fs = require('fs');
fs.writeFileSync(OUT, JSON.stringify({ stats, failures, wmod2Classes, allClasses }, null, 1));
console.log(JSON.stringify(stats));
// ---- dump all classes compactly (for gap analysis) ----
