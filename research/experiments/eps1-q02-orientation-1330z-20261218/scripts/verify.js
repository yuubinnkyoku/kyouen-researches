#!/usr/bin/env node
'use strict'; 
// verify.js â independent verification of the q0=2 orientation-dichotomy theorem session.
// Checks (fresh recomputation from definitions, no reuse of stored analyses):
//  (a) census cross-check: all 130 q0=2 census records (0900z kit, p-coords) vs
//      from-scratch z-coords: W_z == 2*W_p, D_z == 2*d_p, failure holds, sizes match.
//  (b) all 1377 failing pairs m<=100000 (recomputed from scratch):
//      W % 8 == 0 for both cosets; type c (B) has a horizontal witness chord whose
//      window contains exactly one of (0,+-m) and an odd number of points;
//      type d (A) has a vertical witness chord whose window contains exactly one
//      of (+-m,0) and an odd number of points.
//  (c) structural chord census m<=20000, both cosets, ALL chords:
//      B: horizontal diff % 8 == 0 & window count odd; vertical diff % 4 == 2 & count even.
//      A: horizontal diff % 4 == 2 & count even; vertical diff % 8 == 0 & count odd.
//      no chord with diff % 8 == 4 in either coset.
//  (d) all classes with W % 4 == 2 (m<=20000, both cosets): every chord with diff == W
//      has window count <= 4; and no chord with diff == W of the parity-forbidden
//      orientation exists (B: horizontal; A: vertical).
//  (e) sharpness: X = A âª {(0,+-m)} for m in {85,255,325,493} â coset purity is necessary.
//  (f) brute-force C(n,5) spanW cross-check for all classes with size <= 30, m <= 2000,
//      plus all census failing classes with size <= 30.
// Usage: node verify.js

const fs = require('fs');

function isqrt(n) {
  if (n < 0) return -1;
  let r = Math.floor(Math.sqrt(n));
  while (r * r > n) r--;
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

// exact spanW via binary search on square side (same algorithm family as the
// census script; the INDEPENDENT check is (f) brute force + python xcheck)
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
  let lo = 0, hi = 2 * maxR;
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (check(mid)) hi = mid; else lo = mid + 1;
  }
  return lo;
}

// brute force: min over ALL C(n,5) 5-subsets of max(range_x, range_y). n <= ~30.
function spanWBrute(pts) {
  const n = pts.length;
  if (n < 5) return -1;
  let best = Infinity;
  const idx = new Int32Array(5);
  const rec = (start, depth) => {
    if (depth === 5) {
      let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
      for (let k = 0; k < 5; k++) {
        const p = pts[idx[k]];
        if (p[0] < minx) minx = p[0];
        if (p[0] > maxx) maxx = p[0];
        if (p[1] < miny) miny = p[1];
        if (p[1] > maxy) maxy = p[1];
      }
      const s = Math.max(maxx - minx, maxy - miny);
      if (s < best) best = s;
      return;
    }
    for (let i = start; i < n; i++) { idx[depth] = i; rec(i + 1, depth + 1); }
  };
  rec(0, 0);
  return best;
}

function windowCount(S, cx, cy, r) {
  let c = 0;
  for (const p of S) if (Math.abs(p[0] - cx) + Math.abs(p[1] - cy) <= r) c++;
  return c;
}

// all mirror-pair chords with Set-based membership
function allChords(S) {
  const key = new Set();
  for (const p of S) key.add(p[0] + ',' + p[1]);
  const out = [];
  const seen = new Set();
  for (const p of S) {
    if (p[0] > 0 && key.has((-p[0]) + ',' + p[1])) {
      const k = 'h' + p[1];
      if (!seen.has(k)) {
        seen.add(k);
        const b = p[0], t2 = p[1];
        out.push({ orient: 'h', diff: 2 * b, cx: 0, cy: t2, r: b, count: windowCount(S, 0, t2, b) });
      }
    }
    if (p[1] > 0 && key.has(p[0] + ',' + (-p[1]))) {
      const k = 'v' + p[0];
      if (!seen.has(k)) {
        seen.add(k);
        const c = p[1], t1 = p[0];
        out.push({ orient: 'v', diff: 2 * c, cx: t1, cy: 0, r: c, count: windowCount(S, t1, 0, c) });
      }
    }
  }
  return out;
}

const report = { errors: [] };
function err(msg) { report.errors.push(msg); }
const counters = {};

function bump(k) { counters[k] = (counters[k] || 0) + 1; }

function cosets(m) {
  const pts = circlePoints(m);
  const A = pts.filter(p => (p[0] & 1) === 1);
  const B = pts.filter(p => (p[0] & 1) === 0);
  return { pts, A, B };
}

const T = S => S.map(p => [p[0] - p[1], p[0] + p[1]]);

// ---------- (a) census cross-check ----------
const census = JSON.parse(fs.readFileSync('census-q02-failures.json', 'utf8')).failures;
{
  let checked = 0;
  for (const [m, type, size, Wp, dp] of census) {
    const { A, B } = cosets(m);
    const S = type === 'c' ? B : A;
    if (S.length !== size) { err(`census m=${m} type=${type}: size ${S.length} != ${size}`); continue; }
    const Wz = spanW(S), Dz = spanW(T(S));
    if (Wz !== 2 * Wp) err(`census m=${m} type=${type}: W_z ${Wz} != 2*${Wp}`);
    if (Dz !== 2 * dp) err(`census m=${m} type=${type}: D_z ${Dz} != 2*${dp}`);
    if (Wz !== Dz) err(`census m=${m} type=${type}: recomputed non-failure W=${Wz} D=${Dz}`);
    checked++;
  }
  counters.censusChecked = checked;
}

// ---------- (b) all failing pairs m<=100000, recomputed ----------
{
  const ext = JSON.parse(fs.readFileSync('ext-100000.json', 'utf8'));
  counters.extFailPairs = ext.failures.length;
  let checked = 0;
  for (const f of ext.failures) {
    const m = f.m;
    const { A, B } = cosets(m);
    const WB = spanW(B), DB = spanW(T(B)), WA = spanW(A), DA = spanW(T(A));
    if (WB !== f.WB || DB !== f.DB || WA !== f.WA || DA !== f.DA)
      err(`m=${m}: recomputed (W,D) mismatch`);
    if (WB !== DB || WA !== DA) err(`m=${m}: recomputed non-failure`);
    if (WB % 8 !== 0) err(`m=${m}: W(B) % 8 = ${WB % 8} (theorem: 0)`);
    if (WA % 8 !== 0) err(`m=${m}: W(A) % 8 = ${WA % 8} (theorem: 0)`);
    // type c: horizontal witness chord (Â±W/2, Â±t), window contains exactly one of (0,Â±m), odd count
    {
      const half = WB / 2;
      const rem = m * m - half * half;
      const t = isqrt(rem);
      if (t * t !== rem || t === 0) err(`m=${m}: B witness chord square missing`);
      else {
        if (half % 4 !== 0) err(`m=${m}: B witness x=W/2 not â¡0 mod 4`);
        const inB = (x, y) => B.some(p => p[0] === x && p[1] === y);
        if (!inB(half, t) || !inB(-half, t)) err(`m=${m}: B horizontal chord not in B`);
        const cpos = windowCount(B, 0, t, half), cneg = windowCount(B, 0, -t, half);
        if (cpos < 5 && cneg < 5) err(`m=${m}: B horizontal witness window < 5 (${cpos},${cneg})`);
        for (const [cy, c] of [[t, cpos], [-t, cneg]]) {
          if (c >= 5 && c % 2 !== 1) err(`m=${m}: B witness window count even (${c})`);
          const hasPos = inB(0, m), hasNeg = inB(0, -m);
          if (c >= 5) {
            const dpos = Math.abs(m - cy) <= half, dneg = Math.abs(-m - cy) <= half;
            if (dpos === dneg) err(`m=${m}: B witness window y-axis membership not exactly one`);
            if (dpos && !hasPos) err(`m=${m}: (0,m) not in B`);
          }
        }
      }
    }
    // type d: vertical witness chord (Â±t, Â±W/2), window contains exactly one of (Â±m,0), odd count
    {
      const half = WA / 2;
      const rem = m * m - half * half;
      const t = isqrt(rem);
      if (t * t !== rem || t === 0) err(`m=${m}: A witness chord square missing`);
      else {
        if (half % 4 !== 0) err(`m=${m}: A witness y=W/2 not â¡0 mod 4`);
        const inA = (x, y) => A.some(p => p[0] === x && p[1] === y);
        if (!inA(t, half) || !inA(t, -half)) err(`m=${m}: A vertical chord not in A`);
        const cpos = windowCount(A, t, 0, half), cneg = windowCount(A, -t, 0, half);
        if (cpos < 5 && cneg < 5) err(`m=${m}: A vertical witness window < 5 (${cpos},${cneg})`);
        for (const [cx, c] of [[t, cpos], [-t, cneg]]) {
          if (c >= 5 && c % 2 !== 1) err(`m=${m}: A witness window count even (${c})`);
          if (c >= 5) {
            const dpos = Math.abs(m - cx) <= half, dneg = Math.abs(-m - cx) <= half;
            if (dpos === dneg) err(`m=${m}: A witness window x-axis membership not exactly one`);
          }
        }
      }
    }
    checked++;
  }
  counters.failPairsRechecked = checked;
}

// ---------- (c)+(d) structural chord census m<=20000 ----------
{
  const MHI = 20000;
  const split = new Uint8Array(MHI + 1);
  for (let p = 5; p <= MHI; p += 4) {
    let isP = true;
    for (let d = 3; d * d <= p; d += 2) if (p % d === 0) { isP = false; break; }
    if (!isP) continue;
    for (let k = p; k <= MHI; k += p) split[k] = 1;
  }
  let classes = 0, w2classes = 0, chordsChecked = 0;
  for (let m = 1; m <= MHI; m += 2) {
    if (!split[m]) continue;
    const { A, B } = cosets(m);
    if (A.length !== B.length || A.length < 5) continue;
    classes += 2;
    for (const [S, name] of [[B, 'B'], [A, 'A']]) {
      const W = spanW(S);
      const chords = allChords(S);
      for (const c of chords) {
        chordsChecked++;
        if (c.diff % 8 === 4) err(`m=${m} ${name}: chord diff â¡ 4 mod 8 exists (${c.orient} diff=${c.diff})`);
        if (c.orient === 'h') {
          const okDiff = name === 'B' ? c.diff % 8 === 0 : c.diff % 4 === 2;
          const okCount = name === 'B' ? c.count % 2 === 1 : c.count % 2 === 0;
          if (!okDiff) err(`m=${m} ${name}: horizontal chord diff=${c.diff} mod violation`);
          if (!okCount) err(`m=${m} ${name}: horizontal chord window count=${c.count} parity violation`);
        } else {
          const okDiff = name === 'B' ? c.diff % 4 === 2 : c.diff % 8 === 0;
          const okCount = name === 'B' ? c.count % 2 === 0 : c.count % 2 === 1;
          if (!okDiff) err(`m=${m} ${name}: vertical chord diff=${c.diff} mod violation`);
          if (!okCount) err(`m=${m} ${name}: vertical chord window count=${c.count} parity violation`);
        }
      }
      // (d) W â¡ 2 mod 4 classes: S5 shadow
      if (W % 4 === 2) {
        w2classes++;
        for (const c of chords) {
          if (c.diff !== W) continue;
          // parity-forbidden orientation with diff == W must not exist
          if (name === 'B' && c.orient === 'h') err(`m=${m} B: horizontal chord with diff=W=${W} (forbidden)`);
          if (name === 'A' && c.orient === 'v') err(`m=${m} A: vertical chord with diff=W=${W} (forbidden)`);
          if (c.count > 4) err(`m=${m} ${name}: chord diff=W window count=${c.count} > 4 (S5 violation)`);
        }
      }
    }
  }
  counters.structuralClasses = classes;
  counters.w2Classes = w2classes;
  counters.chordsChecked = chordsChecked;
}

// ---------- (e) sharpness: X = A âª {(0,Â±m)} ----------
{
  const expect = {
    85: { W: 77, D: 80, fail: false },
    255: { W: 231, D: 240, fail: false },
    325: { W: 160, D: 160, fail: true, orient: 'v' },
    493: { W: 464, D: 464, fail: true, orient: 'v' },
  };
  for (const [ms, e] of Object.entries(expect)) {
    const m = +ms;
    const { A } = cosets(m);
    const X = A.concat([[0, m], [0, -m]]);
    const W = spanW(X), D = spanW(T(X));
    if (W !== e.W || D !== e.D) err(`sharpness m=${m}: W=${W} D=${D} expected ${e.W}/${e.D}`);
    if ((W === D) !== e.fail) err(`sharpness m=${m}: failure=${W === D} expected ${e.fail}`);
    if (e.fail) {
      // witness must be vertical-only (x odd => horizontal diff=W has W/2 odd... check both)
      const half = W / 2;
      const rem = m * m - half * half;
      const t = isqrt(rem);
      if (t * t !== rem) err(`sharpness m=${m}: no chord square`);
      else {
        const inX = (x, y) => X.some(p => p[0] === x && p[1] === y);
        const hIn = inX(half, t) && inX(-half, t);
        const vIn = inX(t, half) && inX(t, -half);
        if (e.orient === 'v' && !vIn) err(`sharpness m=${m}: expected vertical witness, not in X`);
        if (hIn && e.orient === 'v') err(`sharpness m=${m}: horizontal chord also in X (unexpected)`);
        const cpos = windowCount(X, t, 0, half), cneg = windowCount(X, -t, 0, half);
        if (cpos < 5 && cneg < 5) err(`sharpness m=${m}: vertical witness window < 5`);
      }
    }
    bump('sharpnessChecked');
  }
}

// ---------- (f) brute force cross-check ----------
{
  const targets = new Set();
  for (let m = 1; m <= 2000; m += 2) targets.add(m);
  for (const [m] of census) if (m <= 6324) targets.add(m);
  let bf = 0;
  for (const m of targets) {
    const { A, B } = cosets(m);
    for (const S of [A, B]) {
      if (S.length >= 5 && S.length <= 30) {
        const w1 = spanW(S), w2 = spanWBrute(S);
        if (w1 !== w2) err(`brute m=${m}: spanW=${w1} brute=${w2}`);
        const d1 = spanW(T(S)), d2 = spanWBrute(T(S));
        if (d1 !== d2) err(`brute m=${m}: spanD=${d1} brute=${d2}`);
        bf++;
      }
    }
  }
  counters.bruteForceClasses = bf;
}

report.counters = counters;
report.ok = report.errors.length === 0;
fs.writeFileSync('verify-report.json', JSON.stringify(report, null, 1));
console.log(JSON.stringify({ ok: report.ok, errors: report.errors.length, counters }));
if (report.errors.length) console.log(report.errors.slice(0, 20).join('\n'));
