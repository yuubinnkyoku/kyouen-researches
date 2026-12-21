'use strict';
// rows48_verify.js — cap2 rows a=4..8 assembly verifier (independent route).
//
// Context: cap2(a,b) = max valid points on a-columns x b-rows 2D grid (q=4 game,
// forbidden = 4 distinct points on a common circle or line), with the extra
// restriction of at most 2 points per column (kmax=2).
//
// Headline verified here: cap2(a,b) = min(a+b-1, 2a, 3b) for ALL a<=8, b>=1.
//  - a=1 trivial, a=2 (K2169), a=3 (K2184): universal theorems (cited).
//  - a=4,5: NEW complete determination. UNSAT sides proven by INDEPENDENT
//    complete enumeration (plain subset loops + published ablib predicates,
//    no search engine): (4,2)@6, (5,2)@7, (4,3)@7, (5,3)@8, (4,4)@8,
//    (5,4)@9, (5,5)@10 (profile-structured). SAT sides: published witnesses.
//  - a=6,7: assembly of published values (K2183 map b=2..6 + K2168 diagonal
//    + K2182 embedding); all SAT witnesses re-verified here.
//  - a=8: b=7 was the only unmeasured cell -> NEW engine runs
//    (8,7)@15 UNSAT 145,899n / (8,7)@14 SAT 2,467n (colprof5k2, published
//    byte sha256 6cc4cd73..., calibrated: (7,7)@14 = 15,452n exact match).
//    Composite-law prediction 14 confirmed.
//  - Part D asserts the assembled rows equal min(a+b-1, 2a, 3b) for
//    a=1..8, b=1..a+1 (b>=a+1 is 2a by the embedding theorem K2182 +
//    trivial upper bound, and min gives 2a there, so this covers all b).
//
// Also Part A: exhaustive cross-check of the GENERAL 2+1+1 cocircularity
// criterion for arbitrary column spacing (paper-derived):
//   2 points {u,v} in column c1, singles (c2,p), (c3,q), c1,c2,c3 distinct:
//   cocircular <=> d3*(P^2 - A^2 + 4*d2^2) = d2*(Q^2 - A^2 + 4*d3^2)
//   where A=v-u, P=2p-(u+v), Q=2q-(u+v), d2=c2-c1, d3=c3-c1.
// This generalizes K2184's spacing-(0,1,2) formulas (2A^2=8+P^2+Q^2 and
// 2P^2-Q^2=8+A^2) to arbitrary signed column offsets.
//
// Usage: node rows48_verify.js     (deterministic; no timestamps)
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const lines = [];
function log(s) { lines.push(s); console.log(s); }

// ---------- Part A: general 2+1+1 criterion, exhaustive cross-check ----------
function criterion211(c1, u, v, c2, p, c3, q) {
  const A = v - u, P = 2 * p - u - v, Q = 2 * q - u - v;
  const d2 = c2 - c1, d3 = c3 - c1;
  return d3 * (P * P - A * A + 4 * d2 * d2) === d2 * (Q * Q - A * A + 4 * d3 * d3);
}
function partA() {
  let total = 0, gtTrue = 0, mism = 0, predDisagree = 0;
  const R = 6; // columns and y-values in 0..5
  for (let c1 = 0; c1 < R; c1++) for (let c2 = 0; c2 < R; c2++) {
    if (c2 === c1) continue;
    for (let c3 = 0; c3 < R; c3++) {
      if (c3 === c1 || c3 === c2) continue;
      for (let u = 0; u < R - 1; u++) for (let v = u + 1; v < R; v++)
        for (let p = 0; p < R; p++) for (let q = 0; q < R; q++) {
          const pts = [[c1, u, 0], [c1, v, 0], [c2, p, 0], [c3, q, 0]];
          const r1 = forbidden4(...pts), r2 = forbidden4_rat(...pts);
          if (r1 !== r2) predDisagree++;
          const cr = criterion211(c1, u, v, c2, p, c3, q);
          total++;
          if (r2) gtTrue++;
          if (cr !== r2) mism++;
        }
    }
  }
  log('[A] general 2+1+1 criterion exhaustive cross-check (cols/y in 0..5):');
  log('[A]   configs=' + total + ' cocircular(by ablib)=' + gtTrue +
      ' criterion-vs-ablib mismatches=' + mism +
      ' ablib-internal disagreements=' + predDisagree);
  return mism === 0 && predDisagree === 0;
}

// ---------- Part B: independent UNSAT enumerations (rows a=4,5) ----------
function profileOf(pts) {
  const cnt = new Map();
  for (const [x] of pts) cnt.set(x, (cnt.get(x) || 0) + 1);
  return [...cnt.values()].sort((a, b) => b - a).join('');
}
function quadTypes(pts) {
  // returns list of types for violating quads: '22' (2+2), '211', '1111'
  const n = pts.length, types = [];
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++)
    for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
      const q4 = [pts[i], pts[j], pts[k], pts[l]];
      if (forbidden4(...q4) || forbidden4_rat(...q4)) types.push(profileOf(q4));
    }
  return types;
}
function enumUNSAT(a, b, T) {
  // all T-subsets of the a*b cells with column heights <= 2; count clean configs.
  const n = a * b, idx = [];
  for (let i = 0; i < T; i++) idx.push(i);
  let configs = 0, clean = 0;
  const typeHisto = new Map();
  const height = new Array(a);
  while (true) {
    height.fill(0);
    let ok = true;
    for (const i of idx) {
      const x = Math.floor(i / b);
      if (++height[x] > 2) { ok = false; break; }
    }
    if (ok) {
      configs++;
      const pts = idx.map(i => [Math.floor(i / b), i % b, 0]);
      const types = quadTypes(pts);
      if (types.length === 0) clean++;
      const key = [...new Set(types)].sort().join('+') || 'CLEAN';
      typeHisto.set(key, (typeHisto.get(key) || 0) + 1);
    }
    // next combination
    let k = T - 1;
    while (k >= 0 && idx[k] === n - T + k) k--;
    if (k < 0) break;
    idx[k]++;
    for (let j = k + 1; j < T; j++) idx[j] = idx[j - 1] + 1;
  }
  log('[B] (' + a + ',' + b + ')@' + T + ' independent enumeration: height-ok configs=' +
      configs + ' clean(=valid T-point configs)=' + clean);
  const hs = [...typeHisto.entries()].sort((x, y) => (x[0] < y[0] ? -1 : 1));
  for (const [k2, v] of hs) log('[B]   violation-typeset ' + k2 + ': ' + v);
  return clean === 0;
}
function enum55x10() {
  // (5,5)@10: profile must be (2,2,2,2,2). Enumerate pair per column.
  const PAIRS = [];
  for (let y1 = 0; y1 < 5; y1++) for (let y2 = y1 + 1; y2 < 5; y2++) PAIRS.push([y1, y2]);
  const NP = PAIRS.length; // 10
  let configs = 0, clean = 0, distinctSum = 0;
  const assign = new Array(5).fill(0);
  while (true) {
    configs++;
    const pts = [];
    for (let x = 0; x < 5; x++) {
      const [y1, y2] = PAIRS[assign[x]];
      pts.push([x, y1, 0], [x, y2, 0]);
    }
    const sums = assign.map(i => PAIRS[i][0] + PAIRS[i][1]);
    if (new Set(sums).size === 5) distinctSum++;
    const types = quadTypes(pts);
    if (types.length === 0) clean++;
    // next assignment (base 10 over 5 digits)
    let x = 4;
    while (x >= 0 && assign[x] === NP - 1) x--;
    if (x < 0) break;
    assign[x]++;
    for (let j = x + 1; j < 5; j++) assign[j] = 0;
  }
  log('[B] (5,5)@10 profile-structured enumeration: configs=' + configs +
      ' (all-columns-full) clean=' + clean + ' distinct-pair-sum configs=' + distinctSum);
  return clean === 0;
}

// ---------- Part C: SAT witness re-verification (rows a=4..8) ----------
const WITNESSES = [
  // a=4, a=5 rows (new determination)
  { a: 4, b: 2, T: 5, w: [0, 1, 2, 5, 6], src: 'k2_4x2_5.json (tall kit)' },
  { a: 4, b: 3, T: 6, w: [0, 1, 4, 5, 6, 11], src: 'k5_4x3_6.json (tall kit)' },
  { a: 4, b: 4, T: 7, w: [0, 2, 4, 5, 10, 11, 12], src: 'k2_4x4_7.json (diagonal kit)' },
  { a: 4, b: 5, T: 8, w: [0, 1, 6, 7, 10, 14, 17, 19], src: 'k5_4x5_8.json (diagonal kit)' },
  { a: 5, b: 2, T: 6, w: [0, 2, 3, 4, 7, 9], src: 'k2_5x2_6.json (tall kit)' },
  { a: 5, b: 3, T: 7, w: [0, 1, 4, 5, 7, 11, 14], src: 'k5_5x3_7.json (tall kit)' },
  { a: 5, b: 4, T: 8, w: [0, 1, 5, 7, 9, 14, 16, 19], src: 'k5_5x4_8.json (tall kit)' },
  { a: 5, b: 5, T: 9, w: [0, 2, 5, 6, 11, 13, 19, 20, 23], src: 'k2_5x5_9.json (diagonal kit)' },
  { a: 5, b: 6, T: 10, w: [0, 2, 6, 7, 13, 15, 22, 23, 24, 29], src: 'k5_5x6_10.json (diagonal kit)' },
  // a=6 row (assembly of published values)
  { a: 6, b: 3, T: 8, w: [0, 1, 3, 7, 9, 11, 14, 17], src: 'k5_6x3_8.json (tall kit)' },
  { a: 6, b: 4, T: 9, w: [0, 1, 5, 6, 8, 14, 19, 22, 23], src: 'k5_6x4_9.json (tall kit)' },
  { a: 6, b: 5, T: 10, w: [0, 1, 6, 7, 10, 17, 19, 23, 26, 29], src: 'k5_6x5_10.json (tall kit)' },
  { a: 6, b: 6, T: 11, w: [0, 1, 7, 11, 12, 16, 20, 23, 27, 30, 32], src: 'k2_6x6_11.json (diagonal kit)' },
  { a: 6, b: 7, T: 12, w: [0, 1, 8, 12, 14, 18, 23, 26, 31, 34, 35, 37], src: 'k5_6x7_12.json (diagonal kit)' },
  // a=7 row (assembly of published values)
  { a: 7, b: 3, T: 9, w: [0, 1, 4, 6, 10, 14, 15, 17, 20], src: 'k5_7x3_9.json (tall kit)' },
  { a: 7, b: 4, T: 10, w: [0, 1, 5, 6, 9, 14, 19, 22, 23, 27], src: 'k5_7x4_10.json (tall kit)' },
  { a: 7, b: 5, T: 11, w: [0, 1, 6, 7, 11, 17, 23, 27, 28, 33, 34], src: 'k5_7x5_11.json (tall kit)' },
  { a: 7, b: 6, T: 12, w: [0, 1, 7, 9, 12, 14, 23, 25, 29, 34, 36, 41], src: 'k5_7x6_12.json (tall kit)' },
  { a: 7, b: 7, T: 13, w: [0, 1, 7, 13, 19, 20, 24, 26, 29, 30, 39, 42, 46], src: 'k2_7x7_13.json (diagonal kit)' },
  { a: 7, b: 8, T: 14, w: [0, 1, 9, 15, 17, 18, 29, 31, 35, 38, 40, 44, 48, 50], src: 'k5_7x8_14.json (tall kit)' },
  // a=8 row
  { a: 8, b: 3, T: 9, w: [0, 1, 3, 7, 10, 14, 17, 20, 21], src: 'k5_8x3_9.json (tall kit)' },
  { a: 8, b: 4, T: 11, w: [0, 1, 5, 9, 11, 14, 16, 22, 23, 24, 31], src: 'k5_8x4_11.json (tall kit)' },
  { a: 8, b: 5, T: 12, w: [0, 1, 7, 9, 11, 17, 23, 26, 28, 30, 33, 39], src: 'k5_8x5_12.json (tall kit)' },
  { a: 8, b: 6, T: 13, w: [0, 1, 6, 10, 16, 17, 20, 24, 33, 35, 39, 44, 47], src: 'k5_8x6_13.json (tall kit)' },
  { a: 8, b: 7, T: 14, w: [0, 1, 7, 13, 19, 20, 24, 26, 29, 39, 42, 46, 53, 54], src: 'k5_8x7_14.json (NEW: this session, colprof5k2 2,467n)' },
  { a: 8, b: 8, T: 15, w: [0, 1, 9, 13, 17, 23, 29, 38, 39, 40, 42, 52, 55, 56, 59], src: 'k2_8x8_15.json (diagonal kit)' },
  { a: 8, b: 9, T: 16, w: [0, 1, 10, 16, 19, 21, 32, 34, 39, 42, 47, 53, 60, 62, 63, 65], src: 'k5_8x9_16.json (tall kit)' },
];
function partC() {
  let allOK = true;
  for (const { a, b, T, w, src } of WITNESSES) {
    const pts = w.map(i => [Math.floor(i / b), i % b, 0]);
    let ok = true;
    if (w.length !== T) ok = false;
    if (new Set(w).size !== T) ok = false;
    for (const [x, y] of pts) if (x < 0 || x >= a || y < 0 || y >= b) ok = false;
    const height = new Array(a).fill(0);
    for (const [x] of pts) if (++height[x] > 2) ok = false;
    let bad = 0, quads = 0, critMismatch = 0;
    const n = pts.length;
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++)
      for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
        quads++;
        const q4 = [pts[i], pts[j], pts[k], pts[l]];
        if (forbidden4(...q4) || forbidden4_rat(...q4)) bad++;
        // criterion cross-check on 2+1+1 quads (must say "not cocircular")
        const prof = profileOf(q4);
        if (prof === '211') {
          const byCol = new Map();
          for (const pt of q4) byCol.set(pt[0], (byCol.get(pt[0]) || []).concat([pt]));
          let c1 = null;
          for (const [c, list] of byCol) if (list.length === 2) c1 = c;
          const others = [...byCol.keys()].filter(c => c !== c1);
          const [u1, v1] = byCol.get(c1).map(pt => pt[1]).sort((x, y) => x - y);
          const p2 = byCol.get(others[0])[0][1], q2 = byCol.get(others[1])[0][1];
          if (criterion211(c1, u1, v1, others[0], p2, others[1], q2)) critMismatch++;
        }
      }
    if (bad !== 0 || critMismatch !== 0) ok = false;
    allOK = allOK && ok;
    log('[C] (' + a + ',' + b + ')@' + T + ' witness ' + src + ': points=' + w.length +
        ' quads=' + quads + ' violations=' + bad + ' criterion-mismatches=' + critMismatch +
        ' => ' + (ok ? 'OK' : 'BAD'));
  }
  return allOK;
}

// ---------- Part D: composite law assertion (a=1..8, b=1..a+1) ----------
function partD() {
  // assembled rows: ROWS[a-1][b-1] = cap2(a,b) for b=1..a+1
  // (b>=a+1 is 2a by embedding K2182 + trivial upper; min gives 2a there too)
  const ROWS = [
    [1, 2],                      // a=1
    [2, 3, 4],                   // a=2
    [3, 4, 5, 6],                // a=3
    [3, 5, 6, 7, 8],             // a=4
    [3, 6, 7, 8, 9, 10],         // a=5
    [3, 6, 8, 9, 10, 11, 12],    // a=6
    [3, 6, 9, 10, 11, 12, 13, 14],   // a=7
    [3, 6, 9, 11, 12, 13, 14, 15, 16], // a=8
  ];
  let ok = true, checked = 0;
  for (let a = 1; a <= 8; a++) {
    const row = ROWS[a - 1];
    if (row.length !== a + 1) { ok = false; log('[D] a=' + a + ' row length wrong'); continue; }
    for (let b = 1; b <= a + 1; b++) {
      const law = Math.min(a + b - 1, 2 * a, 3 * b);
      checked++;
      if (row[b - 1] !== law) { ok = false; log('[D] MISMATCH a=' + a + ' b=' + b + ' row=' + row[b - 1] + ' law=' + law); }
    }
  }
  log('[D] composite law cap2(a,b)=min(a+b-1,2a,3b) asserted for a=1..8, b=1..a+1: ' +
      checked + ' cells checked => ' + (ok ? 'ALL MATCH' : 'MISMATCHES'));
  return ok;
}

// ---------- main ----------
log('rows48_verify.js start (cap2 rows a=4..8 — independent verification route)');
let ok = true;
log('--- Part A: general 2+1+1 criterion ---');
ok = partA() && ok;
log('--- Part B: independent UNSAT enumerations (rows a=4,5) ---');
ok = enumUNSAT(4, 2, 6) && ok;
ok = enumUNSAT(5, 2, 7) && ok;
ok = enumUNSAT(4, 3, 7) && ok;
ok = enumUNSAT(5, 3, 8) && ok;
ok = enumUNSAT(4, 4, 8) && ok;
ok = enumUNSAT(5, 4, 9) && ok;
ok = enum55x10() && ok;
log('--- Part C: SAT witnesses (rows a=4..8, 27 witnesses) ---');
ok = partC() && ok;
log('--- Part D: composite law assertion ---');
ok = partD() && ok;
log('ALL ' + (ok ? 'PASS' : 'FAIL'));
require('fs').writeFileSync(__dirname + '/rows48_result.txt', lines.join('\n') + '\n');
