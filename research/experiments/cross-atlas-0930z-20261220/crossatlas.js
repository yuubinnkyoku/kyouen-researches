'use strict';
// crossatlas.js — localize the cross t* where the mirror conditional form value
// crosses the pin, for k=6..12, both windows, with exact BigInt sign evaluation
// at rational spots (fast lane s11, 0930z task 2 — K2715 next-task 3 retro check).
//   ep+ window: t in (cot(pi/(2s-1)), cot(pi/(2s))), pin = f_{2K}+g_{2K},
//               conditional form +g_{2K-2}+1 (k=11: 1 lowest spot, k=12: 7 lowest
//               spots — K2715). Question: for k<=10 is the cross inside the window
//               (thin low-t sliver missed by B<=20 prescans) or outside (below)?
//   ep- window: t in (cot(pi/(2s)), cot(pi/(2s+1))), pin = g2+g_{2K},
//               conditional form +f_{2K-2}+1 (k=10: cross<11.6 K2710; k=12: bracket
//               [14.0625,14.0667] this session). Atlas for k=6..12.
// Method: exact BigInt evaluation of (pin - val) at rational spots; sample the
// window, detect the sign change, then Stern-Brocot mediant bisection to a
// bracket of width < 1e-9; compare with window edges.
const { cipow } = require('./model.js');
function atomsFor(K, A, B) {
  const N = BigInt(A * A + B * B);
  const vals = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    vals.push(np * (im - re)); vals.push(np * (im + re));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  vals.push(nk);
  return vals; // f_{2r}=2r-2, g_{2r}=2r-1, '1'=2K
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function signAt(K, A, B, side) {
  const at = atomsFor(K, A, B);
  const pin = side === 'ep+' ? at[2 * K - 2] + at[2 * K - 1] : at[1] + at[2 * K - 1];
  const val = side === 'ep+' ? at[2 * K - 3] + at[2 * K] : at[2 * K - 4] + at[2 * K];
  const d = pin - val;
  return d > 0n ? 1 : (d < 0n ? -1 : 0); // +1: form value below pin
}
function windowFor(K, side) {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const s = 2 * K - 2;
  return side === 'ep+'
    ? { lo: cot(pi / (2 * s - 1)), hi: cot(pi / (2 * s)) }
    : { lo: cot(pi / (2 * s)), hi: cot(pi / (2 * s + 1)) };
}
function spotsInWindow(lo, hi, maxB) {
  const spots = [];
  for (let B = 1; B <= maxB; B++) {
    for (let A = Math.floor(lo * B) + 1; A <= Math.ceil(hi * B) - 1; A++) {
      const t = A / B;
      if (t <= lo + 1e-9 || t >= hi - 1e-9) continue;
      if (gcd(A, B) !== 1) continue;
      spots.push([A, B]);
    }
  }
  spots.sort((p, q) => p[0] / p[1] - q[0] / q[1]);
  return spots;
}
function bisect(K, side, loSpot, hiSpot) {
  // Stern-Brocot mediant bisection between two rational spots with opposite signs
  let [A1, B1] = loSpot, [A2, B2] = hiSpot;
  let s1 = signAt(K, A1, B1, side), s2 = signAt(K, A2, B2, side);
  if (s1 === s2) return null;
  for (let it = 0; it < 200; it++) {
    if (Math.abs(A1 / B1 - A2 / B2) < 1e-12) break;
    const Am = A1 + A2, Bm = B1 + B2;
    const g = gcd(Am, Bm);
    const A3 = Am / g, B3 = Bm / g;
    const s3 = signAt(K, A3, B3, side);
    if (s3 === 0) { return { bracket: [[A3, B3], [A3, B3]], sign: 0 }; }
    if (s3 === s1) { A1 = A3; B1 = B3; } else { A2 = A3; B2 = B3; }
  }
  return { bracket: [[A1, B1], [A2, B2]], sign: s1 };
}
function analyze(K, side) {
  const w = windowFor(K, side);
  const spots = spotsInWindow(w.lo, w.hi, 200);
  const signs = spots.map(([A, B]) => signAt(K, A, B, side));
  const below = signs.filter(s => s > 0).length;
  // find sign-change bracket(s)
  const changes = [];
  for (let i = 0; i + 1 < spots.length; i++) {
    if (signs[i] !== signs[i + 1] && signs[i] !== 0 && signs[i + 1] !== 0) {
      changes.push(i);
    }
  }
  let cross = null;
  if (changes.length >= 1) {
    const i = changes[0];
    const r = bisect(K, side, spots[i], spots[i + 1]);
    if (r) cross = { bracketLo: r.bracket[0], bracketHi: r.bracket[1], sign: r.sign };
  }
  // where is the below-region (sign +1)?
  const belowIdx = signs.map((s, i) => s > 0 ? i : -1).filter(i => i >= 0);
  const belowTs = belowIdx.map(i => spots[i][0] / spots[i][1]);
  const contiguous = belowIdx.length > 0 && belowIdx.every((v, j) => j === 0 || v === belowIdx[j - 1] + 1);
  const region = belowTs.length === 0 ? 'none' :
    (contiguous ? (belowIdx[0] === 0 ? 'low-t side (from window bottom)' : 'high-t side (to window top)') : 'non-contiguous');
  return {
    K, side, window: [w.lo, w.hi],
    spotsSampled: spots.length, belowCount: below, signChangeCount: changes.length,
    region,
    belowTRange: belowTs.length ? [Math.min(...belowTs), Math.max(...belowTs)] : null,
    cross,
    crossVsWindow: cross ? {
      crossLow: cross.bracketLo[0] / cross.bracketLo[1],
      crossHigh: cross.bracketHi[0] / cross.bracketHi[1],
      insideLow: cross.bracketLo[0] / cross.bracketLo[1] > w.lo,
      insideHigh: cross.bracketHi[0] / cross.bracketHi[1] < w.hi,
    } : null,
  };
}
function main() {
  const out = { script: 'crossatlas.js', cases: [] };
  for (const side of ['ep+', 'ep-']) {
    for (let K = parseInt(process.env.KMIN || 6, 10); K <= parseInt(process.env.KMAX || 12, 10); K++) {
      const r = analyze(K, side);
      out.cases.push(r);
      console.error(JSON.stringify(r));
    }
  }
  console.log(JSON.stringify(out));
}
if (!process.env.EXTENDED) main();
// --- extension: locate the ep+ cross over an extended range below the window ---
function analyzeExtended(K) {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const s = 2 * K - 2;
  const w = windowFor(K, 'ep+');
  const loExt = cot(pi / (2 * s - 3)); // below the ep+ window in t (larger angle)
  const spots = spotsInWindow(loExt, w.hi + 0.001, 200);
  const signs = spots.map(([A, B]) => signAt(K, A, B, 'ep+'));
  const changes = [];
  for (let i = 0; i + 1 < spots.length; i++) {
    if (signs[i] !== signs[i + 1] && signs[i] !== 0 && signs[i + 1] !== 0) changes.push(i);
  }
  const out = { K, extendedRange: [loExt, w.hi], signChangeCount: changes.length, crosses: [] };
  for (const i of changes) {
    const r = bisect(K, 'ep+', spots[i], spots[i + 1]);
    if (r) out.crosses.push({
      bracket: [r.bracket[0][0] / r.bracket[0][1], r.bracket[1][0] / r.bracket[1][1]],
      belowSide: r.sign === 1 ? 'above cross' : 'below cross',
      inEpPlusWindow: r.bracket[0][0] / r.bracket[0][1] > w.lo && r.bracket[1][0] / r.bracket[1][1] < w.hi,
    });
  }
  return out;
}
if (process.env.EXTENDED) {
  const ext = [];
  for (let K = parseInt(process.env.KMIN || 6, 10); K <= parseInt(process.env.KMAX || 12, 10); K++) { const r = analyzeExtended(K); ext.push(r); console.error(JSON.stringify(r)); }
  console.log(JSON.stringify({ script: 'crossatlas.js', mode: 'extended-epplus', cases: ext }));
}
