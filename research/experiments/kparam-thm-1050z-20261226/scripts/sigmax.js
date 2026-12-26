#!/usr/bin/env node
// sigmax.js — SIGMA-MAX-COUNT (K3441): closed form for the maximal-sigma
// slice sigma = 2h-2 of R2-COUNT (K3440), verified against the general
// R2-COUNT divisor formula.
//
// Theorem: for h >= 3 (h = 2 degenerates to the sigma = h slice, both 0),
//   N(h, 2h-2) = #{d : d | C', 1 <= v2(d) <= v2(C') - 1, d^2 < C'}
//     where C' = h(h-1)((h-1)^2 + 1).
// In particular N(h, 2h-2) = 0 iff v2(C') = 1 iff h = 3 (mod 4).
//
// Proof: sigma = 2h-2 gives g = 2, C = 4C' (h(2h-2)((h-2)^2+h^2) =
// 4h(h-1)((h-1)^2+1)). The residue -sigma*h = -(2h-2)h is even, so X, Y are
// even; write X = 2X', Y = 2Y' with X'Y' = C'. The parity condition
// X = Y (mod 2g) = (mod 4) becomes X' = Y' (mod 2). h(h-1) is even, so C' is
// even and X', Y' cannot both be odd; same parity therefore forces both
// even, i.e. 1 <= v2(X') <= v2(C') - 1 (then v2(Y') = v2(C') - v2(X') >= 1).
// t > h is automatic (sigma = 2h-2 > h for h > 2, and for h = 2 the bound
// 2h(h-sigma) = 0 with X >= 2). Ordering X < Y is X'^2 < C'.
// v2(C'): h even => v2(h) + 1 >= 2 (since (h-1)^2 + 1 = 2 mod 8);
// h odd => v2(h-1) (since (h-1)^2 + 1 is odd), which equals 1 iff
// h = 3 (mod 4). Hence the zero criterion. ∎
//
// The same-parity collapse is exactly the M-H2-COUNT (K3439) v2-window
// pattern: at g = 2 the R2-COUNT congruences reduce to a v2-window divisor
// count on C/4.
'use strict';

function v2(x) { let e = 0; while (x % 2 === 0) { x /= 2; e++; } return e; }

function divisorFormula(h, sig) { // R2-COUNT (K3440) reference counter
  const g = 2 * h - sig;
  const C = h * sig * ((sig - h) * (sig - h) + h * h);
  const res = ((g - (sig * h % g)) % g);
  const xlo = Math.max(1, 2 * h * (h - sig) + 1);
  let c = 0;
  let X = res + g * Math.ceil(Math.max(0, xlo - res) / g);
  if (X < xlo) X += g;
  for (; X * X < C; X += g) {
    if (C % X !== 0) continue;
    const Y = C / X;
    if (Y % g !== res) continue;
    if ((X - Y) % (2 * g) !== 0) continue;
    c++;
  }
  return c;
}

function closedForm(h) {
  const Cp = h * (h - 1) * ((h - 1) * (h - 1) + 1);
  const e = v2(Cp);
  if (e < 2) return 0;
  let c = 0;
  for (let d = 1; d * d < Cp; d++) {
    if (Cp % d !== 0) continue;
    const vd = v2(d);
    if (vd >= 1 && vd <= e - 1) c++;
  }
  return c;
}

const HMIN = +process.argv[2] || 2, HMAX = +process.argv[3] || 500;
let mism = 0, totA = 0, totB = 0;
const rows = [];
const zeroAtH3mod4 = []; // h = 3 (mod 4) with N != 0 would refute the criterion
const nonzeroNotH3mod4 = []; // h != 3 (mod 4) with N = 0 (allowed but recorded)
for (let h = HMIN; h <= HMAX; h++) {
  const a = divisorFormula(h, 2 * h - 2), b = closedForm(h);
  totA += a; totB += b;
  if (a !== b) { mism++; if (rows.length < 10) rows.push({ h, divisor: a, closed: b }); }
  if (h >= 3) {
    if (h % 4 === 3 && a !== 0) zeroAtH3mod4.push(h);
    if (h % 4 !== 3 && a === 0) nonzeroNotH3mod4.push(h);
  }
}

// --- witness construction: N(h, 2h-2) >= 1 for all h >= 3 with h != 3 (mod 4)
// h even: d = 2(h-1); h = 1 (mod 4): d = (h-1)/2^(v2(h-1)-1). Verify each
// witness satisfies d | C', 1 <= v2(d) <= v2(C')-1, d^2 < C'.
function witness(h) {
  if (h % 2 === 0) return 2 * (h - 1);
  const s = v2(h - 1); // h odd, s >= 1
  if (s >= 2) return (h - 1) / Math.pow(2, s - 1);
  return null; // h = 3 (mod 4): predicted zero
}
let witOk = 0, witFail = 0;
const witFailRows = [];
for (let h = 3; h <= HMAX; h++) {
  if (h % 4 === 3) continue;
  const d = witness(h);
  if (d === null) { witFail++; if (witFailRows.length < 10) witFailRows.push({ h, err: 'no witness' }); continue; }
  const Cp = h * (h - 1) * ((h - 1) * (h - 1) + 1);
  const e = v2(Cp);
  const ok = Cp % d === 0 && v2(d) >= 1 && v2(d) <= e - 1 && d * d < Cp;
  if (ok) witOk++; else { witFail++; if (witFailRows.length < 10) witFailRows.push({ h, d, Cp, e, vd: v2(d) }); }
}

console.log(JSON.stringify({
  hmin: HMIN, hmax: HMAX,
  mode: 'SIGMA-MAX-COUNT crosscheck (R2-COUNT divisor formula vs closed form, sigma=2h-2)',
  divisorTot: totA, closedTot: totB, mismatches: mism, rows,
  zeroCriterion: { h3mod4_nonzero: zeroAtH3mod4, nonH3mod4_zero_count: nonzeroNotH3mod4.length },
  witness: { ok: witOk, fail: witFail, failRows: witFailRows },
}, null, 1));
