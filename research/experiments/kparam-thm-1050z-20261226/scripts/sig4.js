#!/usr/bin/env node
// sig4.js — SIGMA-4-COUNT (K3442): closed form and complete characterization
// of the second-largest sigma slice sigma = 2h-4 (g = 4) of R2-COUNT (K3440).
//
// Theorem: for h >= 3 (sigma = 2h-4 >= 2 requires h >= 3):
//   (a) h odd  =>  N(h, 2h-4) = 0.
//       Proof: g = 4, sigma*h = (2h-4)h = 2h^2 - 4h = 2 (mod 4) for h odd,
//       so X = 2X', Y = 2Y' with X', Y' ODD and X'Y' = C/4 =: C'' =
//       h(h-2)((h-2)^2 + 4), which is odd. The parity condition
//       X = Y (mod 2g) = (mod 8) becomes X' = Y' (mod 4). But
//       C'' = 3 (mod 4) for every odd h (h=1 mod 4: 1*3*1; h=3 mod 4:
//       3*1*1), so X' and Y' always lie in opposite mod-4 classes and the
//       condition never holds.
//   (b) h even = 2k (h >= 4)  =>
//       N(h, 2h-4) = #{d : d | 4C'(k), 1 <= v2(d) <= v2(C'(k)) + 1, d^2 < 4C'(k)}
//         where C'(k) = k(k-1)((k-1)^2 + 1)   [the K3441 constant at k].
//       Proof: sigma*h = (2h-4)h = 8k(k-1) = 0 (mod 8), so X = 0 (mod 4),
//       X = 4X'. C = h*sigma*((sigma-h)^2 + h^2) = 64*C'(k). Then
//       Y = C/X = 16C'(k)/X', and Y = 0 (mod 4) iff X' | 4C'(k). The parity
//       condition X = Y (mod 8) iff 4X' = 16C'(k)/X' (mod 8) iff
//       X' = 4C'(k)/X' (mod 2); X'*(4C'(k)/X') = 4C'(k) is even, so both
//       odd is impossible and the condition forces both even, i.e.
//       1 <= v2(X') <= v2(4C'(k)) - 1 = v2(C'(k)) + 1. Ordering X < Y is
//       X'^2 < 4C'(k). t > h is automatic (sigma = 2h-4 > h for h > 4; at
//       h = 4 the slice degenerates to sigma = h and xlo = 1 with X >= 4).
//   (c) Complete zero criterion: N(h, 2h-4) = 0 iff h is odd.
//       For even h = 2k >= 4 an explicit witness gives N >= 1:
//       d = X' = h - 2 = 2(k-1): d | 4C'(k) (quotient 2k((k-1)^2+1)),
//       v2(d) = 1 + v2(k-1) <= v2(C'(k)) + 1 (since (k-1) | C'(k)), and
//       d^2 < 4C'(k) iff (k-1) < k((k-1)^2+1), true for k >= 2.
//
// Verification: R2-COUNT divisor formula vs closed form, h = 3..600,
// plus zero-criterion exceptions and direct witness checks.
'use strict';

function v2(x) { let e = 0; while (x % 2 === 0) { x /= 2; e++; } return e; }

function divisorFormula(h, sig) { // R2-COUNT (K3440) reference counter
  const g = 2 * h - sig;
  if (g <= 0) return 0;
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

function closedForm(h) { // SIGMA-4-COUNT
  if (h % 2 === 1) return 0;
  const k = h / 2;
  const Cp = k * (k - 1) * ((k - 1) * (k - 1) + 1); // C'(k) from K3441
  const D = 4 * Cp;
  const eMax = v2(Cp) + 1;
  let c = 0;
  for (let d = 1; d * d < D; d++) {
    if (D % d !== 0) continue;
    const vd = v2(d);
    if (vd >= 1 && vd <= eMax) c++;
  }
  return c;
}

const HMIN = +process.argv[2] || 3, HMAX = +process.argv[3] || 600;
let mism = 0, totA = 0, totB = 0;
const rows = [];
const oddNonZero = [], evenZero = [];
let witOk = 0, witFail = 0;
const witFailRows = [];
for (let h = HMIN; h <= HMAX; h++) {
  const sig = 2 * h - 4;
  if (sig < 2 || sig % 2 !== 0) continue;
  const a = divisorFormula(h, sig), b = closedForm(h);
  totA += a; totB += b;
  if (a !== b) { mism++; if (rows.length < 10) rows.push({ h, divisor: a, closed: b }); }
  if (h % 2 === 1 && a !== 0) oddNonZero.push(h);
  if (h % 2 === 0 && a === 0) evenZero.push(h);
  if (h % 2 === 0) { // witness d = h - 2
    const d = h - 2;
    const k = h / 2, Cp = k * (k - 1) * ((k - 1) * (k - 1) + 1), D = 4 * Cp;
    const ok = D % d === 0 && v2(d) >= 1 && v2(d) <= v2(Cp) + 1 && d * d < D;
    if (ok) witOk++; else { witFail++; if (witFailRows.length < 10) witFailRows.push({ h, d }); }
  }
}
console.log(JSON.stringify({
  hmin: HMIN, hmax: HMAX,
  mode: 'SIGMA-4-COUNT crosscheck (R2-COUNT divisor formula vs closed form, sigma=2h-4)',
  divisorTot: totA, closedTot: totB, mismatches: mism, rows,
  zeroCriterion: { oddNonZero, evenZero },
  witness: { ok: witOk, fail: witFail, failRows: witFailRows },
}, null, 1));
