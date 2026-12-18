'use strict';
// Anchor cross-check: my computations vs published 0900z census (q0=1 failures).
// Also: Lemma S internal consistency (fail(2*l*p^2) == fail(l*p^2)),
// brute-force validation of mismatch classes, and witness-window structure
// of the new split-rest failures.
const L = require('./lib.js');
const fs = require('fs');

const census = JSON.parse(fs.readFileSync('anchor-q012-census.json', 'utf8'));
const split = JSON.parse(fs.readFileSync('out-split-scaling.json', 'utf8'));
const inert = JSON.parse(fs.readFileSync('out-inert-scaling.json', 'utf8'));

// census q0=1 failures: key m -> {W, d, size}
const censusByM = new Map();
for (const f of census.allFailures) {
  if (f.q0 !== 1) continue;
  censusByM.set(f.m, f);
}
console.log('census q0=1 failures:', censusByM.size, '(expect 1115)');

// ---------- (A) my classes with m <= 6324 vs census ----------
let aChecked = 0, aBad = 0;
function checkAgainstCensus(m, W, D, fail, tag) {
  if (m > 6324) return; // M = m^2 > 4e7 outside census
  aChecked++;
  const cf = censusByM.get(m);
  if (fail && !cf) { console.log('ANCHOR: my fail but census no, m=' + m, tag); aBad++; }
  if (!fail && cf) { console.log('ANCHOR: census fail but mine no, m=' + m, tag); aBad++; }
  if (fail && cf && (cf.W !== W || cf.d !== D)) { console.log('ANCHOR: WD diff m=' + m, cf.W, cf.d, W, D); aBad++; }
}
for (const c of split.classes) checkAgainstCensus(c.m, c.W, c.D, c.fail, c.tag + ' p' + c.p);
for (const c of inert.family) checkAgainstCensus(c.m, c.W, c.D, c.fail, 'inert p' + c.p);
console.log('(A) in-census-range classes checked:', aChecked, 'bad:', aBad);

// ---------- (B) all census q0=1 square-M failures: decompose m ----------
// m = 2^a * prod(q^f, q≡3) * prod(l^h, l≡1). Verify: split part is a single
// prime squared (p^2) or single prime (p) [fam12] etc. Count structure.
function factorize(n) {
  const f = {};
  for (let d = 2; d * d <= n; d++) { while (n % d === 0) { f[d] = (f[d] || 0) + 1; n /= d; } }
  if (n > 1) f[n] = (f[n] || 0) + 1;
  return f;
}
const structCount = {};
for (const [m, f] of censusByM) {
  const fac = factorize(m);
  const split = Object.entries(fac).filter(([p, e]) => p % 4 === 1);
  const sig = split.map(([p, e]) => e).sort().join(',');
  structCount[sig] = (structCount[sig] || 0) + 1;
}
console.log('(B) census q0=1 failure m split-exponent signatures:', JSON.stringify(structCount));

// ---------- (C) Lemma S internal consistency: 2*l*p^2 vs l*p^2 ----------
let cChecked = 0, cBad = 0;
const byKey = new Map();
for (const c of split.classes) byKey.set(c.tag + ':p' + c.p + ':l' + c.l + ':h' + c.h, c);
for (const c of split.classes) {
  if (c.tag === '2l*p^2') {
    const l = c.l / 2;
    const twin = byKey.get('l*p^2:p' + c.p + ':l' + l + ':h1');
    if (!twin) continue;
    cChecked++;
    if (twin.fail !== c.fail || twin.W * 2 !== c.W || twin.D * 2 !== c.D) {
      console.log('(C) LemmaS consistency FAIL p', c.p, 'l', l); cBad++;
    }
  }
}
console.log('(C) 2l/l twin pairs checked:', cChecked, 'bad:', cBad);

// ---------- (D) brute-force validation of mismatch classes (size 60/100) ----------
const anchor20 = JSON.parse(fs.readFileSync('anchor-fam20-pmax3000.json', 'utf8'));
const SPLITP = {};
for (const rec of anchor20) SPLITP[rec.p] = [rec.u, rec.v];
function splitUV(l) { return SPLITP[l] || L.cornacchia(l); }
let dChecked = 0, dBad = 0;
const bruteReport = [];
// recompute mismatches: fail vs expected (p^2 fail)
const pFail = new Map(anchor20.map(r => [r.p, r.fail]));
const mismatchClasses = split.classes.filter(c => c.fail !== pFail.get(c.p));
console.log('mismatch classes:', mismatchClasses.length);
const size60mm = mismatchClasses.filter(c => c.size === 60);
const size100mm = mismatchClasses.filter(c => c.size === 100);
console.log('size60 mismatches:', size60mm.length, 'size100:', size100mm.length, 'size180:', mismatchClasses.filter(c => c.size === 180).length);
// brute all size-60 mismatches + first 8 size-100 mismatches
function rebuild(c) {
  const [u, v] = SPLITP[c.p];
  if (c.tag === 'l*p^2') { const [lu, lv] = splitUV(c.l); return L.assembleCircleClass([[lu, lv, 1], [u, v, 2]], 1); }
  if (c.tag === 'l^2*p^2') { const [lu, lv] = splitUV(c.l); return L.assembleCircleClass([[lu, lv, 2], [u, v, 2]], 1); }
  if (c.tag === '2l*p^2') { const [lu, lv] = splitUV(c.l / 2); return L.assembleCircleClass([[lu, lv, 1], [u, v, 2]], 2); }
  // l1*l2
  const fac = factorize(c.l);
  const list = Object.entries(fac).map(([pr, e]) => { const [x, y] = splitUV(+pr); return [x, y, e]; });
  return L.assembleCircleClass([...list, [u, v, 2]], 1);
}
for (const c of size60mm) {
  const pts = rebuild(c);
  const rb = L.WDBrute(pts);
  dChecked++;
  if (rb.W !== c.W || rb.D !== c.D || rb.fail !== c.fail) { console.log('(D) BRUTE MISMATCH', JSON.stringify(c), JSON.stringify(rb)); dBad++; }
}
for (const c of size100mm.slice(0, 8)) {
  const pts = rebuild(c);
  const rb = L.WDBrute(pts);
  dChecked++;
  if (rb.W !== c.W || rb.D !== c.D || rb.fail !== c.fail) { console.log('(D) BRUTE MISMATCH', JSON.stringify(c), JSON.stringify(rb)); dBad++; }
}
console.log('(D) brute-validated mismatch classes:', dChecked, 'bad:', dBad);

// ---------- (E) witness-window structure of new failures ----------
// for each split-rest failure: does the witness window contain the top axis
// point (0, m)? eps=1 pattern check.
let eChecked = 0, eTopAxis = 0, eNoTop = 0;
const witnessDetails = [];
for (const c of split.classes) {
  if (!c.fail) continue;
  const pts = rebuild(c);
  const wc = L.witnessCheck(pts, c.W);
  // find all witness chords and check window contents
  const n = pts.length, half = c.W / 2;
  const found = [];
  const byY = Array.from({ length: n }, (_, i) => i).sort((a, b) => pts[a][1] - pts[b][1] || pts[a][0] - pts[b][0]);
  let i = 0;
  while (i < n) {
    let j = i;
    while (j < n && pts[byY[j]][1] === pts[byY[i]][1]) j++;
    for (let a2 = i; a2 < j; a2++) for (let b2 = a2 + 1; b2 < j; b2++) {
      const A = pts[byY[a2]], C = pts[byY[b2]];
      if (Math.abs(C[0] - A[0]) !== c.W) continue;
      const mx = (A[0] + C[0]) / 2, my = A[1];
      const inwin = pts.filter(p => Math.abs(p[0] - mx) + Math.abs(p[1] - my) <= half);
      found.push({ type: 'h', mid: [mx, my], pts: inwin.length, hasTop: inwin.some(p => p[0] === 0 && p[1] === c.m) });
    }
    i = j;
  }
  const byX = Array.from({ length: n }, (_, i2) => i2).sort((a, b) => pts[a][0] - pts[b][0] || pts[a][1] - pts[b][1]);
  i = 0;
  while (i < n) {
    let j = i;
    while (j < n && pts[byX[j]][0] === pts[byX[i]][0]) j++;
    for (let a2 = i; a2 < j; a2++) for (let b2 = a2 + 1; b2 < j; b2++) {
      const A = pts[byX[a2]], C = pts[byX[b2]];
      if (Math.abs(C[1] - A[1]) !== c.W) continue;
      const my = (A[1] + C[1]) / 2, mx = A[0];
      const inwin = pts.filter(p => Math.abs(p[0] - mx) + Math.abs(p[1] - my) <= half);
      found.push({ type: 'v', mid: [mx, my], pts: inwin.length, hasTop: inwin.some(p => p[0] === 0 && p[1] === c.m) });
    }
    i = j;
  }
  const witnessing = found.filter(f => f.pts >= 5);
  eChecked++;
  if (witnessing.length === 0) { console.log('(E) NO WITNESS?!', JSON.stringify(c)); }
  const anyTop = witnessing.some(f => f.hasTop);
  if (anyTop) eTopAxis++; else eNoTop++;
  if (witnessDetails.length < 40) witnessDetails.push({ ...c, chords: found.length, witnessing: witnessing.length, anyTop, sample: witnessing.slice(0, 2) });
}
console.log('(E) split-rest failures checked:', eChecked, 'with top-axis witness:', eTopAxis, 'without:', eNoTop);

fs.writeFileSync('out-anchor-check.json', JSON.stringify({
  A: { checked: aChecked, bad: aBad },
  B: structCount,
  C: { checked: cChecked, bad: cBad },
  D: { checked: dChecked, bad: dBad },
  E: { checked: eChecked, topAxis: eTopAxis, noTop: eNoTop, details: witnessDetails },
}, null, 1));
console.log('saved out-anchor-check.json');