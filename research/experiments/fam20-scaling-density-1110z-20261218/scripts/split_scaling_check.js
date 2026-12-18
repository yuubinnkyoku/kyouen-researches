'use strict';
// Split-rest scaling: X_{l*m} = l * (X_m ∪ e^{2iθ_l} X_m ∪ e^{-2iθ_l} X_m) for
// l ≡ 1 mod 4 prime (Lemma R, universal). Empirical test of the scaling
// conjecture "X_{rest*p^2} fails <=> X_{p^2} fails" for SPLIT rests, far beyond
// the census range (m up to l^2*p^2 ~ 2.2e8, M = m^2 ~ 5e16).
// Also records whether W(X_{l*p^2}) = l * W(X_{p^2}) exactly (multiplicativity).
const L = require('./lib.js');
const fs = require('fs');

const anchor = JSON.parse(fs.readFileSync('anchor-fam20-pmax3000.json', 'utf8'));
const t0 = Date.now();
const out = { classes: [], summary: {}, meta: {} };
const key = s => s.map(p => p.join(',')).sort().join(';');

// split primes with (u,v)
const SPLITP = {};
for (const rec of anchor) SPLITP[rec.p] = [rec.u, rec.v];
function splitUV(l) {
  if (SPLITP[l]) return SPLITP[l];
  return L.cornacchia(l);
}

// ---------- validation A: assembly vs direct scan (small m) ----------
let valA = 0, valAbad = 0;
const smallClasses = [];
for (const rec of anchor) {
  const { p, u, v } = rec;
  for (const l of [5, 13, 17, 29, 37, 41, 53, 61]) {
    if (l === p) continue;
    const m = l * p * p;
    if (m > 300000) continue;
    const [lu, lv] = splitUV(l);
    const pts = L.assembleCircleClass([[lu, lv, 1], [u, v, 2]], 1);
    const scan = L.scanCircleClass(m);
    if (pts.length !== 60 || key(pts) !== key(scan)) { console.log('VALA MISMATCH', p, l); valAbad++; }
    valA++;
    smallClasses.push({ p, l, pts });
  }
}
console.log('validation A (assembly vs scan):', valA, 'bad', valAbad);

// ---------- validation B: fast W vs brute on real classes ----------
let valB = 0, valBbad = 0;
for (const { p, l, pts } of smallClasses.slice(0, 3)) {
  const rb = L.WDBrute(pts), rf = L.WD(pts);
  if (rb.W !== rf.W || rb.D !== rf.D) { console.log('VALB MISMATCH', p, l); valBbad++; }
  valB++;
  console.log('valB p', p, 'l', l, 'W', rf.W, 'D', rf.D, 'fail', rf.fail, 'ms', Date.now() - t0);
}
// one 100-point class brute (C(100,5)=75M)
{
  const rec = anchor[5]; // p=41
  const [lu, lv] = splitUV(5);
  const pts = L.assembleCircleClass([[lu, lv, 2], [rec.u, rec.v, 2]], 1);
  console.log('100pt class size', pts.length);
  const rb = L.WDBrute(pts), rf = L.WD(pts);
  if (rb.W !== rf.W || rb.D !== rf.D) { console.log('VALB100 MISMATCH'); valBbad++; }
  valB++;
  console.log('valB100 W', rf.W, 'D', rf.D, 'fail', rf.fail, 'bruteW', rb.W, 'bruteD', rb.D, 'ms', Date.now() - t0);
}
out.validation = { assemblyVsScan: { checked: valA, bad: valAbad }, fastVsBrute: { checked: valB, bad: valBbad } };

// ---------- main runs ----------
function classify(splitList, inertScale, m, tag) {
  const pts = L.assembleCircleClass(splitList, inertScale);
  const r = L.WD(pts);
  const wc = L.witnessCheck(pts, r.W);
  return { tag, m, size: pts.length, W: r.W, D: r.D, fail: r.fail, witnessAgrees: wc.witness === r.fail, witness: wc.witness };
}

// family 1: l * p^2 (60 points)
const L1 = [5, 13, 17, 29, 37, 41, 53, 61];
// family 2: l^2 * p^2 (100 points)
const L2 = [5, 13, 17];
// family 3: l1*l2*p^2 (180 points)
const L3 = [[5, 13], [5, 17], [13, 17]];
// family 4 (control): 2*l*p^2 — inert 2 times split; by Lemma S equals 2*X_{l p^2}
const L4 = [10, 26];

let n = 0, mismatches = 0, wMult = 0, wMultBad = 0;
for (const rec of anchor) {
  const { p, u, v, W, D, fail } = rec;
  const base = L.assembleCircleClass([[u, v, 2]], 1);
  const rBase = L.WD(base);
  if (rBase.W !== W || rBase.D !== D || rBase.fail !== fail) throw new Error('base mismatch ' + p);
  const rows = [];
  for (const l of L1) {
    if (l === p) continue;
    const [lu, lv] = splitUV(l);
    const row = classify([[lu, lv, 1], [u, v, 2]], 1, l * p * p, 'l*p^2');
    rows.push({ l, h: 1, row });
  }
  for (const l of L2) {
    if (l === p) continue;
    const [lu, lv] = splitUV(l);
    rows.push({ l, h: 2, row: classify([[lu, lv, 2], [u, v, 2]], 1, l * l * p * p, 'l^2*p^2') });
  }
  for (const [l1, l2] of L3) {
    if (l1 === p || l2 === p) continue;
    const [u1, v1] = splitUV(l1), [u2, v2] = splitUV(l2);
    rows.push({ l: l1 * l2, h: 1, row: classify([[u1, v1, 1], [u2, v2, 1], [u, v, 2]], 1, l1 * l2 * p * p, 'l1*l2*p^2') });
  }
  for (const rl of L4) {
    const l = rl / 2;
    if (l === p) continue;
    const [lu, lv] = splitUV(l);
    rows.push({ l: rl, h: 1, inert: 2, row: classify([[lu, lv, 1], [u, v, 2]], 2, rl * p * p, '2l*p^2') });
  }
  for (const { l, h, row, inert } of rows) {
    // scale = m / p^2 (= l, l^2, l1*l2, or 2l). FIX 2026-12-18: was
    // (inert||1)*l, which was wrong for l^2 rows (gave l, not l^2) and 2l
    // rows (gave 2*rl, not rl). Only expW/expD bookkeeping was affected;
    // W/D/fail/witness values were always correct.
    const scale = row.m / (p * p);
    const expectFail = fail;
    if (row.fail !== expectFail) {
      mismatches++;
      console.log('SCALING MISMATCH', row.tag, 'p', p, 'l', l, 'm', row.m, 'fail', row.fail, 'expected', expectFail);
    }
    if (!row.witnessAgrees) { console.log('WITNESS DISAGREE', row.tag, p, l); mismatches++; }
    if (row.W !== scale * W) { wMultBad++; } else { wMult++; }
    out.classes.push({ p, l, h, tag: row.tag, m: row.m, size: row.size, W: row.W, expW: scale * W, D: row.D, expD: scale * D, fail: row.fail, witnessAgrees: row.witnessAgrees });
    n++;
  }
  if (p % 500 === 0) console.log('progress p', p, 'classes', n, 'ms', Date.now() - t0);
}
out.summary = {
  classesTested: n,
  scalingMismatches: mismatches,
  wMultiplicative: wMult, wNonMultiplicative: wMultBad,
  failCount: out.classes.filter(c => c.fail).length,
  elapsedMs: Date.now() - t0,
};
console.log(JSON.stringify(out.summary));
fs.writeFileSync('out-split-scaling.json', JSON.stringify(out));
console.log('done ms', Date.now() - t0);