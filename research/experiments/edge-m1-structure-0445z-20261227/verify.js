'use strict';(function(){})();
// ============================================================================
// verify.js — EDGE-M1 band-edge structure verifier (0445z fast lane, K3515).
//
// Setting: H(R;X;z), kappa=1. X has-1 non-all-ones, n>=3, s=sum(X)>=6.
// The band edge of the has-1 class is row z*=s-3 (zstar=s-2, K3514 B1/B5).
//
// EDGE-M1 STRUCTURE (conjecture; complete per X here, s=6..14; spot s=15,16
// in edge-spot-s15-16.js): at row z=s-3 the deviations of X vs (s-1,1) are
//  (a) a CONTIGUOUS block of ODD R with step 2,
//  (b) ENDING exactly at R=2s-3,
//  (c) values exactly (s mod 2)/2 at every deviation (X carries the PM tail
//      value where the body band row band1 has a 2),
//  (d) start odd, s+1+(s mod 2) <= start <= 2s-3,
//  (e) NO family has zero deviations for s>=6 (zstar=s-2 exact; the only
//      full-fiber sporadics (2,1,1)@4, (2,2,1)@5 live at s=4,5 - K3514 B5).
//
// CHILD REDUCTION (hand; C3 is the machine guard): for a generic X (some
// token >=3 or >=2 tokens >=2, and ones>=2) every A-child (a>=2 -> a-1) and
// the B-child (remove a 1) at row z=s-3 is a has-1 non-all-ones family of sum
// s-1 at ITS row (s-1)-2 = s-3, hence collapses by BAND-M1 (K3514, machine
// s'<=18) to (s-2,1) at row s-3 = lad1_1(s-3,s-2,R-1) - the SAME u as the
// body's (s-1,1) A-child. So H(R;X;s-3)=mex{u,B_X,C_X} vs band1 = mex{u,
// v(s-1,s-2,R-1), C_Y}: the deviation block localizes to the B-child
// difference (single token (s-1) at z=s-2) and the C-child (row s-4).
// Exceptional classes: X=(2,1^k) (A-child -> all-ones), ones=1 (B-child ->
// 1-free body row of sum s-1).
//
// REFUTATION RECORD (C5): the (S2,1^ones) collapse hypothesis at row s-3
// (X vs the one-big-token family with the same non-1 sum and 1-count) is
// REFUTED: 337 counterpoints s=6..14 (first: (3,2,1)@6 vs (5,1)@6 at R=9).
//
// ALL-EQ dist extension lives in alleq-dist.js (data freeze).
// Fail-closed; deterministic.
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
function lad1_1(z, x, R) {
  const zp = z % 2, off = R - z;
  if (zp === 1) { if (!isOdd(off) && off <= 0) return 2; if (off === 2) return 2; if (off === 1) return 1; if (off >= 3) return 1; return 0; }
  else { if (isOdd(off) && off <= -1) return 2; if (off === 1) return 1; return 0; }
}
function partitionsHas1(s) {
  const out = [];
  function rec(rem, maxP, cur) {
    if (rem === 0) { if (cur.length >= 3 && cur.includes(1) && !cur.every(t => t === 1)) out.push(cur.slice()); return; }
    for (let p = Math.min(rem, maxP); p >= 1; p--) { cur.push(p); rec(rem - p, p, cur); cur.pop(); }
  }
  rec(s, s, []); return out;
}
const audit = { meta: {}, C0: {}, C1: {}, C3: {}, C5: {}, TAMPER: {} };
let FAIL = false;
function assert(name, cond, detail) { if (!cond) { FAIL = true; console.error('FAIL: ' + name + ' ' + (detail || '')); } }

// ------------------------------------------------------------ C0: crosses
{
  const { H } = freshEngine();
  let pts = 0, bad = 0;
  for (let x = 1; x <= 10; x++) for (let z = 0; z <= 12; z++) for (let R = 0; R <= 36; R++) { pts++; if (H(R, [x], z) !== v(x, z, R)) bad++; }
  for (let k = 1; k <= 12; k++) { const X = Array(k).fill(1); for (let z = 0; z <= k; z++) for (let R = 0; R <= 50; R++) { pts++; if (H(R, X, z) !== CF(k, z, R)) bad++; } }
  for (let x = 3; x <= 30; x++) { const z = x - 1; for (let R = 0; R <= 3 * x + 30; R++) { pts++; if (H(R, [x, 1], z) !== lad1_1(z, x, R)) bad++; } }
  audit.C0.crosses = { pts, bad };
  assert('C0', bad === 0);
}

// ------------------------- C1: EDGE-M1 structure, s=6..14 complete
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, fail = 0, zeroDev = 0;
  let endOK = 0, contigOK = 0, valsOK = 0, startOK = 0;
  const badList = [];
  const sizeHist = {};
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    fams++;
    const d = [], vals = new Set();
    for (let R = 0; R <= cap; R++) {
      pts++;
      const hx = H(R, X, z), hy = H(R, [s - 1, 1], z);
      if (hx !== hy) { d.push(R); vals.add(hx + '/' + hy); }
    }
    if (d.length === 0) { zeroDev++; badList.push({ X, s, why: 'zeroDev at s-3, s>=6' }); continue; }
    fail++;
    const contig = d.every(x => isOdd(x)) && d.every((x, i) => i === 0 || x - d[i - 1] === 2);
    const end = d[d.length - 1] === 2 * s - 3;
    const valsOk = [...vals].every(vv => vv === (s % 2) + '/2');
    const start = d[0] >= s + 1 + (s % 2) && d[0] <= 2 * s - 3 && isOdd(d[0]);
    if (contig) contigOK++; else badList.push({ X, s, why: 'non-contiguous', d: d.slice(0, 8) });
    if (end) endOK++; else badList.push({ X, s, why: 'end!=2s-3', last: d[d.length - 1] });
    if (valsOk) valsOK++; else badList.push({ X, s, why: 'bad values', vals: [...vals] });
    if (start) startOK++; else badList.push({ X, s, why: 'bad start', start: d[0] });
    sizeHist[d.length] = (sizeHist[d.length] || 0) + 1;
  }
  audit.C1.edgeM1structure = {
    sRange: '6..14 complete (n>=3, has-1 non-all-ones)', fams, pts, fail, zeroDev,
    contiguousOddBlock: contigOK, endAt2sMinus3: endOK, valuesSmP2: valsOK, startBounds: startOK,
    sizeHist, badList: badList.slice(0, 10),
    law: 'row z=s-3 deviations vs (s-1,1): contiguous odd-R block, end R=2s-3, values (s%2)/2, start in [s+1+(s%2), 2s-3] odd; no zero-dev family for s>=6'
  };
  assert('C1', zeroDev === 0 && contigOK === fail && endOK === fail && valsOK === fail && startOK === fail && fail > 0);
}

// ------------------- C3: child-reduction guard (generic families)
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, bad = 0;
  const badList = [];
  for (let s = 6; s <= 12; s++) for (const X of partitionsHas1(s)) {
    const ones = X.filter(t => t === 1).length;
    const non1 = X.filter(t => t > 1);
    // generic: >=2 ones (B-child stays has-1) and (some token>=3 or >=2 tokens>=2)
    // so that EVERY A-child result stays non-all-ones has-1
    if (ones < 2) continue;
    if (!(non1.some(t => t >= 3) || non1.length >= 2)) continue;
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    fams++;
    for (let R = 1; R <= cap; R++) {
      const u = lad1_1(z, s - 2, R - 1);
      // A-children: each token a>=2 -> a-1 (dedup by value)
      for (const a of [...new Set(non1)]) {
        pts++;
        const Xa = X.slice(); Xa[Xa.indexOf(a)] = a - 1; Xa.sort((p, r) => r - p);
        if (H(R - 1, Xa, z) !== u) { bad++; if (badList.length < 10) badList.push({ X: X.join(','), s, child: 'A' + a, R }); }
      }
      // B-child: remove one 1
      pts++;
      const Xb = X.slice(); Xb.splice(Xb.indexOf(1), 1);
      if (H(R - 1, Xb, z) !== u) { bad++; if (badList.length < 10) badList.push({ X: X.join(','), s, child: 'B', R }); }
    }
  }
  audit.C3.childReduction = {
    fams, pts, bad, badList,
    note: 'generic has-1 families (ones>=2, some token>=3 or >=2 tokens>=2), s=6..12: every A-child and the B-child at row z=s-3 equal lad1_1(s-3,s-2,R-1) = (s-2,1) row s-3 (BAND-M1 at sum s-1). Machine guard of the hand child-reduction in report.md'
  };
  assert('C3', bad === 0 && fams > 50);
}

// ------------------- C5: (S2,1^ones) collapse hypothesis REFUTED
{
  const { H } = freshEngine();
  let fams = 0, pts = 0, bad = 0;
  const first = [];
  for (let s = 6; s <= 14; s++) for (const X of partitionsHas1(s)) {
    const ones = X.filter(t => t === 1).length;
    const non1 = X.filter(t => t > 1);
    if (non1.length === 1) continue; // trivially the family itself
    fams++;
    const S2 = non1.reduce((a, b) => a + b, 0);
    const T = [S2]; for (let i = 0; i < ones; i++) T.push(1);
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    for (let R = 0; R <= cap; R++) { pts++; if (H(R, X, z) !== H(R, T, z)) { bad++; if (first.length < 8) first.push({ X: X.join(','), s, R }); } }
  }
  audit.C5.oneBigTokenHypothesis = {
    fams, pts, counterpoints: bad, first,
    verdict: 'REFUTED (bad>0): row s-3 does NOT collapse to the one-big-token family (S2,1^ones)'
  };
  assert('C5', bad > 0);
}

// ------------------------------------------------------------ TAMPER
{
  const { H } = freshEngine();
  // T1: wrong end (2s-5): the last deviation must NOT be at 2s-5 for all families
  let checked = 0, wrongEnd = 0;
  for (let s = 6; s <= 12; s++) for (const X of partitionsHas1(s)) {
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    const d = [];
    for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, [s - 1, 1], z)) d.push(R);
    if (!d.length) continue;
    checked++;
    if (d[d.length - 1] === 2 * s - 5) wrongEnd++;
  }
  audit.TAMPER.T1_wrongEnd = { checked, familiesWithEnd2sMinus5: wrongEnd, detected: wrongEnd < checked };
  assert('T1', wrongEnd < checked);
  // T2: wrong values ((1-s%2)/2): at the FIRST deviation of each family the pair must be (s%2)/2
  let bad2 = 0, chk2 = 0;
  for (let s = 6; s <= 12; s++) for (const X of partitionsHas1(s)) {
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    for (let R = 0; R <= cap; R++) {
      const hx = H(R, X, z), hy = H(R, [s - 1, 1], z);
      if (hx !== hy) { chk2++; if (!(hx === s % 2 && hy === 2)) bad2++; break; }
    }
  }
  audit.TAMPER.T2_wrongValues = { checked: chk2, mismatches: bad2, detected: bad2 === 0 && chk2 > 0 };
  assert('T2', bad2 === 0 && chk2 > 0);
  // T3: claim all has-1 n>=3 collapse at s-3 (s=6..12) -> must fail everywhere
  let fail3 = 0;
  for (let s = 6; s <= 12; s++) for (const X of partitionsHas1(s)) {
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, [s - 1, 1], z)) { fail3++; break; }
  }
  audit.TAMPER.T3_allCollapseAtEdge = { familiesFailing: fail3, detected: fail3 > 0 };
  assert('T3', fail3 > 0);
}

audit.meta = {
  kit: 'K3515 edge-m1 band-edge structure (0445z fast lane)',
  date: '2026-12-27',
  engine: 'published engine.js (git blob 563e361f...)',
  verdict: FAIL ? 'FAIL' : 'ALL-PASS'
};
require('fs').writeFileSync(__dirname + '/output/audit.json', JSON.stringify(audit, null, 1));
console.log(FAIL ? 'VERdict: FAIL' : 'VERdict: ALL-PASS');
console.log('C1 fams=' + audit.C1.edgeM1structure.fams + ' pts=' + audit.C1.edgeM1structure.pts + ' fail=' + audit.C1.edgeM1structure.fail);
console.log('C3 fams=' + audit.C3.childReduction.fams + ' pts=' + audit.C3.childReduction.pts + ' bad=' + audit.C3.childReduction.bad);
console.log('C5 counterpoints=' + audit.C5.oneBigTokenHypothesis.counterpoints);
if (FAIL) process.exit(1);
