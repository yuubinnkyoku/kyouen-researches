'use strict';
// ============================================================================
// verify.js — MERGE-GENERAL verifier for the general-multiset residual game.
//
// Setting: H(R; X; z), kappa=1, X = multiset of tokens >= 1 (sorted desc),
// moves A (x>=2 -> x-1), B (1 -> remove, z+1), C (z>=1 -> z-1, XOR 1).
//
// Claims verified (all finite-complete per family via the published K1312
// T-CSUM tail theorem: H = s mod 2 for R >= s+z+n-1, n=|X|, s=sum(X)):
//
//  MERGE-GENERAL  : for |X|>=2, z >= s+1  ==>  H(R;X;z) = v(s,z,R)  (all R).
//                   Rows z=s+1..s+3 verified COMPLETELY per X (R <= s+z+n-2);
//                   rows z >= s+2 follow from row z-1 by hand Lemma T.
//  PM-EXACT-IF-1  : if 1 in X, the pre-merge row z=s equals PM(s,R)
//                   (verified completely per X: R <= 2s+n-2).
//  FAR-2 FORM     : if 1 not in X, the pre-merge row equals PM plus extra 2s
//                   at R = M+2k (k>=1), M=q(s+1); no other deviations
//                   (verified completely per X: R <= 2s+n-2).
//  CONSTRAINTS    : the explicit weak constraints (E1-E3)/(O1-O4) on the
//                   pre-merge row (the hand Theorem A premise) hold.
//  SHARPNESS      : the row z=s diverges from v(s,s,.) for every tested X
//                   except (1,1) (recorded).
//
// Engine: the published engine.js (byte-identical to git blob 563e361f...),
// cross-checked here against Hraw (no empty-fiber shortcut), the published
// all-ones CF (K3509) and the published single-token v (K0832).
// ============================================================================
const { H, Hraw } = require('./engine.js');
const { v, q } = require('./vtoken.js');
const { CF } = require('./cf.js');

function PM(s, R) {
  const M = q(s + 1);
  if (R % 2 === 1 && R <= M) return 2;
  if (R % 2 === 0 && R <= M) return 0;
  return s % 2;
}
function sum(X) { return X.reduce((a, b) => a + b, 0); }
function partitions(s) {
  const out = [];
  function rec(rem, maxP, cur) {
    if (rem === 0) { if (cur.length >= 2) out.push(cur.slice()); return; }
    for (let p = Math.min(rem, maxP); p >= 1; p--) { cur.push(p); rec(rem - p, p, cur); cur.pop(); }
  }
  rec(s, s, []);
  return out;
}

const audit = { meta: {}, D0: {}, D1: {}, D2: {}, D3: {}, D4: {}, D5: {}, D6: {}, TAMPER: {} };
let FAIL = false;
function assert(name, cond, detail) {
  if (!cond) { FAIL = true; console.error('FAIL: ' + name + ' ' + (detail || '')); }
}

// ---------------------------------------------------------------- D0: engine cross-checks
{
  let pts = 0, bad = 0;
  for (let x = 1; x <= 30; x++) for (let z = 0; z <= 40; z++) for (let R = 0; R <= 120; R++) {
    pts++; if (H(R, [x], z) !== v(x, z, R)) bad++;
  }
  audit.D0.singleVsV = { pts, bad };
  pts = 0; bad = 0;
  for (let k = 1; k <= 20; k++) {
    const X = Array(k).fill(1);
    for (let z = 0; z <= 40; z++) for (let R = 0; R <= 120; R++) {
      pts++; if (H(R, X, z) !== CF(k, z, R)) bad++;
    }
  }
  audit.D0.allOnesVsCF = { pts, bad };
  // H vs Hraw (no empty-fiber shortcut) on mixed families, small box
  pts = 0; bad = 0;
  for (let s = 2; s <= 7; s++) for (const X of partitions(s)) {
    for (let z = 0; z <= s + 2; z++) for (let R = 0; R <= 30; R++) {
      pts++; if (H(R, X, z) !== Hraw(R, X, z)) bad++;
    }
  }
  audit.D0.HvsHrawMixed = { pts, bad };
  assert('D0', audit.D0.singleVsV.bad === 0 && audit.D0.allOnesVsCF.bad === 0 && audit.D0.HvsHrawMixed.bad === 0);
}

// ---------------------------------------------------------------- D1: MERGE rows (complete per X)
{
  let fams = 0, pts = 0, bad = 0; const badList = [];
  const S0 = 18;
  for (let s = 2; s <= S0; s++) for (const X of partitions(s)) {
    const n = X.length; fams++;
    for (let z = s + 1; z <= s + 3; z++) {
      const cap = s + z + n - 2; // T-CSUM covers R >= s+z+n-1
      for (let R = 0; R <= cap; R++) {
        pts++;
        if (H(R, X, z) !== v(s, z, R)) { bad++; if (badList.length < 10) badList.push({ X, z, R }); }
      }
    }
  }
  {
    let fams = 0, pts = 0, bad = 0; const badList = [];
    for (let s = 2; s <= 12; s++) for (const X of partitions(s)) {
      const n = X.length; fams++;
      for (let z = s + 4; z <= s + 6; z++) {
        const cap = s + z + n - 2;
        for (let R = 0; R <= cap; R++) {
          pts++;
          if (H(R, X, z) !== v(s, z, R)) { bad++; if (badList.length < 10) badList.push({ X, z, R }); }
        }
      }
    }
    audit.D1b = { fams, pts, bad, badList, note: 'rows z=s+4..s+6 complete per X, s<=12 (corroborates the hand Lemma T chain beyond z=s+3)' };
    assert('D1b higher merge rows', bad === 0);
  }
  audit.D1 = { S0, fams, pts, bad, badList, note: 'rows z=s+1..s+3 complete per X (R<=s+z+n-2); tail beyond proved by K1312 T-CSUM; rows z>=s+2 also follow from row z-1 by hand Lemma T' };
  assert('D1 merge rows', bad === 0);
}

// ---------------------------------------------------------------- D2: PM-EXACT-IF-1 (complete per X)
{
  let fams = 0, pts = 0, bad = 0; const badList = [];
  for (let s = 2; s <= 18; s++) for (const X of partitions(s)) {
    if (!X.includes(1)) continue;
    const n = X.length; fams++;
    const cap = 2 * s + n - 2; // T-CSUM covers R >= 2s+n-1
    for (let R = 0; R <= cap; R++) {
      pts++;
      if (H(R, X, s) !== PM(s, R)) { bad++; if (badList.length < 10) badList.push({ X, R, got: H(R, X, s), want: PM(s, R) }); }
    }
  }
  audit.D2 = { fams, pts, bad, badList, note: 'has-1 partitions s<=18, complete per X (R<=2s+n-2)' };
  assert('D2 PM-EXACT-IF-1', bad === 0);
}

// ---------------------------------------------------------------- D3: FAR-2 form census (complete per X)
{
  let fams = 0, pts = 0, formBad = 0; const census = {}; const badList = [];
  for (let s = 2; s <= 18; s++) for (const X of partitions(s)) {
    if (X.includes(1)) continue;
    const n = X.length, M = q(s + 1), cap = 2 * s + n - 2; fams++;
    const devs = [];
    for (let R = 0; R <= cap; R++) {
      pts++;
      const h = H(R, X, s);
      if (h !== PM(s, R)) devs.push([R, h]);
    }
    if (devs.length) census[JSON.stringify(X)] = devs.map(d => d[0]);
    for (const [R, h] of devs) {
      const ok = R > M && (R - M) % 2 === 0 && h === 2 && PM(s, R) === s % 2;
      if (!ok) { formBad++; if (badList.length < 10) badList.push({ X, R, h }); }
    }
  }
  audit.D3 = { fams, pts, formBad, badList, farCount: Object.keys(census).length, maxFarPerFamily: Math.max(0, ...Object.values(census).map(a => a.length)), census, note: '1-free partitions s<=18, complete per X; deviations are exactly far-2s at R=M+2k (k>=1), M=q(s+1)' };
  assert('D3 far-2 form', formBad === 0);
}

// ---------------------------------------------------------------- D4: sharpness census
{
  let fams = 0, div = 0; const nonDiv = [];
  for (let s = 2; s <= 18; s++) for (const X of partitions(s)) {
    const n = X.length, cap = 2 * s + n - 2; fams++;
    let d = false;
    for (let R = 0; R <= cap; R++) if (H(R, X, s) !== v(s, s, R)) { d = true; break; }
    if (d) div++; else nonDiv.push(X);
  }
  audit.D4 = { fams, diverge: div, nonDiverging: nonDiv, note: 'row z=s vs v(s,s,.): divergence means the merge threshold s+1 is sharp for that X' };
  assert('D4 non-diverging set', JSON.stringify(nonDiv) === JSON.stringify([[1,1]]));
}

// ---------------------------------------------------------------- D5: explicit constraints (E1-E3)/(O1-O4)
{
  let fams = 0, pts = 0, bad = 0; const badList = [];
  for (let s = 2; s <= 18; s++) for (const X of partitions(s)) {
    const n = X.length, cap = 2 * s + n - 2; fams++;
    const h = (t) => H(t, X, s);
    const chk = (name, cond) => { if (!cond) { bad++; if (badList.length < 10) badList.push({ X, name }); } };
    if (s % 2 === 0) {
      // s even: (E1) h=0 on even t in [0,s-2]; (E2) h != 1 for ALL t (odd low via E2a, even high E2b, odd high E2c)
      for (let t = 0; t <= s - 2; t += 2) { pts++; chk('E1', h(t) === 0); }
      for (let t = 0; t <= cap; t++) { pts++; chk('E2', h(t) !== 1); }
    } else {
      for (let t = 0; t <= s - 1; t += 2) { pts++; chk('O1', h(t) === 0); }
      for (let t = 1; t <= s - 2; t += 2) { pts++; chk('O2', h(t) !== 1); }
      for (let t = s; t <= cap; t += 2) { pts++; chk('O3', h(t) !== 0); }
      for (let t = s + 1; t <= cap; t += 2) { pts++; chk('O4', h(t) !== 0); }
    }
  }
  audit.D5 = { fams, pts, bad, badList, note: 'the hand Theorem A premises on the pre-merge row: s even => h=0 on even t<=s-2 and h!=1 for ALL t; s odd => (O1) h=0 even t<=s-1, (O2) h!=1 odd t<=s-2, (O3) h!=0 odd t>=s, (O4) h!=0 even t>=s+1; ranges finite via T-CSUM (t<=2s+n-2)' };
  assert('D5 constraints', bad === 0);
}

// ---------------------------------------------------------------- D6: extra families beyond s<=18
{
  let fams = 0, pts = 0, bad = 0; const badList = [];
  function check(X) {
    const s = sum(X), n = X.length; fams++;
    const has1 = X.includes(1);
    // PM or far-2 form on the pre-merge row
    const M = q(s + 1), cap = 2 * s + n - 2;
    for (let R = 0; R <= cap; R++) {
      pts++;
      const h = H(R, X, s);
      if (has1) { if (h !== PM(s, R)) { bad++; if (badList.length < 10) badList.push({ X, R, kind: 'PM' }); } }
      else if (h !== PM(s, R)) {
        const ok = R > M && (R - M) % 2 === 0 && h === 2 && PM(s, R) === s % 2;
        if (!ok) { bad++; if (badList.length < 10) badList.push({ X, R, kind: 'FAR' }); }
      }
    }
    // merge rows z=s+1..s+3 complete
    for (let z = s + 1; z <= s + 3; z++) {
      const zcap = s + z + n - 2;
      for (let R = 0; R <= zcap; R++) {
        pts++;
        if (H(R, X, z) !== v(s, z, R)) { bad++; if (badList.length < 10) badList.push({ X, z, R, kind: 'MRG' }); }
      }
    }
  }
  const famsList = [];
  for (let a = 1; a <= 14; a++) for (let x = 2; x <= 12; x++) famsList.push(Array(a).fill(1).concat([x])); // (1^a,x), s up to 26
  for (let n = 2; n <= 12; n++) famsList.push(Array(n).fill(2)); // all-2s, s up to 24
  for (let x = 2; x <= 22; x++) for (let y = 2; y <= Math.min(x, 24 - x); y++) famsList.push([x, y]); // 2-token s<=24
  for (const X of famsList) check(X);
  audit.D6 = { fams, pts, bad, badList, note: '(1^a,x) a<=14 x<=12 (s<=26), all-2s n<=12 (s<=24), 2-token s<=24; PM-EXACT (has-1) / far-2 form (1-free) + merge rows, complete per X' };
  assert('D6 extra families', bad === 0);
}

// ---------------------------------------------------------------- D7: direct child-value check (premise of Lemma T / Theorem A)
{
  const norm = (X) => X.slice().sort((a, b) => b - a);
  let fams = 0, pts = 0, bad = 0; const badList = [];
  for (let s = 2; s <= 14; s++) for (const X of partitions(s)) {
    const n = X.length; fams++;
    for (let z = s + 1; z <= s + 2; z++) {
      const cap = s + z + n - 2;
      for (let R = 1; R <= cap; R++) {
        // A-children: decrement each distinct token >= 2
        const seen = new Set();
        for (let i = 0; i < X.length; i++) {
          const x = X[i];
          if (seen.has(x)) continue;
          seen.add(x);
          pts++;
          if (x >= 2) {
            const Y = norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)));
            const got = H(R - 1, Y, z);
            if (got !== v(s - 1, z, R - 1)) { bad++; if (badList.length < 10) badList.push({ X, z, R, kind: 'A', x }); }
          } else {
            const Y = norm(X.slice(0, i).concat(X.slice(i + 1)));
            const got = H(R - 1, Y, z + 1);
            if (got !== v(s - 1, z + 1, R - 1)) { bad++; if (badList.length < 10) badList.push({ X, z, R, kind: 'B' }); }
          }
        }
        // C-child
        if (z >= 1) {
          pts++;
          const got = 1 ^ H(R - 1, X, z - 1);
          const want = 1 ^ v(s, z - 1, R - 1); // row z-1 is merge (z-1 >= s) for z >= s+2; for z = s+1 this is the pre-merge row -> checked separately below
          if (z - 1 >= s + 1) {
            if (got !== want) { bad++; if (badList.length < 10) badList.push({ X, z, R, kind: 'C' }); }
          } else {
            // z = s+1: C-child is 1^pre-merge-row; just record consistency: got === 1 ^ H(R-1, X, s) trivially true; skip
          }
        }
      }
    }
  }
  audit.D7 = { fams, pts, bad, badList, note: 'direct enumeration of child values on merge rows z=s+1..s+2 (s<=14): every A-child equals v(s-1,z,R-1), every B-child equals v(s-1,z+1,R-1), C-child (z>=s+2) equals 1^v(s,z-1,R-1) — the exact premises used in the hand Lemma T / Theorem A' };
  assert('D7 child values', bad === 0);
}

// ---------------------------------------------------------------- TAMPER battery (fail-closed)
{
  const t = {};
  // T1: PM with M shifted +2 must be caught by a D2-style check
  {
    let viol = 0;
    const PMt = (s, R) => { const M = q(s + 1) + 2; if (R % 2 === 1 && R <= M) return 2; if (R % 2 === 0 && R <= M) return 0; return s % 2; };
    for (let s = 2; s <= 12; s++) for (const X of partitions(s)) {
      if (!X.includes(1)) continue;
      const n = X.length, cap = 2 * s + n - 2;
      for (let R = 0; R <= cap; R++) if (H(R, X, s) !== PMt(s, R)) viol++;
    }
    t.T1_pmMergeThreshPlus2 = viol;
  }
  // T2: PM with tail parity flipped
  {
    let viol = 0;
    const PMt = (s, R) => { const M = q(s + 1); if (R % 2 === 1 && R <= M) return 2; if (R % 2 === 0 && R <= M) return 0; return (s + 1) % 2; };
    for (let s = 2; s <= 12; s++) for (const X of partitions(s)) {
      if (!X.includes(1)) continue;
      const n = X.length, cap = 2 * s + n - 2;
      for (let R = 0; R <= cap; R++) if (H(R, X, s) !== PMt(s, R)) viol++;
    }
    t.T2_pmTailParityFlip = viol;
  }
  // T3: far-2 checker with far-2s allowed at M+1 (odd offset) must flag real census data
  {
    let viol = 0;
    for (let s = 2; s <= 14; s++) for (const X of partitions(s)) {
      if (X.includes(1)) continue;
      const n = X.length, M = q(s + 1), cap = 2 * s + n - 2;
      for (let R = 0; R <= cap; R++) {
        const h = H(R, X, s);
        if (h !== PM(s, R)) {
          const ok = R > M && (R - M) % 2 === 1 && h === 2; // tampered form: odd offset
          if (!ok) viol++;
        }
      }
    }
    t.T3_farOddOffset = viol;
  }
  // T4: v with q(s)+2 must be caught by a D1-style merge check
  {
    let viol = 0;
    const vt = (x, z, R) => { const orig = v(x, z, R); if (z >= x + 1) { const m = q(x) + 2; if (R % 2 === 1 && R <= m) return 2; if (R % 2 === 0 && R <= m) return 0; return x % 2; } return orig; };
    for (let s = 2; s <= 12; s++) for (const X of partitions(s)) {
      const n = X.length;
      for (let z = s + 1; z <= s + 2; z++) {
        const cap = s + z + n - 2;
        for (let R = 0; R <= cap; R++) if (H(R, X, z) !== vt(s, z, R)) viol++;
      }
    }
    t.T4_vQPlus2 = viol;
  }
  audit.TAMPER = t;
  assert('TAMPER fail-closed', t.T1_pmMergeThreshPlus2 > 0 && t.T2_pmTailParityFlip > 0 && t.T3_farOddOffset > 0 && t.T4_vQPlus2 > 0);
}

// ---------------------------------------------------------------- summary
audit.meta = {
  date: '2026-12-27',
  engineBlob: 'engine.js git blob 563e361faff9935ce7f96d607923a7c2905f5a5a (published all-ones kit, byte-identical)',
  cfBlob: 'cf.js git blob 1e15a6bd57600d0f7871e992b3fb6d72cbbea14b (published all-ones kit, byte-identical)',
  tailTheorem: 'K1312 T-CSUM (proved): H(S+k;X;z) = S mod 2 for k >= z+n-1; makes every per-family check finite-complete',
  verdict: FAIL ? 'FAIL' : 'ALL-PASS',
};
const fs = require('fs');
fs.mkdirSync('output', { recursive: true });
fs.writeFileSync('output/audit.json', JSON.stringify(audit, null, 1));
console.log((FAIL ? 'FAIL' : 'ALL-PASS'));
console.log('D1 pts=' + audit.D1.pts + ' D2 pts=' + audit.D2.pts + ' D3 pts=' + audit.D3.pts + ' D5 pts=' + audit.D5.pts + ' D6 pts=' + audit.D6.pts);
if (FAIL) process.exit(1);
