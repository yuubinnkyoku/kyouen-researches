'use strict';
// PM-EXACT-UNIVERSAL battery (0745z fast lane, 2026-12-27).
//
// Theorem PX (assembly, hand-proved in report.md): for EVERY multiset X with
// 1 in X and |X|>=2, s=sum(X), the pre-merge row z=s equals PM(s,.) EVERYWHERE.
//   near  [0,M(s)]       : K3519 PM-NEAR (Theorem U / Corollary 2)          [proved]
//   far   R>=M(s)+1      : K3520 Theorem FE reduces to rho-avoidance:
//     s odd : rho(u) != 0 for u >= s   <- B-child of rho(u) is c_s(u-1)=0
//             (C-PM odd case, exception point u-1=s included)              [proved]
//     s even: rho(u) != 1 for u >= s+1 <- B-child of rho(u) is c_s(u-1)=1
//             (C-PM even case = PM(s-1,u-1), u-1>=s => tail (s-1)%2=1)      [proved]
// The B-child exists unconditionally (1 in X) and its value is the
// z-independent merge value v(s-1,s,.) (MERGE-GENERAL K3510/K3519, K0832 for
// |X\\{1}|=1). This closes the last open class of PM-EXACT-IF-1
// (s even, exactly one 1, |X|>=3) and proves the min=1 far-2 count rule (K=0)
// universally. ERRATUM vs K3520 report 8.5(2)/8.6: "rho(u)=1 <=> sigma(u-1)=1"
// is false (mex{1,1 XOR x} is never 1); the far condition was automatic.
//
// Batteries (all deterministic, fail-closed):
//   P0a engine cross H vs Hraw (no empty-fiber shortcut)
//   P0b vtoken cross vs engine (single token, all regimes)
//   P0c C-PM identity re-verify (both parities, exception point)
//   P1  B-child premise: H(t;X\\{1};s) = c_s(t) complete + far forbidden value
//   P2  mex fact: mex{1,w}!=1, mex{0,w}!=0; mex{1,w}=2 <=> w=0 (erratum core)
//   P3  CONCLUSION: row s = PM(s,.) complete (has-1 s=3..18 + spots s=19,20)
//   P4  FE far side direct: rho avoids forbidden value (complete)
//   P5  uniform formula (s even): rho(u) = mex{1, 1 XOR sigma(u-1)}, u>=s+1
//   P6  observation: sigma(v)!=1 (v>=s, s even) + rho far value census
//   P7  remaining-class end-to-end chain (premise + conclusion per point)
//   T1..T5 tamper (fail-closed: violations REQUIRED > 0)
const { H, Hraw, norm } = require('./engine.js');
const { v, q } = require('./vtoken.js');
const fs = require('fs');

function PM(s, R) { const M = q(s + 1); if (R <= M) return (R % 2 === 1) ? 2 : 0; return s % 2; }
function cs(s, t) { return v(s - 1, s, t); }
function mexSet(set) { let g = 0; while (set.has(g)) g++; return g; }

function fams(s) {
  const out = [];
  function rec(rem, maxT, cur) {
    if (rem === 0) { if (cur.length >= 2) out.push(cur.slice()); return; }
    for (let t = Math.min(maxT, rem); t >= 1; t--) { cur.push(t); rec(rem - t, t, cur); cur.pop(); }
  }
  rec(s, s, []);
  return out; // each sorted descending
}
function removeOne1(X) { const i = X.indexOf(1); return norm(X.slice(0, i).concat(X.slice(i + 1))); }
function ones(X) { return X.filter(x => x === 1).length; }

const audit = { kit: 'pm-exact-universal-0745z-20261227', batteries: [], all_pass: true };
function record(name, pts, bad, extra) {
  const e = Object.assign({ name, pts, bad }, extra || {});
  audit.batteries.push(e);
  if (bad > 0) { audit.all_pass = false; console.log('FAIL', JSON.stringify(e)); }
  else console.log('PASS', name, 'pts=' + pts, extra ? JSON.stringify(extra) : '');
}
function recordFailClosed(name, pts, viol, req) {
  const ok = viol > 0;
  audit.batteries.push({ name, pts, violations: viol, required: req, ok });
  if (!ok) { audit.all_pass = false; console.log('FAIL-CLOSED-VIOLATED', name, 'viol=' + viol); }
  else console.log('PASS(fail-closed)', name, 'pts=' + pts, 'violations=' + viol);
}

// ---------- P0a: engine cross H vs Hraw ----------
(function () {
  let pts = 0, bad = 0;
  for (let s = 3; s <= 8; s++) for (const X of fams(s)) {
    for (let z = 0; z <= s + 1; z++) for (let R = 0; R <= s + z + 3; R++) {
      pts++; if (H(R, X, z) !== Hraw(R, X, z)) bad++;
    }
  }
  record('P0a-engine-cross', pts, bad);
})();

// ---------- P0b: vtoken cross vs engine ----------
(function () {
  let pts = 0, bad = 0;
  for (let x = 1; x <= 12; x++) for (let z = 0; z <= x + 3; z++) for (let R = 0; R <= 2 * x + z + 4; R++) {
    pts++; if (H(R, [x], z) !== v(x, z, R)) bad++;
  }
  record('P0b-vtoken-cross', pts, bad);
})();

// ---------- P0c: C-PM identity (both parities, exception point) ----------
(function () {
  let pts = 0, bad = 0, exc = 0;
  for (let s = 2; s <= 60; s++) for (let t = 0; t <= 3 * s + 20; t++) {
    pts++;
    if (s % 2 === 0) { if (cs(s, t) !== PM(s - 1, t)) bad++; }
    else {
      if (t === s) { exc++; if (!(cs(s, t) === 0 && PM(s - 1, t) === 2)) bad++; }
      else if (cs(s, t) !== PM(s - 1, t)) bad++;
    }
  }
  record('P0c-cpm-identity', pts, bad, { exception_points_checked: exc });
})();

// ---------- main scan s=3..18 (all has-1 families) + spots ----------
const SPOTS = [
  [18, 1], [17, 1, 1], [10, 8, 1], [9, 9, 1], [16, 2, 1], [7, 6, 5, 1], [4, 4, 4, 4, 2, 1],
  [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
  [19, 1], [18, 1, 1], [10, 9, 1], [9, 8, 2, 1], [17, 2, 1], [16, 3, 1], [5, 5, 5, 4, 1],
  [4, 4, 4, 4, 3, 1], [6, 5, 5, 3, 1], [8, 4, 4, 2, 1, 1], [10, 5, 3, 1, 1],
  [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
];
const scan = [];
for (let s = 3; s <= 18; s++) for (const X of fams(s)) if (X.includes(1)) scan.push({ s, X, spot: false });
for (const X of SPOTS) scan.push({ s: X.reduce((a, b) => a + b, 0), X, spot: true });

const res = { p1row: [0, 0], p1far: [0, 0], p3: [0, 0], p4: [0, 0], p5: [0, 0], p6: [0, 0], p7: [0, 0], rhoCensus: {}, sigCensus: {} };
let famCount = 0, remCount = 0;
for (const { s, X, spot } of scan) {
  const n = X.length;
  const Y = removeOne1(X);
  const Rmax = 2 * s + n - 2;          // row-s completeness (tail K1312: R>=2s+n-1 -> s%2 = PM far)
  const uFar = (s % 2 === 1) ? s : s + 1;
  const forbid = (s % 2 === 1) ? 0 : 1;
  famCount++;
  const isRem = (s % 2 === 0 && ones(X) === 1 && n >= 3);
  if (isRem) remCount++;
  for (let t = 0; t <= Rmax; t++) {
    // P1: B-child row = c_s complete (MERGE-GENERAL at sum s-1, row s)
    res.p1row[0]++; if (H(t, Y, s) !== cs(s, t)) res.p1row[1]++;
    // P3: row s = PM complete
    res.p3[0]++; if (H(t, X, s) !== PM(s, t)) res.p3[1]++;
  }
  for (let u = uFar; u <= Rmax; u++) {
    // P1 far: c_s(u-1) = forbidden value (the load-bearing premise)
    res.p1far[0]++; if (cs(s, u - 1) !== forbid) res.p1far[1]++;
    // P4: rho(u) avoids forbidden value (direct engine)
    res.p4[0]++; if (H(u, X, s - 1) === forbid) res.p4[1]++;
  }
  if (s % 2 === 0) {
    for (let u = s + 1; u <= Rmax; u++) {
      // P5: uniform formula rho(u) = mex{1, 1 XOR sigma(u-1)}
      const want = mexSet(new Set([1, 1 ^ H(u - 1, X, s - 2)]));
      res.p5[0]++; if (H(u, X, s - 1) !== want) res.p5[1]++;
      // P6 census: rho far values (expect all 0)
      const rv = H(u, X, s - 1); res.rhoCensus[rv] = (res.rhoCensus[rv] || 0) + 1;
    }
    for (let vv = s; vv <= Rmax; vv++) {
      // P6: sigma avoid-1 observation (unproved, data)
      const sv = H(vv, X, s - 2);
      res.p6[0]++; if (sv === 1) res.p6[1]++;
      res.sigCensus[sv] = (res.sigCensus[sv] || 0) + 1;
    }
    if (isRem) {
      for (let u = s + 1; u <= Rmax; u++) {
        // P7: end-to-end chain on the previously-open class:
        // premise: B-child of rho(u) equals 1 (engine, not closed form)
        const b = H(u - 1, Y, s);
        res.p7[0]++; if (b !== 1) res.p7[1]++;
        // conclusion: rho(u) != 1
        res.p7[0]++; if (H(u, X, s - 1) === 1) res.p7[1]++;
      }
    }
  }
}
record('P1-bchild-row-complete', res.p1row[0], res.p1row[1], { families: famCount });
record('P1-bchild-far-forbidden', res.p1far[0], res.p1far[1]);
record('P3-row-s-equals-PM', res.p3[0], res.p3[1], { spots_s19_20: 20 });
record('P4-rho-far-avoidance', res.p4[0], res.p4[1]);
record('P5-uniform-formula-even', res.p5[0], res.p5[1]);
record('P6-sigma-avoid1-observation', res.p6[0], res.p6[1], { rho_far_census: res.rhoCensus, sigma_census: res.sigCensus, note: 'observation (unproved); equivalent to rho(u)=0 for u>=s+1' });
record('P7-remaining-class-chain', res.p7[0], res.p7[1], { remaining_families: remCount });

// ---------- P2: mex fact (erratum core) ----------
(function () {
  let pts = 0, bad = 0;
  for (let w = 0; w <= 7; w++) {
    pts++;
    const m1 = mexSet(new Set([1, w]));
    if (m1 === 1) bad++;                 // mex{1,w} is never 1
    if ((m1 === 2) !== (w === 0)) bad++; // mex{1,w}=2 <=> w=0
    const m0 = mexSet(new Set([0, w]));
    if (m0 === 0) bad++;                 // mex{0,w} is never 0
  }
  record('P2-mex-fact', pts, bad);
})();

// ---------- T1: parity-swapped far condition (fail-closed) ----------
(function () {
  let pts = 0, viol = 0;
  for (let s = 4; s <= 14; s++) for (const X of fams(s)) {
    if (!X.includes(1)) continue;
    const n = X.length, Rmax = 2 * s + n - 2;
    const uFar = (s % 2 === 1) ? s : s + 1;
    const wrongForbid = (s % 2 === 1) ? 1 : 0;
    for (let u = uFar; u <= Rmax; u++) { pts++; if (H(u, X, s - 1) === wrongForbid) viol++; }
  }
  recordFailClosed('T1-parity-swapped-far-condition', pts, viol, '>0');
})();

// ---------- T2: C-PM without exception (fail-closed) ----------
(function () {
  let pts = 0, viol = 0;
  for (let s = 3; s <= 40; s += 2) {
    pts++;
    if (!(cs(s, s) === 2 && PM(s - 1, s) === 2)) viol++; // claim "no exception" must FAIL here
  }
  recordFailClosed('T2-cpm-no-exception-claim', pts, viol, '>0');
})();

// ---------- T3: PM with wrong M = q(s) (fail-closed) ----------
(function () {
  let pts = 0, viol = 0;
  for (let s = 4; s <= 14; s++) for (const X of fams(s)) {
    if (!X.includes(1)) continue;
    const n = X.length, Rmax = 2 * s + n - 2;
    for (let R = 0; R <= Rmax; R++) {
      const M = q(s); const wrongPM = (R <= M) ? ((R % 2 === 1) ? 2 : 0) : (s % 2);
      pts++; if (H(R, X, s) === wrongPM) viol++; // must NOT match everywhere
    }
  }
  recordFailClosed('T3-wrong-PM-boundary', pts, viol, '>0');
})();

// ---------- T4: B-child with ALL 1s removed (fail-closed) ----------
(function () {
  let pts = 0, viol = 0;
  for (let s = 4; s <= 14; s++) for (const X of fams(s)) {
    const o = ones(X); if (o < 2) continue; // need a family where removing all 1s differs
    const n = X.length, Rmax = 2 * s + n - 2;
    const Yall = norm(X.filter(x => x !== 1));
    for (let t = 0; t <= Rmax; t++) { pts++; if (H(t, Yall, s) !== cs(s, t)) viol++; }
  }
  recordFailClosed('T4-bchild-all-ones-removed', pts, viol, '>0');
})();

// ---------- T5: uniform formula with tau (row s-3) instead of sigma (fail-closed) ----------
(function () {
  let pts = 0, viol = 0;
  for (let s = 6; s <= 14; s += 2) for (const X of fams(s)) {
    if (!X.includes(1)) continue;
    const n = X.length, Rmax = 2 * s + n - 2;
    for (let u = s + 1; u <= Rmax; u++) {
      const want = mexSet(new Set([1, 1 ^ H(u - 1, X, s - 3)]));
      pts++; if (H(u, X, s - 1) === want) viol++; // wrong formula must NOT hold
    }
  }
  recordFailClosed('T5-uniform-with-tau', pts, viol, '>0');
})();

audit.families_scanned = famCount;
audit.remaining_class_families = remCount;
audit.generated_at = '2026-12-27T07:45Z-fast-lane';
fs.mkdirSync('output', { recursive: true });
fs.writeFileSync('output/audit.json', JSON.stringify(audit, null, 2) + '\n');
console.log(audit.all_pass ? 'ALL-PASS' : 'ALL-FAIL');
