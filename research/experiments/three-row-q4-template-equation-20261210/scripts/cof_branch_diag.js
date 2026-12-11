'use strict';
// K2085 6(i): cofactor branch diagnostic (brute force, exact for finite X)
//
// For every n <= X with (n odd or 8|n), factor odd(n^2+8) by trial division
// with primes <= X. Eligibility: every prime q ≡ 3 (mod 8), q >= 11 divides
// odd(n^2+8) with even exponent (the leftover prime `rest` after trial
// division is checked too: rest ≡ 3 (mod 8) => odd exponent => ineligible).
// Cofactor := leftover prime rest > X (at most one, since odd(n^2+8) <= X^2+8).
//
// Measurements:
//   elig, cof, P(cof|elig)                    [cross-check vs published]
//   cofactor size marginal in u = log q       [du/(2u) kernel vs uniform du]
//   P(cof | elig, s_small bin)                [independence / support edge]
//   P(cof | elig, s bin)                      [budget correlation]
//
// Usage: node cof_branch_diag.js [X]   (default 30000)
const X = Number(process.argv[2] || 30000);
if (!(X >= 1000)) { console.error('bad X'); process.exit(1); }
const LOGX = Math.log(X);
const t0 = Date.now();
const comp = new Uint8Array(X + 1); const primes = [];
for (let i = 2; i <= X; i++) if (!comp[i]) { primes.push(i); for (let j = i * i; j <= X; j += i) comp[j] = 1; }
let elig = 0, cof = 0;
let sumU = 0, sumU2 = 0;
let sumSSmallCof = 0, sumSNoCof = 0;
// cofactor residue mod 8 (model implicitly assumes q=1(8) only, mass (1/2)ln2)
const res8 = new Float64Array(8);
// small-part 5(8)/7(8) prime presence (model families have no 5,7(8) primes)
let n57 = 0, size57 = 0, sizeTot = 0;
// u-histogram: 0.02-wide bins of u/LOGX on (1,2)
const UB = 50; const uH = new Float64Array(UB + 1);
// s_small histogram of ALL eligible (binned by s_small/LOGX, width .1) and cof counts
const SB = 24; const ssTot = new Float64Array(SB + 1); const ssCof = new Float64Array(SB + 1);
const sTot = new Float64Array(SB + 1); const sCof = new Float64Array(SB + 1);
// all base n (no eligibility filter) by s-bin: gives TRUE R(s) = P(elig | size s)
const sAllN = new Float64Array(SB + 1); const sAllEl = new Float64Array(SB + 1);
// all-class (no eligibility filter) cofactor u-histogram: Dickman 1/v reference
const uAll = new Float64Array(UB + 1); let cofAll = 0;
for (let n = 1; n <= X; n++) {
  if (!((n & 1) === 1 || (n & 7) === 0)) continue;
  let m = n * n + 8;
  while (m % 2 === 0) m /= 2; // NOTE: no bitwise ops here: m can exceed 2^31
  let rest = m; let ok = true; let acc57 = 0; // 5,7(8) prime log-size in small part
  for (let k = 0; k < primes.length; k++) {
    const p = primes[k];
    if (p * p > rest) break;
    if (rest % p === 0) {
      let v = 0; while (rest % p === 0) { rest /= p; v++; }
      // record ineligibility but KEEP FACTORING: the all-class cofactor
      // (leftover prime > X) must be computed from the full factorization
      if (p >= 11 && (p & 7) === 3 && (v & 1) === 1) ok = false;
      if (p % 8 === 5 || p % 8 === 7) acc57 += v * Math.log(p);
    }
  }
  // all-class cofactor (no eligibility filter): Dickman largest-prime reference
  if (rest > X) { cofAll++; uAll[Math.min(UB - 1, Math.floor((Math.log(rest) / LOGX - 1) * UB))]++; }
  {
    const sAll = Math.log(m);
    const sbAll = Math.min(SB - 1, Math.floor((sAll / (2 * LOGX)) * SB));
    sAllN[sbAll]++;
  }
  if (!ok) continue;
  if (rest > 1 && rest % 8 === 3) continue; // leftover q=3(8) prime: odd exponent
  elig++;
  const s = Math.log(m);
  const hasCof = rest > X;
  if (rest > 1 && !hasCof && (rest % 8 === 5 || rest % 8 === 7)) acc57 += Math.log(rest);
  sizeTot += s;
  if (acc57 > 0) { n57++; size57 += acc57; }
  const sbin = Math.min(SB - 1, Math.floor((s / (2 * LOGX)) * SB));
  sTot[sbin]++; if (hasCof) sCof[sbin]++;
  sAllEl[sbin]++;
  if (hasCof) {
    cof++;
    res8[rest % 8]++;
    const u = Math.log(rest);
    sumU += u; sumU2 += u * u;
    const sSmall = s - u;
    sumSSmallCof += sSmall;
    const ub = Math.min(UB - 1, Math.floor(((u / LOGX) - 1) * (UB / 1)));
    uH[ub]++;
    const ssbin = Math.min(SB - 1, Math.floor((sSmall / LOGX) * (SB / 2)));
    ssTot[ssbin]++; ssCof[ssbin]++;
  } else {
    sumSNoCof += s;
    const ssbin = Math.min(SB - 1, Math.floor((s / LOGX) * (SB / 2)));
    ssTot[ssbin]++;
  }
}const L = [];
L.push('# cof_branch_diag.js  X=' + X + '  (K2085 6(i): cofactor branch localization)');
L.push('# eligibility: (n odd or 8|n) and all q=3(8), q>=11 divide odd(n^2+8) evenly');
L.push('# cofactor: leftover prime rest > X (rest=1 or rest=1(8) otherwise)');
L.push('elig=' + elig + '  elig/X=' + (elig / X).toFixed(6) + '  cof=' + cof +
  '  P(cof|elig)=' + (cof / elig).toFixed(6));
L.push('E[u|cof]=' + (sumU / cof / LOGX).toFixed(4) + '*logX   (uniform du kernel: 1.5000, du/(2u) kernel: ' + (1 / Math.LN2).toFixed(4) + ')');
L.push('E[s_small|cof]=' + (sumSSmallCof / cof / LOGX).toFixed(4) + '*logX   E[s|no-cof]=' + (sumSNoCof / (elig - cof) / LOGX).toFixed(4) + '*logX');
// kernel comparison: chi2-style deviance of u-histogram vs three candidate laws
// uniform-in-u; Dickman largest-prime 1/v (the du/(2u) model kernel shape);
// and 1/v times the small-part eligibility factor (2-v)^(-1/4) (Mertens for
// q=3(8): P(all exponents even) ~ C/(ln w)^(1/4), w ~ X^(2-v) at top budget)
let devU = 0, devK = 0, devM = 0, nbin = 0, wMnorm = 0;
const wMarr = new Float64Array(UB);
for (let j = 0; j < UB; j++) {
  const lo = 1 + j / UB, hi = 1 + (j + 1) / UB; // u/LOGX in [lo,hi)
  // integral of (1/v)(2-v)^(-1/4) over [lo,hi] (numeric, 8-pt midpoint)
  let wm = 0;
  for (let t = 0; t < 8; t++) { const v = lo + (t + 0.5) * (hi - lo) / 8; wm += (1 / v) * Math.pow(2 - v, -0.25); }
  wm *= (hi - lo) / 8;
  wMarr[j] = wm; wMnorm += wm;
}
for (let j = 0; j < UB; j++) {
  const lo = 1 + j / UB, hi = 1 + (j + 1) / UB; // u/LOGX in [lo,hi)
  const wUni = 1 / UB;
  const wKer = Math.log(hi / lo) / Math.LN2;
  const wMer = wMarr[j] / wMnorm;
  if (uH[j] < 5) continue;
  nbin++;
  devU += (uH[j] - cof * wUni) * (uH[j] - cof * wUni) / (cof * wUni);
  devK += (uH[j] - cof * wKer) * (uH[j] - cof * wKer) / (cof * wKer);
  devM += (uH[j] - cof * wMer) * (uH[j] - cof * wMer) / (cof * wMer);
}
L.push('u-histogram deviance (bins=' + nbin + '): uniform chi2=' + devU.toFixed(1) +
  '   du/(2u) [Dickman 1/v] chi2=' + devK.toFixed(1) + '   1/v*(2-v)^(-1/4) [Mertens-corrected] chi2=' + devM.toFixed(1) + '  (df=' + (nbin - 1) + ')');
L.push('cofactor residues mod 8: 1:' + res8[1] + '  3:' + res8[3] + '  5:' + res8[5] + '  7:' + res8[7] +
  '   (model kernel mass assumes 1/2 of Dickman ln2 = q=1(8) class only)');
L.push('small-part 5,7(8) primes (absent from model families): present in ' + n57 + '/' + elig +
  ' eligible n (' + (100 * n57 / elig).toFixed(1) + '%), log-size share ' + (100 * size57 / sizeTot).toFixed(2) + '% of total eligible log-mass');
L.push('--- P(cof | elig, s_small bin)  s_small/logX, width 1/' + (SB / 2) + ':');
for (let j = 0; j < SB; j++) {
  if (ssTot[j] < 10) continue;
  L.push('  ' + (j / (SB / 2)).toFixed(2) + ': n=' + ssTot[j] + '  P(cof)=' + (ssCof[j] / ssTot[j]).toFixed(4));
}
L.push('--- TRUE R(s) = P(elig | odd(n^2+8) size s), s/2logX width 1/' + SB + ' (vs model R profile):');
for (let j = 0; j < SB; j++) {
  if (sAllN[j] < 10) continue;
  L.push('  ' + (j / SB).toFixed(3) + ': n=' + sAllN[j] + '  R=' + (sAllEl[j] / sAllN[j]).toFixed(4));
}
L.push('all-class cofactor count cofAll=' + cofAll + '  P(elig|cof) overall=' + (cof / cofAll).toFixed(4) +
  ' (model implicit 1/2)  P(cof|base)=' + (cofAll / (0.625 * X)).toFixed(4) + ' (Dickman ln2=' + Math.LN2.toFixed(4) + ')');
L.push('--- P(cof | elig, s bin)  s/2logX, width 1/' + SB + ':');
for (let j = 0; j < SB; j++) {
  if (sTot[j] < 10) continue;
  L.push('  ' + (j / SB).toFixed(3) + ': n=' + sTot[j] + '  P(cof)=' + (sCof[j] / sTot[j]).toFixed(4));
}
L.push('--- P(elig | cofactor at v) per bin: elig-hist / all-hist (the 6(i) correlation):');
L.push('  v-bin   all   elig   P(elig|v)   vs (2-v)^(-1/4) normalized to bin 1.00-1.02');
{
  // reference: P(elig|v) ~ C(2-v)^(-1/4); take C from the first bin average
  let rows = [];
  for (let j = 0; j < UB; j++) {
    if (uAll[j] < 20 || uH[j] < 5) continue;
    rows.push([j, uAll[j], uH[j]]);
  }
  const v0 = 1 + 1 / UB; // ~1.02 representative of first bin
  const c0 = (rows.length ? rows[0][2] / rows[0][1] : 0) / Math.pow(2 - v0, -0.25);
  for (const [j, a, e] of rows) {
    const vlo = 1 + j / UB;
    const pred = c0 * Math.pow(2 - (vlo + 0.01), -0.25);
    L.push('  ' + vlo.toFixed(2) + '  ' + a + '  ' + e + '  ' + (e / a).toFixed(4) + '   ' + pred.toFixed(4));
  }
}
L.push('--- u-histogram (u/logX, width ' + (1 / UB).toFixed(2) + '):');
for (let j = 0; j < UB; j++) {
  const lo = 1 + j / UB;
  const wKer = Math.log((1 + (j + 1) / UB) / lo) / Math.LN2;
  L.push('  ' + lo.toFixed(2) + ': obs=' + uH[j] + '  exp_uni=' + (cof / UB).toFixed(1) + '  exp_1/u=' + (cof * wKer).toFixed(1));
}
L.push('elapsed_ms=' + (Date.now() - t0));
console.log(L.join('\n'));
