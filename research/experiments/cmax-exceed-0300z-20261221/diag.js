// diag.js - famlane 0300z: EXCEED-REDUCTION diagnostics (K2756 gap-(b) sharpening)
// Conventions identical to census.js (K2753 PHASE-EXACT).
//
// Structure under test (hand-derived this session):
//  c-side exceed (c > ceil(Klo/2)-1) needs an integer r in
//    [j+2, k-ceil(Klo/2)] ∩ (max(holeR, k/2), hiT)   (right band, outside hole, inside window)
//  s-side exceed (s > floor(Klo/2)-j) needs an integer r in
//    [floor(Klo/2)+1, min(floor(k/2), k-j-3)] ∩ (loT, holeL)  (left band)
//  Both tested EXACTLY by integer-interval nonemptiness (O(1) per (j,k)).
//
//  Minimal-offset candidates (exact phase identities):
//   c-side: k* = Klo+1 (even Klo) / Klo+2 (odd), r* = (k*+1)/2, phases (h_lo,h_hi) = (7u/4, w) EXACT.
//   s-side: k_s = 2*(floor(Klo/2)+1), r_s = k_s/2, phases (3u/4, w/2) EXACT (both parities).
//  PROVED blocking (step lower bound s_i >= Cmin*u^2, Cmin = 4*Bmin/pi, Bmin = dT_lo/du >= 3.3):
//   c-side odd K_lo' (k*=Klo+2): 1-T_lo >= s_2 >= 4.2u^2 > 49u^2/32 = 1.53u^2  BLOCKED
//   s-side even K_lo' (k_s=Klo+2): 1-T_lo >= s_2 >= 4.2u^2 > 9u^2/32 = 0.28u^2  BLOCKED
//   tail m=2 (even, c-side): 1-T_lo >= s_2 >= 4.2u^2 > 121u^2/32 = 3.78u^2      BLOCKED (thin, 1.11x)
//  Genuine near-miss events (NOT provably blocked; 1-T_lo(Klo+1) = s_1 - eta can be ~0):
//   BAD_c: K_lo' even, T_lo(Klo+1) > cos(7u/4) AND T_hi(Klo+1) < cos(w)
//   BAD_s: K_lo' odd,  T_lo(Klo+1) > cos(3u/4) AND T_hi(Klo+1) < cos(w/2)
'use strict';
const PI = Math.PI;

function tLo(j, k) {
  const u = PI / (4 * k - 3);
  return Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
}
function tHi(j, k) {
  const w = PI / (2 * k - 2);
  return Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2);
}
function isCond(j, k, r) {
  const u = PI / (4 * k - 3), w = PI / (2 * k - 2);
  return Math.cos(2 * r * u - PI / 4) < tLo(j, k) && Math.cos(r * w - PI / 4) > tHi(j, k);
}
function condMembers(j, k) {
  const u = PI / (4 * k - 3), w = PI / (2 * k - 2);
  const TL = tLo(j, k), TH = tHi(j, k);
  const out = [];
  if (TH >= 1) return out;
  const epsHi = Math.acos(TH);
  const loT = (PI / 4 - epsHi) / w, hiT = (PI / 4 + epsHi) / w;
  let segs;
  if (TL > 1) segs = [[loT, hiT]];
  else {
    const epsLo = Math.acos(TL);
    segs = [[loT, (PI / 4 - epsLo) / (2 * u)], [(PI / 4 + epsLo) / (2 * u), hiT]];
  }
  const rMin = j + 2, rMax = k - j - 3, ex = k - j - 2;
  for (const [a, b] of segs) {
    if (!(b > a)) continue;
    const lo = Math.max(rMin, Math.floor(a) - 1), hi = Math.min(rMax, Math.ceil(b) + 1);
    for (let r = lo; r <= hi; r++) {
      if (r === ex) continue;
      if (Math.cos(2 * r * u - PI / 4) < TL && Math.cos(r * w - PI / 4) > TH) out.push(r);
    }
  }
  return out;
}

const J = parseInt(process.argv[2] || '400', 10);
const t0 = Date.now(); // timing only, not printed

let nEven = 0, nOdd = 0, gap01 = {};
// minimal-offset events
let cLoFires = 0, cHiFires = 0, cJoint = 0, cLoFireJ = [], cHiFireJ = [];
let sLoFires = 0, sHiFires = 0, sJoint = 0, sLoFireJ = [], sHiFireJ = [];
let cLoMin = Infinity, cHiMin = Infinity, sLoMin = Infinity, sHiMin = Infinity;
// proved-blocking margins at PROVED-blocked minimal offsets (should be > 0)
let cOddBlockMin = Infinity, sEvenBlockMin = Infinity, cOddBlockJ = -1, sEvenBlockJ = -1, cOddHiMin = Infinity, sEvenHiMin = Infinity;
// step lower bound
let stepMinRatio = Infinity, stepMinAt = '';
// tail: exact interval tests
let cTailExceed = 0, sTailExceed = 0, cTailJ = [], sTailJ = [];
let cTailHoleMarginMin = Infinity, cTailHoleAt = ''; // cos(phase(r*max)) - T_lo, positive = h_lo blocked
let sTailHoleMarginMin = Infinity, sTailHoleAt = ''; // T_lo - cos(phase(r_s)) ... left side: holeL - r_s (real gap)
// birth
let birthOddOK = 0, birthEvenCoverOK = 0, coverFail = 0, birthOther = 0;
let coverMinMargin = Infinity, coverMinJ = -1;
let phaseIdFails = 0;

for (let j = 1; j <= J; j++) {
  let k = 2 * j + 5;
  while (tHi(j, k) >= 1) k++;
  const Khi = k;
  while (tLo(j, k) > 1) k++;
  const Klo = k - 1;
  gap01[Klo - Khi] = (gap01[Klo - Khi] || 0) + 1;
  const even = Klo % 2 === 0;
  if (even) nEven++; else nOdd++;

  // ---- c-side minimal offset k* ----
  const kst = even ? Klo + 1 : Klo + 2;
  const rst = (kst + 1) / 2;
  const u1 = PI / (4 * kst - 3), w1 = PI / (2 * kst - 2);
  if (Math.abs(2 * rst * u1 - PI / 4 - 7 * u1 / 4) > 1e-14 || Math.abs(rst * w1 - PI / 4 - w1) > 1e-14) {
    phaseIdFails++; console.log(`C-PHASE-ID FAIL j=${j}`);
  }
  const mLoC = Math.cos(7 * u1 / 4) - tLo(j, kst);
  const mHiC = tHi(j, kst) - Math.cos(w1);
  if (mLoC < cLoMin) cLoMin = mLoC;
  if (mHiC < cHiMin) cHiMin = mHiC;
  if (even) {
    if (mLoC < 0) { cLoFires++; if (cLoFireJ.length < 40) cLoFireJ.push(j); }
    if (mHiC < 0) { cHiFires++; if (cHiFireJ.length < 40) cHiFireJ.push(j); }
    if (mLoC < 0 && mHiC < 0) cJoint++;
  } else {
    // PROVED blocked (h_lo side): margin mLo should be positive; h_hi side alive (mHi<0) is expected and harmless
    if (mLoC < cOddBlockMin) { cOddBlockMin = mLoC; cOddBlockJ = j; }
    if (mHiC < cOddHiMin) cOddHiMin = mHiC;
    if (mLoC < 0) console.log(`C-ODD-PROVED-BLOCK VIOLATED (h_lo) j=${j} mLo=${mLoC}`);
  }

  // ---- s-side minimal offset k_s = 2*(floor(Klo/2)+1) ----
  const rse = Math.floor(Klo / 2) + 1;
  const kse = 2 * rse;
  const use = PI / (4 * kse - 3), wse = PI / (2 * kse - 2);
  if (Math.abs(2 * rse * use - PI / 4 - 3 * use / 4) > 1e-14 || Math.abs(rse * wse - PI / 4 - wse / 2) > 1e-14) {
    phaseIdFails++; console.log(`S-PHASE-ID FAIL j=${j}`);
  }
  const mLoS = Math.cos(3 * use / 4) - tLo(j, kse);
  const mHiS = tHi(j, kse) - Math.cos(wse / 2);
  if (mLoS < sLoMin) sLoMin = mLoS;
  if (mHiS < sHiMin) sHiMin = mHiS;
  if (!even) {
    if (mLoS < 0) { sLoFires++; if (sLoFireJ.length < 40) sLoFireJ.push(j); }
    if (mHiS < 0) { sHiFires++; if (sHiFireJ.length < 40) sHiFireJ.push(j); }
    if (mLoS < 0 && mHiS < 0) sJoint++;
  } else {
    // PROVED blocked (h_lo side): margin mLo should be positive; h_hi side alive (mHi<0) is expected and harmless
    if (mLoS < sEvenBlockMin) { sEvenBlockMin = mLoS; sEvenBlockJ = j; }
    if (mHiS < sEvenHiMin) sEvenHiMin = mHiS;
    if (mLoS < 0) console.log(`S-EVEN-PROVED-BLOCK VIOLATED (h_lo) j=${j} mLo=${mLoS}`);
  }

  // ---- step lower bound (k in [Khi, Klo+3]) ----
  for (let kk = Khi; kk <= Klo + 3; kk++) {
    const step = tLo(j, kk) - tLo(j, kk + 1);
    const un = PI / (4 * (kk + 1) - 3);
    const ratio = step / (un * un);
    if (ratio < stepMinRatio) { stepMinRatio = ratio; stepMinAt = `j=${j},k=${kk}`; }
  }

  // ---- tail: exact interval tests for all k in (Klo, kDeathEst+30] ----
  const kDeathEst = Math.ceil(PI * (4 * j * j + 13 * j + 8) / 4 + 3 / 4) + 50;
  const C = Math.ceil(Klo / 2), F = Math.floor(Klo / 2);
  for (let kk = Klo + 1; kk <= kDeathEst; kk++) {
    const u = PI / (4 * kk - 3), w = PI / (2 * kk - 2);
    const TL = tLo(j, kk), TH = tHi(j, kk);
    if (TH >= 1) continue; // DEAD-BELOW (cannot happen for kk>=Klo+1 but keep exact)
    const epsHi = Math.acos(TH);
    const loT = (PI / 4 - epsHi) / w, hiT = (PI / 4 + epsHi) / w;
    let holeL = -Infinity, holeR = Infinity, holeEmpty = false;
    if (TL > 1) holeEmpty = true;
    else { const e = Math.acos(TL); holeL = (PI / 4 - e) / (2 * u); holeR = (PI / 4 + e) / (2 * u); }
    // c-side exceed: integer r in [j+2, kk-C] ∩ (max(holeR,kk/2), hiT)
    {
      const L = Math.max(j + 2, Math.floor(Math.max(holeR, kk / 2)) + 1);
      const H = Math.min(kk - C, kk - j - 3, Math.ceil(hiT) - 1);
      if (L <= H) {
        // verify by direct membership (first candidate)
        let wit = -1;
        for (let r = L; r <= Math.min(H, L + 3); r++) if (isCond(j, kk, r)) { wit = r; break; }
        if (wit >= 0) { cTailExceed++; if (cTailJ.length < 20) cTailJ.push(`${j}:${kk}:r${wit}`); }
      }
      // h_lo-side blocking margin at r*max = kk-C (the largest candidate)
      const rmax = kk - C;
      if (rmax >= j + 2 && rmax <= kk - j - 3) {
        const m = kk - Klo;
        const phase = (4 * m + (even ? 3 : -1)) * u / 4;
        const marg = Math.cos(phase) - TL; // >0 => r*max inside hole (h_lo>=0): blocked
        if (marg < cTailHoleMarginMin) { cTailHoleMarginMin = marg; cTailHoleAt = `j=${j},k=${kk},m=${m}`; }
      }
    }
    // s-side exceed: integer r in [F+1, min(floor(kk/2), kk-j-3)] ∩ (loT, holeL)
    if (!holeEmpty) {
      const L = Math.max(F + 1, j + 2, Math.floor(loT) + 1);
      const H = Math.min(Math.floor(kk / 2), kk - j - 3, Math.ceil(holeL) - 1);
      if (L <= H) {
        let wit = -1;
        for (let r = L; r <= Math.min(H, L + 3); r++) if (isCond(j, kk, r)) { wit = r; break; }
        if (wit >= 0) { sTailExceed++; if (sTailJ.length < 20) sTailJ.push(`${j}:${kk}:r${wit}`); }
      }
      // h_lo-side margin at r_s = F+1 (smallest candidate): blocked iff r_s >= holeL
      const rse2 = F + 1;
      if (rse2 >= j + 2 && rse2 <= kk - j - 3 && rse2 <= Math.floor(kk / 2)) {
        const marg = holeL - rse2; // <=0 => r_s inside hole: blocked
        if (marg < sTailHoleMarginMin) { sTailHoleMarginMin = marg; sTailHoleAt = `j=${j},k=${kk}`; }
      }
    }
  }

  // ---- birth parity law (membership-based, k in [Khi, Khi+3]) ----
  let kBirth = -1;
  for (let kk = Khi; kk <= Khi + 3; kk++) { if (condMembers(j, kk).length > 0) { kBirth = kk; break; } }
  const wKhi = PI / (2 * Khi - 2);
  const cover = tHi(j, Khi) < Math.cos(wKhi / 2);
  if (Khi % 2 === 1) { if (kBirth === Khi) birthOddOK++; else { birthOther++; console.log(`BIRTH-ODD FAIL j=${j} kb=${kBirth}`); } }
  else {
    const cm = Math.cos(wKhi / 2) - tHi(j, Khi);
    if (cm < coverMinMargin) { coverMinMargin = cm; coverMinJ = j; }
    if (cover) { if (kBirth === Khi) birthEvenCoverOK++; else { birthOther++; console.log(`BIRTH-EVEN-COVER FAIL j=${j} kb=${kBirth}`); } }
    else { coverFail++; console.log(`COVER FAIL j=${j} Khi=${Khi} margin=${cm}`); }
  }
}

console.log(`J=${J}  Klo even/odd: ${nEven}/${nOdd}  gap Klo-Khi: ${JSON.stringify(gap01)}  phaseIdFails=${phaseIdFails}`);
console.log(`BAD_c (even Klo): h_lo fires ${cLoFires} j=${JSON.stringify(cLoFireJ)} | h_hi fires ${cHiFires} j=${JSON.stringify(cHiFireJ)} | JOINT ${cJoint}`);
console.log(`BAD_s (odd Klo):  h_lo fires ${sLoFires} j=${JSON.stringify(sLoFireJ)} | h_hi fires ${sHiFires} j=${JSON.stringify(sHiFireJ)} | JOINT ${sJoint}`);
console.log(`margins: cLo=${cLoMin.toExponential(4)} cHi=${cHiMin.toExponential(4)} sLo=${sLoMin.toExponential(4)} sHi=${sHiMin.toExponential(4)} (all are cos-thr minus T; negative = fire)`);
console.log(`PROVED-blocked minimal offsets hold (h_lo side): c-odd min margin=${cOddBlockMin.toExponential(4)} (j=${cOddBlockJ})  s-even min margin=${sEvenBlockMin.toExponential(4)} (j=${sEvenBlockJ}); h_hi side alive margins: c-odd min ${cOddHiMin.toExponential(4)}  s-even min ${sEvenHiMin.toExponential(4)}`);
console.log(`step/u^2 min ratio = ${stepMinRatio.toFixed(4)} at ${stepMinAt} (PROVED chain needs >= 4.2; windows: c-odd 1.53, c-tail-m2 3.78, s-even 0.28)`);
console.log(`tail EXACT interval tests: c-exceed ${cTailExceed} ${JSON.stringify(cTailJ)} | s-exceed ${sTailExceed} ${JSON.stringify(sTailJ)}`);
console.log(`tail h_lo margins: c-side min ${cTailHoleMarginMin.toExponential(4)} at ${cTailHoleAt} | s-side min(holeL-r_s) ${sTailHoleMarginMin.toExponential(4)} at ${sTailHoleAt}`);
console.log(`birth: odd OK ${birthOddOK}, even+cover OK ${birthEvenCoverOK}, cover FAIL ${coverFail}, other ${birthOther}; cover min margin ${coverMinMargin.toExponential(4)} (j=${coverMinJ})`);
