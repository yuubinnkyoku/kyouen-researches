#!/usr/bin/env node
'use strict';
// eight_point_obstruction.js — the 8-point circle and the exact limit of the
// chop-budget method (K2540, direct successor of K2539).
//
// Lemma EIGHT: for every s >= 3 (board n = s+1 >= 4), the circle centered
// (s/2, s/2) with radius^2 = s^2/2 - s + 1 passes through the 8 lattice
// points (1,0),(s-1,0),(s,1),(s,s-1),(s-1,s),(1,s),(0,s-1),(0,1) — the
// vertices of the 4-chopped square — and through NO board corner. All its
// board lattice points lie in the chopped square (4 chop inequalities), and
// the circle meets the chopped square exactly at its 8 vertices (each edge
// is a chord; the arcs bulge outside). Hence it carries EXACTLY 8 board
// lattice points (m = 8 >= 5), and its chord polygon IS the chopped square:
//        sum|v| = 4s - 4(2-sqrt2)   exactly.
//
// Obstruction: any uniform budget "every m>=5 circle on the n-board has
// sum|v| <= 4(n-1) - d(n)" therefore forces d(n) <= 4(2-sqrt2) for ALL n>=4.
//
// Method-optimality of threshold 71 (with the current counting side P_lo,
// K2533): closing maxCircle(n) < n at n = 70 needs
//        P_lo(70) > 276 - d(70),  i.e.  d(70) > 2.467939505654...,
// but d(70) <= 4(2-sqrt2) <= 13452/5741 = 2.343145793416... < 2.4679...
// (gap 0.124793712238...). So NO chop-budget improvement can reach 70:
// K2539's threshold 71 is the exact optimum of the P x CHOP method.
// Remaining routes to 70: counting side (raise P_lo(70) by >= 0.1248) or a
// non-chop mechanism.
//
// Census corollary (n=3..12, m>=5, non-4-corner circles): min deficit
// 4(n-1) - sum|v| by corner class, with clean closed forms:
//   2 corners: 2(3-sqrt5) = 1.527864045000420... (n=5, m=5,
//     points (0,0),(4,0),(4,3),(2,4),(0,3), chords 4,3,sqrt5,sqrt5,3)
//   1 corner:  4(3-sqrt5) = 3.055728090000841... (n=7, m=8,
//     points (0,0),(5,0),(6,2),(6,3),(5,5),(3,6),(2,6),(0,5))
//   0 corners: 4(2-sqrt2) = 2.343145750507616... (the 8-point circle,
//     present for EVERY n=4..12 with m=8)
// and 2(3-sqrt5) > 2(2-sqrt2) by the integer identity 9 < 10
// (sqrt5 - sqrt2 < 1 iff 6 < 2*sqrt10 iff 9 < 10).
//
// All arithmetic: BigInt rationals / integer-scaled sqrt bounds (1e-12,
// dual 1e-18 for the obstruction decision). Deterministic. No deps.

const fs = require('fs');

// ---------- sqrt bounds at scale 1e-12 (and 1e-18) ----------
function sqrtLo24(m2) {
  const S = BigInt(m2) * 10n ** 24n;
  let x = BigInt(Math.floor(Math.sqrt(Number(S))));
  while (x * x > S) x--;
  while ((x + 1n) * (x + 1n) <= S) x++;
  return x;
}
function sqrtLo36(m2) {
  const S = BigInt(m2) * 10n ** 36n;
  let x = BigInt(Math.floor(Math.sqrt(Number(S))));
  while (x * x > S) x--;
  while ((x + 1n) * (x + 1n) <= S) x++;
  return x;
}

// ---------- primitive / all vector enumeration (K2533/K2539 machinery) ----------
function gcdInt(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
const LMAX_P = 40, LMAX_S = 30;
const primVecs = [], allVecs = [];
for (let a = -LMAX_P; a <= LMAX_P; a++) for (let b = -LMAX_P; b <= LMAX_P; b++) {
  if (a === 0 && b === 0) continue;
  if (Math.abs(a) <= LMAX_S && Math.abs(b) <= LMAX_S) allVecs.push([a, b, a * a + b * b]);
  if (gcdInt(a, b) === 1) primVecs.push([a, b, a * a + b * b]);
}
const byLen = (x, y) => x[2] - y[2] || x[0] - y[0] || x[1] - y[1];
primVecs.sort(byLen); allVecs.sort(byLen);
const Plo = [0n], Phi = [0n];
{ let s = 0n; for (const v of primVecs) { s += sqrtLo24(v[2]); Plo.push(s); Phi.push(s + BigInt(Plo.length - 1)); } }
const Plo18 = [0n];
{ let s = 0n; for (const v of primVecs) { s += sqrtLo36(v[2]); Plo18.push(s); } }

const E12 = 10n ** 12n;
const dec = (u, p = 12) => { p = BigInt(p); let s = u.toString(); if (s.length <= Number(p)) s = '0'.repeat(Number(p) - s.length + 1) + s; return s.slice(0, s.length - Number(p)) + '.' + s.slice(s.length - Number(p)); };

// ---------- census machinery (K2539) ----------
function circleKey(x1, y1, x2, y2, x3, y3) {
  const ux = x2 - x1, uy = y2 - y1, vx = x3 - x1, vy = y3 - y1;
  const det = ux * vy - uy * vx;
  if (det === 0) return null;
  const s1 = x2 * x2 + y2 * y2 - x1 * x1 - y1 * y1;
  const s2 = x3 * x3 + y3 * y3 - x1 * x1 - y1 * y1;
  let d = -(s1 * vy - s2 * uy);
  let e = -(ux * s2 - vx * s1);
  let f = -((x1 * x1 + y1 * y1) * det + d * x1 + e * y1);
  let dt = det;
  if (dt < 0) { d = -d; e = -e; f = -f; dt = -dt; }
  const g = gcdInt(gcdInt(gcdInt(Math.abs(d), Math.abs(e)), Math.abs(f)), dt) || 1;
  return { d: d / g, e: e / g, f: f / g, det: dt / g, key: (d / g) + ',' + (e / g) + ',' + (f / g) + ',' + (dt / g) };
}
function census(n) {
  const pts = [];
  for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) pts.push([x, y]);
  const N = pts.length;
  const circles = new Map();
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) {
    const c = circleKey(pts[i][0], pts[i][1], pts[j][0], pts[j][1], pts[k][0], pts[k][1]);
    if (!c) continue;
    let arr = circles.get(c.key);
    if (!arr) { arr = { pts: [], c }; circles.set(c.key, arr); }
    if (!arr.pts.includes(i)) arr.pts.push(i);
    if (!arr.pts.includes(j)) arr.pts.push(j);
    if (!arr.pts.includes(k)) arr.pts.push(k);
  }
  return { pts, circles };
}
function perimeterSorted(pts, idxArr, ck) {
  const m = idxArr.length;
  const c = idxArr.map((idx) => pts[idx]);
  const A = (p) => 2 * ck.det * p[0] + ck.d;
  const B = (p) => 2 * ck.det * p[1] + ck.e;
  const half = (p) => { const b = B(p); return (b < 0 || (b === 0 && A(p) > 0)) ? -1 : 1; };
  const cross = (p, q) => A(p) * B(q) - B(p) * A(q);
  const sorted = c.slice().sort((p, q) => {
    const hp = half(p), hq = half(q);
    if (hp !== hq) return hp - hq;
    const cr = cross(p, q);
    return cr > 0 ? -1 : 1;
  });
  let sumLo = 0n;
  for (let i = 0; i < m; i++) {
    const p = sorted[i], q = sorted[(i + 1) % m];
    sumLo += sqrtLo24((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2);
  }
  return { sumLo, sorted };
}

// ---------- checks plumbing ----------
const checks = [];
function check(name, fn) { checks.push({ name, fn }); }
function fail(msg) { throw new Error(msg); }
function eq(a, b, what) { if (a !== b) fail(`${what}: got ${JSON.stringify(a)} expected ${JSON.stringify(b)}`); }

// rational window of the 4-chop deficit 4(2-sqrt2):
//   2-sqrt2 >= 239/408 (sqrt2 <= 577/408, 577^2 = 2*408^2+1)
//   2-sqrt2 <= 3363/5741 (sqrt2 >= 8119/5741, 8119^2 = 2*5741^2-1)
//   4(2-sqrt2) in [239/102, 13452/5741]
const CAP_NUM = 13452n, CAP_DEN = 5741n;   // 4(2-sqrt2) <= 13452/5741
const CAP_LO_NUM = 239n, CAP_LO_DEN = 102n; // 4(2-sqrt2) >= 239/102

check('CHK-EIGHT-ALGEBRA', () => {
  // (a) the 8 points are on the circle: (2x-s)^2 + (2y-s)^2 = 2s^2-4s+4
  //     exactly the pairs (a,b) in {+-s, +-(s-2)} x {+-(s-2), +-s}
  // (b) corners are NOT on it: 2s^2 > 2s^2-4s+4 for s > 1
  // (c) brute force all (a,b) with |a|,|b| <= s, a=b=s (mod 2):
  //     solutions are exactly the 8 (s >= 3); s=2 collapses (domain check)
  let sChecked = 0, solTotal = 0;
  for (let s = 3; s <= 200; s++) {
    const R = 2 * s * s - 4 * s + 4;
    const eight = [
      [1, 0], [s - 1, 0], [s, 1], [s, s - 1], [s - 1, s], [1, s], [0, s - 1], [0, 1]
    ];
    if (new Set(eight.map(p => p.join(','))).size !== 8) fail(`8 points not distinct s=${s}`);
    for (const [x, y] of eight) {
      const a = 2 * x - s, b = 2 * y - s;
      if (a * a + b * b !== R) fail(`point (${x},${y}) not on circle s=${s}`);
      if (!(Math.abs(a) === s || Math.abs(a) === s - 2) || !(Math.abs(b) === s || Math.abs(b) === s - 2)) fail(`unexpected (a,b) s=${s}`);
    }
    // corners: (0,0): a=b=-s -> 2s^2 != R for s>1
    if (2 * s * s === R) fail(`corner on circle s=${s}`);
    // brute force
    let cnt = 0;
    for (let a = -s; a <= s; a++) {
      if (((a - s) & 1) !== 0) continue;
      for (let b = -s; b <= s; b++) {
        if (((b - s) & 1) !== 0) continue;
        if (a * a + b * b === R) {
          cnt++;
          const ok = (Math.abs(a) === s && Math.abs(b) === s - 2) || (Math.abs(a) === s - 2 && Math.abs(b) === s);
          if (!ok) fail(`unexpected solution s=${s} a=${a} b=${b}`);
        }
      }
    }
    if (cnt !== 8) fail(`solution count s=${s}: ${cnt} != 8`);
    sChecked++; solTotal += cnt;
  }
  // domain boundary: s=2 -> (1,0) = (s-1,0) collapse
  const s2 = [[1, 0], [1, 0], [2, 1], [2, 1], [1, 2], [1, 2], [0, 1], [0, 1]];
  if (new Set(s2.map(p => p.join(','))).size !== 4) fail('s=2 collapse check');
  return { sChecked, solutionsPerS: 8, total: solTotal, domain: 's >= 3 (n >= 4); s=2 collapses to 4 points' };
});

check('CHK-EIGHT-PERIM', () => {
  // chord octagon: 4 edges of length s-2 and 4 chords of length sqrt2
  // perim = 4(s-2) + 4*sqrt2 = 4s - 4(2-sqrt2). Float + rational window.
  const SQ2 = Math.sqrt(2);
  for (let s = 3; s <= 60; s++) {
    const pf = 4 * (s - 2) + 4 * SQ2;
    const ff = 4 * s - 4 * (2 - SQ2);
    if (Math.abs(pf - ff) > 1e-9) fail(`perim identity s=${s}`);
  }
  // rational window of 4(2-sqrt2): [239/102, 13452/5741]
  if (577n * 577n !== 2n * 408n * 408n + 1n) fail('577^2 != 2*408^2+1');
  if (8119n * 8119n >= 2n * 5741n * 5741n) fail('8119^2 >= 2*5741^2');
  if (2n * 408n * 408n >= 577n * 577n) fail('sqrt2 <= 577/408 failed');
  // 239/102 < 13452/5741 (window ordering)
  if (239n * 5741n >= 13452n * 102n) fail('cap window ordering failed');
  // float: 4(2-sqrt2) inside the window
  const cap = 4 * (2 - SQ2);
  if (!(239 / 102 < cap && cap < 13452 / 5741)) fail('cap float window');
  return { identity: 'perim(octagon) = 4(s-2) + 4*sqrt2 = 4s - 4(2-sqrt2)', capWindow: '4(2-sqrt2) in [239/102, 13452/5741] = [' + (239 / 102).toFixed(12) + '..., ' + (13452 / 5741).toFixed(12) + '...]', capFloat: cap.toFixed(15) };
});

check('CHK-OBSTRUCT-70', () => {
  // Obstruction: closing at n=70 needs P_lo(70) > 276 - d(70), but the
  // 8-point circle forces d(70) <= 4(2-sqrt2) <= 13452/5741, and
  //   P_lo(70) < 276 - 13452/5741 = 1571064/5741 = 273.6568542...
  // Exact: Plo[70] * 5741 < 1571064 * 10^12   (dual precision 1e-18)
  const lhs = Plo[70] * CAP_DEN;
  const rhs = 1571064n * E12;
  if (lhs >= rhs) fail('obstruction inequality failed (P_lo(70) >= 276 - cap)');
  const lhs18 = Plo18[70] * CAP_DEN;
  const rhs18 = 1571064n * 10n ** 18n;
  if (lhs18 >= rhs18) fail('obstruction inequality failed at 1e-18');
  // margin: (rhs - lhs) / (5741 * 10^12)
  const margin = Number(rhs - lhs) / 1e12 / 5741;
  const margin18 = Number(rhs18 - lhs18) / 1e18 / 5741;
  if (Math.abs(margin - margin18) > 1e-9) fail('dual-precision margin mismatch');
  // threshold-70 requirement: d > 276 - P_lo(70)
  const reqNum = 276n * E12 - Plo[70]; // (276 - P_lo(70)) * 10^12
  // cap < requirement: 13452/5741 < reqNum/10^12  <=> 13452*10^12*... exact:
  if (CAP_NUM * E12 * 1n >= reqNum * CAP_DEN) fail('cap >= requirement (obstruction broken)');
  const gap = Number(reqNum * CAP_DEN - CAP_NUM * E12) / 1e12 / Number(CAP_DEN);
  // positive control: overclaim d = 3 would pass the chain arithmetic at 70
  // (P_lo(70) > 273) but is falsified by the 8-point circle (cap < 3)
  if (Plo[70] <= 273n * E12) fail('positive control failed');
  if (CAP_NUM >= 3n * CAP_DEN) fail('cap >= 3 (overclaim not falsified)');
  return {
    P_lo_70: dec(Plo[70]), budget70_at_cap: '276 - 13452/5741 = 273.6568542...',
    margin: margin.toFixed(12), requirement_d70: (Number(reqNum) / 1e12).toFixed(12),
    cap: '13452/5741 = ' + (13452 / 5741).toFixed(12) + '...', gap: gap.toFixed(12),
    control: 'd=3 passes arithmetic at 70 (P_lo(70)=273.532 > 273) but cap 2.3431 < 3 falsifies it'
  };
});

check('CHK-THRESH-ROBUST', () => {
  // Even at the maximal budget d = 4(2-sqrt2) (the cap), the threshold stays
  // at 71: P_lo(71) > 280 - cap and P_lo(70) <= 276 - cap.
  // So NO budget-side improvement moves the threshold below 71 (or to 70).
  const b71 = 280n * E12 * CAP_DEN - CAP_NUM * E12; // (280 - cap)*10^12*5741
  if (Plo[71] * CAP_DEN <= b71) fail('P_lo(71) <= 280 - cap');
  const b70 = 276n * E12 * CAP_DEN - CAP_NUM * E12;
  if (Plo[70] * CAP_DEN > b70) fail('P_lo(70) > 276 - cap (threshold would drop)');
  // sensitivity band recap (K2539): threshold 71 iff d in (d_lo, d_hi)
  //   d_lo = 280 - P_lo(71), d_hi = 276 - P_hi(70)
  const dLo = 280n * E12 - Plo[71];
  const dHi = 276n * E12 - Phi[70];
  // cap strictly inside the band
  if (CAP_NUM * E12 * 1n <= dLo * CAP_DEN) fail('cap <= d_lo');
  if (CAP_NUM * E12 * 1n >= dHi * CAP_DEN) fail('cap >= d_hi');
  // K2539 proven deficit 239/204 also inside the band (cross)
  if (239n * E12 * 1n <= dLo * 204n) fail('K2539 deficit <= d_lo');
  if (239n * E12 * 1n >= dHi * 204n) fail('K2539 deficit >= d_hi');
  // K2539 threshold cross: with d = 239/204, first pass at 71
  let t = -1;
  for (let n = 3; n <= 3000; n++) {
    if (Plo[n] * 204n > (816n * BigInt(n - 1) - 239n) * E12) { t = n; break; }
  }
  eq(t, 71, 'K2539 threshold cross');
  // with d = cap, first pass is ALSO 71 (not 70)
  let tc = -1;
  for (let n = 3; n <= 3000; n++) {
    if (Plo[n] * CAP_DEN > (4n * BigInt(n - 1) * CAP_DEN - CAP_NUM) * E12) { tc = n; break; }
  }
  eq(tc, 71, 'threshold at maximal budget');
  return {
    band: 'threshold 71 iff d in (280 - P_lo(71), 276 - P_hi(70)] = (0.636987610809, 2.467939505584]',
    d_lo: (Number(dLo) / 1e12).toFixed(12), d_hi: (Number(dHi) / 1e12).toFixed(12),
    capInside: true, thresholdAtCap: tc, thresholdAtK2539: t,
    conclusion: '71 is optimal and robust: no chop budget in the admissible range reaches 70'
  };
});

check('CHK-CENSUS-DEFICIT', () => {
  // census n=3..12, m>=5, non-4-corner circles: min deficit by corner class
  const SQ2 = Math.sqrt(2), SQ5 = Math.sqrt(5);
  const expect = {
    2: { deficit: 6 - 2 * SQ5, n: 5, m: 5, chords: [16, 9, 5, 5, 9] },       // squared chord lengths (lengths 4,3,sqrt5,sqrt5,3)
    1: { deficit: 12 - 4 * SQ5, n: 7, m: 8, chords: [25, 5, 1, 5, 5, 1, 5, 25] }, // squared chord lengths
    0: { deficit: 4 * (2 - SQ2), n: 4, m: 8, chords: null }
  };
  const best = { 0: null, 1: null, 2: null };
  let m5total = 0, eightFound = 0, chopSanity = 0;
  for (let n = 3; n <= 12; n++) {
    const s = n - 1;
    const { pts, circles } = census(n);
    const cornerSet = new Set(['0,0', `${s},0`, `0,${s}`, `${s},${s}`]);
    for (const ent of circles.values()) {
      if (ent.pts.length < 5) continue;
      const cornerPts = ent.pts.filter((i) => cornerSet.has(pts[i][0] + ',' + pts[i][1]));
      if (cornerPts.length >= 3) continue;
      const cc = cornerPts.length;
      const { sumLo, sorted } = perimeterSorted(pts, ent.pts, ent.c);
      const perim = Number(sumLo) / 1e12;
      const deficit = 4 * s - perim;
      m5total++;
      // K2539 sanity: every m>=5 circle satisfies the 2-chop budget
      if (sumLo * 204n <= (816n * BigInt(n - 1) - 239n) * E12) chopSanity++;
      if (!best[cc] || deficit < best[cc].deficit) best[cc] = { deficit, n, m: ent.pts.length, pts: sorted.map(p => p.join(',')).join(' ') };
      // identify the 8-point circle: center (s/2, s/2), m=8, corners=0
      if (cc === 0 && ent.pts.length === 8) {
        const cx = -ent.c.d / (2 * ent.c.det), cy = -ent.c.e / (2 * ent.c.det);
        if (Math.abs(cx - s / 2) < 1e-12 && Math.abs(cy - s / 2) < 1e-12 && Math.abs(deficit - 4 * (2 - SQ2)) < 1e-9) eightFound++;
      }
    }
  }
  // closed-form checks (float, 1e-9)
  for (const cc of [2, 1, 0]) {
    const b = best[cc], e = expect[cc];
    if (!b) fail(`no m>=5 circle with ${cc} corners`);
    if (b.n !== e.n || b.m !== e.m) fail(`argmin corners=${cc}: n=${b.n} m=${b.m} (expected n=${e.n} m=${e.m})`);
    if (Math.abs(b.deficit - e.deficit) > 1e-9) fail(`argmin deficit corners=${cc}: ${b.deficit} vs ${e.deficit}`);
  }
  // exact closed forms via integer identities:
  //   2-corner argmin perim = 10 + 2*sqrt5 (squared chords 16,9,5,5,9)
  //   2(3-sqrt5) > 2(2-sqrt2) iff sqrt5-sqrt2 < 1 iff 6 < 2*sqrt10 iff 9 < 10
  if (!(9 < 10)) fail('integer identity 9 < 10');
  // verify the 2-corner argmin circle chords exactly
  {
    const pts2 = best[2].pts.split(' ').map(p => p.split(',').map(Number));
    const chords = [];
    for (let i = 0; i < pts2.length; i++) {
      const p = pts2[i], q = pts2[(i + 1) % pts2.length];
      chords.push((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2);
    }
    const want = expect[2].chords.slice().sort((a, b) => a - b).join(',');
    if (chords.slice().sort((a, b) => a - b).join(',') !== want) fail(`2-corner argmin chords: ${chords}`);
  }
  // 1-corner argmin chords
  {
    const pts1 = best[1].pts.split(' ').map(p => p.split(',').map(Number));
    const chords = [];
    for (let i = 0; i < pts1.length; i++) {
      const p = pts1[i], q = pts1[(i + 1) % pts1.length];
      chords.push((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2);
    }
    const want = expect[1].chords.slice().sort((a, b) => a - b).join(',');
    if (chords.slice().sort((a, b) => a - b).join(',') !== want) fail(`1-corner argmin chords: ${chords}`);
  }
  return {
    m5total, chopSanityAll: chopSanity === m5total, eightPointCirclesFound: eightFound,
    minDeficit: {
      corners2: { value: '2(3-sqrt5) = ' + best[2].deficit.toFixed(15), n: best[2].n, m: best[2].m },
      corners1: { value: '4(3-sqrt5) = ' + best[1].deficit.toFixed(15), n: best[1].n, m: best[1].m },
      corners0: { value: '4(2-sqrt2) = ' + best[0].deficit.toFixed(15), n: best[0].n, m: best[0].m }
    },
    claim: '0-corner min = 4(2-sqrt2) is the 8-point circle (universal); 2(3-sqrt5) > 2(2-sqrt2) by 9 < 10'
  };
});

check('CHK-CROSS-K2539', () => {
  eq(dec(Plo[71]), '279.363012389191', 'P_lo(71) (K2539)');
  eq(dec(Plo[70]), '273.532060494346', 'P_lo(70) (K2539)');
  eq(dec(Phi[70]), '273.532060494416', 'P_hi(70) (K2539)');
  // chop deficit window (K2539): 2(2-sqrt2) in [239/204, 6726/5741]
  if (239n * 5741n >= 6726n * 204n) fail('K2539 chop window ordering');
  // 4(2-sqrt2) window is the doubled K2539 window
  if (CAP_NUM !== 2n * 6726n || CAP_DEN !== 5741n) fail('cap = 2x K2539 upper chop bound');
  // cap lower 239/102 = 2 x (239/204): 239*204 = 2*239*102
  if (CAP_LO_NUM * 204n !== 2n * 239n * CAP_LO_DEN) fail('cap lower = 2x K2539 lower chop bound');
  return { P_lo_71: dec(Plo[71]), P_lo_70: dec(Plo[70]), P_hi_70: dec(Phi[70]), capIsDoubledK2539Window: true };
});

check('CHK-MUT', () => {
  // MUT-1: census without the 8-point circle -> 0-corner min deficit changes
  // (recompute n=4 census skipping the 8-point circle key)
  {
    const { pts, circles } = census(4);
    const s = 3, SQ2 = Math.sqrt(2);
    const cornerSet = new Set(['0,0', `${s},0`, `0,${s}`, `${s},${s}`]);
    let mn = Infinity, mnNo8 = Infinity;
    for (const ent of circles.values()) {
      if (ent.pts.length < 5) continue;
      const cornerPts = ent.pts.filter((i) => cornerSet.has(pts[i][0] + ',' + pts[i][1]));
      if (cornerPts.length !== 0) continue;
      const { sumLo } = perimeterSorted(pts, ent.pts, ent.c);
      const deficit = 4 * s - Number(sumLo) / 1e12;
      if (deficit < mn) mn = deficit;
      const is8 = ent.pts.length === 8 && Math.abs(-ent.c.d / (2 * ent.c.det) - s / 2) < 1e-12 && Math.abs(-ent.c.e / (2 * ent.c.det) - s / 2) < 1e-12;
      if (!is8 && deficit < mnNo8) mnNo8 = deficit;
    }
    if (Math.abs(mn - 4 * (2 - SQ2)) > 1e-9) fail('MUT-1 baseline');
    if (mnNo8 <= 4 * (2 - SQ2) + 0.1) fail('MUT-1 not killed (0-corner min without 8-pt circle unchanged)');
  }
  // MUT-2: overclaim d = 3 -> chain arithmetic passes at 70 but cap < 3
  if (Plo[70] <= 273n * E12) fail('MUT-2 control: d=3 would not pass at 70');
  if (CAP_NUM >= 3n * CAP_DEN) fail('MUT-2 not killed (cap >= 3)');
  // MUT-3: inflate P_lo(70) by +0.2 -> obstruction flips (would claim 70
  // provable at cap) — killed because the real P_lo(70) is 0.2 lower
  {
    const ploBad = Plo[70] + 2n * 10n ** 11n; // +0.2 at 1e-12 scale
    if (ploBad * CAP_DEN <= 1571064n * E12) fail('MUT-3 not killed (+0.2 P_lo still obstructed)');
  }
  // MUT-4: s=2 domain: the 8 points collapse to 4 (n=3 board) — the lemma
  // needs s >= 3; check the collapse is real
  {
    const s = 2;
    const eight = [[1, 0], [s - 1, 0], [s, 1], [s, s - 1], [s - 1, s], [1, s], [0, s - 1], [0, 1]];
    if (new Set(eight.map(p => p.join(','))).size !== 4) fail('MUT-4 not killed (s=2 no collapse)');
  }
  // MUT-5: 2-corner argmin circle dropped -> 2-corner min changes
  {
    const { pts, circles } = census(5);
    const s = 4, SQ5 = Math.sqrt(5);
    const cornerSet = new Set(['0,0', `${s},0`, `0,${s}`, `${s},${s}`]);
    let mn = Infinity, mnNoArg = Infinity;
    for (const ent of circles.values()) {
      if (ent.pts.length < 5) continue;
      const cornerPts = ent.pts.filter((i) => cornerSet.has(pts[i][0] + ',' + pts[i][1]));
      if (cornerPts.length !== 2) continue;
      const { sumLo } = perimeterSorted(pts, ent.pts, ent.c);
      const deficit = 4 * s - Number(sumLo) / 1e12;
      if (deficit < mn) mn = deficit;
      const isArg = ent.pts.length === 5;
      if (!isArg && deficit < mnNoArg) mnNoArg = deficit;
    }
    if (Math.abs(mn - (6 - 2 * SQ5)) > 1e-9) fail('MUT-5 baseline');
    if (mnNoArg <= 6 - 2 * SQ5 + 0.05) fail('MUT-5 not killed');
  }
  return { mut1: '0-corner min changes without the 8-pt circle', mut2: 'd=3 passes arithmetic, falsified by cap', mut3: '+0.2 P_lo(70) flips obstruction', mut4: 's=2 collapse (domain s>=3)', mut5: '2-corner min changes without argmin circle' };
});

// ---------- run ----------
function main() {
  const out = process.argv[2] || 'output/log.json';
  const results = [];
  let allPass = true;
  const t0 = Date.now();
  for (const c of checks) {
    const s = Date.now();
    let r;
    try { r = { pass: true, data: c.fn() }; }
    catch (e) { r = { pass: false, data: null, error: e.message }; allPass = false; }
    r.ms = Date.now() - s;
    results.push({ name: c.name, ...r });
    console.log((r.pass ? ' PASS ' : ' FAIL ') + c.name + ' (' + r.ms + 'ms)' + (r.pass ? '' : ' — ' + r.error));
  }
  const log = {
    meta: { kit: 'eight-point-obstruction-1826z-20261216', generated: new Date().toISOString(), allPass, checks: results.length, totalMs: Date.now() - t0, node: process.version },
    allPass,
    checks: results,
  };
  fs.writeFileSync(out, JSON.stringify(log, null, 1) + '\n');
  console.log('allPass=' + allPass + ' checks=' + results.length + ' totalMs=' + (Date.now() - t0));
  if (!allPass) process.exit(1);
}
main();
