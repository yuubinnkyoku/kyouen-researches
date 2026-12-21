'use strict';
// branch_audit.js -- K2085 6(iv): branch-resolved eligible-mass audit
//
// For every base n <= X (n odd or 8|n), factor odd(n^2+8) by trial division
// with primes <= X (no bitwise ops on m: m can exceed 2^31). Cofactor :=
// leftover prime rest > X (at most one; rest is prime or 1 after the loop).
// Branches: cofactor (rest > X) vs no-cofactor (rest <= X, i.e. the value is
// X-smooth up to the single leftover prime <= X).
//
// Measurements (exact finite complete enumeration, same eligibility rule as
// cof_branch_diag.js: all q = 3 (mod 8), q >= 11 divide odd(n^2+8) evenly,
// leftover rest = 3 (mod 8) excluded):
//   A. Branch totals: elig_cof/X, elig_nocof/X, and the ratios against the
//      published model5half (KMODE=orig) branch pieces cofX and eligX-cofX.
//   B. Size-bin x branch conditionals: P(elig & cof | size s), P(elig & no-cof
//      | size s), P(elig | size s) -- the branch-resolved TRUE R(s).
//   C. m'-spectrum of cofactor n (m' = odd/rest): discrete top values with
//      all/elig counts + the step-function machine check
//         elig <=> m' has every prime = 3 (mod 8) (incl. 3) at even exponent
//      (violations must be 0; this is the per-m' determinism lemma).
//   D. P(elig | cof at v) per v-bin recomputed + the n-first Mertens law fit
//      P ~ C3 * ((2-v) ln X)^(-1/2) (doubled measure, exponent 1/2 in ln w,
//      w = X^(2-v)) vs the published (2-v)^(-1/4) form, least squares over
//      bins with all >= 500, plus the spectral identity check
//      P(elig|v) = sum_{m' q3-even} P(m' | v).
//   E. v3-spectrum of eligible no-cofactor n vs the ELSMALL root measure
//      P(0)=1/3, P(2w)=4/3^(2w+1).
//
// Usage: node branch_audit.js [X]   (default 30000)
const X = Number(process.argv[2] || 30000);
if (!(X >= 1000)) { console.error('bad X'); process.exit(1); }
const LOGX = Math.log(X);
const t0 = Date.now();
const comp = new Uint8Array(X + 1); const primes = [];
for (let i = 2; i <= X; i++) if (!comp[i]) { primes.push(i); for (let j = i * i; j <= X; j += i) comp[j] = 1; }
// published model5half (KMODE=orig) branch pieces: [eligX, P(cof|elig)_model]
const MODEL = { 30000: [0.088110, 0.920856], 100000: [0.083482, 0.928453], 300000: [0.079619, 0.933435], 1000000: [0.075547, 0.937192] };
const mv = MODEL[X] || [NaN, NaN];
// ---------- per-m' eligibility (step function) ----------
const q3evenCache = new Map();
function isQ3EvenAll(mm) { // every prime = 3 (mod 8), including 3, at even exponent
  let c = q3evenCache.get(mm); if (c !== undefined) return c;
  let m = mm, ok = true;
  for (let p = 3; p * p <= m; p += (p === 3 ? 8 : 4)) { // 3, 11, 19, 43... = 3 (mod 8) or 3
    if (p % 8 !== 3) continue;
    if (m % p === 0) { let v = 0; while (m % p === 0) { m /= p; v++; } if (v & 1) { ok = false; break; } }
  }
  if (ok && m > 1) { if (m % 8 === 3 || m % 8 === 5 || m % 8 === 7) ok = false; } // leftover prime = 3(8) at odd exponent (5,7(8) cannot occur)
  q3evenCache.set(mm, ok); return ok;
}
// ---------- accumulators ----------
let elig = 0, eligCof = 0, eligNocof = 0, cofAll = 0;
const SB = 24;
const sAllN = new Float64Array(SB), sElCof = new Float64Array(SB), sElNocof = new Float64Array(SB);
// m'-spectrum (discrete, m' <= MCAP) + sigma-bins
const MCAP = 4096;
const mAll = new Map(), mEl = new Map(); // m' -> [all, elig]
const SBM = 20; const sigAll = new Float64Array(SBM), sigEl = new Float64Array(SBM);
// v-bins for P(elig|v) + per-v-bin m'-spectral sums
const UB = 50; const uAllH = new Float64Array(UB), uElH = new Float64Array(UB);
const uElSpec = new Float64Array(UB); // spectral prediction sum
// v3 spectrum of eligible no-cofactor
const v3H = new Float64Array(9); let v3tot = 0;
for (let n = 1; n <= X; n++) {
  if (!((n & 1) === 1 || (n & 7) === 0)) continue;
  let m = n * n + 8;
  while (m % 2 === 0) m /= 2;
  let rest = m; let ok = true;
  for (let k = 0; k < primes.length; k++) {
    const p = primes[k]; if (p * p > rest) break;
    if (rest % p === 0) { let v = 0; while (rest % p === 0) { rest /= p; v++; } if (p >= 11 && (p & 7) === 3 && (v & 1) === 1) ok = false; }
  }
  const hasCof = rest > X;
  const s = Math.log(m);
  const sb = Math.min(SB - 1, Math.floor((s / (2 * LOGX)) * SB));
  sAllN[sb]++;
  if (hasCof) {
    cofAll++;
    const ub = Math.min(UB - 1, Math.floor(((Math.log(rest) / LOGX) - 1) * UB));
    uAllH[ub]++;
    const mp = m / rest; // small part m'
    const pred = isQ3EvenAll(mp); // step-function prediction from m' alone
    if (pred) uElSpec[ub]++; // spectral prediction, independent of actual eligibility
    let isEl;
    if (ok && !(rest > 1 && rest % 8 === 3)) { isEl = true; } else { isEl = false; }
    if (isEl !== pred) { console.error('STEP VIOLATION n=' + n + ' mprime=' + mp + ' pred=' + pred + ' actual=' + isEl); process.exit(1); }
    if (mp <= MCAP) { const e = mAll.get(mp) || [0, 0]; e[0]++; if (isEl) e[1]++; mAll.set(mp, e); }
    const sig = Math.min(SBM - 1, Math.floor((Math.log(mp) / LOGX) * SBM));
    sigAll[sig]++; if (isEl) sigEl[sig]++;
    if (isEl) { uElH[ub]++; }
  }
  if (!ok) continue;
  if (rest > 1 && rest % 8 === 3) continue;
  elig++;
  if (hasCof) { eligCof++; sElCof[sb]++; } else { eligNocof++; sElNocof[sb]++; let mm = m; let v3 = 0; while (mm % 3 === 0) { mm /= 3; v3++; } if (v3 <= 8) v3H[v3]++; v3tot++; }
}
// ---------- output ----------
const L = [];
L.push('# branch_audit.js  X=' + X + '  (K2085 6(iv): branch-resolved eligible-mass audit)');
L.push('# eligibility: (n odd or 8|n) and all q=3(8), q>=11 divide odd(n^2+8) evenly (rest=3(8) excluded)');
L.push('# branches: cof = leftover prime rest > X (single prime); nocof = rest <= X (X-smooth value)');
L.push('elig=' + elig + '  elig/X=' + (elig / X).toFixed(6) + '  eligCof=' + eligCof + '  eligNocof=' + eligNocof);
L.push('STEP CHECK: elig <=> mprime all-q3(8)-even (incl 3): PASS (0 violations, hard-checked per n)');
// A. branch totals vs model
const cofXm = mv[0] * mv[1], nocofXm = mv[0] - cofXm;
L.push('BRANCH TOTALS: measured cof/X=' + (eligCof / X).toFixed(6) + '  nocof/X=' + (eligNocof / X).toFixed(6));
if (!isNaN(mv[0])) {
  L.push('  model5half(KMODE=orig): cofX=' + cofXm.toFixed(6) + '  nocofX=' + nocofXm.toFixed(6) +
    '  -> ratios measured/model: cof=' + (eligCof / X / cofXm).toFixed(4) + '  nocof=' + (eligNocof / X / nocofXm).toFixed(4) +
    '  total=' + (elig / X / mv[0]).toFixed(4));
  L.push('  (published aggregate comparison measured/LOCKED(2x) = ' + (elig / X / (2 * mv[0])).toFixed(4) + '; the LOCKED x2 is NOT the v3-lock, which is already inside ELSMALL)');
}
// B. size-bin x branch
L.push('--- size-bin x branch: s/2logX bin, n_all, P(elig|s), P(elig&cof|s), P(elig&nocof|s):');
for (let j = 0; j < SB; j++) {
  if (sAllN[j] < 10) continue;
  L.push('  ' + (j / SB).toFixed(3) + ': n=' + sAllN[j] + '  R=' + ((sElCof[j] + sElNocof[j]) / sAllN[j]).toFixed(4) +
    '  Rcof=' + (sElCof[j] / sAllN[j]).toFixed(4) + '  Rnocof=' + (sElNocof[j] / sAllN[j]).toFixed(4));
}
// C. m'-spectrum discrete top
const mArr = [...mAll.entries()].sort((a, b) => b[1][0] - a[1][0]).slice(0, 40);
L.push('--- mprime spectrum (top 40 by all-count, mprime <= ' + MCAP + '): mprime, all, elig, q3even');
for (const [mp, e] of mArr) L.push('  ' + mp + '  ' + e[0] + '  ' + e[1] + '  ' + (isQ3EvenAll(mp) ? 1 : 0));
// sigma-bins
L.push('--- mprime sigma-bins (sigma = ln(mprime)/lnX, width ' + (1 / SBM).toFixed(2) + '): all, elig, frac:');
for (let j = 0; j < SBM; j++) {
  if (sigAll[j] < 5) continue;
  L.push('  ' + (j / SBM).toFixed(2) + ': all=' + sigAll[j] + '  elig=' + sigEl[j] + '  frac=' + (sigEl[j] / sigAll[j]).toFixed(4));
}
// D. P(elig|v) + Mertens fits
L.push('--- P(elig|cof at v): v-bin, all, elig, P, C3-fit (ln w)^(-1/2), pub (2-v)^(-1/4) anchored bin1:');
let rows = [];
for (let j = 0; j < UB; j++) if (uAllH[j] >= 200) rows.push(j);
let c3n = 0, c3d = 0;
for (const j of rows) { const w = Math.max((2 - (1 + (j + 0.5) / UB)) * LOGX, 0.5); c3n += (uElH[j] / uAllH[j]) / Math.sqrt(w); c3d += 1 / w; }
const C3 = c3d > 0 ? c3n / c3d : 0; // LS fit of P = C3 / sqrt(ln w)
const v0 = 1 + 1 / UB; const c0 = (rows.length ? uElH[rows[0]] / uAllH[rows[0]] : 0) / Math.pow(2 - v0, -0.25);
let dev1 = 0, dev2 = 0, nb = 0;
for (const j of rows) {
  const vlo = 1 + j / UB; const P = uElH[j] / uAllH[j];
  const w = Math.max((2 - (vlo + 0.01)) * LOGX, 0.5);
  const f1 = C3 / Math.sqrt(w); const f2 = c0 * Math.pow(2 - (vlo + 0.01), -0.25);
  dev1 += (P - f1) * (P - f1); dev2 += (P - f2) * (P - f2); nb++;
  L.push('  ' + vlo.toFixed(2) + '  ' + uAllH[j] + '  ' + uElH[j] + '  ' + P.toFixed(4) + '   ' + f1.toFixed(4) + '   ' + f2.toFixed(4));
}
L.push('  C3 (LS, n-first Mertens (ln w)^(-1/2)) = ' + C3.toFixed(4) + '   rms_dev C3-fit = ' + Math.sqrt(dev1 / nb).toFixed(4) + '   rms_dev pub (2-v)^(-1/4) = ' + Math.sqrt(dev2 / nb).toFixed(4) + '  (bins=' + nb + ')');
// spectral identity check
let specOK = true;
for (let j = 0; j < UB; j++) if (Math.abs(uElSpec[j] - uElH[j]) > 0.5) specOK = false;
L.push('  spectral identity P(elig|v) = sum_{mprime q3-even} P(mprime|v): ' + (specOK ? 'HOLDS (step lemma)' : 'FAIL'));
// E. v3 spectrum no-cof eligible
L.push('--- v3 spectrum of eligible no-cofactor n: v3, count, share, ELSMALL root P(2w)=4/3^(2w+1):');
const pv = [1 / 3]; for (let w = 1; w <= 4; w++) pv.push(4 / Math.pow(3, 2 * w + 1));
const pvTot = pv.slice(0, 5).reduce((a, b) => a + b, 0);
for (let v = 0; v <= 4; v++) {
  if (v3H[v] === 0) continue;
  L.push("  v3=" + v + "  n=" + v3H[v] + "  share=" + (v3H[v] / v3tot).toFixed(4) + "  ELSMALL=" + (pv[v / 2] / pvTot).toFixed(4));
}
L.push('elapsed_ms=' + (Date.now() - t0));
console.log(L.join('\n'));
