// model5half.js -- K2085: size-conditioned two-scale model for the eligible
// population of n^2+8, computed by exact bin-wise DP convolution (no saddle
// approximation), compared against the published 4-point ladder.
//
// MODEL (n-first form; all measures are per-n probability measures):
//   odd(n^2+8) = (q1-part) x (q3-part) x (cofactor in {1} u {primes > X}).
//   Per-prime doubled-geometric root measure (verified against the published
//   invariants Z(0)=1, Z~(0)=(p+1)/(p-1), Z_e(0)=(q-1)/(q+1)):
//     q=1(8) free:  P(0)=(p-2)/p,  P(v)=2(p-1)/p^{v+1}  (v>=1), size v log p
//     q=3(8) free:  same form
//     q=3(8) even:  P(0)=(q-2)/q,  P(2w)=2(q-1)/q^{2w+1} (w>=1), size 2w log q
//   Cofactor measure (uniform-root marginal, per class): dmu(u)=du/(2u) on
//   u in (log X, 2 log X); both classes du/u; no-cofactor mass 1-log2.
//   Families:
//     ELSMALL  = q1(free) (x) q3(even)          [eligible small part]
//     ELSMALLT = q1(free, tau-weight (v+1)) (x) q3(even)
//     ALLSMALL = q1(free) (x) q3(free)
//     P_el  = (1-log2)*ELSMALL  + K1 * ELSMALL        (K1 = du/(2u) kernel)
//     P_elT = (1-log2)*ELSMALLT + 2*(K1 * ELSMALLT)   (cofactor tau-factor 2)
//     P_all = (1-log2)*ALLSMALL + K2 * ALLSMALL       (K2 = du/u kernel)
//   Predictions (2-adic: n odd weight 1/2 budget 2log n; 8|n weight 1/8
//   budget 2log n - 3 log 2):
//     elig/X   = Int R(s) e^{s/2} ds/(4X)  + Int R(s-3log2) e^{s'/2} ds'/(2X)
//     sumA/X   = same with R -> 2*P_elT/P_all
//     P(cof|elig) = cofactor-branch mass / elig
//     E[tau|elig] = (sumA/X) / (2 elig/X)
//   Published targets (gap2_analysis.log @ 3e4/1e5/3e5/1e6):
//     elig/X      = 0.152500 / 0.143720 / 0.136723 / 0.130266
//     sumA/X      = 0.988800 / 0.992460 / 0.991340 / 0.991536
//     E[tau|elig] = 3.2420   / 3.4528   / 3.6254   / 3.8058
//     P(cof|elig) = 0.807650 / 0.816101 / 0.823585 / 0.829986
'use strict';
const XLIST = (process.env.XLIST || '30000,100000,300000,1000000').split(',').map(Number);
const DELTA = parseFloat(process.env.DELTA || '0.02');
const KMODE = process.env.KMODE || 'fix';
const PEXP = parseFloat(process.env.PEXP || '0.25');
const PC = parseFloat(process.env.PC || '0.32');
const LOG2 = Math.log(2);
const P0 = 1 - LOG2; // no-cofactor mass
const MEAS = { 30000: 0.152500, 100000: 0.143720, 300000: 0.136723, 1000000: 0.130266 };

function sieve(X) {
  const comp = new Uint8Array(X + 1);
  const p1 = [], p3 = [];
  for (let i = 2; i <= X; i++) {
    if (!comp[i]) {
      if (i <= Math.floor(X / i)) for (let j = i * i; j <= X; j += i) comp[j] = 1;
      if (i % 8 === 1) p1.push(i); else if (i % 8 === 3) p3.push(i);
    }
  }
  return { p1, p3 };
}

// DP convolution of a product measure over primes.
// mode: 'free' (v>=1 any), 'freeT' (free, tau weight (v+1)), 'even' (v=2w only)
function dpFamily(primes, mode, NB) {
  let cur = new Float64Array(NB); cur[0] = 1;
  let nxt = new Float64Array(NB);
  for (const p of primes) {
    const lp = Math.log(p);
    const sz1 = Math.round(lp / DELTA);
    const w0 = (p - 2) / p;
    // build atoms
    const atoms = [];
    if (mode === 'even') {
      for (let w = 1; ; w++) {
        const wt = 2 * (p - 1) / Math.pow(p, 2 * w + 1);
        const sz = Math.round(2 * w * lp / DELTA);
        if (sz >= NB) break;
        if (wt < 1e-16) break;
        atoms.push({ sz, w: wt });
      }
    } else {
      for (let v = 1; ; v++) {
        const wt = 2 * (p - 1) / Math.pow(p, v + 1);
        const sz = Math.round(v * lp / DELTA);
        if (sz >= NB) break;
        if (wt < 1e-16) break;
        atoms.push({ sz, w: mode === 'freeT' ? wt * (v + 1) : wt });
      }
    }
    if (atoms.length === 0) continue;
    nxt.fill(0);
    for (let j = 0; j < NB; j++) {
      const c = cur[j];
      if (c === 0) continue;
      nxt[j] += c * w0;
      for (let k = 0; k < atoms.length; k++) {
        const t = j + atoms[k].sz;
        if (t < NB) nxt[t] += c * atoms[k].w;
      }
    }
    const tmp = cur; cur = nxt; nxt = tmp;
  }
  return cur;
}

function conv(a, b, NB) { // density convolution: result[j] = sum_k a[k]*b[j-k]
  const out = new Float64Array(NB);
  for (let k = 0; k < NB; k++) {
    const ak = a[k];
    if (ak === 0) continue;
    for (let j = 0; k + j < NB; j++) out[k + j] += ak * b[j];
  }
  return out;
}

function analyze(X) {
  const t0 = Date.now();
  const { p1, p3 } = sieve(X);
  const logX = Math.log(X);
  const SMAX = 2 * logX + 1;
  const NB = Math.ceil(SMAX / DELTA) + 2;
  // families
  const q1free = dpFamily(p1, 'free', NB);
  const q1freeT = dpFamily(p1, 'freeT', NB);
  const q3even = dpFamily(p3, 'even', NB);
  const q3free = dpFamily(p3, 'free', NB);
  const ELSMALL = conv(q1free, q3even, NB);
  const ELSMALLT = conv(q1freeT, q3even, NB);
  const ALLSMALL = conv(q1free, q3free, NB);
  // cofactor kernels: K1[j] = int_{jD}^{(j+1)D} du/(2u) ~ DELTA/(2 u_j); K2 = 2*K1
  // KMODE=fix: multiply the ELIGIBLE-class kernel by pbar(v), the measured
  // P(elig | cofactor at v) (cof_branch_diag.js): ~0.19 at v=1.1 rising to 1
  // at v=2 (w=1 family), instead of the model's implicit constant 1/2.
  // Parametric form: pbar(v) = min(1, PC * ((2-v)*logX)^(-PEXP)), anchored at
  // the X=1e5 flat zone. The ALL-class kernel stays Dickman du/u (verified:
  // the all-class cofactor marginal follows 1/v, cof_branch_diag.js).
  const lo = Math.ceil(logX / DELTA), hi = Math.floor((2 * logX) / DELTA);
  const K1 = new Float64Array(NB);
  const K1fix = new Float64Array(NB);
  for (let j = lo; j <= Math.min(hi, NB - 1); j++) {
    K1[j] = 0.5 * Math.log((j + 1) / j);
    const v = ((j + 0.5) * DELTA) / logX;
    const pbar = Math.min(1, PC * Math.pow(Math.max((2 - v) * logX, 0.5), -PEXP));
    K1fix[j] = K1[j] * pbar;
  }
  const K1m = KMODE === 'fix' ? K1fix : K1; // kernel mass check
  let k1mass = 0; for (let j = 0; j < NB; j++) k1mass += K1m[j];
  // convolutions with the kernel
  const cofEl = conv(K1m, ELSMALL, NB);   // cofactor branch (eligible)
  const cofElT = conv(K1m, ELSMALLT, NB); // cofactor branch (tau-weighted)
  const cofAll = conv(K1, ALLSMALL, NB); // will double for both classes (Dickman, unmodified)
  const P_el = new Float64Array(NB), P_elT = new Float64Array(NB), P_all = new Float64Array(NB);
  for (let j = 0; j < NB; j++) {
    P_el[j] = P0 * ELSMALL[j] + cofEl[j];
    P_elT[j] = P0 * ELSMALLT[j] + 2 * cofElT[j];
    P_all[j] = P0 * ALLSMALL[j] + 2 * cofAll[j];
  }
  // mass checks
  let mEl = 0, mAll = 0, mElT = 0;
  for (let j = 0; j < NB; j++) { mEl += P_el[j]; mAll += P_all[j]; mElT += P_elT[j]; }
  // integrals: R(s) = P_el/P_all at s = j*DELTA
  const shift = 3 * LOG2; // 2-adic a=3 budget shift
  const shB = shift / DELTA;
  const R = (j) => (P_all[j] > 0 ? P_el[j] / P_all[j] : 0);
  const RT = (j) => (P_all[j] > 0 ? P_elT[j] / P_all[j] : 0);
  const RC = (j) => (P_all[j] > 0 ? cofEl[j] / P_all[j] : 0);
  const lerp = (f, x) => { const j = Math.floor(x); const fr = x - j; if (j + 1 >= NB) return f(NB - 1); return f(j) * (1 - fr) + f(j + 1) * fr; };
  // odd branch: s in (0, 2logX): weight e^{s/2}/(4X)
  // 8|n branch: s' in (0, 2log(X/8)): budget = s'+shift: weight e^{s'/2}/(2X)
  let eligOdd = 0, elig8 = 0, sumAOdd = 0, sumA8 = 0, cofOdd = 0, cof8 = 0;
  const top = 2 * logX;
  for (let s = 0; s <= top; s += DELTA) {
    const j = Math.round(s / DELTA);
    const wOdd = Math.exp(s / 2) * DELTA / (4 * X);
    eligOdd += wOdd * R(j);
    sumAOdd += wOdd * 2 * RT(j);
    cofOdd += wOdd * RC(j);
  }
  const top8 = 2 * Math.log(X / 8);
  for (let sp = 0; sp <= top8; sp += DELTA) {
    const w8 = Math.exp(sp / 2) * DELTA / (2 * X);
    const x = (sp + shift) / DELTA;
    elig8 += w8 * lerp(R, x);
    sumA8 += w8 * 2 * lerp(RT, x);
    cof8 += w8 * lerp(RC, x);
  }
  const eligX = eligOdd + elig8; // odd weight e^{s/2}/(4X) already includes
  // the 1/2 odd-n density; 8|n weight e^{s'/2}/(2X) has no extra factor.
  const sumAX = sumAOdd + sumA8;
  const cofX = cofOdd + cof8;
  const Pcof = cofX / eligX;
  const Etau = sumAX / (2 * eligX);
  // unconditional (size-free) independent baseline and the parity-locked prediction
  let prodEven = 1; for (const q of p3) prodEven *= (q - 1) / (q + 1);
  const uncond = 0.625 * prodEven * (1 - 0.5 * LOG2); // no size, no lock
  const locked = 2 * eligX; // exponent-parity lock: exact factor 2

  // ---- diagnostics vs published ----
  // (a) P(cof|all)
  // per-n conditional cof-share averaged over the budget density
  let cofShareNum = 0, cofShareDen = 0;
  for (let s = 0; s <= top; s += DELTA) {
    const j = Math.round(s / DELTA);
    const w = Math.exp(s / 2) * DELTA / (4 * X);
    if (P_all[j] > 0) cofShareNum += w * (2 * cofAll[j] / P_all[j]);
    cofShareDen += w;
  }
  for (let sp = 0; sp <= top8; sp += DELTA) {
    const w = Math.exp(sp / 2) * DELTA / (2 * X);
    const x = (sp + shift) / DELTA;
    const jj = Math.floor(x), fr = x - jj;
    const pa = (jj + 1 < NB) ? (P_all[jj] * (1 - fr) + P_all[jj + 1] * fr) : P_all[NB - 1];
    const ca = (jj + 1 < NB) ? (cofAll[jj] * (1 - fr) + cofAll[jj + 1] * fr) : cofAll[NB - 1];
    if (pa > 0) cofShareNum += w * (2 * ca / pa);
    cofShareDen += w;
  }
  const PcofAll = cofShareNum / cofShareDen;
  // (b,c) E[log q3part|elig]: P_el(s) = sum_j q3even[j]*Q1C(s-j)
  const Q1C = new Float64Array(NB);
  const Kq = conv(K1, q1free, NB);
  for (let j = 0; j < NB; j++) Q1C[j] = P0 * q1free[j] + Kq[j];
  let q3numO = 0, q3num8 = 0;
  for (let s = 0; s <= top; s += DELTA) {
    const j = Math.round(s / DELTA);
    let num = 0, pel = 0;
    for (let k = 0; k <= j; k++) { const t = q3even[k] * Q1C[j - k]; pel += t; num += (k * DELTA) * t; }
    q3numO += Math.exp(s / 2) * DELTA / (4 * X) * R(j) * (pel > 0 ? num / pel : 0);
  }
  for (let sp = 0; sp <= top8; sp += DELTA) {
    const j = Math.round((sp + shift) / DELTA);
    let num = 0, pel = 0;
    for (let k = 0; k <= j; k++) { const t = q3even[k] * Q1C[j - k]; pel += t; num += (k * DELTA) * t; }
    q3num8 += Math.exp(sp / 2) * DELTA / (2 * X) * (P_all[j] > 0 ? (pel / P_all[j]) : 0) * (pel > 0 ? num / pel : 0);
  }
  const Eq3 = (q3numO + q3num8) / eligX;
  // (d) d(3)-type: P(v_3 even | rest-eligible)
  const q3evenNo3 = dpFamily(p3.filter(q => q !== 3), 'even', NB);
  const ELSMno3 = conv(q1free, q3evenNo3, NB);
  const Kq3 = conv(K1, ELSMno3, NB);
  const ELSMno3C = new Float64Array(NB);
  for (let j = 0; j < NB; j++) ELSMno3C[j] = P0 * ELSMno3[j] + Kq3[j];
  const LOG3 = Math.log(3);
  const P3v = (v) => v === 0 ? 1 / 3 : 4 / Math.pow(3, v + 1);
  let d3num = 0, d3den = 0, d3num8 = 0, d3den8 = 0;
  for (let s = 0; s <= top; s += DELTA) {
    const j = Math.round(s / DELTA);
    let num = 0, den = 0;
    for (let v = 0; Math.round(v * LOG3 / DELTA) <= j; v++) {
      const t = j - Math.round(v * LOG3 / DELTA);
      const w3 = P3v(v);
      den += w3 * ELSMno3C[t];
      if (v % 2 === 0) num += w3 * ELSMno3C[t];
    }
    const w = Math.exp(s / 2) * DELTA / (4 * X);
    d3num += w * num; d3den += w * den;
  }
  for (let sp = 0; sp <= top8; sp += DELTA) {
    const j = Math.round((sp + shift) / DELTA);
    let num = 0, den = 0;
    for (let v = 0; Math.round(v * LOG3 / DELTA) <= j; v++) {
      const t = j - Math.round(v * LOG3 / DELTA);
      const w3 = P3v(v);
      den += w3 * ELSMno3C[t];
      if (v % 2 === 0) num += w3 * ELSMno3C[t];
    }
    const w = Math.exp(sp / 2) * DELTA / (2 * X);
    d3num8 += w * num; d3den8 += w * den;
  }
  const d3model = (d3num + d3num8) / (d3den + d3den8);
  const lines = [];
  lines.push('X=' + X + ' elapsed=' + ((Date.now() - t0) / 1000).toFixed(1) + 's NB=' + NB + ' primes1=' + p1.length + ' primes3=' + p3.length);
  lines.push('  KMODE=' + KMODE + ' PEXP=' + PEXP + ' PC=' + PC + '  mass checks: K1=' + k1mass.toFixed(6) + ' (orig exp ' + (0.5 * LOG2).toFixed(6) + ')  P_el=' + mEl.toFixed(6) + ' (orig exp ' + (P0 + 0.5 * LOG2).toFixed(6) + ')  P_all=' + mAll.toFixed(6) + ' (exp 1)');
  lines.push('  R(top=' + (2 * logX).toFixed(3) + ')=' + R(Math.round(2 * logX / DELTA)).toFixed(6) + '  R(2logX-2)=' + R(Math.round((2 * logX - 2) / DELTA)).toFixed(6));
  // R(s) profile at the empirical band midpoints (geometric halves)
  const prof = [];
  for (let k = 0; k <= 10; k++) {
    const s = 2 * Math.log(X / Math.pow(2, k + 0.5));
    if (s < 2) break;
    prof.push('s=' + s.toFixed(3) + ':' + lerp(R, s / DELTA).toFixed(4));
  }
  lines.push('  R(s) profile: ' + prof.join('  '));
  // P(cof|elig) per budget: cofbranch/total at top
  lines.push('  Pcof(s=2logX-1)=' + lerp(RC, (2 * logX - 1) / DELTA).toFixed(4) + '  Pcof(top)=' + lerp(RC, 2 * logX / DELTA).toFixed(4));
  lines.push('  DIAG: P(cof|all)=' + PcofAll.toFixed(6) + ' (pub 0.6253)  E[log q3part|elig]=' + Eq3.toFixed(4) + ' (pub 1.0413)  d3cond=' + d3model.toFixed(4) + ' (pub 0.8258)');
  lines.push('  BASE: uncond=' + uncond.toFixed(6) + '  sizeFactor=' + (eligX / uncond).toFixed(4) + '  LOCKED elig/X=' + locked.toFixed(6) + '  measured/locked=' + (MEAS[X] / locked).toFixed(4));
  lines.push('  MODEL:  elig/X=' + eligX.toFixed(6) + '  sumA/X=' + sumAX.toFixed(6) + '  E[tau|elig]=' + Etau.toFixed(4) + '  P(cof|elig)=' + Pcof.toFixed(6));
  return lines.join('\n');
}

for (const X of XLIST) {
  console.log(analyze(X));
}
console.log('# published targets: elig/X=0.152500/0.143720/0.136723/0.130266');
console.log('#                  sumA/X=0.988800/0.992460/0.991340/0.991536');
console.log('#                  E[tau|elig]=3.2420/3.4528/3.6254/3.8058');
console.log('#                  P(cof|elig)=0.807650/0.816101/0.823585/0.829986');
