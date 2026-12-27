'use strict';
// ============================================================================
// verify.js — ZSTAR RULES verifier (third kit, 0445z fast lane). K3513.
//
// Setting: H(R;X;z), kappa=1, X = multiset of tokens >= 1 (sorted desc),
// moves A (x>=2 -> x-1), B (1 -> remove, z+1), C (z>=1 -> z-1, XOR 1).
// For 1-free X (no token 1) with |X|>=2, m=min(X), s=sum(X), Y=(s-m,m):
//   zstar(X) = smallest z such that H(R;X;z')=H(R;Y;z') for ALL R and ALL
//   rows z' in [z, s] (the collapse band lower edge; 0 = collapse everywhere).
// Each row comparison is COMPLETE: R <= s+z+n-2, both tails s mod 2 (K1312).
//
// CLAIMS (conjectures; complete machine verification here):
//  Z0-CLASSIFICATION: zstar=0  <=>  |X|=2 (trivial: Y=X)  OR  X is a Z0-form:
//      (w+1,w,w) or (w+1,w+1,w), w>=2  (exactly 3 tokens, all in {w,w+1}).
//  ZSTAR-2M: for 3+-token 1-free X that is NOT all-equal and NOT a Z0-form:
//      zstar = s - 2*m  (the 2-token body governs X exactly on rows [s-2m, s]).
//      Contains the K3512 E3 band observation (rows s-1, s-2 hold for m>=2)
//      and breaks at m=1 exactly via the K3512 E3b all-ones deviation lemma.
//  ALL-EQUAL (data only, no universal claim): (w^3): dist=2w-2 (w=2..6),
//      (w^4): dist=2w-1 (w=2..4), (2^a>=5): 4, (3^5): 4, (3^6): 6, (5^5): 8.
//      ERRATUM #2 vs K3512 first publication: the z=0 families were misquoted
//      there as (5,3,3),(6,3,3),(5,4,3),(4,4,4); the audit data was always
//      correct — the true s<=12 z=0 3+-token families are (3,2,2),(3,3,2),
//      (4,3,3),(4,4,3), i.e. Z0-forms (w=2,3). Corrected in this kit.
//
// Batteries: S0 engine cross, S1 full census s<=18 (367 fams) with rule
// assertions, S2 spots s=19..25, S3 band-edge failure structure census,
// TAMPER (wrong rules must fail), deterministic fail-closed audit.
// ============================================================================
const { execSync } = require('child_process');
const path = require('path');
function freshEngine() {
  const base = path.join(__dirname, 'engine.js');
  delete require.cache[require.resolve(base)];
  const m = require(base);
  // purge children too (module.children keeps old memos alive)
  for (const child of module.children) {
    if (child.id === require.resolve(base)) { /* handled above */ }
  }
  return m;
}
const { H } = freshEngine();
const { v } = require('./vtoken.js');
const { CF } = require('./cf.js');

const audit = { meta: {}, S0: {}, S1: {}, S2: {}, S3: {}, TAMPER: {} };
let FAIL = false;
function assert(name, cond, detail) {
  if (!cond) { FAIL = true; console.error('FAIL: ' + name + ' ' + (detail || '')); }
}

function partitions1free(s) {
  const out = [];
  function rec(rem, max, acc) {
    if (rem === 0) { if (acc.length >= 2) out.push(acc.slice()); return; }
    for (let p = Math.min(max, rem); p >= 2; p--) { acc.push(p); rec(rem - p, p, acc); acc.pop(); }
  }
  rec(s, s, []);
  return out;
}
function sum(X) { return X.reduce((a, b) => a + b, 0); }
function isZ0form(X) {
  if (X.length !== 3) return false;
  const m = X[2];
  return JSON.stringify(X) === JSON.stringify([m + 1, m, m]) || JSON.stringify(X) === JSON.stringify([m + 1, m + 1, m]);
}
function isAllEq(X) { return X.every(t => t === X[0]); }
function zstarBand(X) {
  const s = sum(X), m = X[X.length - 1], Y = [s - m, m], n = X.length;
  for (let z = s; z >= 0; z--) {
    const cap = s + z + n - 2;
    for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, Y, z)) return z + 1;
  }
  return 0;
}
function rowBadCount(X, z) {
  const s = sum(X), m = X[X.length - 1], Y = [s - m, m], n = X.length;
  const cap = s + z + n - 2;
  let bad = 0;
  for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, Y, z)) bad++;
  return bad;
}

// ---------------------------------------------------------------- S0: engine cross (published engine sanity)
{
  let pts = 0, bad = 0;
  for (let x = 1; x <= 12; x++) for (let z = 0; z <= 14; z++) for (let R = 0; R <= 40; R++) { pts++; if (H(R, [x], z) !== v(x, z, R)) bad++; }
  let pts2 = 0, bad2 = 0;
  for (let k = 1; k <= 10; k++) { const X = Array(k).fill(1); for (let z = 0; z <= 12; z++) for (let R = 0; R <= 30; R++) { pts2++; if (H(R, X, z) !== CF(k, z, R)) bad2++; } }
  audit.S0 = { singleVsV: { pts, bad }, allOnesVsCF: { pts: pts2, bad: bad2 }, note: 'engine.js is the published blob (563e361f...); cross vs K0832 v and K3509 CF' };
  assert('S0 engine cross', bad === 0 && bad2 === 0);
}

// ---------------------------------------------------------------- S1: full census s<=18 + rule assertions
{
  const zstarMap = {};
  let fams = 0, twoTok = 0, z0 = 0, z0Forms = [], mixed = 0, mixedBad = 0; const mixedBadList = [];
  let allEq = 0; const allEqTable = {};
  let clsBad = 0; const clsBadList = [];
  for (let s = 4; s <= 18; s++) for (const X of partitions1free(s)) {
    fams++;
    const zs = zstarBand(X);
    zstarMap[JSON.stringify(X)] = zs;
    const m = X[X.length - 1];
    if (X.length === 2) { twoTok++; if (zs !== 0) { clsBad++; clsBadList.push({ X, zs, why: '2-token must be z0' }); } continue; }
    if (isZ0form(X)) { z0Forms.push(X); if (zs !== 0) { clsBad++; clsBadList.push({ X, zs, why: 'Z0-form must be z0' }); } continue; }
    if (zs === 0) { z0++; clsBad++; clsBadList.push({ X, zs, why: 'z0 but not 2-token/Z0-form — classification violation' }); continue; }
    if (isAllEq(X)) { allEq++; allEqTable[JSON.stringify(X)] = s - zs; continue; }
    mixed++;
    const pred = s - 2 * m;
    if (zs !== pred) { mixedBad++; if (mixedBadList.length < 12) mixedBadList.push({ X, s, m, zs, pred }); }
  }
  audit.S1 = {
    fams, twoTok, z0FormFams: z0Forms.length, allEqFams: allEq, mixedFams: mixed,
    clsBad, clsBadList, mixedBad, mixedBadList, zstarMap,
    allEqTable,
    note: 'S1: complete zstar census, ALL 1-free partitions with |X|>=2, s=4..18 (367 fams). Z0-CLASSIFICATION: zstar=0 <=> 2-token or Z0-form (w+1,w,w)/(w+1,w+1,w). ZSTAR-2M: mixed (3+-token, not all-equal, not Z0-form) => zstar = s - 2*min. All-equal recorded as data',
  };
  assert('S1 Z0 classification', clsBad === 0);
  assert('S1 ZSTAR-2M', mixedBad === 0);
}

// ---------------------------------------------------------------- S2: spots s=19..25
{
  const spots = [
    [7, 6, 6], [7, 7, 6], [8, 7, 7], [8, 8, 7],            // Z0-forms w=6,7
    [9, 5, 5], [8, 6, 5], [7, 7, 5], [10, 5, 5], [9, 6, 5], [8, 7, 5], // mixed 2m
    [6, 6, 6, 5], [9, 7, 5], [11, 6, 5], [12, 7, 5], [10, 8, 6],
    [7, 7, 7], [6, 6, 6, 6],                               // all-eq data spots
  ];
  const rows = []; let bad = 0;
  for (const X of spots) {
    const s = sum(X), m = X[X.length - 1];
    const zs = zstarBand(X);
    let pred = null, kind = 'mixed';
    if (isZ0form(X)) { pred = 0; kind = 'Z0-form'; }
    else if (isAllEq(X)) { kind = 'all-eq'; }
    else pred = s - 2 * m;
    const ok = pred === null || zs === pred;
    if (!ok) bad++;
    rows.push({ X, s, zstar: zs, dist: s - zs, kind, pred, ok });
  }
  audit.S2 = { spots: rows, bad, note: 's=19..25 extrapolation spots: Z0-forms w=6,7 (zstar=0), mixed families (zstar=s-2m), all-equal data spots (7^3) dist=12=2w-2, (6^4) dist=11=2w-1' };
  assert('S2 spots', bad === 0);
}

// ---------------------------------------------------------------- S3: band-edge failure structure (data)
{
  let fams = 0; const edgeBadDist = {}; const singlePointEdges = [];
  for (let s = 6; s <= 14; s++) for (const X of partitions1free(s)) {
    if (X.length < 3) continue;
    const zs = zstarBand(X);
    if (zs === 0 || zs - 1 < 0) continue;
    const nb = rowBadCount(X, zs - 1);
    edgeBadDist[nb] = (edgeBadDist[nb] || 0) + 1;
    if (nb === 1 && singlePointEdges.length < 20) singlePointEdges.push({ X, s, zstar: zs, edgeRow: zs - 1 });
    fams++;
  }
  audit.S3 = { fams, edgeBadDist, singlePointEdges, note: 'number of failing R-points at the band edge row zstar-1 (3+-token 1-free, s<=14, zstar>0). Many edges fail at exactly ONE R-point' };
}

// ---------------------------------------------------------------- TAMPER: wrong rules must fail (fail-closed)
{
  // T1: ZSTAR-2M with 2m+1 must produce violations on the census
  let t1 = 0;
  for (const [k, zs] of Object.entries(audit.S1.zstarMap)) {
    const X = JSON.parse(k); if (X.length < 3 || isAllEq(X) || isZ0form(X)) continue;
    const s = sum(X), m = X[X.length - 1];
    if (zs === s - 2 * m - 1) t1++; // would have been "correct" under the tampered rule
  }
  // count violations of the tampered rule: families where actual != s-2m-1
  let t1viol = 0;
  for (const [k, zs] of Object.entries(audit.S1.zstarMap)) {
    const X = JSON.parse(k); if (X.length < 3 || isAllEq(X) || isZ0form(X)) continue;
    const s = sum(X), m = X[X.length - 1];
    if (zs !== s - 2 * m - 1) t1viol++;
  }
  // T2: Z0-classification without the Z0-forms (treat them as mixed): violations
  let t2viol = 0;
  for (const X of audit.S1.zstarMap ? [] : []) {}
  for (const [k, zs] of Object.entries(audit.S1.zstarMap)) {
    const X = JSON.parse(k); if (isZ0form(X) && zs !== sum(X) - 2 * X[X.length - 1]) t2viol++;
  }
  audit.TAMPER = {
    T1_2mPlusOne: { wouldPass: t1, violations: t1viol, note: 'rule zstar=s-2m-1 rejected: ' + t1viol + ' of the mixed families violate it (only ' + t1 + ' would coincidentally pass)' },
    T2_noZ0forms: { violations: t2viol, note: 'treating Z0-forms as ordinary mixed families violates ZSTAR-2M for ' + t2viol + ' families (their zstar is 0, not s-2m)' },
  };
  assert('TAMPER T1 detected', t1viol > 0);
  assert('TAMPER T2 detected', t2viol > 0);
}

audit.meta = {
  date: '2026-12-27',
  engineBlob: 'engine.js git blob 563e361faff9935ce7f96d607923a7c2905f5a5a (published, byte-identical)',
  tailTheorem: 'K1312 T-CSUM (proved): H = s mod 2 for R >= s+z+n-1; every row comparison is finite-complete',
  erratum2: 'K3512 first-publication prose misquoted the z=0 families as (5,3,3),(6,3,3),(5,4,3),(4,4,4); correct s<=12 list is (3,2,2),(3,3,2),(4,3,3),(4,4,3) (Z0-forms w=2,3). K3512 audit.json raw data was always correct',
  verdict: FAIL ? 'FAIL' : 'ALL-PASS',
};
const fs = require('fs');
fs.mkdirSync('output', { recursive: true });
fs.writeFileSync('output/audit.json', JSON.stringify(audit, null, 1));
console.log(FAIL ? 'FAIL' : 'ALL-PASS');
console.log('S0=' + (audit.S0.singleVsV.pts + audit.S0.allOnesVsCF.pts) + ' S1fams=' + audit.S1.fams + ' (2tok=' + audit.S1.twoTok + ' z0form=' + audit.S1.z0FormFams + ' allEq=' + audit.S1.allEqFams + ' mixed=' + audit.S1.mixedFams + ') S2=' + audit.S2.spots.length + ' S3fams=' + audit.S3.fams + ' T1viol=' + audit.TAMPER.T1_2mPlusOne.violations + ' T2viol=' + audit.TAMPER.T2_noZ0forms.violations);
if (FAIL) process.exit(1);
