#!/usr/bin/env node
// gausspair-check.js — AB-DICHOTOMY / GAUSS-PAIR verification
// (Family A, j=1, h === 3 mod 4 bands, famBand candidates).
//
// THEOREMS (hand proofs in the K item):
//  Setup: k=h+1, Q=2h^2+2h+1, N=kQ, F|N (window), G=N/F, t=F-k, b=G-k,
//  u=t^2+h^2, v=b^2+h^2, M=uv, g=gcd(u,v), A1=tb+h^2, B1=tb-h^2,
//  y1=(b-t)/2, y2=(t+b)/2, so M = A1^2+(2h y1)^2 = B1^2+(2h y2)^2.
//
//  AB-DICHOTOMY (universal): for every shared prime p | g (p odd, p∤2h):
//    p | t-b  =>  p | y1, p | A1,  p ∤ y2, p ∤ B1
//    p | t+b  =>  p | y2, p | B1,  p ∤ y1, p ∤ A1
//  Proof: v_p(M)=v_p(u)+v_p(v)>=2. If p|t-b then p|y1 (p odd) so both
//  terms of A1^2 = M-(2h y1)^2 are 0 mod p^2 => p|A1; p∤y2 (EXACT-ONE-OF)
//  so v_p((2h y2)^2)=0 => v_p(B1^2)=0. Symmetric for t+b.
//
//  GAUSS-PAIR (universal, v_p(u)=v_p(v)=1): write p=pi*conj(pi) in Z[i],
//  oriented so pi | t+hi (exactly one of pi,conj(pi) divides t+hi, once).
//    p | t-b: pi | b+hi is FORCED. (The cross config pi | b-hi would give
//      v_conj(pi)((t+hi)(b-hi)) = 0, contradicting p|A1, p|y1.)
//      Hence pi^2 | B1+2h y2 i, and A1+2h y1 i = p*(A1'+2h y1' i) with
//      A1'+2h y1' i coprime to p in Z[i]. With alpha=(t+hi)/pi,
//      beta=(b+hi)/pi: alpha-beta = conj(pi)*m, m=(t-b)/p.
//    p | t+b: pi | b-hi is FORCED. Hence pi^2 | A1+2h y1 i, and
//      B1+2h y2 i = p*(B1'+2h y2' i) coprime to p. With beta'=(b-hi)/pi:
//      alpha+beta' = conj(pi)*m', m'=(t+b)/p.
//
//  Machine checks (BigInt-exact):
//   - pi | x+yi  <=>  p | x*a+y*c  and  p | y*a-x*c      (pi = a+ci)
//   - pi^2 | z   <=>  p^2 | both components of z*conj(pi)^2
//   - exact alpha/beta algebra: alpha*pi = t+hi, Norm(alpha)=u/p,
//     alpha-beta = conj(pi)*m (t-b side) / alpha+beta' = conj(pi)*m' (t+b).
//   - shared-coverage: prod p^min(v_p(u),v_p(v)) over primes of Q and W
//     equals g  (per-candidate validation of SHARED-SOURCE completeness).
// Usage: node gausspair-check.js HMIN HMAX OUT.json
'use strict';
const { famBand } = require('./conic-class.js');
const { factorBig, gcdBig } = require('./lib-extra.js');
const fs = require('fs');

const HMIN = Number(process.argv[2] || 3);
const HMAX = Number(process.argv[3]);
const OUT = process.argv[4];
if (!HMAX || !OUT) { console.error('usage: node gausspair-check.js HMIN HMAX OUT.json'); process.exit(1); }

const vp = (n, p) => { let e = 0; while (n % p === 0n) { n /= p; e++; } return e; };
function modpow(b, e, m) { let r = 1n; b %= m; while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; }
function isqrtB(n) { if (n < 2n) return n; let x = 1n << (BigInt(n.toString(2).length) / 2n + 1n); while (true) { const y = (x + n / x) >> 1n; if (y >= x) break; x = y; } return x; }

// Cornacchia: p prime, p = 1 mod 4 -> [a, c] with a^2+c^2 = p, a >= 0, c >= 0
function cornacchia(p) {
  let x = 0n;
  for (let r = 2n; r < 2000n; r++) {
    const c = modpow(r, (p - 1n) / 4n, p);
    if ((c * c) % p === p - 1n) { x = c; break; }
  }
  if (x === 0n) throw new Error('no-sqrtm1 ' + p);
  let m1 = p, m2 = x;
  while (m2 * m2 > p) { const m = m1 % m2; m1 = m2; m2 = m; }
  const a = m2, c = isqrtB(p - a * a);
  if (a * a + c * c !== p) throw new Error('cornacchia ' + p);
  return [a, c];
}

const stats = {
  HMIN, HMAX, bands: 0, cand: 0,
  viol: {},
  sharedCand: 0,
  primeInst: 0,
  srcQ: 0, srcW: 0,
  dich: { 'Q-t+b': 0, 'Q-t-b': 0, 'Q-both': 0, 'W-t-b': 0, 'W-other': 0 },
  ab: { inst: 0, tmInst: 0, tpInst: 0, violTM: 0, violTP: 0 },
  gauss: {
    inst11: 0, inst11TM: 0, inst11TP: 0, inst11W: 0, inst11Q: 0,
    viol: {},
    examplesTM: [],   // W-source or Q t-b (1,1) instances with alpha/beta/m
    examplesTP: [],   // Q t+b (1,1) instances with alpha/beta'/m'
    minAbsM: null, minAbsMCase: null,
  },
  ms: 0,
};
const t0 = Date.now();
const viol = (tag) => { stats.viol[tag] = (stats.viol[tag] || 0) + 1; };
const gviol = (tag) => { stats.gauss.viol[tag] = (stats.gauss.viol[tag] || 0) + 1; };

for (let h = HMIN; h <= HMAX; h += 4) {
  const cands = famBand(h);
  if (!cands.length) continue;
  stats.bands++;
  const k = BigInt(h + 1), H = BigInt(h);
  const Q = 2n * H * H + 2n * H + 1n;
  const W = 2n * H * H + 6n * H + 5n;
  const fQ = factorBig(Q), fW = factorBig(W);
  // union of primes of Q and W
  const allP = [];
  const seen = new Set();
  for (const [p] of fQ) { allP.push([p, true, fW.has(p)]); seen.add(p.toString()); }
  for (const [p] of fW) { if (!seen.has(p.toString())) allP.push([p, false, true]); }
  for (const cand of cands) {
    stats.cand++;
    const t = cand.t, b = cand.b;
    const T = BigInt(t), Bb = BigInt(b);
    const u = T * T + H * H;
    const v = Bb * Bb + H * H;
    const g = gcdBig(u, v);
    if (g === 1n) continue;
    stats.sharedCand++;
    const y1 = (b - t) / 2, y2 = (t + b) / 2;
    const A1 = T * Bb + H * H;
    const B1 = T * Bb - H * H;
    const Y1 = BigInt(y1), Y2 = BigInt(y2);
    const TWO_H_Y1 = 2n * H * Y1;   // = 2h*y1
    const TWO_H_Y2 = 2n * H * Y2;
    // collect shared primes among primes of Q and W
    const shared = [];
    let gprod = 1n;
    for (const [p, inQ, inW] of allP) {
      if (u % p !== 0n || v % p !== 0n) continue;
      const vu = vp(u, p), vv = vp(v, p);
      shared.push({ p, vu, vv, inQ, inW });
      gprod *= p ** BigInt(Math.min(vu, vv));
    }
    if (gprod !== g) viol('shared-coverage');
    let hasQ = false, hasW = false;
    for (const sh of shared) {
      stats.primeInst++;
      const p = sh.p;
      if (p % k === 0n) viol('shared-p|k');
      if (p % H === 0n) viol('shared-p|h');
      const divTP = (T + Bb) % p === 0n;
      const divTM = (Bb - T) % p === 0n;
      if (divTP && divTM) viol('exact-one-of');
      if (!divTP && !divTM) viol('divides-neither');
      if (sh.inQ) { stats.srcQ++; hasQ = true; } else { stats.srcW++; hasW = true; }
      if (!sh.inQ && !divTM) viol('W-source=>t-b');
      if (divTP && !sh.inQ) viol('t+b=>Q');
      let dich;
      if (sh.inQ) dich = divTP && divTM ? 'Q-both' : divTP ? 'Q-t+b' : 'Q-t-b';
      else dich = divTM ? 'W-t-b' : 'W-other';
      stats.dich[dich]++;
      // ---- AB-DICHOTOMY ----
      stats.ab.inst++;
      const sideTM = divTM;
      if (sideTM) {
        stats.ab.tmInst++;
        if (A1 % p !== 0n) { viol('ab:tm-A1'); stats.ab.violTM++; }
        if (B1 % p === 0n) { viol('ab:tm-B1-not'); stats.ab.violTM++; }
        if (Y1 % p !== 0n) { viol('ab:tm-y1'); stats.ab.violTM++; }
        if (Y2 % p === 0n) { viol('ab:tm-y2-not'); stats.ab.violTM++; }
      } else {
        stats.ab.tpInst++;
        if (B1 % p !== 0n) { viol('ab:tp-B1'); stats.ab.violTP++; }
        if (A1 % p === 0n) { viol('ab:tp-A1-not'); stats.ab.violTP++; }
        if (Y2 % p !== 0n) { viol('ab:tp-y2'); stats.ab.violTP++; }
        if (Y1 % p === 0n) { viol('ab:tp-y1-not'); stats.ab.violTP++; }
      }
      // ---- GAUSS-PAIR (only for v_p(u)=v_p(v)=1) ----
      if (sh.vu !== 1 || sh.vv !== 1) continue;
      const G = stats.gauss;
      G.inst11++;
      if (sideTM) G.inst11TM++; else G.inst11TP++;
      if (sh.inQ) G.inst11Q++; else G.inst11W++;
      let [a, c] = cornacchia(p);
      const divBy = (x, y) => (x * a + y * c) % p === 0n && (y * a - x * c) % p === 0n;
      if (!divBy(T, H)) { c = -c; }               // swap pi <-> conj(pi)
      if (!divBy(T, H)) { gviol('orient'); continue; }
      // pi = a+ci divides t+hi exactly once (v_p(u)=1 guarantees multiplicity 1)
      if (divBy(T, H) && ((T * a + H * c) % (p * p) === 0n) && ((H * a - T * c) % (p * p) === 0n)) gviol('pi^2|t+hi');
      if (sideTM) {
        // same-side forced: pi | b+hi, pi !| b-hi
        if (!divBy(Bb, H)) gviol('tm:same-side');
        if (divBy(Bb, -H)) gviol('tm:cross-must-fail');
        // pi^2 | B1 + 2h y2 i  <=> p^2 | components of (B1+2h y2 i)*conj(pi)^2
        const A2 = a * a - c * c, B2 = -2n * a * c;
        const zr = B1 * A2 - TWO_H_Y2 * B2;
        const zi = B1 * B2 + TWO_H_Y2 * A2;
        if (zr % (p * p) !== 0n || zi % (p * p) !== 0n) gviol('tm:pi^2|B1+2hy2i');
        // (A1 + 2h y1 i)/p coprime to p in Z[i]
        const wx = A1 / p, wy = TWO_H_Y1 / p;
        if (A1 % p !== 0n || TWO_H_Y1 % p !== 0n) gviol('tm:componentwise');
        else {
          if ((wx * a + wy * c) % p === 0n && (wy * a - wx * c) % p === 0n) gviol('tm:pi|w');
          if ((wx * a - wy * c) % p === 0n && (wy * a + wx * c) % p === 0n) gviol('tm:conj(pi)|w');
        }
        // exact alpha/beta algebra
        const ax = (T * a + H * c) / p, ay = (H * a - T * c) / p;
        const bx = (Bb * a + H * c) / p, by = (H * a - Bb * c) / p;
        if (ax * a - ay * c !== T || ax * c + ay * a !== H) gviol('tm:alpha*pi!=t+hi');
        if (bx * a - by * c !== Bb || bx * c + by * a !== H) gviol('tm:beta*pi!=b+hi');
        if (ax * ax + ay * ay !== u / p) gviol('tm:Norm(alpha)!=u/p');
        if (bx * bx + by * by !== v / p) gviol('tm:Norm(beta)!=v/p');
        const m = (T - Bb) / p;   // negative
        if (ax - bx !== m * a || ay - by !== -m * c) gviol('tm:alpha-beta!=conj(pi)m');
        const absM = -m;
        if (G.minAbsM === null || absM < G.minAbsM) { G.minAbsM = absM; G.minAbsMCase = { h, F: cand.F, p: p.toString() }; }
        G.minAbsMStr = G.minAbsM.toString();
        if (G.examplesTM.length < 12) {
          G.examplesTM.push({
            h, F: cand.F, t, b, p: p.toString(), src: sh.inQ ? 'Q' : 'W',
            pi: a + '+' + c + 'i', vu: sh.vu, vv: sh.vv,
            alpha: ax + '+' + ay + 'i', beta: bx + '+' + by + 'i', m: m.toString(),
            normAlpha: (u / p).toString(), normBeta: (v / p).toString(),
            normAlphaFac: null,
          });
        }
      } else {
        // cross forced: pi | b-hi, pi !| b+hi
        if (!divBy(Bb, -H)) gviol('tp:cross');
        if (divBy(Bb, H)) gviol('tp:same-side-must-fail');
        // pi^2 | A1 + 2h y1 i
        const A2 = a * a - c * c, B2 = -2n * a * c;
        const zr = A1 * A2 - TWO_H_Y1 * B2;
        const zi = A1 * B2 + TWO_H_Y1 * A2;
        if (zr % (p * p) !== 0n || zi % (p * p) !== 0n) gviol('tp:pi^2|A1+2hy1i');
        // (B1 + 2h y2 i)/p coprime to p
        const wx = B1 / p, wy = TWO_H_Y2 / p;
        if (B1 % p !== 0n || TWO_H_Y2 % p !== 0n) gviol('tp:componentwise');
        else {
          if ((wx * a + wy * c) % p === 0n && (wy * a - wx * c) % p === 0n) gviol('tp:pi|w');
          if ((wx * a - wy * c) % p === 0n && (wy * a + wx * c) % p === 0n) gviol('tp:conj(pi)|w');
        }
        // exact alpha/beta' algebra
        const ax = (T * a + H * c) / p, ay = (H * a - T * c) / p;
        const bpx = (Bb * a - H * c) / p, bpy = (-H * a - Bb * c) / p;
        if (ax * a - ay * c !== T || ax * c + ay * a !== H) gviol('tp:alpha*pi!=t+hi');
        if (bpx * a - bpy * c !== Bb || bpx * c + bpy * a !== -H) gviol('tp:beta\'*pi!=b-hi');
        if (ax * ax + ay * ay !== u / p) gviol('tp:Norm(alpha)!=u/p');
        if (bpx * bpx + bpy * bpy !== v / p) gviol('tp:Norm(beta\')!=v/p');
        const mp = (T + Bb) / p;   // positive
        if (ax + bpx !== mp * a || ay + bpy !== -mp * c) gviol('tp:alpha+beta\'!=conj(pi)m\'');
        if (G.examplesTP.length < 12) {
          G.examplesTP.push({
            h, F: cand.F, t, b, p: p.toString(), src: sh.inQ ? 'Q' : 'W',
            pi: a + '+' + c + 'i', vu: sh.vu, vv: sh.vv,
            alpha: ax + '+' + ay + 'i', betaPrime: bpx + '+' + bpy + 'i', mPrime: mp.toString(),
            normAlpha: (u / p).toString(), normBeta: (v / p).toString(),
          });
        }
      }
    }
  }
  if ((h - HMIN) % 400 === 0) console.error('h=' + h + ' cand=' + stats.cand + ' shared=' + stats.sharedCand + ' inst11=' + stats.gauss.inst11 + ' viol=' + JSON.stringify(stats.viol) + ' gviol=' + JSON.stringify(stats.gauss.viol));
}
stats.ms = Date.now() - t0;
stats.gauss.minAbsM = stats.gauss.minAbsM === null ? null : stats.gauss.minAbsM.toString();
fs.writeFileSync(OUT, JSON.stringify(stats, (key, val) => typeof val === 'bigint' ? val.toString() : val, 1) + '\n');
console.error(JSON.stringify({
  HMIN, HMAX, cand: stats.cand, sharedCand: stats.sharedCand, primeInst: stats.primeInst,
  srcQ: stats.srcQ, srcW: stats.srcW, dich: stats.dich,
  inst11: stats.gauss.inst11, inst11TM: stats.gauss.inst11TM, inst11TP: stats.gauss.inst11TP,
  viol: stats.viol, gviol: stats.gauss.viol, ms: stats.ms,
}));
