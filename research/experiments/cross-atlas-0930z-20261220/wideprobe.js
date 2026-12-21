'use strict';
// wideprobe.js — for the ep+ mirror conditional form +g_{2K-2}+1 vs the ep+ pin
// f_{2K}+g_{2K}: scan a WIDE range t in [2, window_hi] (well below the ep+
// window), spots sorted by t, count and localize every sign change.
// Purpose (K2718): characterize where the +g_{2K-2}+1 cross lives for k<=10:
//   k=6,7: no cross anywhere in [2, window_hi] (form stays ABOVE the pin);
//   k=8,9,10: cross exists BELOW the window (ext-atlas range extended);
// so the k=11 in-window appearance is a genuine phase transition.
// Method: exact BigInt sign at rational spots (B<=MAXB), sorted by t,
// Stern-Brocot mediant bisection to width < 1e-9 per sign change.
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
function signAt(K, A, B) {
  const at = atomsFor(K, A, B);
  const pin = at[2 * K - 2] + at[2 * K - 1];   // f_{2K}+g_{2K}
  const val = at[2 * K - 3] + at[2 * K];       // g_{2K-2}+1
  const d = pin - val;
  return d > 0n ? 1 : (d < 0n ? -1 : 0); // +1: form BELOW pin
}
function bisect(K, s0, s1) {
  let [a0, b0] = s0, [a1, b1] = s1; // a0/b0 < a1/b1, signs differ
  for (let i = 0; i < 80; i++) {
    const m = [a0 + a1, b0 + b1];
    const sg = signAt(K, m[0], m[1]);
    if (sg === 0) return { bracket: [m, m], sign: 0 };
    if (sg === signAt(K, a0, b0)) { a0 = m[0]; b0 = m[1]; }
    else { a1 = m[0]; b1 = m[1]; }
    if (Math.abs(a1 / b1 - a0 / b0) < 1e-9) break;
  }
  return { bracket: [[a0, b0], [a1, b1]], sign: signAt(K, a0, b0) };
}
function main() {
  const maxB = parseInt(process.env.MAXB || '60', 10);
  const kmin = parseInt(process.env.KMIN || '6', 10);
  const kmax = parseInt(process.env.KMAX || '10', 10);
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const out = { script: 'wideprobe.js', maxB, cases: [] };
  for (let K = kmin; K <= kmax; K++) {
    const s = 2 * K - 2;
    const hi = cot(pi / (2 * s)); // ep+ window upper edge
    const lo = 2.0;
    const spots = [];
    for (let B = 1; B <= maxB; B++) {
      for (let A = Math.floor(lo * B); A <= Math.ceil(hi * B); A++) {
        if (gcd(A, B) !== 1) continue;
        const t = A / B;
        if (t < lo || t > hi) continue;
        spots.push([A, B]);
      }
    }
    spots.sort((x, y) => x[0] / x[1] - y[0] / y[1]);
    const signs = spots.map(([A, B]) => signAt(K, A, B));
    const changes = [];
    for (let i = 0; i + 1 < spots.length; i++) {
      if (signs[i] !== signs[i + 1] && signs[i] !== 0 && signs[i + 1] !== 0) changes.push(i);
    }
    const crosses = changes.map(i => {
      const r = bisect(K, spots[i], spots[i + 1]);
      return {
        t: [r.bracket[0][0] / r.bracket[0][1], r.bracket[1][0] / r.bracket[1][1]],
        belowWindow: r.bracket[1][0] / r.bracket[1][1] < cot(pi / (2 * s - 1)),
      };
    });
    out.cases.push({
      K, range: [lo, hi], spots: spots.length,
      signAtLowEnd: signs[0], signAtHighEnd: signs[signs.length - 1],
      signChangeCount: changes.length, crosses,
    });
    console.error(JSON.stringify(out.cases[out.cases.length - 1]));
  }
  console.log(JSON.stringify(out));
}
main();
