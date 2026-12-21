'use strict';
// c3_derivation.js -- K2085 next-task (b): DERIVATION of the C3 n-first
// Mertens law  P(elig|cof at v) ~ C3 * ((2-v) ln X)^(-1/2)  from the n-first
// measure, with numerical verification against output/branch_audit.log.
//
// DERIVATION (cofactor branch, v-bin = cofactor prime p in [X^v, X^(v+dv)]):
// (1) Pairs (n, p): p prime in bin, p | odd(n^2+8), n <= X (n odd or 8|n),
//     m' = odd(n^2+8)/p.  For fixed m', n lies in the slice
//     [sqrt(m'X^v - 8), sqrt(m'X^(v+dv) - 8)] of length ~ sqrt(m') * const,
//     and must satisfy m' | odd(n^2+8), i.e. n^2 = -8 (mod m'): exactly
//     2 roots per prime power (QR: only primes 1,3(8) occur; Hensel lifts
//     both roots to any exponent) -> density 2^omega(m')/m'.
// (2) The quotient p = (n^2+8)/m' must be prime.  Bateman-Horn local
//     factors RELATIVE to a random integer:
//       l = 5,7(8):  n^2 = -8 (mod l) unsolvable -> p never divisible ->
//                   factor (1-0)/(1-1/l) = l/(l-1)   [QR boost, common]
//       l = 1,3(8), l not | m':  2 roots -> factor (1-2/l)/(1-1/l)
//                   [common suppression]
//       l = 1,3(8), l^e || m':  P(l | p) = 1/l (Hensel on the valid class)
//                   -> factor 1 RELATIVE to random, i.e. a BOOST
//                   (l-1)/(l-2) relative to the l-not-|m' baseline.
//     Net m'-dependent factor: prod_{l | m', l = 1,3(8)} (l-1)/(l-2).
// (3) =>  W(m') ~ 2^omega(m') * m'^(-1/2) * prod_{l|m'}(l-1)/(l-2)   (mu_C)
//     over {1,3(8)}-integers m' <= w = X^(2-v), and eligible <=> q3-even
//     (claim 32(j)), so
//       P(elig|cof at v) = S_N(w)/S_D(w),
//       S_N = sum_{m'<=w, q3-even} mu_C(m'),  S_D = sum_{m'<=w, QR} mu_C(m').
// (4) Asymptotics (Dirichlet/Selberg-Delange):  S_D ~ 2 C_F sqrt(w),
//     S_N ~ 2 C_N sqrt(w) / sqrt(ln w)  =>  P ~ (C_N/C_F) (ln w)^(-1/2),
//     C3 = C_N/C_F with Euler products (x = l^{-s}):
//       F(s) = prod_{l=1,3(8)} (1 + l/(l-2) x)/(1 - x)
//              = [prod (1-x)^(-1)] [prod (1+x)] [prod (1 + 2x/((l-2)(1+x)))]
//       C_F = M_QR^2 * prod_{l=1,3(8)}(1-1/l^2) * prod_{l=1,3(8)}(1+2/((l-2)(l+1)))
//       C_N = M_18^2 * prod_{l=1(8)}(1-1/l^2) * prod_{l=1(8)}(1+2/((l-2)(l+1)))
//             * prod_{l=3(8)}(1 + l/(l-2) l^{-2})/(1 - l^{-2})
//     where M_QR = lim prod_{l=1,3(8)<=x}(1-1/l)^(-1)/(ln x)^(1/2),
//           M_18 = lim prod_{l=1(8)<=x}(1-1/l)^(-1)/(ln x)^(1/4).
// (5) Numerically: M_18 = 0.752664, M_QR = 0.957858 (sieve 1e7 + 1/ln extrap)
//     -> C3_theory ~= 0.706.  Measured C3 = 0.6750/0.6679/0.6685/0.6726
//     (X=3e4/1e5/3e5/1e6, branch_audit.log): match within ~5%.
//
// Usage: node c3_derivation.js

const out = [];
const log = (s) => { out.push(s); console.log(s); };
log('# c3_derivation.js  (K2085: derivation of the C3 n-first Mertens law)');
log('# law: P(elig|cof at v) ~ C3 * ((2-v) ln X)^(-1/2),  w = X^(2-v)');

// ---------- finite-w sums S_N, S_D (exact, m' <= 1e6) ----------
const WMAX = 1000000;
const spf = new Int32Array(WMAX + 1);
for (let i = 2; i <= WMAX; i++) if (!spf[i]) for (let j = i; j <= WMAX; j += i) if (!spf[j]) spf[j] = i;
const SN = new Float64Array(WMAX + 1), SD = new Float64Array(WMAX + 1);
let sn = 1, sd = 1; SN[1] = 1; SD[1] = 1;
for (let m = 2; m <= WMAX; m++) {
  let mm = m, okQR = true, okQ3 = true, omega = 0, bh = 1;
  while (mm > 1) {
    const p = spf[mm]; let e = 0;
    while (mm % p === 0) { mm /= p; e++; }
    omega++;
    const r = p & 7;
    if (r === 5 || r === 7) { okQR = false; break; }
    if (r === 3 && (e & 1)) okQ3 = false;
    if (r === 1 || r === 3) bh *= (p - 1) / (p - 2);
  }
  if (okQR) { const w = Math.pow(2, omega) * bh / Math.sqrt(m); sd += w; if (okQ3) sn += w; }
  SN[m] = sn; SD[m] = sd;
}

// ---------- per-bin comparison with measured (branch_audit.log, X=1e6) ----------
log('# --- per-bin P(elig|cof at v): prediction S_N(w)/S_D(w) vs measured (X=1e6):');
const meas1e6 = [[1.32,0.1984],[1.34,0.2046],[1.36,0.2131],[1.38,0.2069],[1.40,0.2145],[1.42,0.2185],[1.44,0.2169],[1.46,0.2372],[1.48,0.2429],[1.50,0.2417],[1.52,0.2445],[1.54,0.2558],[1.56,0.2674],[1.58,0.2792],[1.60,0.3045],[1.62,0.3345],[1.64,0.3257],[1.66,0.3441],[1.68,0.2992],[1.70,0.2997],[1.72,0.3316],[1.74,0.3575]];
const lX = Math.log(1000000);
let sumR = 0, cnt = 0, sumSmooth = 0, cntSmooth = 0;
for (const pair of meas1e6) {
  const v = pair[0], pm = pair[1];
  const w = Math.min(WMAX, Math.floor(Math.exp((2 - v) * lX)));
  const P = SN[w] / SD[w];
  log('  v=' + v.toFixed(2) + ' w=' + w + ' P_pred=' + P.toFixed(4) + ' P_meas=' + pm.toFixed(4) + ' ratio=' + (P / pm).toFixed(4));
  sumR += P / pm; cnt++;
  if (v <= 1.66) { sumSmooth += P / pm; cntSmooth++; }
}
log('# mean ratio pred/meas: all bins = ' + (sumR / cnt).toFixed(4) + ', smooth regime v<=1.66 = ' + (sumSmooth / cntSmooth).toFixed(4));

// ---------- C3 fit of the prediction on the measured grid ----------
log('# --- C3(LS) of the finite-w prediction vs measured (branch_audit.log):');
const measC3 = { 30000: 0.6750, 100000: 0.6679, 300000: 0.6685, 1000000: 0.6726 };
for (const X of [30000, 100000, 300000, 1000000]) {
  const lX2 = Math.log(X);
  let sA = 0, sB = 0;
  for (let i = 0; i < 50; i++) {
    const v = 1 + (i + 0.5) / 50;
    const w = Math.min(WMAX, Math.floor(Math.exp((2 - v) * lX2)));
    if (w < 2) continue;
    const P = SN[w] / SD[w];
    const t = 1 / Math.sqrt((2 - v) * lX2);
    sA += P * t; sB += t * t;
  }
  log('  X=' + X + ' C3_pred=' + (sA / sB).toFixed(4) + '  C3_meas=' + measC3[X].toFixed(4) + '  ratio=' + ((sA / sB) / measC3[X]).toFixed(4));
}

// ---------- asymptotic constant via Euler products ----------
log('# --- asymptotic C3 = C_N/C_F via Euler products:');
// Mertens constants M_18, M_QR (sieve to 1e7, 1/ln extrapolation)
const LIM = 10000000;
const sv = new Uint8Array(LIM + 1);
let l18 = 0, lqr = 0;
const cps = []; let cp = 0;
for (let x = 1e5; x <= LIM; x *= 10) cps.push(x);
const cres = [];
for (let i = 2; i <= LIM; i++) {
  if (!sv[i]) {
    const r = i & 7;
    if (r === 1) { l18 -= Math.log(1 - 1 / i); lqr -= Math.log(1 - 1 / i); }
    else if (r === 3) { lqr -= Math.log(1 - 1 / i); }
    for (let j = i * i; j <= LIM; j += i) sv[j] = 1;
  }
  while (cp < cps.length && i >= cps[cp]) {
    const x = cps[cp];
    cres.push({ x, c18: Math.exp(l18) / Math.pow(Math.log(x), 0.25), cqr: Math.exp(lqr) / Math.pow(Math.log(x), 0.5) });
    cp++;
  }
}
const extrap = (arr, key) => {
  const a = arr[arr.length - 2], b = arr[arr.length - 1];
  const ta = 1 / Math.log(a.x), tb = 1 / Math.log(b.x);
  return b[key] + (b[key] - a[key]) * (0 - tb) / (tb - ta);
};
const M18 = extrap(cres, 'c18'), MQR = extrap(cres, 'cqr');
log('  M_18 = ' + M18.toFixed(6) + '  M_QR = ' + MQR.toFixed(6) + '  (sieve 1e7, 1/ln extrap)');
// convergent products
let p1sq = 1, p13sq = 1, cmid = 1, cmid1 = 1, c3part = 1;
for (let i = 2; i <= 1000000; i++) {
  if (sv[i]) continue;
  const r = i & 7;
  if (r === 1) { p1sq *= 1 - 1 / (i * i); cmid1 *= 1 + 2 / ((i - 2) * (i + 1)); p13sq *= 1 - 1 / (i * i); cmid *= 1 + 2 / ((i - 2) * (i + 1)); }
  else if (r === 3) { p13sq *= 1 - 1 / (i * i); cmid *= 1 + 2 / ((i - 2) * (i + 1)); c3part *= (1 + i / (i - 2) / (i * i)) / (1 - 1 / (i * i)); }
}
const CF = MQR * MQR * p13sq * cmid;
const CN = M18 * M18 * p1sq * cmid1 * c3part;
log('  C_F = ' + CF.toFixed(6) + '  C_N = ' + CN.toFixed(6));
log('  C3_theory = C_N/C_F = ' + (CN / CF).toFixed(6));
log('  measured C3 (X=1e6) = 0.6726 -> ratio theory/measured = ' + ((CN / CF) / 0.6726).toFixed(4));
log('# epistemic: finite sums exact for m<=1e6; asymptotics heuristic (Selberg-Delange level, not a theorem); measured values are exact complete enumerations.');
