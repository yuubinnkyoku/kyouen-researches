'use strict';
// Family B w-scan: complete enumeration of family B classes with m <= MBOUND.
// Family B class <-> (k, w): sf(4k^2+1) = sf(w^2+4) = s, w < 4k (k odd, w odd),
//   c = 2kw+2, H = 4k-w, b = 4k+w, s_x = c-4, span = b+H = 8k, m = a2*s*y
// where w^2+4 = a2^2 * s and (2k)^2 - s*y^2 = -1 (negative Pell, x = 2k = 2 mod 4,
// y = a2 * y' ... careful: m^2 = (4k^2+1)(w^2+4): 4k^2+1 = s*y^2 with y = a
// (the a from 4k^2+1 = a^2 s), w^2+4 = a2^2 s: m = a * a2 * s.
// For m <= M: w <= sqrt(2M) (since m ~ 2kw >= 2*(w/4)*w = w^2/2), and for each w
// the negative Pell solutions give k; m = a*a2*s automatically checked.
// Threat (gap-8 refutation): W = 8k-2 (then span = W+2, w2). Pure: W = 8k.
const { pointsOf, rungsOf, WDfast, factorize } = require('./core.js');

function bisqrt(n) { if (n < 2n) return n; let x = n, y = (x + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }

// squarefree split of n: [s, a] with n = a^2 * s, s squarefree
function sfSplit(n) {
  const f = factorize(n);
  let s = 1, a = 1;
  for (const [p, e] of f) { if (e % 2 === 1) s *= Math.pow(p, 1); a *= Math.pow(p, Math.floor(e / 2)); }
  return [s, a];
}

// negative Pell x^2 - s y^2 = -1: fundamental solution via CF (odd period), or null
function negPellFund(s) {
  const S = BigInt(s);
  const a0 = bisqrt(S);
  if (a0 * a0 === S) return null;
  // CF: m, d, a
  let m = 0n, d = 1n, a = a0;
  let h1 = 1n, h0 = a; // convergents p: p_{-2}=0? use standard: p_{-1}=1, p_0=a0
  let p1 = 1n, p0 = a0, q1 = 0n, q0 = 1n;
  const period = [];
  let x = p0, y = q0;
  if (x * x - S * y * y === -1n) return [x, y];
  for (let i = 0; i < 4000000; i++) {
    m = d * a - m;
    d = (S - m * m) / d;
    a = (a0 + m) / d;
    const p = a * p0 + p1, q = a * q0 + q1;
    p1 = p0; p0 = p; q1 = q0; q0 = q;
    if (x * x - S * y * y === -1n) { /* shouldn't hit before period end */ }
    if (a === 2n * a0) { // period end marker for even-period check below
      // check this convergent
      if (p0 * p0 - S * q0 * q0 === -1n) return [p0, q0];
      return null; // period completed without -1: even period, unsolvable
    }
    if (p0 * p0 - S * q0 * q0 === -1n) return [p0, q0];
  }
  return null;
}

const MBOUND = Number(process.argv[2] || 1e9);
const wmax = Number(process.argv[3] || Math.floor(Math.sqrt(2 * MBOUND)));
let nClasses = 0, nThreat = 0, nPure = 0;
for (let w = 1; w <= wmax; w += 2) {
  const n2 = w * w + 4;
  const [s, a2] = sfSplit(n2);
  if (s === 1) continue; // w^2+4 a perfect square: no (w>=1: 5,13,... never square)
  const fund = negPellFund(s);
  if (!fund) continue;
  // solutions: (x1 + y1 sqrt(s))^{2j+1}
  let x = fund[0], y = fund[1]; // current solution
  const x1 = fund[0], y1 = fund[1];
  let j = 0;
  while (true) {
    // m = a * a2 * s where 4k^2+1 = s*y^2? NO: careful.
    // m^2 = (4k^2+1)(w^2+4) = (s*y^2)(a2^2 s) => m = a2 * s * y.
    // k = x/2 must be odd.
    if (x % 4n === 2n) {
      const k = Number(x / 2n);
      const m = Number(BigInt(a2) * BigInt(s) * y);
      if (m > MBOUND) break;
      if (4 * k > w) { // family B side
        const c = 2 * k * w + 2, H = 4 * k - w, b = 4 * k + w, sx = c - 4;
        const rungs = rungsOf(m);
        if (rungs.get(c) === H && rungs.get(sx) === b) {
          const pts = pointsOf(m);
          const [W, D] = WDfast(pts);
          const threat = W === 8 * k - 2 && D <= W + 6;
          const pure = W === 8 * k;
          nClasses++; if (threat) nThreat++; if (pure) nPure++;
          console.log(JSON.stringify({ m, k, w, s, n: pts.length, W, D, gap: D - W, Wmod4: ((W % 4) + 4) % 4, span8k: 8 * k, threat, pure, COUNTEREXAMPLE: threat }));
        } else {
          console.error('STRUCTFAIL m=' + m + ' k=' + k + ' w=' + w);
        }
      }
    }
    // next odd power
    const nx = x * x1 + BigInt(s) * y * y1;
    const ny = x * y1 + y * x1;
    x = nx; y = ny;
    if (BigInt(a2) * BigInt(s) * y > BigInt(MBOUND)) break;
  }
}
console.log('familyB w-scan: w<=' + wmax + ' classes=' + nClasses + ' threats=' + nThreat + ' pure=' + nPure);
