// quartet_products.js — K1948 follow-up: verify the quartet structure behind
// neg-neg same-w span sharing (next-issue #1 preliminary investigation).
//
// Discovery (from e2_branch_table_16m.log minimum-span rows):
//   Two same-field pairs (A1,B1),(A2,B2) (A=neg, B=pos) form a QUARTET when
//   the two neg branches collide at a common w with EQUAL spans, and the two
//   pos branches collide at a common (different) w. All collision coordinates
//   are bilinear products of tau numerators/denominators:
//     w_neg  = -den(tau(A1)) * num(tau(B2))
//     r(A1)  =  den(tau(A1)) * num(tau(A2))      r(A2) = num(tau(A1)) * den(tau(A2))
//     w_pos  =  num(tau(A1)) * den(tau(B2))
//     span(B1) = r(A2)   (crossed),  span(B2) = r(A1)  (crossed)
//   and both collisions have equal spans on the neg side.
//
// Run: node scripts/quartet_products.js

'use strict';
const fs = require('fs');

// tau values (p>=q convention) from same_field_pairs_16m.log S7 (published)
const TAU = {
  'neg(53,41)':      [-6n, 47n],
  'pos(65,29)':      [47n, 18n],
  'neg(33973,17876)': [-16097n, 51849n],
  'pos(16690,593)':  [17283n, 16097n],
  'neg(65,41)':      [-12n, 53n],
  'pos(89,17)':      [53n, 36n],
  'neg(46804,28013)': [-18791n, 74817n],
  'pos(21865,3074)': [24939n, 18791n],
  'neg(5,4)':        [-1n, 9n],
  'pos(2,1)':        [3n, 1n],
};

// observed minimum-span rows from e2_branch_table_16m.log (published):
// branch -> [w, r, span] at the branch's minimum-span point
const OBS = {
  'neg(53,41)':      [-812301n, 756559n, 891686n],
  'neg(33973,17876)': [-812301n, 311094n, 891686n],
  'pos(65,29)':      [96582n, null, 311094n],   // r not needed for pos rows
  'pos(16690,593)':  [96582n, null, 756559n],
  'neg(65,41)':      [-1321767n, 995923n, 1495001n],
  'neg(46804,28013)': [-1321767n, 897804n, 1495001n],
  'pos(89,17)':      [225492n, null, 897804n],
  'pos(21865,3074)': [225492n, null, 995923n],
};

function num(b) { return TAU[b][0] < 0n ? -TAU[b][0] : TAU[b][0]; }
function den(b) { return TAU[b][1]; }

let BAD = 0;
function check(name, got, want) {
  const ok = got === want;
  if (!ok) { BAD++; console.log('  BAD ' + name + ': got ' + got + ' want ' + want); }
  else console.log('  OK  ' + name + ' = ' + got);
}

function quartet(tag, A1, B1, A2, B2) {
  console.log('Quartet ' + tag + ': (' + A1 + ',' + B1 + ') x (' + A2 + ',' + B2 + ')');
  // neg-neg collision at common w, equal spans
  check('w(A1)==w(A2) (common w)', OBS[A1][0], OBS[A2][0]);
  check('span(A1)==span(A2) (equal spans)', OBS[A1][2], OBS[A2][2]);
  // bilinear product identities
  check('w_neg = -den(tau(A1))*num(tau(B2))', -den(A1) * num(B2), OBS[A1][0]);
  check('r(A1) = den(tau(A1))*num(tau(A2))', den(A1) * num(A2), OBS[A1][1]);
  check('r(A2) = num(tau(A1))*den(tau(A2))', num(A1) * den(A2), OBS[A2][1]);
  // pos-pos collision at common w
  check('w(B1)==w(B2) (common w)', OBS[B1][0], OBS[B2][0]);
  check('w_pos = num(tau(A1))*den(tau(B2))', num(A1) * den(B2), OBS[B1][0]);
  // crossed span/r matching
  check('span(B1) = r(A2) (crossed)', OBS[B1][2], OBS[A2][1]);
  check('span(B2) = r(A1) (crossed)', OBS[B2][2], OBS[A1][1]);
  // within-pair reciprocity (K1948 S7, re-checked here)
  function tauProd(x, y) {
    const n1 = TAU[x][0] * TAU[y][1], d1 = TAU[x][1] * TAU[y][0];
    return [n1, d1]; // tau(x)*tau(y) = n1/d1... careful: tau = num/den with sign on num
  }
  // tau(x)*tau(y) with signed numerators:
  function prod(x, y) { return [TAU[x][0] * TAU[y][0], TAU[x][1] * TAU[y][1]]; }
  // tau(x)*tau(y) = -1/3  <=>  3*num(x)*num(y) == -den(x)*den(y)
  const p1 = prod(A1, B1), p2 = prod(A2, B2);
  check('tau(A1)*tau(B1) = -1/3 (3*n1*n2 == -d1*d2)', p1[0] * 3n, -p1[1]);
  check('tau(A2)*tau(B2) = -1/3 (3*n1*n2 == -d1*d2)', p2[0] * 3n, -p2[1]);
  // cross products (structure, not claims): tau(A1)*tau(A2), tau(B1)*tau(B2)
  const pa = prod(A1, A2), pb = prod(B1, B2);
  console.log('  obs tau(A1)*tau(A2) = ' + pa[0] + '/' + pa[1] + '  tau(B1)*tau(B2) = ' + pb[0] + '/' + pb[1]);
  // neg-side equal spans also equal to... (observation only)
  console.log('  obs shared neg span = ' + OBS[A1][2] + '; pos spans ' + OBS[B1][2] + ', ' + OBS[B2][2]);
  console.log('');
}

// D values from same_field_pairs_16m.log S2 (published) for cross-field check
const D = {
  'neg(53,41)': 4096105n,
  'pos(65,29)': 36864945n,
  'neg(33973,17876)': 13523770535366610n,
  'pos(16690,593)': 1502641170596290n,
  'neg(65,41)': 4032145n,
  'pos(89,17)': 36289305n,
  'neg(46804,28013)': 198279792115831170n,
  'pos(21865,3074)': 22031088012870130n,
};
function isSquareRational(d1, d2) {
  // d2/d1 = (y/x)^2 with integers iff d1*d2 is a perfect square (and d1,d2>0)
  const g = (a, b) => b ? g(b, a % b) : a;
  const gg = g(d1, d2), x = d1 / gg, y = d2 / gg;
  // y/x square in Q iff x*y is a perfect square
  const p = x * y;
  let lo = 1n, hi = p;
  while (lo <= hi) { const m = (lo + hi) / 2n, s = m * m;
    if (s === p) return true; if (s < p) lo = m + 1n; else hi = m - 1n; }
  return false;
}

console.log('# quartet_products: bilinear tau-product structure of same-w collisions');
console.log('# inputs: e2_branch_table_16m.log min-span rows + same_field_pairs_16m.log S7 tau values (both published in K1947/K1948 kits)');
console.log('');
quartet('Q1', 'neg(53,41)', 'pos(65,29)', 'neg(33973,17876)', 'pos(16690,593)');
quartet('Q2', 'neg(65,41)', 'pos(89,17)', 'neg(46804,28013)', 'pos(21865,3074)');

console.log('Cross-field check (quartet links DIFFERENT fields):');
console.log('  Q1: D(A2)/D(A1) rational square? ' + isSquareRational(D['neg(53,41)'], D['neg(33973,17876)']) + ' (expect false)');
console.log('  Q1: D(B2)/D(B1) rational square? ' + isSquareRational(D['pos(65,29)'], D['pos(16690,593)']) + ' (expect false)');
console.log('  Q2: D(A2)/D(A1) rational square? ' + isSquareRational(D['neg(65,41)'], D['neg(46804,28013)']) + ' (expect false)');
console.log('  Q2: D(B2)/D(B1) rational square? ' + isSquareRational(D['pos(89,17)'], D['pos(21865,3074)']) + ' (expect false)');
console.log('');

// third same-w collision (degenerate): w=-3, neg(1,1) & neg(5,4), both span 3
console.log('Degenerate third neg-neg same-w collision (observation):');
console.log('  w=-3: neg(1,1) span 3, neg(5,4) span 3 (neg(1,1) has no pos(p,q) partner; Phi=(9,1,0) degenerate)');
console.log('  -den(tau(neg(5,4)))*num(tau(pos(2,1))) = ' + (-den('neg(5,4)') * num('pos(2,1)')) + ' (vs w=-3: partial structure only)');
console.log('');

// pos-pos same-w collision NOT explained by quartets (observation):
console.log('Unexplained pos-pos same-w collision (no same-field pairs involved):');
console.log('  w=8953896: pos(257,34) span 35052696, pos(301729,60817) span 40423879 (spans differ; neither branch in the 14 same-field pairs)');
console.log('');

console.log('TOTAL_BAD=' + BAD);
