// crosscheck.js — G1 gate: my BigInt factorization pipeline (first_occurrence.js)
// vs the repo's root-sieve census engine (factor_mult.js, K8269 kit) on:
//   (a) ALL s in [3, 1e5]  — full factorization lists + mult compared
//   (b) 3000 random s in [1e5, 1e6] — mult compared
//   (c) aggregate census stats at Smax=1e6 (T, N, firstOccurrence) vs published values
'use strict';
const { census } = require('../ref/factor_mult.js');
const { factorS, multFromFac } = require('./first_occurrence.js');

let fails = 0;
function cmpFac(s, mine, theirs) {
  // mine: [[BigInt p, e]], theirs: [[Number p, e]]
  // compare odd parts; 2-exponent compared separately
  const a = mine.filter(([p]) => p !== 2n).map(([p, e]) => [p.toString(), e]).sort();
  const b = theirs.filter(([p]) => p !== 2).map(([p, e]) => [String(p), e]).sort();
  const a2m = (mine.find(([p]) => p === 2n) || [0n, 0])[1];
  const a2t = (theirs.find(([p]) => p === 2) || [0, 0])[1];
  if (a2m !== a2t) return false;
  if (a.length !== b.length) return false;
  for (let i = 0; i < a.length; i++) {
    if (a[i][0] !== b[i][0] || a[i][1] !== b[i][1]) return false;
  }
  return true;
}

// (a) exhaustive s <= 1e5
const S1 = 100000;
const r1 = census(S1, { dump: true });
let mismA = 0, mismFac = 0;
for (let s = 3; s <= S1; s++) {
  const { fac } = factorS(s);
  const { mult } = multFromFac(fac);
  const d = r1.dump.get(s);
  if (mult !== d.mult) {
    mismA++;
    if (mismatches < 5) console.log('MULT MISMATCH s=' + s + ' mine=' + mult + ' theirs=' + d.mult);
  }
  if (!cmpFac(s, fac, d.f)) {
    mismFac++;
    if (mismFac <= 5) console.log('FAC MISMATCH s=' + s + ' mine=' + JSON.stringify(fac.map(x => [x[0].toString(), x[1]])) + ' theirs=' + JSON.stringify(d.f));
  }
}
var mismatches = mismA;
console.log(`(a) exhaustive s<=${S1}: mult mismatches=${mismA}, factorization mismatches=${mismFac}`);

// (b) random s in [1e5, 1e6]
const S2 = 1000000;
const r2 = census(S2, { dump: true });
let seed = 123456789;
function rnd() { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed; }
let mismB = 0, tested = 0;
for (let i = 0; i < 3000; i++) {
  const s = 100000 + (rnd() % (S2 - 100000));
  const { fac } = factorS(s);
  const { mult } = multFromFac(fac);
  const d = r2.dump.get(s);
  tested++;
  if (mult !== d.mult) { mismB++; if (mismB <= 5) console.log('MULT MISMATCH s=' + s + ' mine=' + mult + ' theirs=' + d.mult); }
}
console.log(`(b) ${tested} random s in [1e5,1e6]: mult mismatches=${mismB}`);

// (c) aggregates at 1e6 vs published census (K8269 kit: T=247880 N=130262)
console.log(`(c) census(1e6): T=${r2.T} N=${r2.N} (published: T=247880 N=130262) ` + ((r2.T === 247880 && r2.N === 130262) ? 'MATCH' : 'MISMATCH'));
const fo = [...r2.firstOcc.entries()].sort((x, y) => x[0] - y[0]).map(([m, s]) => m + '@' + s).join(' ');
console.log('    firstOccurrence: ' + fo);
const ok = (mismA === 0 && mismFac === 0 && mismB === 0 && r2.T === 247880 && r2.N === 130262);
console.log(ok ? 'G1 PASS' : 'G1 FAIL');
process.exit(ok ? 0 : 1);
