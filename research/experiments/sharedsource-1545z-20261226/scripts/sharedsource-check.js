#!/usr/bin/env node
// sharedsource-check.js — Q-DIV-M / R >= 2R(Q) / SHARED-SOURCE verification
// (Family A, j=1, h === 3 mod 4 bands, famBand candidates).
//
// THEOREMS (hand proofs in the K item):
//  Q-DIV-M: k=h+1, Q=2h^2+2h+1=k^2+h^2, N=kQ, F|N, G=N/F, t=F-k, b=G-k.
//    u=t^2+h^2=F^2-2kF+Q, v=b^2+h^2=G^2-2kG+Q, FG=kQ, gcd(k,Q)=1.
//    For every prime p|Q: v_p(u)+v_p(v) >= v_p(Q). Precisely, with
//    phi=v_p(F) (so v_p(G)=v_p(Q)-phi): 0<phi<v_p(Q) => v_p(u)=phi,
//    v_p(v)=v_p(Q)-phi (generic exact split); phi=0 => v_p(v)>=v_p(Q);
//    phi=v_p(Q) => v_p(u)>=v_p(Q). Also p|u <=> p|F or F===2k (mod p).
//  R-GE-2RQ: R(M) >= 2*R(Q). Proof: t>k (F=2k impossible: 2|Q), so
//    u=t^2+h^2 > Q and M/Q = uv/Q > u > Q. If M has a prime outside Q,
//    R(M) >= R(Q)*2. Else M/Q = prod_{p|Q} p^delta_p with
//    prod p^delta_p > Q = prod p^{e_p} forces some delta_p > e_p, and
//    (e_p+delta_p+1)/(e_p+1) >= (2e_p+2)/(e_p+1) = 2.
//  SHARED-SOURCE: p | g=gcd(u,v) => p | (t-b)(t+b); p|t+b => p|Q;
//    p|t-b => p|Q or p|W, W=2h^2+6h+5=(h+1)^2+(h+2)^2=Q+4k; and
//    p∤k, p∤h. Hence every prime of g divides Q or W, and a shared
//    prime OUTSIDE Q must divide t-b.
//  W-COROLLARY: a shared prime outside Q has v_p(M)>=2, so
//    R(M) >= 3*R(Q).
//  Band equation (universal, from FG=N): tb + k(t+b) = kh(2h+1).
// Usage: node sharedsource-check.js HMIN HMAX OUT.json
'use strict';
const { famBand, classPointsConic } = require('./conic-class.js');
const { factorBig, gcdBig } = require('./lib-extra.js');
const fs = require('fs');

const HMIN = Number(process.argv[2] || 3);
const HMAX = Number(process.argv[3]);
const OUT = process.argv[4];
if (!HMAX || !OUT) { console.error('usage: node sharedsource-check.js HMIN HMAX OUT.json'); process.exit(1); }

const vp = (n, p) => { let e = 0; while (n % p === 0n) { n /= p; e++; } return e; };
function rFactor(fac) { let r = 1; for (const [p, e] of fac) if (Number(p % 4n) === 1) r *= (e + 1); return r; }
const facStr = (fac) => [...fac.entries()].map(([p, e]) => p.toString() + (e > 1 ? '^' + e : '')).join('*');

const stats = {
  HMIN, HMAX, bands: 0, cand: 0, wit: 0, fail: 0,
  viol: {},
  ratioMin: null, ratioMinCase: null,   // min of R/(RQ) as float
  eq2RQ: 0, eq2RQCase: null,
  lt4RQ: 0, lt4RQCase: null,   // R < 4R(Q) (finite-law candidate R>=4R(Q))
  ratioFrac: {},               // exact reduced fraction R/RQ histogram
  uNew1: 0, uNew1Case: null,   // u entirely composed of Q's primes
  vNew1: 0, vNew1Case: null,   // v entirely composed of Q's primes
  rqHist: {},                            // R(Q) histogram
  rqGe8: 0,                              // R(Q)>=8 => R>=16 by R>=2R(Q)
  boost: { cases: 0, phi0: 0, phiE: 0, phiMid: 0, midCase: null },
  shared: {
    n: 0, wit: 0, fail: 0,
    rHist: {}, minR: null, minRCase: null,
    smallR: [],                           // shared-split records with R <= 28 (full anatomy)
    primeSrc: { Q: 0, W: 0 },             // per shared prime
    dich: { 'Q-t+b': 0, 'Q-t-b': 0, 'Q-both': 0, 'W-t-b': 0, 'W-other': 0 },
    candSrc: { Q: 0, W: 0, QW: 0 },
    minRQ: null, minRQCase: null,
    wSource: 0, wSourceMinR: null, wSourceMinRCase: null,
    rGE16: 0,
  },
  nonShared: { n: 0, minR: null, minRCase: null },
  ms: 0,
};
const t0 = Date.now();
const viol = (tag) => { stats.viol[tag] = (stats.viol[tag] || 0) + 1; };

for (let h = HMIN; h <= HMAX; h += 4) {
  const cands = famBand(h);
  if (!cands.length) continue;
  stats.bands++;
  const k = BigInt(h + 1), H = BigInt(h);
  const Q = 2n * H * H + 2n * H + 1n;
  const W = 2n * H * H + 6n * H + 5n;
  const fQ = factorBig(Q), fW = factorBig(W);
  const RQ = rFactor(fQ);
  if (gcdBig(k, Q) !== 1n) viol('gcd(k,Q)>1');
  if ((W - Q) !== 4n * k) viol('W-Q!=4k');
  for (const cand of cands) {
    stats.cand++;
    const F = BigInt(cand.F), t = cand.t, b = cand.b;
    const G = (k * Q) / F;
    if (F * G !== k * Q) viol('FG!=N');
    const u = BigInt(t) * BigInt(t) + H * H;
    const v = BigInt(b) * BigInt(b) + H * H;
    const M = u * v;
    const g = gcdBig(u, v);
    const ic = classPointsConic(h, t, b).pts.length;
    if (ic === 3) stats.wit++; else stats.fail++;
    const fu = factorBig(u), fv = factorBig(v);
    const fM = new Map();
    for (const [p, e] of fu) fM.set(p, (fM.get(p) || 0) + e);
    for (const [p, e] of fv) fM.set(p, (fM.get(p) || 0) + e);
    // NO-INERT recheck: all primes of M odd and 1 mod 4
    for (const [p] of fM) {
      const pr = Number(p % 4n);
      if (pr !== 1) viol('prime-' + pr + 'mod4-in-M');
    }
    const R = rFactor(fM);
    if (R !== rFactor(fu) * rFactor(fv) / Math.pow(1, 1)) { /* r1*r2 >= R; not an equality check */ }
    const r1 = rFactor(fu), r2 = rFactor(fv);
    stats.rqHist[RQ] = (stats.rqHist[RQ] || 0) + 1;
    if (RQ >= 8) stats.rqGe8++;
    // band equation
    if (BigInt(t) * BigInt(b) + k * BigInt(t + b) !== k * H * BigInt(2 * h + 1)) viol('band-eq');
    // u > Q (t > k)
    if (u <= Q) viol('u<=Q');
    // Q-DIV-M
    if (M % Q !== 0n) viol('Q!|M');
    for (const [p, e] of fQ) {
      if (vp(M, p) < e) viol('v_p(M)<v_p(Q)');
      const phi = vp(F, p);
      if (phi > 0 && phi < e) {
        if (vp(u, p) !== phi || vp(v, p) !== e - phi || vp(M, p) !== e) viol('generic-split');
      }
      if (vp(M, p) > e) {
        stats.boost.cases++;
        if (phi === 0) stats.boost.phi0++;
        else if (phi === e) stats.boost.phiE++;
        else { stats.boost.phiMid++; if (!stats.boost.midCase) stats.boost.midCase = { h, F: cand.F, t, b, p: p.toString() }; }
      }
      // p|u <=> p|F or F===2k (mod p); p|v <=> p|G or G===2k (mod p)
      const pu = vp(u, p) >= 1;
      const cu = (F % p === 0n) || ((F - 2n * k) % p === 0n);
      if (pu !== cu) viol('p|u-bicond');
      const pv = vp(v, p) >= 1;
      const cv = (G % p === 0n) || ((G - 2n * k) % p === 0n);
      if (pv !== cv) viol('p|v-bicond');
    }
    // R >= R(Q), R >= 2R(Q)
    if (R < RQ) viol('R<RQ');
    if (R < 2 * RQ) viol('R<2RQ');
    const ratio = R / RQ;
    if (stats.ratioMin === null || ratio < stats.ratioMin) { stats.ratioMin = ratio; stats.ratioMinCase = { h, F: cand.F, t, b, R, RQ }; }
    if (R === 2 * RQ) { stats.eq2RQ++; if (!stats.eq2RQCase) stats.eq2RQCase = { h, F: cand.F, t, b, R, RQ }; }
    // exact fraction R/RQ
    {
      const gg = gcdBig(BigInt(R), BigInt(RQ));
      const key = (BigInt(R) / gg).toString() + '/' + (BigInt(RQ) / gg).toString();
      stats.ratioFrac[key] = (stats.ratioFrac[key] || 0) + 1;
    }
    // finite-law candidate: R >= 4R(Q); and u,v each have a prime outside Q
    if (R < 4 * RQ) { stats.lt4RQ++; if (!stats.lt4RQCase) stats.lt4RQCase = { h, F: cand.F, t, b, R, RQ }; }
    {
      let uNew = u, vNew = v;
      for (const [p] of fQ) { while (uNew % p === 0n) uNew /= p; while (vNew % p === 0n) vNew /= p; }
      if (uNew === 1n) { stats.uNew1++; if (!stats.uNew1Case) stats.uNew1Case = { h, F: cand.F, t, b, u: u.toString(), v: v.toString(), R, RQ }; }
      if (vNew === 1n) { stats.vNew1++; if (!stats.vNew1Case) stats.vNew1Case = { h, F: cand.F, t, b, u: u.toString(), v: v.toString(), R, RQ }; }
    }

    // SHARED-SOURCE
    let sharedAnatomy = null, hasQ = false, hasW = false;
    if (g > 1n) {
      const fg = factorBig(g);
      sharedAnatomy = [];
      for (const [p, e] of fg) {
        const inQ = fQ.has(p), inW = fW.has(p);
        if (p % k === 0n) viol('shared-p|k');
        if (p % H === 0n) viol('shared-p|h');
        if (!inQ && !inW) viol('shared-p-not-in-QW');
        const divTP = (BigInt(t + b) % p === 0n);
        const divTM = (BigInt(b - t) % p === 0n);
        if (!divTP && !divTM) viol('shared-p-divides-neither');
        if (divTP && !inQ) viol('t+b=>Q');
        if (divTM && !inQ && !inW) viol('t-b=>QW');
        if (inQ) { stats.shared.primeSrc.Q++; hasQ = true; }
        else { stats.shared.primeSrc.W++; hasW = true; if (!divTM) viol('W-source-must-divide-t-b'); }
        let dich;
        if (inQ) dich = divTP && divTM ? 'Q-both' : divTP ? 'Q-t+b' : 'Q-t-b';
        else dich = divTM ? 'W-t-b' : 'W-other';
        stats.shared.dich[dich] = (stats.shared.dich[dich] || 0) + 1;
        sharedAnatomy.push({
          p: p.toString(), e, vu: vp(u, p), vv: vp(v, p),
          vQ: inQ ? fQ.get(p) : 0, vW: inW ? fW.get(p) : 0,
          divTP, divTM, src: inQ ? 'Q' : 'W',
        });
      }
    }
    const isShared = g > 1n;
    if (isShared) {
      const S = stats.shared;
      S.n++; if (ic === 3) S.wit++; else S.fail++;
      S.rHist[R] = (S.rHist[R] || 0) + 1;
      if (S.minR === null || R < S.minR) { S.minR = R; S.minRCase = { h, F: cand.F, t, b, ic, R, RQ, r1, r2, g: g.toString() }; }
      if (R >= 16) S.rGE16++;
      if (S.minRQ === null || RQ < S.minRQ) { S.minRQ = RQ; S.minRQCase = { h, F: cand.F, t, b, R, RQ }; }
      if (hasW) {
        S.wSource++;
        if (S.wSourceMinR === null || R < S.wSourceMinR) { S.wSourceMinR = R; S.wSourceMinRCase = { h, F: cand.F, t, b, ic, R, RQ }; }
        if (R < 3 * RQ) viol('W-coro R<3RQ');
      }
      S.candSrc[hasQ && hasW ? 'QW' : hasQ ? 'Q' : 'W']++;
      if (R <= 28) {
        S.smallR.push({
          h, F: cand.F, t, b, ic, R, RQ, r1, r2,
          g: g.toString(),
          u: u.toString(), v: v.toString(),
          uFac: facStr(fu), vFac: facStr(fv),
          QFac: facStr(fQ), WFac: facStr(fW),
          shared: sharedAnatomy,
        });
      }
    } else {
      stats.nonShared.n++;
      if (stats.nonShared.minR === null || R < stats.nonShared.minR) { stats.nonShared.minR = R; stats.nonShared.minRCase = { h, F: cand.F, t, b, R }; }
    }
  }
  if ((h - HMIN) % 400 === 0) console.error('h=' + h + ' cand=' + stats.cand + ' viol=' + JSON.stringify(stats.viol));
}
stats.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(stats, null, 1) + '\n');
console.error(JSON.stringify({
  HMIN, HMAX, cand: stats.cand, wit: stats.wit, fail: stats.fail,
  viol: stats.viol, ratioMin: stats.ratioMin, eq2RQ: stats.eq2RQ,
  sharedN: stats.shared.n, sharedMinR: stats.shared.minR,
  sharedMinRQ: stats.shared.minRQ, wSource: stats.shared.wSource,
  nonSharedMinR: stats.nonShared.minR, boost: stats.boost, ms: stats.ms,
}));
