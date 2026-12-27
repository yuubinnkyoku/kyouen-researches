'use strict';
// ============================================================================
// verify.js — EDGE-M1 START RULE verifier (0445z fast lane, K3516).
//
// Setting: H(R;X;z), kappa=1. X has-1 non-all-ones, n>=3, s=sum(X)>=6.
// K3515 established the band-edge row z=s-3 deviation shape (contiguous odd
// block, end R=2s-3, values (s%2)/2) but left the START open. This kit CLOSES
// the start rule (conjecture; machine-complete s=6..14 here + s=15,16 in
// edge-spot-s15-16.js):
//
//  START RULE: partition the class into
//    GENERIC  (ones>=2 and (some token>=3 or >=2 non-1 tokens)):
//             start = s+1+(s%2)  (the K3515 lower bound, ALWAYS attained;
//             maximal block [s+1+(s%2), 2s-3], size (s-2-(s%2))/2),
//    OTHER    (ones=1, or (2,1^k)): with m = min non-1 token,
//             start = s+1+m-((m+s) mod 2), block [start, 2s-3].
//  (2,1^k) is the m=2 case of the OTHER formula; at ODD s it coincides with
//  the generic block (m=2 offset = (s%2)), at even s it is 2 later.
//
//  CORRECTED CHILD REDUCTION (ERRATUM vs K3515 report §2; machine C2/C3/C4):
//    H(R;X;s-3) = mex{ lad1_1(s-3,s-2,R-1),          <- every A-child (C4)
//                     lad1_0(s-2,s-2,R-1),          <- the B-child (C3)
//                     1 ^ H(R-1;X;s-4) }            <- the C-child
//  The B-child option is the sum-(s-1) family X-1 at row s-2 (B move raises
//  z), which by BAND-M1 (K3514) collapses to the body (s-2,1) at ITS band row
//  z=(s-1)-1=s-2, i.e. the PROVED d=0 ladder row lad1_0 — NOT lad1_1 as the
//  K3515 report stated. K3515's published C3 statement (the B-family at row
//  s-3 equals lad1_1) is true but is not the B-child option value.
//
//  UNIVERSALITY LAWS (machine):
//    U1 (C5):  the FULL row s-3 is identical across all generic X of sum s
//              (and equals the one-big-token family's row; all R).
//    U2 (C6):  row s-4 at EVEN arguments is identical across generic X.
//              (At odd arguments it is family-sensitive: 748 counterpoints.)
//    U3 (C6b): row s-5 at odd arguments is NOT universal (8 counterpoints,
//              data) — the descent does not continue naively.
//    U4 (C8):  the FULL row s-3 of OTHER families depends only on (s, m).
//
// Fail-closed; deterministic.
// ============================================================================
const { v } = require('./vtoken.js');
const { CF } = require('./cf.js');
function freshEngine() {
  for (const k of Object.keys(require.cache)) if (k.endsWith('engine.js')) delete require.cache[k];
  for (let i = module.children.length - 1; i >= 0; i--) if (module.children[i].filename.endsWith('engine.js')) module.children.splice(i, 1);
  const e = require('./engine.js');
  if (typeof global !== 'undefined' && typeof global.gc === 'function') global.gc();
  return e;
}
function isOdd(x) { return x % 2 !== 0; }
function lad1_0(z, x, R) { // d=0 row of (x,1): H(R;(x,1);x) — PROVED (K3502/K3503)
  const zp = z % 2, off = R - z;
  if (zp === 1) { if (!isOdd(off) && off <= 0) return 2; if (off === 1) return 1; return 0; }
  else { if (isOdd(off) && off <= -1) return 2; if (off >= 1) return 1; return 0; }
}
function lad1_1(z, x, R) { // d=1 row of (x,1): H(R;(x,1);x-1) — PROVED (K3502/K3503)
  const zp = z % 2, off = R - z;
  if (zp === 1) { if (!isOdd(off) && off <= 0) return 2; if (off === 2) return 2; if (off === 1) return 1; if (off >= 3) return 1; return 0; }
  else { if (isOdd(off) && off <= -1) return 2; if (off === 1) return 1; return 0; }
}
function mex(s) { let g = 0; while (s.has(g)) g++; return g; }
function partitionsHas1(s) {
  const out = [];
  function rec(rem, maxP, cur) {
    if (rem === 0) { if (cur.length >= 3 && cur.includes(1) && !cur.every(t => t === 1)) out.push(cur.slice()); return; }
    for (let p = Math.min(rem, maxP); p >= 1; p--) { cur.push(p); rec(rem - p, p, cur); cur.pop(); }
  }
  rec(s, s, []); return out;
}
function isGeneric(X) {
  const ones = X.filter(t => t === 1).length;
  const non1 = X.filter(t => t > 1);
  return ones >= 2 && (non1.some(t => t >= 3) || non1.length >= 2);
}
function blockFrom(start, s) { const out = []; for (let R = start; R <= 2 * s - 3; R += 2) out.push(R); return out; }

const audit = { meta: {}, C0: {}, C1: {}, C2: {}, C2b: {}, C3: {}, C4: {}, C5: {}, C6: {}, C6b: {}, C7: {}, C8: {}, TAMPER: {} };
let FAIL = false;
function assert(name, cond, detail) { if (!cond) { FAIL = true; console.error('FAIL: ' + name + ' ' + (detail || '')); } }

// ------------------------------------------------------------ C0: crosses
{
  const { H } = freshEngine();
  let pts = 0, bad = 0;
  for (let x = 1; x <= 10; x++) for (let z = 0; z <= 12; z++) for (let R = 0; R <= 36; R++) { pts++; if (H(R, [x], z) !== v(x, z, R)) bad++; }
  for (let k = 1; k <= 12; k++) { const X = Array(k).fill(1); for (let z = 0; z <= k; z++) for (let R = 0; R <= 50; R++) { pts++; if (H(R, X, z) !== CF(k, z, R)) bad++; } }
  for (let x = 2; x <= 40; x++) { const z = x, c = (x + 1) + z + 30; for (let R = 0; R <= c; R++) { pts++; if (H(R, [x, 1], z) !== lad1_0(z, x, R)) bad++; } }
  for (let x = 3; x <= 40; x++) { const z = x - 1, c = (x + 1) + z + 30; for (let R = 0; R <= c; R++) { pts++; if (H(R, [x, 1], z) !== lad1_1(z, x, R)) bad++; } }
  audit.C0.crosses = { pts, bad };
  assert('C0', bad === 0);
}

// ------------------------- C1: GENERIC BLOCK MAXIMALITY, s=6..14 complete
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, ok = 0;
  const badList = [];
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    if (!isGeneric(X)) continue;
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    fams++;
    const expect = blockFrom(s + 1 + (s % 2), s);
    const dev = [];
    for (let R = 0; R <= cap; R++) { pts++; if (H(R, X, z) !== H(R, [s - 1, 1], z)) dev.push(R); }
    if (dev.length === expect.length && dev.every((r, i) => r === expect[i])) ok++;
    else badList.push({ X: X.join(','), s, dev: dev.slice(0, 8), expectStart: expect[0] });
  }
  audit.C1.genericMaximal = {
    fams, pts, ok,
    badList: badList.slice(0, 10),
    law: 'generic has-1 (ones>=2 and (token>=3 or >=2 non-1)): row s-3 deviations vs (s-1,1) = EXACTLY [s+1+(s%2), s+3, ..., 2s-3] (maximal block; start = K3515 lower bound always attained)'
  };
  assert('C1', ok === fams && fams > 200);
}

// ------------------------- C2: THREE-OPTION DECOMPOSITION (generic)
{
  const { H } = freshEngine();
  let pts = 0, bad = 0;
  const badList = [];
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    if (!isGeneric(X)) continue;
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    for (let R = 1; R <= cap; R++) {
      const u = lad1_1(z, s - 2, R - 1);
      const b = lad1_0(s - 2, s - 2, R - 1);
      const cOpt = 1 ^ H(R - 1, X, s - 4);
      pts++;
      if (H(R, X, z) !== mex(new Set([u, b, cOpt]))) { bad++; if (badList.length < 10) badList.push({ X: X.join(','), s, R }); }
    }
  }
  audit.C2.threeOption = {
    pts, bad, badList,
    law: 'generic X, row z=s-3: H(R;X;s-3) = mex{ lad1_1(s-3,s-2,R-1) [A-children], lad1_0(s-2,s-2,R-1) [B-child], 1^H(R-1;X;s-4) [C-child] }'
  };
  assert('C2', bad === 0 && pts > 6000);
}

// ------------------------- C2b: BODY SIDE decomposition
{
  const { H } = freshEngine();
  let pts = 0, bad = 0;
  for (let s = 6; s <= 14; s++) {
    const Y = [s - 1, 1], z = s - 3, cap = s + z + 2 - 2;
    for (let R = 1; R <= cap; R++) {
      const u = lad1_1(z, s - 2, R - 1);
      const b = v(s - 1, s - 2, R - 1);
      const cOpt = 1 ^ H(R - 1, Y, s - 4);
      pts++;
      if (H(R, Y, z) !== mex(new Set([u, b, cOpt]))) bad++;
    }
  }
  audit.C2b = { pts, bad, law: 'band1: H(R;(s-1,1);s-3) = mex{ lad1_1(s-3,s-2,R-1) [A], v(s-1,s-2,R-1) [B: single token], 1^H(R-1;(s-1,1);s-4) [C] }' };
  assert('C2b', bad === 0);
}

// ------------------------- C3: B-CHILD REDUCTION (generic) — ERRATUM guard
{
  const { H } = freshEngine();
  let pts = 0, bad = 0;
  const badList = [];
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    if (!isGeneric(X)) continue;
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    const Xb = X.slice(); Xb.splice(Xb.indexOf(1), 1);
    const capB = s + (s - 2) + Xb.length - 2;
    for (let R = 1; R <= Math.min(cap, capB + 1); R++) {
      pts++;
      if (H(R - 1, Xb, s - 2) !== lad1_0(s - 2, s - 2, R - 1)) { bad++; if (badList.length < 10) badList.push({ X: X.join(','), s, R }); }
    }
  }
  audit.C3.bChild = {
    pts, bad, badList,
    law: 'generic X (ones>=2): the B-child option H(R-1;X-1;s-2) = lad1_0(s-2,s-2,R-1) (BAND-M1 at row s-2 of the sum-(s-1) class; body (s-2,1) d=0 row). CORRECTS the K3515 report §2 claim that the B-child equals lad1_1'
  };
  assert('C3', bad === 0 && pts > 6000);
}

// ------------------------- C4: A-CHILDREN = lad1_1 (generic), s=6..14
{
  const { H } = freshEngine();
  let pts = 0, bad = 0;
  const badList = [];
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    if (!isGeneric(X)) continue;
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    const non1 = X.filter(t => t > 1);
    for (let R = 1; R <= cap; R++) {
      const u = lad1_1(z, s - 2, R - 1);
      for (const a of [...new Set(non1)]) {
        const Xa = X.slice(); Xa[Xa.indexOf(a)] = a - 1; Xa.sort((p, r) => r - p);
        pts++;
        if (H(R - 1, Xa, z) !== u) { bad++; if (badList.length < 10) badList.push({ X: X.join(','), s, child: 'A' + a, R }); }
      }
    }
  }
  audit.C4.aChildren = {
    pts, bad, badList,
    law: 'generic X: every A-child option H(R-1;X_a;s-3) = lad1_1(s-3,s-2,R-1) (BAND-M1 at row s-3 of the sum-(s-1) class). Extends K3515 C3 (s=6..12) to s=6..14'
  };
  assert('C4', bad === 0 && pts > 10000);
}

// ------------------------- C5: ROW s-3 UNIVERSALITY (generic, all R)
{
  const { H } = freshEngine();
  let pts = 0, bad = 0;
  const badList = [];
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    if (!isGeneric(X)) continue;
    const non1 = X.filter(t => t > 1);
    if (non1.length < 2) continue; // one-big-token itself is the reference
    const ones = X.filter(t => t === 1).length;
    const S2 = non1.reduce((a, b2) => a + b2, 0);
    const T = [S2]; for (let i = 0; i < ones; i++) T.push(1);
    const n = X.length, z = s - 3;
    const capT = Math.min(s + z + n - 2, s + z + T.length - 2);
    for (let R = 0; R <= capT; R++) { pts++; if (H(R, X, z) !== H(R, T, z)) { bad++; if (badList.length < 10) badList.push({ X: X.join(','), s, R }); } }
  }
  audit.C5.rowSm3Universal = {
    pts, bad, badList,
    law: 'U1: the FULL row s-3 (all R) is identical across all generic X of sum s (reference: the one-big-token family (S2,1^ones))'
  };
  assert('C5', bad === 0 && pts > 4000);
}

// ------------------------- C6: ROW s-4 EVEN-ARG UNIVERSALITY (generic)
{
  const { H } = freshEngine();
  let pts = 0, bad = 0, oddDis = 0;
  const badList = [];
  for (let s = 6; s <= 14; s++) {
    const gen = partitionsHas1(s).filter(isGeneric);
    const Xref = gen[0];
    const capRef = s + (s - 4) + Xref.length - 2;
    for (const X of gen) {
      const cap = Math.min(s + (s - 4) + X.length - 2, capRef);
      for (let R = 0; R <= cap; R += 2) { pts++; if (H(R, X, s - 4) !== H(R, Xref, s - 4)) { bad++; if (badList.length < 10) badList.push({ X: X.join(','), s, R }); } }
      for (let R = 1; R <= cap; R += 2) { if (H(R, X, s - 4) !== H(R, Xref, s - 4)) oddDis++; }
    }
  }
  audit.C6.rowSm4EvenUniversal = {
    pts, bad, badList, oddArgumentDisagreements: oddDis,
    law: 'U2: row s-4 at EVEN arguments is identical across generic X of sum s; at ODD arguments it is family-sensitive (oddDis counterpoints)'
  };
  assert('C6', bad === 0 && pts > 2500 && oddDis > 0);
}

// ------------------------- C6b: ROW s-5 ODD-ARG NON-UNIVERSALITY (data)
{
  const { H } = freshEngine();
  let pts = 0, dis = 0;
  const first = [];
  for (let s = 7; s <= 14; s++) {
    const gen = partitionsHas1(s).filter(isGeneric);
    const Xref = gen[0];
    const capRef = s + (s - 5) + Xref.length - 2;
    for (const X of gen) {
      const cap = Math.min(s + (s - 5) + X.length - 2, capRef);
      for (let R = 1; R <= cap; R += 2) { pts++; if (H(R, X, s - 5) !== H(R, Xref, s - 5)) { dis++; if (first.length < 8) first.push({ X: X.join(','), s, R, got: H(R, X, s - 5), ref: H(R, Xref, s - 5) }); } }
    }
  }
  audit.C6b.rowSm5Odd = {
    pts, counterpoints: dis, first,
    law: 'U3 (data): row s-5 at odd arguments is NOT universal within the generic class (descent does not continue naively; the U2 universality is not explained by a naive one-step descent)'
  };
  assert('C6b', dis > 0);
}

// ------------------------- C7: EXCEPTIONAL START RULE, s=6..14 complete
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, ok = 0, ones1 = 0, two1k = 0;
  const badList = [];
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    if (isGeneric(X)) continue;
    const ones = X.filter(t => t === 1).length;
    if (ones === 1) ones1++; else two1k++;
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    const m = Math.min(...X.filter(t => t > 1));
    const start = s + 1 + m - ((m + s) % 2);
    const expect = blockFrom(start, s);
    const dev = [];
    for (let R = 0; R <= cap; R++) { pts++; if (H(R, X, z) !== H(R, [s - 1, 1], z)) dev.push(R); }
    fams++;
    if (dev.length === expect.length && dev.every((r, i) => r === expect[i])) ok++;
    else badList.push({ X: X.join(','), s, m, start, dev: dev.slice(0, 8) });
  }
  audit.C7.exceptionalStartRule = {
    fams, pts, ok, ones1, two1k,
    badList: badList.slice(0, 10),
    law: 'OTHER has-1 families (ones=1, or (2,1^k)): row s-3 deviations = EXACTLY [s+1+m-((m+s) mod 2), ..., 2s-3] with m = min non-1 token. (2,1^k) is the m=2 case; at odd s it coincides with the generic block'
  };
  assert('C7', ok === fams && fams > 90);
}

// ------------------------- C8: EXCEPTIONAL ROW s-3 UNIVERSALITY within m
{
  const { H } = freshEngine();
  let pts = 0, bad = 0, groups = 0;
  const badList = [];
  for (let s = 6; s <= 14; s++) {
    const fams = partitionsHas1(s).filter(X => !isGeneric(X));
    const byM = {};
    for (const X of fams) {
      const m = Math.min(...X.filter(t => t > 1));
      (byM[m] = byM[m] || []).push(X);
    }
    for (const mS of Object.keys(byM)) {
      const group = byM[mS];
      if (group.length < 2) continue;
      groups++;
      const capG = Math.max(...group.map(X => s + (s - 3) + X.length - 2));
      for (const X of group) for (let R = 0; R <= capG; R++) { pts++; if (H(R, X, s - 3) !== H(R, group[0], s - 3)) { bad++; if (badList.length < 10) badList.push({ X: X.join(','), s, m: mS, R }); } }
    }
  }
  audit.C8.exceptionalRowUniversal = {
    pts, bad, groups, badList,
    law: 'U4: the FULL row s-3 of OTHER families depends only on (s, m): families with the same (s, m) have identical rows (all R)'
  };
  assert('C8', bad === 0 && pts > 2000);
}

// ------------------------------------------------------------ TAMPER
{
  const { H } = freshEngine();
  // T1: overgeneralize the generic start to ALL has-1 families -> must fail somewhere
  let checked = 0, violations = 0;
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    if (isGeneric(X)) continue;
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    const expect = blockFrom(s + 1 + (s % 2), s);
    const dev = [];
    for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, [s - 1, 1], z)) dev.push(R);
    checked++;
    if (!(dev.length === expect.length && dev.every((r, i) => r === expect[i]))) violations++;
  }
  audit.TAMPER.T1_allGeneric = { checked, violations, detected: violations > 0 };
  assert('T1', violations > 0);
  // T2: overgeneralize the m-formula to ALL has-1 families -> must fail somewhere
  let checked2 = 0, violations2 = 0;
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    if (!isGeneric(X)) continue;
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    const m = Math.min(...X.filter(t => t > 1));
    const expect = blockFrom(s + 1 + m - ((m + s) % 2), s);
    const dev = [];
    for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, [s - 1, 1], z)) dev.push(R);
    checked2++;
    if (!(dev.length === expect.length && dev.every((r, i) => r === expect[i]))) violations2++;
  }
  audit.TAMPER.T2_allExceptional = { checked: checked2, violations: violations2, detected: violations2 > 0 };
  assert('T2', violations2 > 0);
  // T3: wrong generic end (2s-5) -> no generic family may end there
  let checked3 = 0, wrongEnd = 0;
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    if (!isGeneric(X)) continue;
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    const dev = [];
    for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, [s - 1, 1], z)) dev.push(R);
    if (!dev.length) continue;
    checked3++;
    if (dev[dev.length - 1] === 2 * s - 5) wrongEnd++;
  }
  audit.TAMPER.T3_wrongEnd = { checked: checked3, familiesWithEnd2sMinus5: wrongEnd, detected: wrongEnd === 0 && checked3 > 0 };
  assert('T3', wrongEnd === 0 && checked3 > 0);
  // T4: claim row s-4 fully universal (odd args too) -> must fail
  let oddDis = 0;
  for (let s = 6; s <= 14; s++) {
    const gen = partitionsHas1(s).filter(isGeneric);
    const Xref = gen[0];
    const capRef = s + (s - 4) + Xref.length - 2;
    for (const X of gen) {
      const cap = Math.min(s + (s - 4) + X.length - 2, capRef);
      for (let R = 1; R <= cap; R += 2) { if (H(R, X, s - 4) !== H(R, Xref, s - 4)) oddDis++; }
    }
  }
  audit.TAMPER.T4_rowSm4FullyUniversal = { counterpoints: oddDis, detected: oddDis > 0 };
  assert('T4', oddDis > 0);
  // T5: three-option WITHOUT the C-child XOR -> must fail somewhere
  let pts5 = 0, bad5 = 0;
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    if (!isGeneric(X)) continue;
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    for (let R = 1; R <= cap; R++) {
      const u = lad1_1(z, s - 2, R - 1);
      const b = lad1_0(s - 2, s - 2, R - 1);
      const cx = H(R - 1, X, s - 4);
      pts5++;
      if (H(R, X, z) !== mex(new Set([u, b, cx]))) bad5++;
    }
  }
  audit.TAMPER.T5_noXor = { pts: pts5, mismatches: bad5, detected: bad5 > 0 };
  assert('T5', bad5 > 0);
}

audit.meta = {
  kit: 'K3516 edge-m1 start rule (0445z fast lane)',
  date: '2026-12-27',
  engine: 'published engine.js (git blob 563e361f...)',
  verdict: FAIL ? 'FAIL' : 'ALL-PASS'
};
require('fs').writeFileSync(__dirname + '/output/audit.json', JSON.stringify(audit, null, 1));
console.log(FAIL ? 'VERdict: FAIL' : 'VERdict: ALL-PASS');
console.log('C1 generic fams=' + audit.C1.genericMaximal.fams + ' ok=' + audit.C1.genericMaximal.ok);
console.log('C2 pts=' + audit.C2.threeOption.pts + ' bad=' + audit.C2.threeOption.bad);
console.log('C3 pts=' + audit.C3.bChild.pts + ' bad=' + audit.C3.bChild.bad);
console.log('C4 pts=' + audit.C4.aChildren.pts + ' bad=' + audit.C4.aChildren.bad);
console.log('C5 pts=' + audit.C5.rowSm3Universal.pts + ' bad=' + audit.C5.rowSm3Universal.bad);
console.log('C6 pts=' + audit.C6.rowSm4EvenUniversal.pts + ' bad=' + audit.C6.rowSm4EvenUniversal.bad + ' oddDis=' + audit.C6.rowSm4EvenUniversal.oddArgumentDisagreements);
console.log('C6b counterpoints=' + audit.C6b.rowSm5Odd.counterpoints);
console.log('C7 exceptional fams=' + audit.C7.exceptionalStartRule.fams + ' ok=' + audit.C7.exceptionalStartRule.ok);
console.log('C8 pts=' + audit.C8.exceptionalRowUniversal.pts + ' bad=' + audit.C8.exceptionalRowUniversal.bad);
if (FAIL) process.exit(1);
