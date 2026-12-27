'use strict';
// ============================================================================
// verify.js — PRE-MERGE COLLAPSE verifier (second kit, 0445z fast lane).
//
// Setting: H(R;X;z), kappa=1, X = multiset of tokens >= 1 (sorted desc),
// moves A (x>=2 -> x-1), B (1 -> remove, z+1), C (z>=1 -> z-1, XOR 1).
// m = min(X), s = sum(X), Y(X) := (s-m, m)  [the "collapsed" 2-token family;
// valid since n>=2 and all tokens >= m give s-m >= m].
//
// Claims:
//  PM-COLLAPSE (row z=s, conjecture; complete per X here):
//      H(R;X;s) = H(R;(s-m,m);s)  for ALL R.
//      Verified for every partition of every s<=18 (1-free and has-1),
//      plus structured extras (E5). The comparison R<=2s+n-2 is COMPLETE per X
//      because the K1312 T-CSUM tail gives both sides s mod 2 beyond.
//  FAR-2 COUNT RULE (2-token; PROVED by extraction from the K3502 proved
//      bodies — E1 is the machine guard of that extraction):
//      row z=s of (x,y), y<=x, equals PM(s,R) plus far-2s exactly at
//      R = M+2k, k=1..c, M=q(s+1), c = floor((y-1)/2) + [y even and x odd].
//  GENERAL FAR-2 COUNT (conjecture via PM-COLLAPSE; complete per X here):
//      1-free X: c(X) = floor((m-1)/2) + [m even and s odd], block k=1..c.
//  BAND (1-free only; complete per row here):
//      PM-COLLAPSE also holds at rows z=s-1 and z=s-2 (s<=14 here).
//      has-1 FAILS at row s-1 (recorded: exactly the all-ones families).
//  ALL-ONES DEVIATION LEMMA (hand, PROVED from K3509 CF + K3502 body; E3b guards it):
//      for every odd k>=3, H(k+2;(1^k);k-1)=2 (CF far-2: z=k-1 even, j=(k-1)/2,
//      far=2k-2j+1=k+2) and H(k+2;(k-1,1);k-1)=1 (K3502 y=1 body: d=0, off=3
//      -> P region). The has-1 row s-1 refutation sits exactly at R=s+2
//      (NOT R=2s-3; that earlier reading coincides only at k=5 - ERRATUM).
//  REDUCTION (hand, proved; E6 is direct evidence):
//      row_s(X)=row_s(Y) => row_{s+1}(X)=row_{s+1}(Y) => ... all rows >= s+1,
//      because for z>=s+1 every A-child is v(s-1,z,R-1) and every B-child is
//      v(s-1,z+1,R-1) (merge of sum s-1), identical for X and Y; rows >= s+1
//      of Y are v(s,z,R) (2-token merge, PROVED K3502/K3503).
//      Hence MERGE-GENERAL (K3510, universal) <= PM-COLLAPSE (single conjecture).
//
// Engines: the published engine.js (git blob 563e361f..., Map memo) for
// general multisets, cross-checked in E0 against v (K0832), CF (K3509) and
// Hraw; and a typed-array 2-token engine (the published cand25-kit
// makeEngine pattern) for the wide 2-token grids E1/T4, cross-checked against
// the published engine in E1a. One engine instance per section (memo shared
// within a section, released between sections). Fail-closed; deterministic
// (no randomness, fixed iteration order).
// ============================================================================
const { v, q } = require('./vtoken.js');
const { CF } = require('./cf.js');
function freshEngine() {
  for (const k of Object.keys(require.cache)) if (k.endsWith('engine.js')) delete require.cache[k];
  // also purge module.children: Node keeps loaded child modules referenced there,
  // which would retain the old engine's memo Map past the cache deletion
  for (let i = module.children.length - 1; i >= 0; i--) if (module.children[i].filename.endsWith('engine.js')) module.children.splice(i, 1);
  const e = require('./engine.js');
  if (typeof global !== 'undefined' && typeof global.gc === 'function') global.gc();
  return e;
}

function PM(s, R) {
  const M = q(s + 1);
  if (R % 2 === 1 && R <= M) return 2;
  if (R % 2 === 0 && R <= M) return 0;
  return s % 2;
}
function sum(X) { return X.reduce((a, b) => a + b, 0); }
function minT(X) { return X[X.length - 1]; } // sorted desc
function collapsed(X) { const s = sum(X); return [s - minT(X), minT(X)]; }
function c2tok(x, y) { return Math.floor((y - 1) / 2) + ((y % 2 === 0 && x % 2 === 1) ? 1 : 0); }
function cGen(X) { const s = sum(X), m = minT(X); return Math.floor((m - 1) / 2) + ((m % 2 === 0 && s % 2 === 1) ? 1 : 0); }
// predicted pre-merge row: PM + far-2 block k=1..c
function rowPred(c, s, R) {
  const M = q(s + 1);
  if (R > M && ((R - M) % 2 === 0) && (R - M) / 2 >= 1 && (R - M) / 2 <= c) return 2;
  return PM(s, R);
}
function partitions(s) {
  const out = [];
  function rec(rem, maxP, cur) {
    if (rem === 0) { if (cur.length >= 2) out.push(cur.slice()); return; }
    for (let p = Math.min(rem, maxP); p >= 1; p--) { cur.push(p); rec(rem - p, p, cur); cur.pop(); }
  }
  rec(s, s, []); return out;
}
// typed-array 2-token engine (published cand25-kit makeEngine pattern):
// state (a>=b>=0 tokens, z>=0, R>=0); A: a-1 (a>=2) / b-1 (b>=2);
// B: b==1 -> remove, z+1; b==0: a==1 -> (0,0,z+1); C: z-1 XOR 1.
function makeEngine2tok(AS, BS, ZS, RS) {
  const memo = new Int8Array(AS * BS * ZS * RS).fill(-1);
  const key = (a, b, z, R) => ((a * BS + b) * ZS + z) * RS + R;
  function H2(a, b, z, R) {
    if (a < b) { const t = a; a = b; b = t; }
    const k = key(a, b, z, R);
    const m = memo[k];
    if (m >= 0) return m;
    let val = 0;
    if (R >= 1) {
      const s0 = [false, false, false, false, false];
      if (b === 0) {
        if (a === 0) { if (z >= 1) s0[1 ^ H2(0, 0, z - 1, R - 1)] = true; }
        else if (a > 1) { s0[H2(a - 1, 0, z, R - 1)] = true; if (z >= 1) s0[1 ^ H2(a, 0, z - 1, R - 1)] = true; }
        else { s0[H2(0, 0, z + 1, R - 1)] = true; if (z >= 1) s0[1 ^ H2(1, 0, z - 1, R - 1)] = true; }
      } else {
        if (a > 1) s0[H2(a - 1, b, z, R - 1)] = true; else s0[H2(b, 0, z + 1, R - 1)] = true;
        if (b > 1) s0[H2(a, b - 1, z, R - 1)] = true; else s0[H2(a, 0, z + 1, R - 1)] = true;
        if (z >= 1) s0[1 ^ H2(a, b, z - 1, R - 1)] = true;
      }
      while (s0[val]) val++;
    }
    memo[k] = val;
    return val;
  }
  return H2;
}

const audit = { meta: {}, E0: {}, E1: {}, E2: {}, E3: {}, E3b: {}, E4: {}, E5: {}, E6: {}, E7: {}, TAMPER: {} };
let FAIL = false;
function assert(name, cond, detail) {
  if (!cond) { FAIL = true; console.error('FAIL: ' + name + ' ' + (detail || '')); }
}

// ---------------------------------------------------------------- E0: engine cross-checks (published Map engine)
{
  const { H, Hraw } = freshEngine();
  let pts = 0, bad = 0;
  for (let x = 1; x <= 24; x++) for (let z = 0; z <= 30; z++) for (let R = 0; R <= 90; R++) {
    pts++; if (H(R, [x], z) !== v(x, z, R)) bad++;
  }
  audit.E0.singleVsV = { pts, bad };
  pts = 0; bad = 0;
  for (let k = 1; k <= 16; k++) {
    const X = Array(k).fill(1);
    for (let z = 0; z <= 30; z++) for (let R = 0; R <= 90; R++) { pts++; if (H(R, X, z) !== CF(k, z, R)) bad++; }
  }
  audit.E0.allOnesVsCF = { pts, bad };
  pts = 0; bad = 0;
  for (let s = 2; s <= 7; s++) for (const X of partitions(s)) {
    for (let z = 0; z <= s + 2; z++) for (let R = 0; R <= 30; R++) { pts++; if (H(R, X, z) !== Hraw(R, X, z)) bad++; }
  }
  audit.E0.HvsHrawMixed = { pts, bad };
  assert('E0', audit.E0.singleVsV.bad === 0 && audit.E0.allOnesVsCF.bad === 0 && audit.E0.HvsHrawMixed.bad === 0);
}

// ---------------------------------------------------------------- E1: 2-token far-2 count rule (machine guard of the K3502 extraction)
{
  // E1a: typed engine vs published engine on a box (justifies the swap)
  const { H } = freshEngine();
  {
    const H2 = makeEngine2tok(21, 11, 40, 60);
    let pts = 0, bad = 0;
    for (let y = 1; y <= 10; y++) for (let x = y; x <= 20; x++) for (let z = 0; z <= 30; z++) {
      const cap = x + y + z + 8;
      for (let R = 0; R <= Math.min(cap, 59); R++) { pts++; if (H(R, [x, y], z) !== H2(x, y, z, R)) bad++; }
    }
    audit.E1.crossVsPublished = { pts, bad, note: 'typed-array 2-token engine vs the published Map engine, y<=10 x<=20 z<=30 (R capped by dims)' };
    assert('E1a cross', bad === 0);
  }
  // E1b: the count rule itself, wide grid, complete per family
  {
    const YMAX = 16, XMAX = 44, SMAX = YMAX + XMAX; // s <= 60
    const ZS = 2 * SMAX + 2, RS = 2 * SMAX + 2; // z' <= 2s, R' <= 2s (B-moves bounded by total decrements)
    const H2 = makeEngine2tok(XMAX + 1, YMAX + 1, ZS, RS);
    let fams = 0, pts = 0, bad = 0, maxC = 0; const badList = [];
    for (let y = 2; y <= YMAX; y++) for (let x = y; x <= XMAX; x++) {
      const s = x + y, c = c2tok(x, y), cap = 2 * s; // n=2
      fams++; if (c > maxC) maxC = c;
      for (let R = 0; R <= cap; R++) {
        pts++;
        if (H2(x, y, s, R) !== rowPred(c, s, R)) { bad++; if (badList.length < 10) badList.push({ x, y, s, R, got: H2(x, y, s, R), want: rowPred(c, s, R) }); }
      }
    }
    audit.E1.countRule = { fams, pts, bad, maxC, badList, note: '2-token pre-merge row z=s vs PM+far-2 block k=1..c, c=floor((y-1)/2)+[y even & x odd]; y<=16, x<=44 (s<=60), complete per family (R<=2s; T-CSUM beyond). PROVED by extraction from the K3502 proved bodies (see report); this is the machine guard of that extraction' };
    assert('E1b two-token count rule', bad === 0);
  }
}

// ---------------------------------------------------------------- E2+E3+E4 combined scan (shared memo):
// PM-COLLAPSE row z=s (all partitions s<=18), band rows z=s-1,s-2 (1-free, s<=14),
// has-1 row z=s-1 census (s<=12), general far-2 count (1-free, s<=18).
{
  const { H } = freshEngine();
  let fams1 = 0, pts1 = 0, bad1 = 0; const badList1 = [];
  let fams2 = 0, pts2 = 0, bad2 = 0; const badList2 = [];
  let fams4 = 0, pts4 = 0, bad4 = 0, maxC4 = 0; const badList4 = [];
  const band = { 1: { fams: 0, pts: 0, bad: 0, badList: [] }, 2: { fams: 0, pts: 0, bad: 0, badList: [] } };
  let famsH = 0, ptsH = 0, badH = 0; const badListH = [];
  for (let s = 4; s <= 18; s++) for (const X of partitions(s)) {
    const n = X.length, Y = collapsed(X), cap = 2 * s + n - 2;
    const has1 = X.includes(1);
    // row z=s: collapse (E2) + far-2 count (E4, 1-free)
    if (has1) {
      fams2++;
      for (let R = 0; R <= cap; R++) { pts2++; if (H(R, X, s) !== H(R, Y, s)) { bad2++; if (badList2.length < 10) badList2.push({ X, R }); } }
    } else {
      fams1++; fams4++;
      const c = cGen(X); if (c > maxC4) maxC4 = c;
      for (let R = 0; R <= cap; R++) {
        pts1++; if (H(R, X, s) !== H(R, Y, s)) { bad1++; if (badList1.length < 10) badList1.push({ X, R }); }
        pts4++; if (H(R, X, s) !== rowPred(c, s, R)) { bad4++; if (badList4.length < 10) badList4.push({ X, R, got: H(R, X, s), want: rowPred(c, s, R) }); }
      }
      // band rows z=s-1, s-2 (6<=s<=14), complete per row
      for (const dz of [1, 2]) {
        if (s < 6 || s > 14) continue;
        const z = s - dz, bcap = s + z + n - 2;
        band[dz].fams++;
        for (let R = 0; R <= bcap; R++) { band[dz].pts++; if (H(R, X, z) !== H(R, Y, z)) { band[dz].bad++; if (band[dz].badList.length < 10) band[dz].badList.push({ X, z, R }); } }
      }
    }
    // has-1 row z=s-1 census (s<=12) — recorded, not asserted
    if (has1 && s >= 4 && s <= 12) {
      const z = s - 1, hcap = s + z + n - 2;
      famsH++;
      for (let R = 0; R <= hcap; R++) { ptsH++; if (H(R, X, z) !== H(R, Y, z)) { badH++; if (badListH.length < 12) badListH.push({ X, z, R, hx: H(R, X, z), hy: H(R, Y, z) }); } }
    }
  }
  audit.E2 = {
    oneFree: { fams: fams1, pts: pts1, bad: bad1, badList: badList1 },
    has1: { fams: fams2, pts: pts2, bad: bad2, badList: badList2 },
    note: 'PM-COLLAPSE row z=s: H(R;X;s)=H(R;(s-m,m);s), complete per X (R<=2s+n-2; both tails s mod 2 by T-CSUM), all partitions 4<=s<=18'
  };
  audit.E3 = {
    row_s_minus_1: { fams: band[1].fams, pts: band[1].pts, bad: band[1].bad, badList: band[1].badList, note: '1-free PM-COLLAPSE at row z=s-1, complete per row, all partitions 6<=s<=14' },
    row_s_minus_2: { fams: band[2].fams, pts: band[2].pts, bad: band[2].bad, badList: band[2].badList, note: '1-free PM-COLLAPSE at row z=s-2, complete per row, all partitions 6<=s<=14' },
    has1_row_s_minus_1: { fams: famsH, pts: ptsH, bad: badH, badList: badListH, allOnesPattern: badListH.length > 0 ? badListH.every(e => e.X.every(t => t === 1)) : null, note: 'has-1 row z=s-1 census (s<=12): FAILS (band is 1-free-specific); observed failures are all-ones families (1^odd) at R=s+2 (position PROVED for all odd k>=3 in E3b; the R=2s-3 reading in the first publication was an erratum coinciding only at k=5)' }
  };
  audit.E4 = { fams: fams4, pts: pts4, bad: bad4, maxC: maxC4, badList: badList4, note: 'general far-2 count: 1-free pre-merge row = PM + far-2 block k=1..c, c=floor((m-1)/2)+[m even & s odd]; complete per X (R<=2s+n-2), all 1-free partitions s<=18. 2-token instance PROVED (E1/K3502); general case follows from PM-COLLAPSE (conjecture)' };
  assert('E2 collapse', bad1 === 0 && bad2 === 0);
  assert('E3 band', band[1].bad === 0 && band[2].bad === 0);
  assert('E4 general count', bad4 === 0);
}

// ---------------------------------------------------------------- E3b: all-ones has-1 row s-1 deviation lemma (machine guard of the hand proof)
// LEMMA (hand, PROVED from proved components only):
//   for every odd k>=3:
//     H(k+2;(1^k);k-1) = 2   [K3509 CF: z=k-1 even -> j=(k-1)/2, far=2k-2j+1=k+2, R=far -> 2]
//     H(k+2;(k-1,1);k-1) = 1 [K3502 odd-y body with Y=1: d=x-z=0, off=R-z=3 -> P region -> 1]
//   hence the has-1 band refutation at row z=s-1 sits exactly at R=s+2 for the
//   all-ones family (1^s), s odd >= 3. (b) uniqueness of the deviation point and
//   even-k full equality, complete per X (R<=s+z+n-2; both tails s mod 2 by T-CSUM).
{
  const { H } = freshEngine();
  let lemmaPts = 0, lemmaBad = 0; const lemmaBadList = [];
  for (let k = 3; k <= 39; k += 2) {
    const X = Array(k).fill(1), Y = [k - 1, 1], z = k - 1, R = k + 2;
    lemmaPts += 3;
    if (H(R, X, z) !== 2) { lemmaBad++; if (lemmaBadList.length < 10) lemmaBadList.push({ k, side: 'allOnesEngine', got: H(R, X, z), want: 2 }); }
    if (H(R, Y, z) !== 1) { lemmaBad++; if (lemmaBadList.length < 10) lemmaBadList.push({ k, side: 'Yengine', got: H(R, Y, z), want: 1 }); }
    if (CF(k, z, R) !== 2) { lemmaBad++; if (lemmaBadList.length < 10) lemmaBadList.push({ k, side: 'CF', got: CF(k, z, R), want: 2 }); }
  }
  let rowFams = 0, rowPts = 0, rowBad = 0; const rowBadList = []; const devList = [];
  for (let k = 3; k <= 19; k++) {
    const X = Array(k).fill(1), Y = [k - 1, 1], z = k - 1;
    const cap = 3 * k - 3; // s+z+n-2 with s=k, z=k-1, n=k
    const devs = [];
    for (let R = 0; R <= cap; R++) { rowPts++; if (H(R, X, z) !== H(R, Y, z)) devs.push(R); }
    rowFams++;
    const want = (k % 2 === 1) ? [k + 2] : [];
    if (JSON.stringify(devs) !== JSON.stringify(want)) { rowBad++; if (rowBadList.length < 10) rowBadList.push({ k, devs, want }); }
    if (devs.length) devList.push({ k, devs });
  }
  audit.E3b = {
    lemma: { pts: lemmaPts, bad: lemmaBad, badList: lemmaBadList, note: 'odd k=3..39: H(k+2;(1^k);k-1)=2 (engine and K3509 CF agree), H(k+2;(k-1,1);k-1)=1 (engine). Both sides PROVED symbolically from K3509 CF (far-2 at R=k+2) and the K3502 y=1 body (d=0, off=3 -> P); this battery is the machine guard of that hand proof' },
    rowUniqueness: { fams: rowFams, pts: rowPts, bad: rowBad, badList: rowBadList, devList, note: 'full row z=k-1, (1^k) vs (k-1,1), complete per X (R<=3k-3, T-CSUM tails): odd k -> exactly one deviation, at R=k+2 (h=2 vs 1); even k -> zero deviations. Uniqueness machine-verified k<=19; the position itself is PROVED for all odd k>=3' },
  };
  assert('E3b lemma', lemmaBad === 0);
  assert('E3b row uniqueness', rowBad === 0);
}

// ---------------------------------------------------------------- E5: structured extras (collapse + far-2 count, complete per X)
{
  const famsList = [];
  for (let a = 1; a <= 14; a++) for (let x = 2; x <= 12; x++) famsList.push([x].concat(Array(a).fill(1))); // (1^a,x) s<=26, desc
  for (let n = 2; n <= 12; n++) famsList.push(Array(n).fill(2)); // (2^n) s<=24
  for (let a = 1; a <= 4; a++) for (let x = 3; x <= 10; x++) famsList.push([x].concat(Array(a).fill(2))); // (2^a,x) s<=18, desc
  for (let a = 1; a <= 3; a++) for (let x = 4; x <= 7; x++) famsList.push([x].concat(Array(a).fill(3))); // (3^a,x) s<=16, desc
  for (let w = 3; w <= 4; w++) for (let a = 2; a <= 3; a++) famsList.push(Array(a).fill(w)); // (w^a) s<=12
  let fams = 0, ptsC = 0, badC = 0, ptsF = 0, badF = 0; const badList = [];
  for (const X of famsList) {
    const { H } = freshEngine();
    const s = sum(X), n = X.length, Y = collapsed(X), cap = 2 * s + n - 2;
    fams++;
    for (let R = 0; R <= cap; R++) {
      ptsC++; if (H(R, X, s) !== H(R, Y, s)) { badC++; if (badList.length < 10) badList.push({ X, R, kind: 'COL' }); }
      if (!X.includes(1)) {
        ptsF++;
        const c = cGen(X);
        if (H(R, X, s) !== rowPred(c, s, R)) { badF++; if (badList.length < 10) badList.push({ X, R, kind: 'FAR' }); }
      }
    }
  }
  audit.E5 = { fams, ptsCollapse: ptsC, badCollapse: badC, ptsFar: ptsF, badFar: badF, badList, note: 'structured extras beyond the s<=18 partition scan: (1^a,x) a<=14 x<=12 (s<=26), (2^n) n<=12 (s<=24), (2^a,x) a<=4 x<=10 (s<=18), (3^a,x) a<=3 x<=7 (s<=16), (w^a) w<=4 a<=3 (s<=12); PM-COLLAPSE row s (all) + far-2 count (1-free), complete per X' };
  assert('E5 extras', badC === 0 && badF === 0);
}

// ---------------------------------------------------------------- E6: reduction evidence (rows s+1, s+2 equality + child-value premises)
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, bad = 0; const badList = [];
  for (let s = 3; s <= 14; s++) for (const X of partitions(s)) {
    const n = X.length, Y = collapsed(X);
    fams++;
    for (const dz of [1, 2]) {
      const z = s + dz, cap = s + z + n - 2;
      for (let R = 0; R <= cap; R++) { pts++; if (H(R, X, z) !== H(R, Y, z)) { bad++; if (badList.length < 10) badList.push({ X, z, R }); } }
    }
  }
  audit.E6.rowsAbove = { fams, pts, bad, badList, note: 'rows z=s+1,s+2: H(R;X;z)=H(R;Y;z) — direct evidence of the hand reduction step (given row s equality, all rows above agree because A/B-children are merge values of sum s-1, identical for X and Y; rows of Y are v by the PROVED 2-token merge)' };
  assert('E6 rows above', bad === 0);
  // child-value premises of the reduction, directly enumerated (s<=12)
  const norm = (X) => X.slice().sort((a, b) => b - a);
  let pf = 0, pp = 0, bb = 0; const badList2 = [];
  for (let s = 3; s <= 12; s++) for (const X of partitions(s)) {
    const n = X.length; pf++;
    for (const dz of [1, 2]) {
      const z = s + dz, cap = s + z + n - 2;
      for (let R = 1; R <= cap; R++) {
        const seen = new Set();
        for (let i = 0; i < X.length; i++) {
          const x = X[i]; if (seen.has(x)) continue; seen.add(x);
          pp++;
          if (x >= 2) {
            const Yc = norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)));
            if (H(R - 1, Yc, z) !== v(s - 1, z, R - 1)) { bb++; if (badList2.length < 10) badList2.push({ X, z, R, kind: 'A', x }); }
          } else {
            const Yc = norm(X.slice(0, i).concat(X.slice(i + 1)));
            if (H(R - 1, Yc, z + 1) !== v(s - 1, z + 1, R - 1)) { bb++; if (badList2.length < 10) badList2.push({ X, z, R, kind: 'B' }); }
          }
        }
      }
    }
  }
  audit.E6.childPremises = { fams: pf, pts: pp, bad: bb, badList: badList2, note: 'direct enumeration of the reduction premises (s<=12, rows z=s+1..s+2): every A-child = v(s-1,z,R-1), every B-child = v(s-1,z+1,R-1) — merge of sum s-1 (K3510 scope)' };
  assert('E6 child premises', bb === 0);
}

// ---------------------------------------------------------------- E7: zstar census (1-free, s<=12): collapse band lower edge, searched z=s..0
{
  const { H } = freshEngine();
  const zstar = {};
  let fams = 0;
  for (let s = 6; s <= 12; s++) for (const X of partitions(s)) {
    if (X.includes(1)) continue;
    const n = X.length, Y = collapsed(X);
    fams++;
    let zst = s;
    for (let z = s; z >= 0; z--) {
      const cap = s + z + n - 2;
      let ok = true;
      for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, Y, z)) { ok = false; break; }
      if (ok) { zst = z; } else { break; }
    }
    zstar[JSON.stringify(X)] = zst;
  }
  const dist = {};
  for (const X of Object.keys(zstar)) {
    const d = sum(JSON.parse(X)) - zstar[X];
    dist[d] = (dist[d] || 0) + 1;
  }
  audit.E7 = { fams, zstar, distSMinusZstar: dist, note: 'zstar(X) = smallest z such that PM-COLLAPSE holds on the whole band [zstar, s] (scanned down from s to the first failing row; complete per row), 1-free partitions 6<=s<=12. dist = s - zstar = (band length - 1). 2-token families have Y=X, so collapse holds trivially down to z=0 (dist = s); small dist for a 3+-token family marks a genuine band edge. This census maps where the 2-token body still governs a general multiset' };
}

// ---------------------------------------------------------------- TAMPER battery (fail-closed)
{
  const t = {};
  // T1: collapse with the SECOND-smallest token instead of min must flag
  {
    const { H } = freshEngine();
    let viol = 0;
    for (let s = 6; s <= 14; s++) for (const X of partitions(s)) {
      if (X.includes(1) || X.length < 3) continue;
      const n = X.length, m2 = X[X.length - 2], Yw = [s - m2, m2], cap = 2 * s + n - 2;
      for (let R = 0; R <= cap; R++) if (H(R, X, s) !== H(R, Yw, s)) viol++;
    }
    t.T1_secondMinCollapse = viol;
  }
  // T2: general far-2 count with c+1 must flag
  {
    const { H } = freshEngine();
    let viol = 0;
    for (let s = 4; s <= 14; s++) for (const X of partitions(s)) {
      if (X.includes(1)) continue;
      const n = X.length, c = cGen(X) + 1, cap = 2 * s + n - 2;
      for (let R = 0; R <= cap; R++) if (H(R, X, s) !== rowPred(c, s, R)) viol++;
    }
    t.T2_countPlus1 = viol;
  }
  // T3: far-2 block shifted to k=2..c+1 must flag
  {
    const { H } = freshEngine();
    let viol = 0;
    for (let s = 4; s <= 14; s++) for (const X of partitions(s)) {
      if (X.includes(1)) continue;
      const n = X.length, M = q(s + 1), c = cGen(X), cap = 2 * s + n - 2;
      const shifted = (R) => { const k = (R - M) / 2; if (R > M && (R - M) % 2 === 0 && k >= 2 && k <= c + 1) return 2; return PM(s, R); };
      for (let R = 0; R <= cap; R++) if (H(R, X, s) !== shifted(R)) viol++;
    }
    t.T3_blockShift = viol;
  }
  // T4: 2-token count with the bonus on y ODD instead of y even must flag (typed engine)
  {
    const YMAX = 16, XMAX = 40, SMAX = YMAX + XMAX;
    const H2 = makeEngine2tok(XMAX + 1, YMAX + 1, 2 * SMAX + 2, 2 * SMAX + 2);
    let viol = 0;
    for (let y = 2; y <= YMAX; y++) for (let x = y; x <= XMAX; x++) {
      const s = x + y, c = Math.floor((y - 1) / 2) + ((y % 2 === 1 && x % 2 === 1) ? 1 : 0), cap = 2 * s;
      for (let R = 0; R <= cap; R++) if (H2(x, y, s, R) !== rowPred(c, s, R)) viol++;
    }
    t.T4_bonusOnOddY = viol;
  }
  audit.TAMPER = t;
  assert('TAMPER fail-closed', t.T1_secondMinCollapse > 0 && t.T2_countPlus1 > 0 && t.T3_blockShift > 0 && t.T4_bonusOnOddY > 0);
}

// ---------------------------------------------------------------- summary
audit.meta = {
  date: '2026-12-27',
  engineBlob: 'engine.js git blob 563e361faff9935ce7f96d607923a7c2905f5a5a (published all-ones kit, byte-identical); typed 2-token engine = published cand25-kit makeEngine pattern, cross-checked in E1.crossVsPublished',
  tailTheorem: 'K1312 T-CSUM (proved): H = S mod 2 for R >= s+z+n-1; makes every per-family row comparison finite-complete',
  provedBase: 'K3502 (proved): H(R;(x,y);z) = bodyFor(y)(z,x,R) for ALL y>=1, x>=y, z, R; 2-token merge rows z>=s+1 are v(s,z,R)',
  verdict: FAIL ? 'FAIL' : 'ALL-PASS',
};
const fs = require('fs');
fs.mkdirSync('output', { recursive: true });
fs.writeFileSync('output/audit.json', JSON.stringify(audit, null, 1));
console.log(FAIL ? 'FAIL' : 'ALL-PASS');
console.log('E0=' + (audit.E0.singleVsV.pts + audit.E0.allOnesVsCF.pts + audit.E0.HvsHrawMixed.pts) + ' E1=' + (audit.E1.crossVsPublished.pts + audit.E1.countRule.pts) + ' E2=' + (audit.E2.oneFree.pts + audit.E2.has1.pts) + ' E3=' + (audit.E3.row_s_minus_1.pts + audit.E3.row_s_minus_2.pts + audit.E3.has1_row_s_minus_1.pts) + ' E3b=' + (audit.E3b.lemma.pts + audit.E3b.rowUniqueness.pts) + ' E4=' + audit.E4.pts + ' E5=' + (audit.E5.ptsCollapse + audit.E5.ptsFar) + ' E6=' + (audit.E6.rowsAbove.pts + audit.E6.childPremises.pts) + ' E7fams=' + audit.E7.fams);
if (FAIL) process.exit(1);
