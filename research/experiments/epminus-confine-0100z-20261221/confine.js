// confine.js - ep- conditionality as a pair of cosine inequalities in r (phase-window)
// and the confinement structure of conditional members (fast lane s11, 0100z 2026-12-21)
//
// Conventions (K2701 / K2749 / K2750):
//   g(x) = cos x + sin x, f(x) = sin x - cos x, fi = 2k-4-2j
//   member_r(theta) = g(2r*theta) + f(fi*theta)
//   ep- window: theta in (pi/(4k-3), pi/(4k-4)), box = g(2*theta) + g(2k*theta)
//   h = member - box; conditional <=> internal root <=> h_lo < 0 < h_hi (K2750 M-, universal)
//   u = pi/(4k-3) (theta_lo), w = pi/(2k-2), theta_hi = pi/(4k-4) = w/2
//   valid r: 1 <= r <= k-1, 2r !== fi (excluded member <=> c = j+2)
//   degenerate member (j,r) = (0,1): h_hi === 0 exactly (shared-boundary identity,
//   K2749 addendum-6 / K2752 FLICKER-CLOSE) - excluded from edge-sign censuses.
//
// Endpoint decompositions under test (direct derivation, g(x) = sqrt2*cos(x-pi/4),
// f(pi/2-x) = sqrt2*cos(x+pi/4), 2ku = pi/2+3u/2, fi*u = pi/2-(4j+5)u/2,
// g(2ku) = sqrt2*cos(3u/2+pi/4), product-to-sum cosX-cosY = -2 sin sin):
//   (A) h_r(theta_lo)/sqrt2 = cos(2ru - pi/4) - cos(2u - pi/4)
//          - 2*sin((j+2)u + pi/4) * sin((2j+1)u/2)
//   (B) h_r(theta_hi)/sqrt2 = cos(rw - pi/4) - cos(w - pi/4)
//          - 2*sin((j+2)w/2 + pi/4) * sin(jw/2)
//   (both follow from K2749 addendum-5 product forms as well; pure algebra)
//
// PHASE-EXACT (exact corollary of (A)+(B) + K2750 M-):
//   conditional <=> cos(2ru - pi/4) < T_lo  AND  cos(rw - pi/4) > T_hi, where
//   T_lo = cos(2u - pi/4) + 2*sin((j+2)u + pi/4)*sin((2j+1)u/2)
//   T_hi = cos(w - pi/4) + 2*sin((j+2)w/2 + pi/4)*sin(jw/2)
//   Both thresholds are r-independent and sit near sqrt2/2 + O(j/k):
//   the whole ep- conditionality of F_j is two explicit cosine inequalities in r.

'use strict';
const fs = require('fs');
const PI = Math.PI;
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const fiOf = (j, k) => 2 * k - 4 - 2 * j;
const valid = (j, k, r) => r >= 1 && r <= k - 1 && 2 * r !== fiOf(j, k);
const degenerate = (j, r) => j === 0 && r === 1; // h_hi === 0 identically

function hOf(j, k, r, th) {
  const fi = fiOf(j, k);
  return g(2 * r * th) + f(fi * th) - g(2 * th) - g(2 * k * th);
}
function endpoints(j, k, r) {
  const u = PI / (4 * k - 3), w = PI / (2 * k - 2);
  return { hLo: hOf(j, k, r, u), hHi: hOf(j, k, r, w / 2), u, w };
}
function thresholds(j, k) {
  const u = PI / (4 * k - 3), w = PI / (2 * k - 2);
  const Tlo = Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
  const Thi = Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2);
  return { Tlo, Thi, u, w };
}
// exact-identity endpoint values from (A)/(B)
function hLoA(j, k, r) {
  const u = PI / (4 * k - 3);
  return (Math.cos(2 * r * u - PI / 4) - Math.cos(2 * u - PI / 4)
    - 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2)) * Math.SQRT2;
}
function hHiB(j, k, r) {
  const w = PI / (2 * k - 2);
  return (Math.cos(r * w - PI / 4) - Math.cos(w - PI / 4)
    - 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2)) * Math.SQRT2;
}
// true edge-sign conditionality (exact arithmetic semantics; degenerate excluded)
function isCond(j, k, r) {
  if (!valid(j, k, r) || degenerate(j, r)) return false;
  const { hLo, hHi } = endpoints(j, k, r);
  return hLo < 0 && hHi > 0;
}

const out = [];
const say = s => out.push(s);
let fails = 0;
const check = (name, cond, detail) => {
  say((cond ? 'OK  ' : 'FAIL') + ' ' + name + (detail ? '  ' + detail : ''));
  if (!cond) fails++;
};

// ---------- mode [0] identity (A)/(B) ----------
say('== mode [0] endpoint decompositions (A)/(B) ==');
{
  let maxA = 0, maxB = 0, n = 0;
  for (let j = 0; j <= 8; j++) {
    for (let k = j + 3; k <= 80; k++) {
      for (let r = 1; r <= k - 1; r++) {
        if (!valid(j, k, r)) continue;
        const { hLo, hHi } = endpoints(j, k, r);
        maxA = Math.max(maxA, Math.abs(hLo - hLoA(j, k, r)));
        maxB = Math.max(maxB, Math.abs(hHi - hHiB(j, k, r)));
        n++;
      }
    }
  }
  check('identity (A) h_lo/sqrt2 single-cosine form', maxA < 1e-12, 'max|dh|=' + maxA.toExponential(3) + ' over ' + n + ' members');
  check('identity (B) h_hi/sqrt2 single-cosine form', maxB < 1e-12, 'max|dh|=' + maxB.toExponential(3));
}

// ---------- mode [1] PHASE-EXACT census ----------
say('== mode [1] PHASE-EXACT: conditional <=> cos(2ru-pi/4)<T_lo AND cos(rw-pi/4)>T_hi ==');
{
  let n = 0, mism = 0, mismDetail = [];
  let minTloMinusThi = Infinity, tloGtThi = true, tloArg = null;
  let minMargin = Infinity;
  for (let j = 0; j <= 10; j++) {
    for (let k = j + 3; k <= 300; k++) {
      const { Tlo, Thi, u, w } = thresholds(j, k);
      const d = Tlo - Thi;
      if (d < minTloMinusThi) { minTloMinusThi = d; tloArg = { j, k }; }
      if (d <= 0) tloGtThi = false;
      for (let r = 1; r <= k - 1; r++) {
        if (!valid(j, k, r)) continue;
        if (degenerate(j, r)) continue; // h_hi === 0: both sides false in exact arithmetic
        n++;
        const { hLo, hHi } = endpoints(j, k, r);
        const es = hLo < 0 && hHi > 0;
        const ph = Math.cos(2 * r * u - PI / 4) < Tlo && Math.cos(r * w - PI / 4) > Thi;
        if (es !== ph) {
          mism++;
          if (mismDetail.length < 8) mismDetail.push({ j, k, r, hLo, hHi });
        } else {
          const m = Math.min(Math.abs(hLo), Math.abs(hHi),
            Math.abs(Math.cos(2 * r * u - PI / 4) - Tlo), Math.abs(Math.cos(r * w - PI / 4) - Thi));
          if (m > 0) minMargin = Math.min(minMargin, m);
        }
      }
    }
  }
  check('phase-window equivalence', mism === 0, mism + ' mismatches over ' + n + ' member-evals' + (mism ? ' ' + JSON.stringify(mismDetail).slice(0, 300) : ''));
  check('T_lo > T_hi always (sliver nonempty)', tloGtThi, 'min(T_lo-T_hi)=' + minTloMinusThi.toExponential(3) + ' at ' + JSON.stringify(tloArg));
  say('     agreement margin >= ' + minMargin.toExponential(3) + ' (min nonzero distance to a threshold)');
}

// ---------- mode [2] confinement census ----------
say('== mode [2] confinement census: where do conditional members live? ==');
{
  const KMAX = 600, JMAX = 30;
  // K2749 addendum-4 general-s death asymptotic at s=3
  const kd3 = j => Math.PI * (16 * (j + 3) * (j + 3) + (4 * j + 5) * (4 * j + 5) - 25) / 96 + 0.75;
  const perJ = [];
  for (let j = 0; j <= JMAX; j++) {
    let count = 0, maxK = -1;
    let leftMaxS = -1, rightMaxC = -1;       // left: r <= k/2, right: r > k/2
    let K2 = -1, K2ach = [];                 // max k of a conditional outside {j+2, k-j-3}
    for (let k = j + 3; k <= KMAX; k++) {
      for (let r = 1; r <= k - 1; r++) {
        if (!isCond(j, k, r)) continue;
        count++;
        maxK = Math.max(maxK, k);
        const s = r - j, c = k - r;
        if (r <= k / 2) leftMaxS = Math.max(leftMaxS, s);
        else rightMaxC = Math.max(rightMaxC, c);
        if (r !== j + 2 && r !== k - j - 3) {
          if (k > K2) { K2 = k; K2ach = []; }
          if (k === K2) K2ach.push(r);
        }
      }
    }
    let lingerMax = -1;
    for (let k = j + 3; k <= KMAX; k++) if (isCond(j, k, j + 2)) lingerMax = k;
    perJ.push({ j, count, maxK, leftMaxS, rightMaxC, K2, K2ach, lingerMax });
  }
  for (const p of perJ) {
    say('     j=' + String(p.j).padStart(2) + ' cond=' + String(p.count).padStart(4) + ' maxK=' + p.maxK +
      ' leftMaxS=' + p.leftMaxS + ' rightMaxC=' + p.rightMaxC +
      ' K2=' + p.K2 + '(ach s={' + p.K2ach.map(r => r - p.j).join(',') + '})');
  }
  say('     leftMaxS by j=0..' + JMAX + ': [' + perJ.map(p => p.leftMaxS).join(', ') + ']');
  say('     rightMaxC by j=0..' + JMAX + ': [' + perJ.map(p => p.rightMaxC).join(', ') + ']');
  // L1: weak linear confinement bound on the left (measured curve reported above)
  let l1 = true, bad1 = [];
  for (const p of perJ) if (p.leftMaxS > 2 * p.j + 5) { l1 = false; bad1.push('j=' + p.j + ' s=' + p.leftMaxS); }
  check('L1: left-side conditional => s = r-j <= 2j+5 (j=0..' + JMAX + ', k<=' + KMAX + ')', l1, bad1.length ? JSON.stringify(bad1.slice(0, 5)) : 'holds; sharp curve ~ 1.2j+3 reported above');
  // L2: right-side confinement (curve fits 2j+3+floor((j-1)/5) for j=1..30)
  let l2 = true, bad2 = [], fitOk = true;
  for (const p of perJ) {
    if (p.rightMaxC > 3 * p.j + 5) { l2 = false; bad2.push('j=' + p.j + ' c=' + p.rightMaxC); }
    if (p.j >= 1 && p.rightMaxC !== -1 && p.rightMaxC !== 2 * p.j + 3 + Math.floor((p.j - 1) / 5)) fitOk = false;
  }
  check('L2: right-side conditional => c = k-r <= 3j+5', l2, bad2.length ? JSON.stringify(bad2.slice(0, 5)) : 'holds; curve = 2j+3+floor((j-1)/5) fit ' + (fitOk ? 'EXACT for j=1..30' : 'broken (see curve)'));
  // L3/L4: last non-core conditional = s=3 death (j=2..21); j=26..28 anomaly: s=4
  const kd4 = j => Math.PI * (16 * (j + 4) * (j + 4) + (4 * j + 5) * (4 * j + 5) - 25) / 160 + 0.75;
  let l3 = true, l4 = true, bad3 = [], bad4 = [], anom = [];
  for (const p of perJ) {
    if (p.K2 === -1 || p.K2 >= KMAX) continue;
    if (p.j <= 21) {
      if (!p.K2ach.includes(p.j + 3)) { l3 = false; bad3.push('j=' + p.j + ' ach=' + JSON.stringify(p.K2ach)); }
      if (p.j >= 2 && !(p.K2ach.length === 1 && p.K2ach[0] === p.j + 3)) { l3 = false; bad3.push('j=' + p.j + ' multi'); }
      if (Math.abs(p.K2 - kd3(p.j)) > 1.5) { l4 = false; bad4.push('j=' + p.j + ' K2=' + p.K2 + ' pred=' + kd3(p.j).toFixed(1)); }
    } else {
      anom.push({ j: p.j, K2: p.K2, achS: p.K2ach.map(r => r - p.j), kd4: kd4(p.j).toFixed(1) });
      if (Math.abs(p.K2 - kd4(p.j)) > 3.5) { l4 = false; bad4.push('j=' + p.j + ' K2=' + p.K2 + ' kd4=' + kd4(p.j).toFixed(1)); }
    }
  }
  check('L3: last non-core conditional (k=K2<' + KMAX + ', j<=21) is the s=3 member r=j+3 (j>=2: uniquely)', l3, bad3.length ? JSON.stringify(bad3.slice(0, 5)) : 'j=1 debut overlap only');
  check('L4: K2(j) = k_death(j,3) asymptotic (K2749 add-4) within +-1.5 (j<=21); j>=26: s=4 death vs k_death(j,4) within +-3.5', l4, bad4.length ? JSON.stringify(bad4.slice(0, 5)) : 'anomalies (s=4 achiever): ' + JSON.stringify(anom));
  say('     NOTE: for j=26..28 the s=3 member is NOT conditional anywhere in k<=' + KMAX + ' (its ep- interval');
  say('     starts beyond the scan: k_off(j,3) > ' + KMAX + '); the last non-core conditional in range is s=4.');
  // L5: nothing outlives the linger (only meaningful when linger has started; j<=12: full death)
  let l5 = true, bad5 = [], notStarted = [];
  for (const p of perJ) {
    if (p.lingerMax === -1) { notStarted.push(p.j); continue; }
    if (p.maxK !== p.lingerMax) { l5 = false; bad5.push('j=' + p.j + ' fam=' + p.maxK + ' linger=' + p.lingerMax); }
  }
  check('L5: family maxK = linger maxK whenever linger has started (j=0..' + JMAX + ', k<=' + KMAX + ')', l5, bad5.length ? JSON.stringify(bad5.slice(0, 5)) : 'linger not yet started for j in [' + notStarted.join(',') + '] (k_off(j,2) > ' + KMAX + ', consistent with K2748 k_last table)');
  // mode [2b]: j=26..28 s=3 interval beyond the scan ceiling
  say('     -- mode [2b] s=3 interval for j=26..28, k<=1000 --');
  {
    let ok = true;
    for (const j of [26, 27, 28]) {
      let start = -1, end = -1;
      for (let k = j + 4; k <= 1000; k++) {
        if (isCond(j, k, j + 3)) { if (start === -1) start = k; end = k; }
      }
      const pred = kd3(j);
      const okJ = start > 600 && Math.abs(end - pred) <= 1.5;
      if (!okJ) ok = false;
      say('     j=' + j + ': s=3 ep- interval = [' + start + ', ' + end + ']  k_death(j,3) asymptotic = ' + pred.toFixed(1) + (okJ ? ' -> OK' : ' -> FAIL'));
    }
    check('s=3 interval for j=26..28 starts beyond 600 and ends at k_death(j,3) asymptotic +-1.5', ok, '(confirms k_off(j,3) > 600 and validates the general-s death formula there)');
  }
}

// ---------- mode [3] asymptotics + large-k exact structure ----------
say('== mode [3] thresholds asymptotics + sliver + large-k sign structure ==');
{
  const S2 = Math.SQRT2 / 2;
  for (const j of [0, 3, 6]) {
    for (const k of [10000, 1000000]) {
      const { Tlo, Thi, u, w } = thresholds(j, k);
      const predLo = Math.SQRT2 * u * (2 * j + 3) / 2;
      const predHi = Math.SQRT2 * w * (j + 1) / 2;
      const alo = Math.acos(Math.min(1, Tlo)), ahi = Math.acos(Math.min(1, Thi));
      say('     j=' + j + ' k=' + k +
        ' (T_lo-s2)/(sqrt2*u*(2j+3)/2)=' + ((Tlo - S2) / predLo).toFixed(8) +
        ' (T_hi-s2)/(sqrt2*w*(j+1)/2)=' + ((Thi - S2) / predHi).toFixed(8) +
        ' sliver(dr units)=' + ((ahi - alo) / w).toFixed(6));
    }
  }
  // exact large-k sign-structure law:
  //   h_lo < 0 <=> r <= j+1 or c <= j+1 ;  h_hi > 0 <=> r >= j+2 and c >= j+3
  let lawOk = true, lawBad = [];
  for (let j = 0; j <= 6; j++) {
    for (const k of [10000, 100000, 1000000]) {
      const { Tlo, Thi, u, w } = thresholds(j, k);
      for (let r = 1; r <= k - 1; r++) {
        if (!valid(j, k, r) || degenerate(j, r)) continue;
        const lo = Math.cos(2 * r * u - PI / 4) < Tlo;
        const hi = Math.cos(r * w - PI / 4) > Thi;
        const c = k - r;
        const predLo = r <= j + 1 || c <= j + 1;
        const predHi = r >= j + 2 && c >= j + 3;
        if (lo !== predLo) { lawOk = false; if (lawBad.length < 5) lawBad.push({ j, k, r, lo, predLo }); }
        if (hi !== predHi) { lawOk = false; if (lawBad.length < 5) lawBad.push({ j, k, r, hi, predHi }); }
      }
    }
  }
  check('large-k sign structure: h_lo<0 <=> r<=j+1 or c<=j+1 ; h_hi>0 <=> r>=j+2 and c>=j+3 (j=0..6, k in {1e4,1e5,1e6})', lawOk, lawOk ? '' : JSON.stringify(lawBad));
}

// ---------- mode [5] post-death sign-structure law (structural form of (b)) ----------
say('== mode [5] post-death sign-structure law + direct (b) extension ==');
{
  const table = { 0: 7, 1: 20, 2: 40, 3: 66, 4: 98, 5: 137, 6: 181, 7: 232, 8: 290, 9: 353, 10: 423, 11: 500, 12: 582 };
  let ok = true, bad = [], totalCond = 0;
  for (const jstr of Object.keys(table)) {
    const j = Number(jstr), kd = table[jstr];
    let condHere = 0;
    for (let k = kd + 1; k <= 1000; k++) {
      const { Tlo, Thi, u, w } = thresholds(j, k);
      for (let r = 1; r <= k - 1; r++) {
        if (!valid(j, k, r) || degenerate(j, r)) continue;
        const lo = Math.cos(2 * r * u - PI / 4) < Tlo;
        const hi = Math.cos(r * w - PI / 4) > Thi;
        const c = k - r;
        if (lo !== (r <= j + 1 || c <= j + 1)) { ok = false; if (bad.length < 5) bad.push({ j, k, r, side: 'lo', lo }); }
        if (hi !== (r >= j + 2 && c >= j + 3)) { ok = false; if (bad.length < 5) bad.push({ j, k, r, side: 'hi', hi }); }
        if (lo && hi) condHere++;
      }
    }
    totalCond += condHere;
    if (condHere !== 0) { ok = false; bad.push('cond j=' + j + ' count=' + condHere); }
  }
  check('sign-structure law holds for ALL k in (k_death(j), 1000], j=0..12, AND zero conditionals there', ok,
    ok ? 'direct (b) verification extended to j=0..12, k<=1000 (previously j=3,5 k<=300)' : JSON.stringify(bad.slice(0, 5)));
}

// ---------- mode [4] death tail: zero conditionals after family death ----------
say('== mode [4] post-death tail census (unresolved (b) extension) ==');
{
  const table = { 1: 20, 2: 40, 3: 66, 4: 98, 5: 137, 6: 181, 7: 232, 8: 290, 9: 353, 10: 423, 11: 500, 12: 582 };
  let allok = true;
  for (const jstr of Object.keys(table)) {
    const j = Number(jstr), kd = table[jstr];
    let maxK = -1;
    for (let k = j + 3; k <= kd + 5; k++) {
      for (let r = 1; r <= k - 1; r++) {
        if (isCond(j, k, r)) maxK = Math.max(maxK, k);
      }
    }
    let tailHits = 0;
    for (let k = maxK + 1; k <= maxK + 120; k++) {
      for (let r = 1; r <= k - 1; r++) {
        if (isCond(j, k, r)) tailHits++;
      }
    }
    const ok = maxK === kd && tailHits === 0;
    if (!ok) allok = false;
    say('     j=' + j + ': familyDeath=' + maxK + ' (table ' + kd + ') tail120=' + tailHits + (ok ? ' -> OK' : ' -> FAIL'));
  }
  // j=0: no table entry; report empirical death + tail
  {
    const j = 0;
    let maxK = -1;
    for (let k = 3; k <= 60; k++) for (let r = 1; r <= k - 1; r++) if (isCond(j, k, r)) maxK = Math.max(maxK, k);
    let tailHits = 0;
    for (let k = maxK + 1; k <= maxK + 120; k++) for (let r = 1; r <= k - 1; r++) if (isCond(j, k, r)) tailHits++;
    say('     j=0: familyDeath=' + maxK + ' tail120=' + tailHits + ' (no table; linger r=2)');
    if (tailHits !== 0) allok = false;
  }
  check('family death matches K2749 table AND 120-length tails are empty (j=0..12)', allok);
}

// ---------- mode [6] LEFT-GATE lemma (one-line universal proof, machine-checked) ----------
// T_hi - cos((j+1)w - pi/4) = 2*sqrt2*sin(jw/2)*sin((j+2)w/2)  (exact identity)
//   (from cos(w-pi/4)-cos((j+1)w-pi/4) = 2 sin((j+2)w/2-pi/4) sin(jw/2) and
//    sin(A-B)+sin(A+B) = 2 sin A cos B with A=(j+2)w/2, B=pi/4)
// j >= 1, k >= j+3: RHS > 0  =>  cos((j+1)w-pi/4) < T_hi  =>  h_hi(r) < 0 for ALL r <= j+1
//   (rw <= (j+1)w => |rw-pi/4| >= |(j+1)w-pi/4| => cos(rw-pi/4) <= cos((j+1)w-pi/4) < T_hi)
// j = 0: RHS = 0  =>  h_hi(1) === 0 exactly (the degenerate flicker member).
say('== mode [6] LEFT-GATE lemma ==');
{
  let maxId = 0, nId = 0;
  for (let j = 0; j <= 12; j++) {
    for (let k = j + 3; k <= 300; k++) {
      const w = PI / (2 * k - 2);
      const { Thi } = thresholds(j, k);
      const rhs = 2 * Math.SQRT2 * Math.sin(j * w / 2) * Math.sin((j + 2) * w / 2);
      maxId = Math.max(maxId, Math.abs(Thi - Math.cos((j + 1) * w - PI / 4) - rhs));
      nId++;
    }
  }
  check('LEFT-GATE identity T_hi - cos((j+1)w-pi/4) = 2*sqrt2*sin(jw/2)*sin((j+2)w/2)', maxId < 1e-14, 'max|d|=' + maxId.toExponential(3) + ' over ' + nId + ' (j,k)');
  // consequence: h_hi < 0 for all valid r <= j+1 (j >= 1); j=0 r=1: h_hi === 0
  let okc = true, maxHhi = 0, badc = [];
  for (let j = 1; j <= 12; j++) {
    for (let k = j + 3; k <= 300; k++) {
      for (let r = 1; r <= Math.min(j + 1, k - 1); r++) {
        if (!valid(j, k, r)) continue;
        const { hHi } = endpoints(j, k, r);
        if (hHi >= 0) { okc = false; if (badc.length < 5) badc.push({ j, k, r, hHi }); }
      }
    }
  }
  check('LEFT-GATE consequence: h_hi < 0 for all valid r <= j+1 (j=1..12, k<=300)', okc, badc.length ? JSON.stringify(badc) : '0 violations');
  // j=0 degenerate: h_hi(1) === 0
  let max0 = 0;
  for (let k = 4; k <= 300; k++) {
    if (!valid(0, k, 1)) continue;
    const { hHi } = endpoints(0, k, 1);
    max0 = Math.max(max0, Math.abs(hHi));
  }
  check('j=0 r=1: h_hi === 0 exactly (degenerate flicker member)', max0 < 1e-14, 'max|h_hi|=' + max0.toExponential(3));
}

say('');
say('ALL DONE' + (fails === 0 ? '' : ' WITH ' + fails + ' FAILURES'));
const dir = __dirname + '/outputs';
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(dir + '/confine-results.txt', out.join('\n') + '\n');
