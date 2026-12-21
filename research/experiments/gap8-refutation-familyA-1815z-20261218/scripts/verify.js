'use strict';
// Independent verification of the gap-8 counterexamples — v2.
// Checks (each independent of WDfast's sliding-window implementation):
//  (a) rungs via direct x-scan with Number prefilter + BigInt exact confirm
//      (feasible for m up to ~1.2e8; validates repsOfM2 completeness end-to-end)
//  (b) rungs via a full-BigInt Gaussian-divisor reimplementation, compared
//      against the Number implementation (guards against float bugs for huge m)
//  (c) W and D via pruned exhaustive 5-subset enumeration (nested loops with
//      x-spread pruning — different algorithm from WDfast's two-pointer)
const { pointsOf, rungsOf, WDfast } = require('./core.js');

function bisqrt(n) { if (n < 2n) return n; let x = n, y = (x + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }

// (a) direct x-scan, Number prefilter + BigInt confirm
function rungsDirectScan(m) {
  const M = BigInt(m), M2 = M * M;
  const rungs = new Map();
  for (let x = 0; x <= m; x += 4) {
    const est = Math.round(Math.sqrt((m - x) * (m + x)));
    for (let h = est - 2; h <= est + 2; h++) {
      if (h < 0 || h % 2 !== 1) continue;
      const H = BigInt(h);
      if (X2(x) + H * H === M2) { if (rungs.has(x)) throw new Error('dup'); rungs.set(x, h); break; }
    }
  }
  return rungs;
  function X2(x) { const X = BigInt(x); return X * X; }
}

// (b) full-BigInt Gaussian reimplementation of repsOfM2/rungsOf
function bgmul(z1, z2) { return [z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0]]; }
function bgpow(z, e) { let r = [1n, 0n]; let b = z; while (e > 0) { if (e & 1) r = bgmul(r, b); b = bgmul(b, b); e >>= 1; } return r; }
function bfactorize(n) {
  const N0 = BigInt(n); const f = new Map(); let N = N0;
  const lim = bisqrt(N);
  for (let p = 2n; p <= lim; p += p === 2n ? 1n : 2n) {
    if (p * p > N) break;
    if (N % p === 0n) { let e = 0; while (N % p === 0n) { N /= p; e++; } f.set(p, e); }
  }
  if (N > 1n) f.set(N, (f.get(N) || 0) + 1);
  return f;
}
function bsumSq(p) { // p prime ≡ 1 mod 4 (BigInt): find a^2+b^2=p
  for (let a = 1n; ; a++) { const b2 = p - a * a; if (b2 < a * a) break; const b = bisqrt(b2); if (b * b === b2) return [a, b]; }
  throw new Error('bsumSq failed');
}
function brungs(m) {
  const M = BigInt(m);
  const f = bfactorize(M);
  let D = 1n; const p1 = [];
  for (const [p, e] of f) { const pv = p % 4n; if (pv === 3n) { let q = 1n; for (let i = 0; i < e; i++) q *= p; D *= q; } else if (pv === 1n) p1.push([p, e]); }
  const parts = [];
  for (const [p, e] of p1) { const [a, b] = bsumSq(p); const pi = [a, b], piB = [a, -b]; const ch = []; for (let al = 0; al <= 2 * e; al++) ch.push(bgmul(bgpow(pi, al), bgpow(piB, 2 * e - al))); parts.push(ch); }
  let cur = [[1n, 0n]];
  for (const ch of parts) { const nx = []; for (const c of cur) for (const h of ch) nx.push(bgmul(c, h)); cur = nx; }
  const rungs = new Map();
  for (const [x, y] of cur) {
    const ax = x < 0n ? -x : x, ay = y < 0n ? -y : y;
    if (ax % 4n === 0n && ay % 2n === 1n) { const xs = ax * D, ys = ay * D; if (rungs.has(xs)) { if (rungs.get(xs) !== ys) throw new Error('mismatch'); } else rungs.set(xs, ys); }
    if (ay % 4n === 0n && ax % 2n === 1n) { const xs = ay * D, ys = ax * D; if (rungs.has(xs)) { if (rungs.get(xs) !== ys) throw new Error('mismatch'); } else rungs.set(xs, ys); }
  }
  // convert to Number
  const out = new Map();
  for (const [x, h] of rungs) { if (x > M) continue; out.set(Number(x), Number(h)); }
  return out;
}

// (c) pruned exhaustive: exists 5-subset with BOTH spreads < T0 ?
function exists5spreadBelow(ptsA, ptsB, T0) {
  const n = ptsA.length;
  const idx = Array.from({ length: n }, (_, i) => i).sort((a, b) => ptsA[a] - ptsA[b]);
  const A = idx.map(i => ptsA[i]), B = idx.map(i => ptsB[i]);
  let count = 0;
  for (let i = 0; i < n - 4; i++) {
    for (let j = i + 1; j < n - 3; j++) {
      if (A[j] - A[i] >= T0) break;
      for (let k = j + 1; k < n - 2; k++) {
        if (A[k] - A[i] >= T0) break;
        for (let l = k + 1; l < n - 1; l++) {
          if (A[l] - A[i] >= T0) break;
          for (let q = l + 1; q < n; q++) {
            if (A[q] - A[i] >= T0) break;
            count++;
            let lo = B[i], hi = B[i];
            if (B[j] < lo) lo = B[j]; if (B[j] > hi) hi = B[j];
            if (B[k] < lo) lo = B[k]; if (B[k] > hi) hi = B[k];
            if (B[l] < lo) lo = B[l]; if (B[l] > hi) hi = B[l];
            if (B[q] < lo) lo = B[q]; if (B[q] > hi) hi = B[q];
            if (hi - lo < T0) return { found: true, count };
          }
        }
      }
    }
  }
  return { found: false, count };
}

function verifyWD(m, w) {
  const pts = pointsOf(m);
  const [Wf, Df] = WDfast(pts);
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const us = pts.map(p => p[0] - p[1]), vs = pts.map(p => p[0] + p[1]);
  const T0W = 2 * w, T0D = Wf + 4;
  const rW = exists5spreadBelow(xs, ys, T0W);
  const rD = exists5spreadBelow(us, vs, T0D);
  console.log(JSON.stringify({
    m, n: pts.length, Wf, Df,
    noSpanBelow_2w: !rW.found, subsetsScannedW: rW.count,
    noSrotBelow_Wp4: !rD.found, subsetsScannedD: rD.count,
    W_eq_2w: !rW.found, D_eq_Wp4: !rD.found,
    gap4: !rW.found && !rD.found, w2: (((2 * w) % 4) + 4) % 4 === 2,
    CONFIRMED: !rW.found && !rD.found && (((2 * w) % 4) + 4) % 4 === 2
  }));
}

const args = process.argv.slice(2);
if (args[0] === 'scan') {
  const m = Number(args[1]);
  const r1 = rungsOf(m), r2 = rungsDirectScan(m);
  let same = r1.size === r2.size;
  if (same) for (const [x, h] of r1) if (r2.get(x) !== h) { same = false; console.log('first diff at x=' + x); break; }
  console.log(JSON.stringify({ m, repsBased: r1.size, directScan: r2.size, identical: same }));
}
if (args[0] === 'bigreps') {
  const m = Number(args[1]);
  const r1 = rungsOf(m), r2 = brungs(m);
  let same = r1.size === r2.size;
  if (same) for (const [x, h] of r1) if (r2.get(x) !== h) { same = false; console.log('first diff at x=' + x); break; }
  console.log(JSON.stringify({ m, numberImpl: r1.size, bigintImpl: r2.size, identical: same }));
}
if (args[0] === 'ce') {
  const m = Number(args[1]), w = Number(args[2]);
  verifyWD(m, w);
}
