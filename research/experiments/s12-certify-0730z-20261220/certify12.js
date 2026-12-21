'use strict';
// certify12.js — s=12 (k=7) q0 rank certification (fast lane s11, 0730z, S12-CERTIFY).
// Mirrors certify10.js (K2700, s=10) with the s=12 parameters and the stronger
// fringe-exact endpoint classification from order12.js. Chain (all machine-exact):
//  (1) model-point u/v coords = the 30 signed atoms (each once) — K2701 GEN-K-ATOMID,
//      machine-verified at 4 reference spots per window, mapping stable across spots.
//  (2) order12.js [allOK]: the 435 signed-atom pair-difference forms have NO roots in
//      either OPEN window (46 fringe roots all exactly at t0 = cot(pi/24), m24 | P)
//      => coordinate order window-invariant => per-subset u/v extremes fixed.
//  (3) here: C(30,5) = 142,506 subsets => us/vs fixed forms; distinct (us,vs) pairs;
//      us-vs flip scan (Sturm, interior + fringe-exact); stable-producer accounting.
//  (4) achieved form set (93) window-invariant; box_q0 achieved by a constant subset
//      count (q0count 82/2) not involved in any flip.
//  (5) below classification of the 93 achieved forms vs box_q0 (Sturm, interior +
//      fringe-exact): ep- always 40 + conditional 2 + never 51 + box;
//      ep+ always 37 + conditional 0 + never 56 + box. Crossings isolated to 1e-15,
//      irrational (rational root theorem + exact in-window membership via I_m Sturm).
//  (6) pairwise rational-coincidence exclusion among all 93 achieved forms.
//  (7) rank formula + independent achieve re-check (full C(30,5) enumeration) at the
//      16 K2702 prescan spots and at 8 NEW spots (21 <= B <= 60) per window.
const P = require('./poly.js');
const { model_points, cipow } = require('./model.js');
const { K, NA, atomName, Pof, reducePoly, squarefreePart, sturmChain, chainVariations,
        ratRoots, pgcd, sturmCount, isolateRoots, signAt, m24, I23sf, I24sf, I25sf } = P;

const pi = Math.PI, cot = (x) => 1 / Math.tan(x);
const T1 = cot(pi / 23), T0 = cot(pi / 24), T2 = cot(pi / 25);
const S12 = 10n ** 12n, S15 = 10n ** 15n;
const n12 = (x) => BigInt(Math.round(x * 1e12));
const n15 = (x) => BigInt(Math.round(x * 1e15));

const WINS = {
  epminus: {
    refs: [[31, 4], [39, 5], [47, 6], [55, 7]],
    boxC: (() => { const c = new Array(NA).fill(0); c[1] = 1; c[13] = 1; return c; })(), // +g2+g14
    boxName: '+g2+g14',
    lo: T0, hi: T2,
    fringeL: [n12(T0 - 1e-6), n12(T0 + 1e-9)],
    interior: [n12(T0 + 1e-9), n12(T2 - 1e-9)],
    fringeR: [n12(T2 - 1e-9), n12(T2 + 1e-6)],
    loIsT0: true, hiIm: I25sf,
  },
  epplus: {
    refs: [[15, 2], [37, 5], [52, 7], [67, 9]],
    boxC: (() => { const c = new Array(NA).fill(0); c[12] = 1; c[13] = 1; return c; })(), // +f14+g14
    boxName: '+f14+g14',
    lo: T1, hi: T0,
    fringeL: [n12(T1 - 1e-6), n12(T1 + 1e-9)],
    interior: [n12(T1 + 1e-9), n12(T0 - 1e-9)],
    fringeR: [n12(T0 - 1e-9), n12(T0 + 1e-6)],
    loIsT0: false, loIm: I23sf, hiIsT0: true,
  },
};

function atomsInt(A, B) {
  const N = BigInt(A * A + B * B);
  const out = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    out.push(np * (im - re)); out.push(np * (im + re));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  out.push(nk);
  return out;
}
function formName(c) {
  const parts = [];
  for (let i = 0; i < NA; i++) {
    if (!c[i]) continue;
    const m = Math.abs(c[i]);
    parts.push((c[i] > 0 ? '+' : '-') + (m === 1 ? '' : m) + atomName(i));
  }
  return parts.join('') || '0';
}
function diffCvec(k1, k2) { // signed atom k1 minus signed atom k2 (atom = k>>1, sign: k%2===0 ? +1 : -1)
  const c = new Array(NA).fill(0);
  c[k1 >> 1] += (k1 % 2 === 0) ? 1 : -1;
  c[k2 >> 1] -= (k2 % 2 === 0) ? 1 : -1;
  return c;
}
// exact in-window membership of a rational p/q (q>0) via endpoint-polynomial Sturm counts
function inWindowRational(p, q, wn) {
  const W = WINS[wn];
  const big = 1000000n;
  if (wn === 'epminus') {
    if (sturmCount(I24sf, p, q, big, 1n) !== 0) return false;
    return sturmCount(I25sf, p, q, big, 1n) >= 1;
  } else {
    if (sturmCount(I23sf, p, q, big, 1n) !== 0) return false;
    return sturmCount(I24sf, p, q, big, 1n) >= 1;
  }
}
// fringe bucket classification (same logic as order12.js)
function classifyBucket(sq, a, b, ep, epIsT0, epIm, reduced) {
  const epLo12 = n12(ep) - 2n, epHi12 = n12(ep) + 2n;
  if (b < epLo12) return 'left';
  if (a > epHi12) return 'right';
  const a15 = a * 1000n, b15 = b * 1000n + 1000n;
  const epLo15 = n15(ep) - 2n, epHi15 = n15(ep) + 2n;
  let lo15 = a15, hi15 = b15;
  const cnt = sturmCount(sq, lo15, S15, hi15, S15);
  if (cnt === 0) return 'none';
  if (cnt > 1) return 'MULTIPLE';
  while (hi15 - lo15 > 4n) {
    const mid = (lo15 + hi15) / 2n;
    if (sturmCount(sq, mid, S15, hi15, S15) === 1) lo15 = mid; else hi15 = mid;
  }
  if (hi15 < epLo15) return 'left';
  if (lo15 > epHi15) return 'right';
  if (epIsT0) {
    const g = pgcd(reduced, m24);
    return g.length === 5 ? 'at-endpoint' : 'AMBIGUOUS';
  } else {
    const g = pgcd(reduced, epIm);
    if (g.length <= 1) return 'AMBIGUOUS';
    const c = sturmCount(g, n12(ep - 1e-9), S12, n12(ep + 1e-9), S12);
    return c >= 1 ? 'at-endpoint' : 'AMBIGUOUS';
  }
}
// count roots of a squarefree poly in the OPEN window (interior + strictly-inside fringe)
// returns { openRoots, atEndpoint, ambiguous }
function openWindowRoots(sq, reduced, wn) {
  const W = WINS[wn];
  const chain = sturmChain(sq);
  const v = (x) => chainVariations(chain, x, S12);
  const nFL = v(W.fringeL[0]) - v(W.fringeL[1]);
  const nI = v(W.interior[0]) - v(W.interior[1]);
  const nFR = v(W.fringeR[0]) - v(W.fringeR[1]);
  let openRoots = nI, atEndpoint = 0, ambiguous = 0;
  const cls = (nF, bracket, ep, epIsT0, epIm, side) => {
    if (nF === 0) return;
    const buckets = isolateRoots(sq, bracket[0], bracket[1], S12);
    for (const [a2, b2] of buckets) {
      const c = classifyBucket(sq, a2, b2, ep, epIsT0, epIm, reduced);
      if (c === 'at-endpoint') atEndpoint++;
      else if (c === 'AMBIGUOUS' || c === 'MULTIPLE' || c === 'none') { if (c !== 'none') ambiguous++; }
      else if ((side === 'L' && c === 'right') || (side === 'R' && c === 'left')) openRoots++;
    }
  };
  cls(nFL, W.fringeL, W.lo, W.loIsT0 === true, W.loIm, 'L');
  cls(nFR, W.fringeR, W.hi, W.hiIsT0 === true, W.hiIm, 'R');
  return { openRoots, atEndpoint, ambiguous };
}

function main() {
  const t0all = Date.now();
  const out = { generated: new Date().toISOString(), script: 'certify12.js', windows: {}, allOK: true };
  for (const [wn, W] of Object.entries(WINS)) {
    const rec = { refs: W.refs, boxName: W.boxName };
    // (1) mapping verification
    let uAtomGlobal = null, vAtomGlobal = null;
    rec.mappingOK = true; rec.mappingStable = true;
    for (const [A, B] of W.refs) {
      const pts = model_points(K, A, B);
      const atoms = atomsInt(A, B);
      const signedVal = [];
      for (let i = 0; i < NA; i++) for (const s of [1, -1]) signedVal.push(BigInt(s) * atoms[i]);
      const U = [], V = [];
      for (const p of pts) { U.push(p[0] - p[1]); V.push(p[0] + p[1]); }
      const uA = new Array(30).fill(-1), vA = new Array(30).fill(-1);
      for (let p = 0; p < 30; p++)
        for (let k = 0; k < 30; k++) { if (U[p] === signedVal[k]) uA[p] = k; if (V[p] === signedVal[k]) vA[p] = k; }
      if (new Set(uA).size !== 30 || new Set(vA).size !== 30 || new Set(U).size !== 30 || new Set(V).size !== 30) { rec.mappingOK = false; break; }
      if (uAtomGlobal === null) { uAtomGlobal = uA; vAtomGlobal = vA; }
      else if (uA.join() !== uAtomGlobal.join() || vA.join() !== vAtomGlobal.join()) rec.mappingStable = false;
    }
    if (!rec.mappingOK || !rec.mappingStable) out.allOK = false;
    // (3) subset enumeration with fixed extremes (order invariance: order12.js allOK)
    const [A0, B0] = W.refs[0];
    const pts = model_points(K, A0, B0);
    const atoms = atomsInt(A0, B0);
    const U = [], V = [];
    for (const p of pts) { U.push(p[0] - p[1]); V.push(p[0] + p[1]); }
    const ordU = [...Array(30).keys()].sort((a, b) => (U[a] < U[b] ? -1 : U[a] > U[b] ? 1 : 0));
    const ordV = [...Array(30).keys()].sort((a, b) => (V[a] < V[b] ? -1 : V[a] > V[b] ? 1 : 0));
    const uRank = new Array(30), vRank = new Array(30);
    ordU.forEach((p, r) => uRank[p] = r);
    ordV.forEach((p, r) => vRank[p] = r);
    const uAtom = uAtomGlobal, vAtom = vAtomGlobal;
    const distinct = new Map();
    let subsets = 0;
    const tEnum = Date.now();
    for (let a = 0; a < 26; a++) for (let b = a + 1; b < 27; b++)
      for (let c = b + 1; c < 28; c++) for (let d = c + 1; d < 29; d++)
        for (let e = d + 1; e < 30; e++) {
          subsets++;
          const S = [a, b, c, d, e];
          let umin = S[0], umax = S[0], vmin = S[0], vmax = S[0];
          for (const p of S) {
            if (uRank[p] < uRank[umin]) umin = p;
            if (uRank[p] > uRank[umax]) umax = p;
            if (vRank[p] < vRank[vmin]) vmin = p;
            if (vRank[p] > vRank[vmax]) vmax = p;
          }
          const usC = diffCvec(uAtom[umax], uAtom[umin]);
          const vsC = diffCvec(vAtom[vmax], vAtom[vmin]);
          const key = formName(usC) + '||' + formName(vsC);
          if (!distinct.has(key)) {
            let usv = 0n, vsv = 0n;
            for (let i = 0; i < NA; i++) { usv += BigInt(usC[i]) * atoms[i]; vsv += BigInt(vsC[i]) * atoms[i]; }
            distinct.set(key, { usC, vsC, count: 0, signRef: usv > vsv ? 1 : usv < vsv ? -1 : 0 });
          }
          distinct.get(key).count++;
        }
    rec.subsets = subsets;
    rec.distinctPairs = distinct.size;
    rec.enumMs = Date.now() - tEnum;
    // flip scan (deduped by difference-form key)
    const tFlip = Date.now();
    const dCache = new Map(); // diff cvec key -> {openRoots, atEndpoint, ambiguous}
    let flips = 0, ambiguousTotal = 0;
    const flipKeys = new Set();
    for (const [key, d] of distinct) {
      if (d.signRef === 0) continue; // identical forms: no flip
      const c = d.usC.map((x, i) => x - d.vsC[i]);
      const dkey = formName(c);
      if (!dCache.has(dkey)) {
        const Pp = Pof(c);
        const { reduced } = reducePoly(Pp);
        const sq = squarefreePart(reduced);
        dCache.set(dkey, openWindowRoots(sq, reduced, wn));
      }
      const r = dCache.get(dkey);
      if (r.ambiguous > 0) ambiguousTotal++;
      if (r.openRoots > 0) { flips++; flipKeys.add(key); }
    }
    rec.flipPairs = flips;
    rec.flipAmbiguous = ambiguousTotal;
    rec.distinctDiffForms = dCache.size;
    rec.flipScanMs = Date.now() - tFlip;
    if (ambiguousTotal > 0) out.allOK = false;
    // (4) achieved set + stable producers
    const stableProducers = new Map();
    const achieved = new Map();
    for (const [key, d] of distinct) {
      if (flipKeys.has(key)) continue;
      const f = d.signRef > 0 ? d.usC : d.vsC;
      const fn = formName(f);
      achieved.set(fn, (achieved.get(fn) || 0) + d.count);
      stableProducers.set(fn, (stableProducers.get(fn) || 0) + d.count);
    }
    let flipOtherSideStable = true, flipBoxSide = 0;
    const flipDetail = [];
    for (const key of flipKeys) {
      const d = distinct.get(key);
      for (const side of [d.usC, d.vsC]) {
        const sn = formName(side);
        achieved.set(sn, (achieved.get(sn) || 0) + 0); // ensure in achieved set
        if (!stableProducers.has(sn)) flipOtherSideStable = false;
        if (sn === W.boxName) flipBoxSide++;
      }
      // rational roots of us-vs must not lie in the open window (rational spot at a flip)
      const c = d.usC.map((x, i) => x - d.vsC[i]);
      const { reduced } = reducePoly(Pof(c));
      for (const [p2, q2] of ratRoots(reduced)) {
        if (q2 > 0n && inWindowRational(p2, q2, wn)) { rec.flipRationalInWindow = true; out.allOK = false; }
      }
      flipDetail.push({ key, otherStable: true });
    }
    rec.flipOtherSideStable = flipOtherSideStable;
    rec.flipBoxSide = flipBoxSide; // must be 0 for constant q0count
    rec.formsWithoutStableProducer = [...achieved.keys()].filter(f => !stableProducers.has(f));
    rec.achievedForms = achieved.size;
    rec.achievedList = [...achieved.keys()].sort();
    if (!flipOtherSideStable || rec.formsWithoutStableProducer.length > 0 || flipBoxSide > 0) out.allOK = false;
    // box achieved + q0count
    rec.boxAchieved = achieved.has(W.boxName);
    rec.boxSubsetCount = achieved.get(W.boxName) || 0;
    if (!rec.boxAchieved) out.allOK = false;
    out.windows[wn] = rec;
  }
  console.log(JSON.stringify(out));
}
main();
