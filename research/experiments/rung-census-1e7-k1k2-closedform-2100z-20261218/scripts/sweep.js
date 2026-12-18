#!/usr/bin/env node
// s11 fast lane 2100z: direct rung census + full W/D gap census for coset-B
// classes (odd m, |B| >= 5), following the definitions of K2615/K2572/K2623:
//   B = {(x,y) on x^2+y^2=m^2 : x = 0 mod 4}   (m odd -> y odd automatically)
//   W(B) = min over 5-subsets of max(range_x, range_y)
//   D(B) = min over 5-subsets of max(range(x-y), range(x+y))
//   gap = D - W ; failure <=> W == D ; w2 <=> W = 2 mod 4
// Tests per class:
//   (star)  w2: is W/2 a rung height of B?  (Family V rung condition, K2634 T')
//   (star2) w2: min over rung heights h of |W - 2h|  (nm; nm = 0 <=> star violation)
//   gap-8 conjecture check: w2 => gap >= 8 (census extension of 1530z 1e6)
//   K2623 check: failure => W = 0 mod 8
//   k=1 closed form (Theorem S6): |B| = 6 <=> m = p*u; W,D predicted exactly.
//   avg-collision mining: exists pair of rung heights whose average is a height.
// Usage:
//   node sweep.js <N> <mStart> <mEnd> <outDir> [--calib] [--dump <file>]
// --calib: dump all classes in range to calib-<mStart>-<mEnd>.jsonl
// --dump <file>: only process the m values listed (one per line) in <file>,
//                dump full records to dump.jsonl (for python spot checks).
'use strict';
const fs = require('fs');
const path = require('path');

const N = parseInt(process.argv[2], 10);
const mStart = parseInt(process.argv[3], 10);
const mEnd = parseInt(process.argv[4], 10);
const outDir = process.argv[5];
const CALIB = process.argv.includes('--calib');
let DUMPFILE = null;
if (process.argv.includes('--dump')) DUMPFILE = process.argv[process.argv.indexOf('--dump') + 1];

fs.mkdirSync(outDir, { recursive: true });

// ---------- sieves (cached) ----------
const cacheDir = path.join(outDir, '.cache');
fs.mkdirSync(cacheDir, { recursive: true });
const spfFile = path.join(cacheDir, 'spf' + N + '.bin');
const gFile = path.join(cacheDir, 'gauss' + N + '.bin');

function isqrt(n) {
  let r = Math.floor(Math.sqrt(n));
  while (r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}

let spf, gauss;
if (fs.existsSync(spfFile) && fs.existsSync(gFile)) {
  const b1 = fs.readFileSync(spfFile);
  spf = new Int32Array(b1.buffer, b1.byteOffset, N + 1);
  const b2 = fs.readFileSync(gFile);
  gauss = new Int32Array(b2.buffer, b2.byteOffset, N + 1);
} else {
  spf = new Int32Array(N + 1);
  for (let i = 2; i <= N; i++) spf[i] = i;
  for (let i = 2; i * i <= N; i++) {
    if (spf[i] !== i) continue;
    for (let j = i * i; j <= N; j += i) if (spf[j] === j) spf[j] = i;
  }
  gauss = new Int32Array(N + 1);
  for (let a = 1; a * a <= N; a++) {
    const a2 = a * a;
    for (let b = 1; b <= a; b++) {
      const n = a2 + b * b;
      if (n > N) break;
      gauss[n] = a; // store the larger leg; the other is isqrt(n - a*a)
    }
  }
  fs.writeFileSync(spfFile, Buffer.from(spf.buffer, spf.byteOffset, 4 * (N + 1)));
  fs.writeFileSync(gFile, Buffer.from(gauss.buffer, gauss.byteOffset, 4 * (N + 1)));
}

// ---------- per-class buffers ----------
const MAXN = 2048;
const winY = new Int32Array(MAXN);
const cand = new Float64Array(2 * MAXN * MAXN);
const xsA = new Int32Array(MAXN), ysA = new Int32Array(MAXN);
const usA = new Int32Array(MAXN), vsA = new Int32Array(MAXN);

function exists5(xs, ys, n, s) {
  for (let i = 0; i < n; i++) {
    const xhi = xs[i] + s;
    let j = i, cnt = 0;
    while (j < n && xs[j] <= xhi) { winY[cnt++] = ys[j]; j++; }
    if (cnt >= 5) {
      const arr = winY.subarray(0, cnt);
      arr.sort();
      let lo = 0;
      for (let hi = 0; hi < cnt; hi++) {
        const y = arr[hi];
        while (y - arr[lo] > s) lo++;
        if (hi - lo + 1 >= 5) return true;
      }
    }
    if (j >= n) break;
  }
  return false;
}

function minSpan(xs, ys, n) {
  let cc = 0;
  for (let i = 0; i < n; i++)
    for (let j = i + 1; j < n; j++) {
      cand[cc++] = Math.abs(xs[i] - xs[j]);
      cand[cc++] = Math.abs(ys[i] - ys[j]);
    }
  const arr = cand.subarray(0, cc);
  arr.sort();
  // dedupe in place -> u[] implicit: binary search over unique values
  // collect unique bounds
  let lo = 0, hi = cc - 1;
  // binary search on indices with skipping duplicates:
  // find smallest feasible value
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (exists5(xs, ys, n, arr[mid])) hi = mid; else lo = mid + 1;
  }
  return arr[lo];
}

// gaussian helpers
function cmul(z, w) { return [z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]]; }

// ---------- aggregation ----------
const agg = {
  classes: 0, w2: 0, w0: 0, failure: 0,
  failWmod8: [0, 0, 0, 0, 0, 0, 0, 0],
  gap8w2: 0, gapLess8w2: 0, gapLe2w2: 0,
  starViolations: 0, nm4: 0,
  k1: 0, k1Mismatch: 0,
  collW2: 0, collW0: 0,
  nmHist: {},       // nm/4 -> count (w2 classes)
  posHist: {},      // #heights < W/2 -> count (w2 classes)
  gapMod8w2: [0, 0, 0, 0, 0, 0, 0, 0],
  rHist: {},        // R -> count
  minGapW2: null, minNmW2: null,
  minGapW0: null,
  decade: {},       // decade -> {classes, w2, minGapW2, minNmW2}
};
const recs = {
  violations: [], gap8: [], nm4: [], w0small: [], fail: [],
  k1mismatch: [], starV: [], collExamples: [], nearmiss: [],
};

function decadeOf(m) { return Math.pow(10, Math.floor(Math.log10(m))); }
function decEntry(m) {
  const d = decadeOf(m);
  if (!agg.decade[d]) agg.decade[d] = { classes: 0, w2: 0, minGapW2: null, minNmW2: null };
  return agg.decade[d];
}

let calibStream = null;
if (CALIB) calibStream = fs.createWriteStream(path.join(outDir, `calib-${mStart}-${mEnd}.jsonl`));
let dumpStream = null;
let dumpSet = null;
if (DUMPFILE) {
  dumpSet = new Set(fs.readFileSync(DUMPFILE, 'utf8').split('\n').map(s => parseInt(s, 10)).filter(x => x > 0));
  dumpStream = fs.createWriteStream(path.join(outDir, 'dump.jsonl'));
}

// ---------- main class loop ----------
function processClass(m) {
  // factor m
  let mm = m, ureal = 1;
  const p1 = [], e1 = [];
  while (mm > 1) {
    const p = spf[mm];
    let e = 0;
    while (mm % p === 0) { mm /= p; e++; }
    if (p % 4 === 1) { p1.push(p); e1.push(e); }
    else ureal *= Math.pow(p, e);
  }
  if (p1.length === 0) return null;
  // enumerate reps z = prod pi^s * pibar^(2e-s) * ureal, s in [0,2e] (unit 1),
  // then dedupe by (|Re|,|Im|): z and conj(z) give the same rep; distinct
  // s-classes are distinct reps (unique factorization in Z[i]).
  let zs = [[ureal, 0]];
  for (let idx = 0; idx < p1.length; idx++) {
    const p = p1[idx], e = e1[idx];
    const a = gauss[p];
    const b = isqrt(p - a * a);
    const powPi = [[1, 0]];
    for (let j = 1; j <= 2 * e; j++) powPi.push(cmul(powPi[j - 1], [a, b]));
    const powPib = [[1, 0]];
    for (let j = 1; j <= 2 * e; j++) powPib.push(cmul(powPib[j - 1], [a, -b]));
    const nz = [];
    for (const z of zs) {
      for (let s = 0; s <= 2 * e; s++) {
        const t = cmul(cmul(z, powPi[s]), powPib[2 * e - s]);
        nz.push(t);
      }
    }
    zs = nz;
  }
  const seen = new Set();
  const reps = [];
  for (const z of zs) {
    const X = Math.abs(z[0]), Y = Math.abs(z[1]);
    const key = X * 4194304 + Y; // X,Y <= 1e7 < 2^22
    if (!seen.has(key)) { seen.add(key); reps.push([X, Y]); }
  }
  // rungs: (xr, h) with xr = even coordinate
  const rungs = [];
  for (const [X, Y] of reps) {
    let xr, h;
    if (X % 2 === 0) { xr = X; h = Y; } else { xr = Y; h = X; }
    rungs.push([xr, h]);
  }
  const R = rungs.length - 1;
  const n = 2 + 4 * R;
  if (n < 5) return null;
  // points sorted by x
  const pts = [];
  for (const [xr, h] of rungs) {
    if (xr === 0) { pts.push([0, h]); pts.push([0, -h]); }
    else { pts.push([xr, h]); pts.push([xr, -h]); pts.push([-xr, h]); pts.push([-xr, -h]); }
  }
  pts.sort((u, v) => u[0] - v[0] || u[1] - v[1]);
  for (let i = 0; i < n; i++) { xsA[i] = pts[i][0]; ysA[i] = pts[i][1]; }
  const W = minSpan(xsA, ysA, n);
  for (let i = 0; i < n; i++) { usA[i] = xsA[i] - ysA[i]; vsA[i] = xsA[i] + ysA[i]; }
  // sort rotated by u
  const ridx = Array.from({ length: n }, (_, i) => i);
  ridx.sort((u, v) => usA[u] - usA[v]);
  const us2 = new Int32Array(n), vs2 = new Int32Array(n);
  for (let i = 0; i < n; i++) { us2[i] = usA[ridx[i]]; vs2[i] = vsA[ridx[i]]; }
  const D = minSpan(us2, vs2, n);
  const gap = D - W;
  const isW2 = (W % 4 === 2);
  const rec = { m, n, R, W, D, gap, w2: isW2, rungs };
  return rec;
}

function analyze(rec) {
  const { m, n, R, W, D, gap, w2 } = rec;
  agg.classes++;
  if (!agg.rHist[R]) agg.rHist[R] = 0;
  agg.rHist[R]++;
  const de = decEntry(m);
  de.classes++;
  if (w2) {
    agg.w2++; de.w2++;
    agg.gapMod8w2[gap % 8]++;
    if (agg.minGapW2 === null || gap < agg.minGapW2) agg.minGapW2 = gap;
    if (de.minGapW2 === null || gap < de.minGapW2) de.minGapW2 = gap;
    if (gap < 8) {
      agg.gapLess8w2++;
      recs.violations.push({ ...rec });
      if (gap <= 2) agg.gapLe2w2++;
    }
    if (gap === 8) { agg.gap8w2++; recs.gap8.push({ m, W, D, R, n }); }
    // (star) rung test
    const half = W / 2;
    let nm = null, starV = false;
    for (const [xr, h] of rec.rungs) {
      if (h === half) { starV = true; }
      const d = Math.abs(W - 2 * h);
      if (nm === null || d < nm) nm = d;
    }
    const nmkey = nm / 4;
    agg.nmHist[nmkey] = (agg.nmHist[nmkey] || 0) + 1;
    if (agg.minNmW2 === null || nm < agg.minNmW2) agg.minNmW2 = nm;
    if (de.minNmW2 === null || nm < de.minNmW2) de.minNmW2 = nm;
    // position of W/2 in the sorted height order (how many heights < W/2)
    let pos = 0;
    for (const [, h] of rec.rungs) if (h < half) pos++;
    agg.posHist[pos] = (agg.posHist[pos] || 0) + 1;
    if (starV) { agg.starViolations++; recs.starV.push({ ...rec }); }
    if (nm === 4) { agg.nm4++; recs.nm4.push({ ...rec }); }
    recs.nearmiss.push({ m, W, D, gap, nm, R, n });
  } else {
    agg.w0++;
    if (agg.minGapW0 === null || gap < agg.minGapW0) agg.minGapW0 = gap;
    if (gap <= 16) recs.w0small.push({ ...rec });
  }
  if (gap === 0) {
    agg.failure++;
    agg.failWmod8[W % 8]++;
    if (recs.fail.length < 400) recs.fail.push({ m, W, R, n });
  }
  // k=1 closed form check
  if (n === 6) {
    agg.k1++;
    // recompute prediction
    let mm = m, p = 0, u = 1;
    while (mm > 1) {
      const q = spf[mm]; let e = 0;
      while (mm % q === 0) { mm /= q; e++; }
      if (q % 4 === 1) { p = q; } else u *= Math.pow(q, e);
    }
    const A = gauss[p], B = isqrt(p - A * A);
    const Wp = u * Math.max(2 * A * A, 4 * A * B);
    const Dp = u * (4 * A * B + 2 * A * A - 2 * B * B);
    if (W !== Wp || D !== Dp) {
      agg.k1Mismatch++;
      recs.k1mismatch.push({ m, W, D, Wp, Dp, A, B, u });
    }
  }
  // avg-collision mining
  const hs = rec.rungs.map(r => r[1]);
  const hset = new Set(hs);
  let coll = null;
  outer:
  for (let i = 0; i < hs.length; i++)
    for (let j = i + 1; j < hs.length; j++) {
      const s = hs[i] + hs[j];
      if (s % 2 === 0 && hset.has(s / 2)) { coll = [hs[i], hs[j], s / 2]; break outer; }
    }
  if (coll) {
    if (w2) { agg.collW2++; if (recs.collExamples.length < 60) recs.collExamples.push({ m, W, D, gap, R, n, coll }); }
    else agg.collW0++;
  }
}

// ---------- run ----------
let count = 0;
const t0 = Date.now();
if (DUMPFILE) {
  for (let m = mStart; m <= mEnd; m += 2) {
    if (!dumpSet.has(m)) continue;
    const rec = processClass(m);
    if (rec) dumpStream.write(JSON.stringify(rec) + '\n');
  }
  dumpStream.end();
} else {
  for (let m = Math.max(5, mStart + (mStart % 2 === 0 ? 1 : 0)); m <= mEnd; m += 2) {
    const rec = processClass(m);
    if (rec) {
      analyze(rec);
      count++;
      if (CALIB) calibStream.write(JSON.stringify({ m: rec.m, n: rec.n, R: rec.R, W: rec.W, D: rec.D, gap: rec.gap, w2: rec.w2, rungs: rec.rungs }) + '\n');
    }
    if ((m - mStart) % 500000 < 2) {
      console.error(`m=${m} classes=${count} el=${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
  }
  if (CALIB) calibStream.end();
}

// keep top 100 nearmiss by nm
recs.nearmiss.sort((a, b) => a.nm - b.nm);
recs.nearmiss = recs.nearmiss.slice(0, 2000);

const sliceName = `${mStart}-${mEnd}`;
fs.writeFileSync(path.join(outDir, `summary-${sliceName}.json`), JSON.stringify({ N, mStart, mEnd, agg, recs }, null, 1));
fs.writeFileSync(path.join(outDir, `progress-${sliceName}.done`), String(Date.now()));
console.log(`slice ${sliceName}: classes=${count} w2=${agg.w2} failure=${agg.failure} el=${((Date.now() - t0) / 1000).toFixed(1)}s`);
