'use strict';
// ============================================================================
// verify.js — BAND-M1 / has-1 band verifier (0445z fast lane, fourth kit K3514).
//
// Setting: H(R;X;z), kappa=1, X = multiset of tokens >= 1 (sorted desc),
// moves A (x>=2 -> x-1), B (1 -> remove, z+1), C (z>=1 -> z-1, XOR 1).
// s = sum(X), m = min(X). For has-1 families m=1 and (s-m,m) = (s-1,1).
//
// Claims (see report.md for the hand proofs):
//  BAND-M1 (conjecture; complete per X here, s=4..18):
//      every has-1 NON-ALL-ONES family X (|X|>=2) satisfies
//          H(R;X;s-2) = H(R;(s-1,1);s-2) = lad1_1(s-2, s-1, R)
//          H(R;X;s-1) = H(R;(s-1,1);s-1) = lad1_0(s-1, s-1, R)
//      (row s-1 for s<=14 is K3512's observation; here extended complete to
//      s<=18 and identified with the PROVED K3502 body_1 ladder rows).
//      Unified with K3512 E3b (1-free s<=14) and K3513 ZSTAR-2M: EVERY
//      non-all-ones family collapses to (s-m,m) on rows [s-2, s].
//      This is the m=1 instance of ZSTAR-2M (zstar = s-2m = s-2).
//  ALL-ONES ROW-(s-2) SINGLE-DEVIATION LAW (hand, PROVED from K3509 CF +
//      K3502 body_1; B2 is the machine guard):
//      for every k>=3, X=(1^k) vs Y=(k-1,1) at row z=k-2 deviate at EXACTLY
//      ONE R:  k odd  -> R=k+1  (H_X=0, H_Y=1)
//              k even -> R=k+3  (H_X=2, H_Y=0)
//      and agree everywhere else. (k=2: X=Y trivial.)
//  HAS-1 Z0 CLASSIFICATION (conjecture; complete per X here, s=4..18):
//      the has-1 non-all-ones families with FULL-FIBER collapse to (s-1,1)
//      (all rows z=0..s) are EXACTLY (2,1,1)@s=4 and (2,2,1)@s=5.
//      Complement of K3513's Z0-CLASSIFICATION (1-free: 8 Z0-forms).
//  HAS-1 PM-EXACT (machine here, complete per X, s=4..18):
//      row s of every has-1 non-all-ones family equals PM(s,R) EXACTLY
//      (K=0: no far-2s). Hand side: L1(s) and the far-zone no-2 condition
//      are proved for lad1_0 by two parity cases (report.md), so by the
//      K3511 Theorems N/F/G this holds for ALL s conditional on row s-1
//      collapse + MERGE-GENERAL at sum s-1.
//
// Completeness convention (as in K3512/K3513): per-X row comparison over
// R <= s+z+n-2 (K1312 T-CSUM tail); B6 spots 40 points beyond the cap.
//
// Engines: published engine.js (Map memo; K3512/K3513 kits, byte-identical),
// cross-checked in B0 against v (K0832), CF (K3509) and the transcribed
// ladder rows lad1_0/lad1_1 (K3502 body_1; K3503 Theorem 8 explicit forms).
// One engine instance per section. Fail-closed; deterministic.
// ============================================================================
const { v, q } = require('./vtoken.js');
const { CF } = require('./cf.js');
function freshEngine() {
  for (const k of Object.keys(require.cache)) if (k.endsWith('engine.js')) delete require.cache[k];
  for (let i = module.children.length - 1; i >= 0; i--) if (module.children[i].filename.endsWith('engine.js')) module.children.splice(i, 1);
  const e = require('./engine.js');
  if (typeof global !== 'undefined' && typeof global.gc === 'function') global.gc();
  return e;
}
function isOdd(x) { return x % 2 !== 0; }
// K3502 body_1 ladder rows (PROVED; explicit zone forms from the K3503
// Theorem 8 report, verbatim). d = x - z. off = R - z. zp = z mod 2.
function lad1_0(z, x, R) { // d=0 row of (x,1): H(R;(x,1);x)
  const zp = z % 2, off = R - z;
  if (zp === 1) { if (!isOdd(off) && off <= 0) return 2; if (off === 1) return 1; return 0; }
  else { if (isOdd(off) && off <= -1) return 2; if (off >= 1) return 1; return 0; }
}
function lad1_1(z, x, R) { // d=1 row of (x,1): H(R;(x,1);x-1)
  const zp = z % 2, off = R - z;
  if (zp === 1) { if (!isOdd(off) && off <= 0) return 2; if (off === 2) return 2; if (off === 1) return 1; if (off >= 3) return 1; return 0; }
  else { if (isOdd(off) && off <= -1) return 2; if (off === 1) return 1; return 0; }
}
function PM(s, R) {
  const M = q(s + 1);
  if (R % 2 === 1 && R <= M) return 2;
  if (R % 2 === 0 && R <= M) return 0;
  return s % 2;
}
function sum(X) { return X.reduce((a, b) => a + b, 0); }
function minT(X) { return X[X.length - 1]; }
function capOf(s, z, n) { return s + z + n - 2; }
// has-1 non-all-ones partitions of s with >= 2 tokens
function partitionsHas1(s) {
  const out = [];
  function rec(rem, maxP, cur) {
    if (rem === 0) { if (cur.length >= 2 && cur.includes(1) && !cur.every(t => t === 1)) out.push(cur.slice()); return; }
    for (let p = Math.min(rem, maxP); p >= 1; p--) { cur.push(p); rec(rem - p, p, cur); cur.pop(); }
  }
  rec(s, s, []); return out;
}
// 1-free partitions of s with >= 2 tokens
function partitions1free(s) {
  const out = [];
  function rec(rem, maxP, cur) {
    if (rem === 0) { if (cur.length >= 2 && cur.every(t => t >= 2)) out.push(cur.slice()); return; }
    for (let p = Math.min(rem, maxP); p >= 2; p--) { cur.push(p); rec(rem - p, p, cur); cur.pop(); }
  }
  rec(s, s, []); return out;
}
const audit = { meta: {}, B0: {}, B1: {}, B2: {}, B3: {}, B4: {}, B5: {}, B6: {}, B7: {}, TAMPER: {} };
let FAIL = false;
function assert(name, cond, detail) {
  if (!cond) { FAIL = true; console.error('FAIL: ' + name + ' ' + (detail || '')); }
}

// ------------------------------------------------------------ B0: crosses
{
  const { H } = freshEngine();
  let pts = 0, bad = 0;
  for (let x = 1; x <= 12; x++) for (let z = 0; z <= 14; z++) for (let R = 0; R <= 40; R++) { pts++; if (H(R, [x], z) !== v(x, z, R)) bad++; }
  audit.B0.singleVsV = { pts, bad };
  pts = 0; bad = 0;
  for (let k = 1; k <= 14; k++) { const X = Array(k).fill(1); for (let z = 0; z <= k; z++) for (let R = 0; R <= 60; R++) { pts++; if (H(R, X, z) !== CF(k, z, R)) bad++; } }
  audit.B0.allOnesVsCF = { pts, bad };
  pts = 0; bad = 0;
  for (let x = 2; x <= 40; x++) { const z = x, c = capOf(x + 1, z, 2) + 30; for (let R = 0; R <= c; R++) { pts++; if (H(R, [x, 1], z) !== lad1_0(z, x, R)) bad++; } }
  audit.B0.lad1_0VsEngine = { pts, bad, note: 'x=2..40, z=x (row d=0), R<=cap+30' };
  pts = 0; bad = 0;
  for (let x = 3; x <= 40; x++) { const z = x - 1, c = capOf(x + 1, z, 2) + 30; for (let R = 0; R <= c; R++) { pts++; if (H(R, [x, 1], z) !== lad1_1(z, x, R)) bad++; } }
  audit.B0.lad1_1VsEngine = { pts, bad, note: 'x=3..40, z=x-1 (row d=1), R<=cap+30' };
  assert('B0', audit.B0.singleVsV.bad === 0 && audit.B0.allOnesVsCF.bad === 0 && audit.B0.lad1_0VsEngine.bad === 0 && audit.B0.lad1_1VsEngine.bad === 0);
}

// ------------------------------------- B1: BAND-M1, row z=s-2, s=4..18
{
  const { H } = freshEngine();
  let fams = 0, trivial = 0, nontriv = 0, pts = 0, badE = 0, badL = 0;
  const badList = [];
  for (let s = 4; s <= 18; s++) for (const X of partitionsHas1(s)) {
    fams++;
    const n = X.length, z = s - 2, Y = [s - 1, 1], cap = capOf(s, z, n);
    if (n === 2) trivial++; else nontriv++;
    for (let R = 0; R <= cap; R++) {
      pts++;
      const hx = H(R, X, z);
      if (hx !== H(R, Y, z)) { badE++; if (badList.length < 10) badList.push({ X, s, z, R }); }
      if (hx !== lad1_1(z, s - 1, R)) badL++;
    }
  }
  audit.B1.bandM1RowSminus2 = {
    fams, trivial2tok: trivial, nontriv3plus: nontriv, pts, badVsY: badE, badVsLad1_1: badL, badList,
    note: 'has-1 non-all-ones, row z=s-2, X vs Y=(s-1,1) and vs lad1_1(s-2,s-1,R); complete per X (R<=s+z+n-2, K1312 T-CSUM; B6 spots beyond)'
  };
  assert('B1', badE === 0 && badL === 0);
}

// ----------------------- B2: all-ones single-deviation law at row z=k-2
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, badDev = 0, badCF = 0, badLad = 0, late = 0;
  const badList = [];
  for (let k = 3; k <= 40; k++) {
    fams++;
    const s = k, X = Array(k).fill(1), z = k - 2, Y = [k - 1, 1], n = k;
    const cap = capOf(s, z, n), window = cap + 20;
    const predR = isOdd(k) ? k + 1 : k + 3;
    const predHX = isOdd(k) ? 0 : 2, predHY = isOdd(k) ? 1 : 0;
    let count = 0;
    for (let R = 0; R <= window; R++) {
      pts++;
      const hx = H(R, X, z), hy = H(R, Y, z);
      if (hx !== CF(k, z, R)) badCF++;
      if (hy !== lad1_1(z, k - 1, R)) badLad++;
      if (hx !== hy) {
        count++;
        if (R > cap) late++;
        if (R !== predR || hx !== predHX || hy !== predHY) { badDev++; if (badList.length < 10) badList.push({ k, R, hx, hy, predR, predHX, predHY }); }
      }
    }
    if (count !== 1) { badDev++; if (badList.length < 10) badList.push({ k, count }); }
  }
  audit.B2.allOnesSingleDeviation = {
    fams, pts, badDev, badCFcross: badCF, badLadCross: badLad, lateBeyondCap: late, badList,
    law: 'k>=3: exactly one deviation at row z=k-2: k odd -> R=k+1 (0/1); k even -> R=k+3 (2/0); k=2 trivial (X=Y)',
    note: 'PROVED by zone comparison K3509 CF vs K3502 body_1 lad1_1 (report.md); this is the machine guard, k=3..40, window cap+20'
  };
  assert('B2', badDev === 0 && badCF === 0 && badLad === 0 && late === 0);
}

// ------------------------------------- B3: row z=s-1, has-1, s=4..18
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, badE = 0, badL = 0;
  const badList = [];
  for (let s = 4; s <= 18; s++) for (const X of partitionsHas1(s)) {
    fams++;
    const n = X.length, z = s - 1, Y = [s - 1, 1], cap = capOf(s, z, n);
    for (let R = 0; R <= cap; R++) {
      pts++;
      const hx = H(R, X, z);
      if (hx !== H(R, Y, z)) { badE++; if (badList.length < 10) badList.push({ X, s, z, R }); }
      if (hx !== lad1_0(z, s - 1, R)) badL++;
    }
  }
  audit.B3.rowSminus1 = {
    fams, pts, badVsY: badE, badVsLad1_0: badL, badList,
    note: 'has-1 non-all-ones, row z=s-1 vs (s-1,1) and lad1_0; s<=14 = K3512 observation; here complete s=4..18 and identified with the PROVED body_1 d=0 row'
  };
  assert('B3', badE === 0 && badL === 0);
}

// ------------------- B4: 1-free row z=s-2, s=15..18 (direct; K3512 did s<=14)
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, bad = 0;
  const badList = [];
  for (let s = 15; s <= 18; s++) for (const X of partitions1free(s)) {
    fams++;
    const m = minT(X), n = X.length, z = s - 2, Y = [s - m, m], cap = capOf(s, z, n);
    for (let R = 0; R <= cap; R++) { pts++; if (H(R, X, z) !== H(R, Y, z)) { bad++; if (badList.length < 10) badList.push({ X, s, z, R }); } }
  }
  audit.B4.oneFreeRowSminus2 = {
    fams, pts, bad, badList,
    note: '1-free row z=s-2 vs (s-m,m), s=15..18 direct (K3512 E3b covered s<=14; K3513 zstar scan implies this for mixed families - independent direct check)'
  };
  assert('B4', bad === 0);
}

// --------------- B5: has-1 Z0 classification (full-fiber scan, s=4..18)
{
  const { H } = freshEngine();
  let fams = 0, pts = 0;
  const full = [];
  for (let s = 4; s <= 18; s++) for (const X of partitionsHas1(s)) {
    const n = X.length; if (n < 3) continue; // 2-token (s-1,1) is trivially identical
    fams++;
    let ok = true, firstFail = null;
    for (let z = 0; z <= s && ok; z++) {
      const cap = capOf(s, z, n);
      for (let R = 0; R <= cap; R++) {
        pts++;
        if (H(R, X, z) !== H(R, [s - 1, 1], z)) { ok = false; firstFail = z; break; }
      }
    }
    if (ok) full.push({ X, s });
    else if (firstFail > s - 3) { /* fails only below s-3: impossible per B1; recorded via assert */ }
  }
  const expected = [{ X: [2, 1, 1], s: 4 }, { X: [2, 2, 1], s: 5 }];
  const same = full.length === expected.length && full.every((f, i) => f.X.join(',') === expected[i].X.join(',') && f.s === expected[i].s);
  audit.B5.has1Z0classification = {
    fams3plus: fams, pts, fullFiberFamilies: full, expected, match: same,
    note: 'has-1 non-all-ones n>=3, s=4..18 complete: full-fiber collapse to (s-1,1) (ALL rows z=0..s) exactly for (2,1,1)@4 and (2,2,1)@5. Complement of K3513 Z0-CLASSIFICATION (1-free: 8 Z0-forms)'
  };
  assert('B5', same);
}

// ------------------------------- B6: extended-cap spot (row s-2, n>=3)
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, late = 0;
  for (let s = 4; s <= 16; s++) for (const X of partitionsHas1(s)) {
    const n = X.length; if (n < 3) continue;
    fams++;
    const z = s - 2, cap = capOf(s, z, n);
    for (let R = 0; R <= cap + 40; R++) { pts++; if (H(R, X, z) !== H(R, [s - 1, 1], z) && R > cap) late++; }
  }
  audit.B6.extendedCapSpot = { fams, pts, lateBeyondCap: late, note: 'row s-2, s=4..16 n>=3, R<=cap+40: no deviations beyond the completeness cap' };
  assert('B6', late === 0);
}

// ------------------- B7: has-1 non-all-ones row s = PM exactly (K=0)
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, bad = 0;
  const badList = [];
  for (let s = 4; s <= 18; s++) for (const X of partitionsHas1(s)) {
    fams++;
    const n = X.length, z = s, cap = capOf(s, z, n);
    for (let R = 0; R <= cap; R++) { pts++; if (H(R, X, z) !== PM(s, R)) { bad++; if (badList.length < 10) badList.push({ X, s, R, h: H(R, X, z), pm: PM(s, R) }); } }
  }
  audit.B7.rowSisPMexact = {
    fams, pts, bad, badList,
    note: 'has-1 non-all-ones row z=s equals PM(s,R) EXACTLY (K=floor((m+s%2-1)/2)=0 at m=1: no far-2s). Machine s=4..18 complete; hand side: L1(s)+far-zone proved for lad1_0 (report.md) => ALL s conditional on row s-1 collapse + K3511 Thms N/F/G + MERGE-GENERAL at s-1'
  };
  assert('B7', bad === 0);
}

// ------------------------------------------------------------ TAMPER
{
  const { H } = freshEngine();
  // T1: pretend all-ones also collapse at row s-2 (k=4..18) -> must see deviations
  let seen = 0;
  for (let k = 4; k <= 18; k++) {
    const s = k, X = Array(k).fill(1), z = k - 2, n = k, cap = capOf(s, z, n);
    for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, [s - 1, 1], z)) seen++;
  }
  audit.TAMPER.T1_allOnesCollapse = { deviationsSeen: seen, detected: seen > 0 };
  assert('T1', seen > 0);
  // T2: wrong predicted deviation position (k+2 odd / k+4 even): the two
  // sides must AGREE at the wrong position (no deviation there), refuting
  // the wrong law. Detected = agreement at every checked wrong position.
  let checked = 0, agree = 0;
  for (let k = 3; k <= 20; k++) {
    const s = k, X = Array(k).fill(1), z = k - 2, n = k, cap = capOf(s, z, n);
    const wrongR = isOdd(k) ? k + 2 : k + 4;
    if (wrongR <= cap) { checked++; const hx = H(wrongR, X, z), hy = H(wrongR, [k - 1, 1], z); if (hx === hy) agree++; }
  }
  audit.TAMPER.T2_wrongPosition = { checked, agreeAtWrongR: agree, detected: agree === checked && checked >= 15 };
  assert('T2', agree === checked && checked >= 15);
  // T3: buggy lad1_1 (JS negative modulo, off%2===1) -> must mismatch engine
  function lad1_1bug(z, x, R) {
    const zp = z % 2, off = R - z;
    if (zp === 1) { if (off % 2 === 0 && off <= 0) return 2; if (off === 2) return 2; if (off === 1) return 1; if (off >= 3) return 1; return 0; }
    else { if (off % 2 === 1 && off <= -1) return 2; if (off === 1) return 1; return 0; }
  }
  let bad3 = 0;
  for (let x = 3; x <= 40; x++) { const z = x - 1, c = capOf(x + 1, z, 2); for (let R = 0; R <= c; R++) if (H(R, [x, 1], z) !== lad1_1bug(z, x, R)) bad3++; }
  audit.TAMPER.T3_buggyLad = { mismatches: bad3, detected: bad3 > 0 };
  assert('T3', bad3 > 0);
  // T4: pretend ALL has-1 n>=3 collapse at row s-3 (s=4..12) -> must fail
  let bad4 = 0;
  for (let s = 4; s <= 12; s++) for (const X of partitionsHas1(s)) {
    const n = X.length; if (n < 3) continue;
    const z = s - 3, cap = capOf(s, z, n);
    for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, [s - 1, 1], z)) { bad4++; break; }
  }
  audit.TAMPER.T4_allCollapseAtSminus3 = { familiesFailing: bad4, detected: bad4 > 0 };
  assert('T4', bad4 > 0);
}

// ------------------------------------------------------------ audit
audit.meta = {
  kit: 'K3514 band-m1-has1 (0445z fast lane)',
  date: '2026-12-27',
  engine: 'published engine.js (K3512/K3513 kits, git blob 563e361f...)',
  cf: 'K3509 all-ones CF (published cf.js, git blob 1e15a6bd...)',
  ladderRows: 'lad1_0/lad1_1 transcribed from the K3503 Theorem 8 report (proved); cross vs engine in B0',
  completeness: 'per X: R<=s+z+n-2 (K1312 T-CSUM); B6 spots cap+40',
  verdict: FAIL ? 'FAIL' : 'ALL-PASS'
};
const fs = require('fs');
fs.writeFileSync(__dirname + '/output/audit.json', JSON.stringify(audit, null, 1));
console.log(FAIL ? 'VERdict: FAIL' : 'VERdict: ALL-PASS');
let totalPts = 0;
for (const k of ['B0', 'B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7']) {
  const sec = audit[k];
  for (const kk of Object.keys(sec)) if (sec[kk] && typeof sec[kk].pts === 'number') totalPts += sec[kk].pts;
}
console.log('total pts (B0..B7): ' + totalPts);
if (FAIL) process.exit(1);
