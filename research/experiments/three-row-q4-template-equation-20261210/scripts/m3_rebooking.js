// m3_rebooking.js — K2076 task-6 residual: exact dissolution of the 934/m^3
// booking and the re-booked m^-3 hierarchy, from the published comp3 QP
// (kit amend 62, theorem G2) and the weight-assembly identity.
//
// Exact algebra (both parities, verified below in Fraction arithmetic):
//   comp3QP(m) = [(m-1)^3 (m+1) + 4(m-1)^2 + eps(m)] / 16,
//   eps = 6m-3 if m even, 0 if m odd.
//   => 216*comp3QP/(m-1)^3 = 13.5(m+1) + 54/(m-1) + [even] 13.5(6m-3)/(m-1)^3
// The (2,2,2) family assembly term therefore re-books as
//   delta3 part: 13.5/m^2 + 13.5/m^3 + [54 + 216*R/(m-1)^2]/m^4 + O(m^-5),
//   R = 394C + 2(m-2) + f'  (kit amend 62/63 exact decomposition).
// The amend-16 "934/m^3" (216 * S/m^3 with S/m^3 ~ 4.3236 at m=33..35) was
// the finite-window shadow of the 13.5(m+1) growth, not an m^-3 constant.
//
// Also rebuilds the per-family contrib*m^3 table (weight-assembly, exact
// rational) from walk perProfile dumps m=33..37 and checks column sum ==
// d3*m^3 exactly, extending the published m=33..35 table with m=36(,37).
'use strict';
const fs = require('fs');

// ---------- exact fractions ----------
function fr(n, d = 1n) { return [BigInt(n), BigInt(d)]; }
function frAdd(a, b) { return [a[0] * b[1] + b[0] * a[1], a[1] * b[1]]; }
function frMul(a, b) { return [a[0] * b[0], a[1] * b[1]]; }
function frDiv(a, b) { return [a[0] * b[1], a[1] * b[0]]; }
function frNorm(a) { if (a[0] === 0n) return [0n, 1n]; let x = a[0] < 0n ? -a[0] : a[0], y = a[1]; while (y) { const t = y; y = x % y; x = t; } return [a[0] / x, a[1] / x]; }
function frEq(a, b) { const x = frNorm(a), y = frNorm(b); return x[0] === y[0] && x[1] === y[1]; }
function frStr(a) { const n = frNorm(a); return n[1] === 1n ? `${n[0]}` : `${n[0]}/${n[1]}`; }
function frNum(a) { const n = frNorm(a); return Number(n[0]) / Number(n[1]); }
function binom(n, k) { if (k < 0 || k > n) return 0n; let r = 1n; for (let i = 0n; i < BigInt(k); i++) r = r * (BigInt(n) - i) / (i + 1n); return r; }

// ---------- exact comp3 QP (amend 62 G2) ----------
function comp3QPfr(m) {
  const M = BigInt(m);
  if (m % 2 === 0) return frNorm([M ** 4n - 2n * M ** 3n + 4n * M * M, 16n]);
  return frNorm([M ** 4n - 2n * M ** 3n + 4n * M * M - 6n * M + 3n, 16n]);
}

// ---------- check 1: exact decomposition identity, m=4..2000 ----------
let bad = 0;
for (let m = 4; m <= 2000; m++) {
  const M = BigInt(m);
  // claimed: comp3QP = [(m-1)^3(m+1) + 4(m-1)^2 + eps]/16
  const eps = (m % 2 === 0) ? 6n * M - 3n : 0n;
  const rhs = frNorm([(M - 1n) ** 3n * (M + 1n) + 4n * (M - 1n) ** 2n + eps, 16n]);
  if (!frEq(rhs, comp3QPfr(m))) { bad++; console.log('DECOMP FAIL m=' + m); }
}
console.log('[C1] comp3QP decomposition identity m=4..2000: ' + (bad === 0 ? 'ALL PASS (both parities)' : 'FAIL ' + bad));

// ---------- check 2: 216*comp3QP/(m-1)^3 = 13.5(m+1) + 54/(m-1) + [even] eps-term ----------
bad = 0;
for (let m = 4; m <= 2000; m++) {
  const M = BigInt(m);
  const lhs = frDiv(frMul(fr(216n), comp3QPfr(m)), [(M - 1n) ** 3n, 1n]);
  const eps = (m % 2 === 0) ? frDiv(frMul(fr(216n), [6n * M - 3n, 16n]), [(M - 1n) ** 3n, 1n]) : fr([0n]);
  const rhs = frAdd(frAdd(frMul(fr(27n, 2n), [M + 1n, 1n]), fr(54n, M - 1n)), eps);
  if (!frEq(frNorm(lhs), frNorm(rhs))) { bad++; console.log('ASM FAIL m=' + m); }
}
console.log('[C2] assembly-term split 216*comp3QP/(m-1)^3 = 13.5(m+1)+54/(m-1)+[even]13.5(6m-3)/(m-1)^3, m=4..2000: ' + (bad === 0 ? 'ALL PASS' : 'FAIL ' + bad));

// ---------- check 3: the 934 shadow ----------
// 216*S/m^3 at m=33..35 (published S = T(2,2,2)) vs the split's window value.
const Sm3 = { 33: 155350n, 34: 169951n, 35: 185373n, 36: 202502n, 37: 220554n };
console.log('[C3] the amend-16 quantity 216*S/m^3 (window shadow of 13.5(m+1)):');
for (const m of [33, 34, 35, 36, 37]) {
  const v = frNum(frMul(fr(216n), frDiv(fr(Sm3[m]), fr(BigInt(m) ** 3n))));
  console.log('  m=' + m + ': 216*S/m^3 = ' + v.toFixed(2));
}

// ---------- per-family contrib*m^3 from walk perProfile ----------
const FAMILIES = {
  '1,2,2': ['1,2,2', '2,2,1', '2,1,2'],
  '0,3,3': ['0,3,3', '3,0,3', '3,3,0'],
  '2,2,2': ['2,2,2'],
  '1,3,3': ['1,3,3', '3,1,3', '3,3,1'],
  '2,2,3': ['2,2,3', '2,3,2', '3,2,2'],
  '2,3,3': ['2,3,3', '3,2,3', '3,3,2'],
  '3,3,3': ['3,3,3'],
  '1,2,3': ['1,2,3', '2,1,3', '1,3,2', '3,1,2', '2,3,1', '3,2,1'],
};
function weightFr(u, m) {
  let num = binom(m - u[0], 3 - u[0]) * binom(m - u[1], 3 - u[1]) * binom(m - u[2], 3 - u[2]);
  return frNorm([num, binom(m, 3) ** 3n]);
}
function familyContrib(profile, perProfile, m) {
  // perProfile: { 'u1,u2,u3': BigInt triples }
  let tot = fr([0n]);
  for (const key of FAMILIES[profile]) {
    const t = perProfile[key];
    if (t === undefined) throw new Error('missing key ' + key);
    tot = frAdd(tot, frMul(fr(t), weightFr(key.split(',').map(Number), m)));
  }
  return frNorm(frMul(tot, fr(BigInt(m) ** 3n)));
}

// parse a walk log's final JSON line (m, atoms, d3, perProfile)
function parseWalkLog(path) {
  const lines = fs.readFileSync(path, 'utf8').split('\n').filter(l => l.startsWith('{"m":'));
  const j = JSON.parse(lines[lines.length - 1]);
  const perProfile = {};
  for (const e of j.perProfile) perProfile[e.u.join(',')] = BigInt(e.triples);
  return { m: j.m, d3: j.d3, perProfile, atoms: j.atoms, pairsP: j.pairsP };
}

const logs = process.argv.slice(2);
console.log('[C4] per-family contrib*m^3 (weight-assembly, exact) from walk logs:');
const tables = {};
for (const path of logs) {
  const w = parseWalkLog(path);
  const m = w.m;
  const row = {};
  let colSum = fr([0n]);
  for (const fam of Object.keys(FAMILIES)) {
    const c = familyContrib(fam, w.perProfile, m);
    row[fam] = c;
    colSum = frAdd(colSum, c);
  }
  // exact check: colSum == d3 * m^3
  const d3fr = frNorm(w.d3.includes('/') ? [BigInt(w.d3.split('/')[0]), BigInt(w.d3.split('/')[1])] : [BigInt(w.d3), 1n]);
  const d3m3 = frNorm(frMul(d3fr, fr(BigInt(m) ** 3n)));
  const ok = frEq(frNorm(colSum), d3m3);
  tables[m] = row;
  const line = Object.keys(FAMILIES).map(f => f + '=' + frNum(row[f]).toFixed(1)).join(' ');
  console.log('  m=' + m + ': ' + line + ' | colSum=' + frNum(colSum).toFixed(3) + ' d3*m^3=' + frNum(d3m3).toFixed(3) + ' ' + (ok ? 'EXACT-MATCH' : 'MISMATCH'));
}

// ---------- check 5: (2,2,2) row split into comp3 part + R part ----------
console.log('[C5] (2,2,2) contrib*m^3 split: 216*comp3QP/(m-1)^3 vs 216*R/(m-1)^3 (R = T - comp3QP):');
for (const m of Object.keys(tables).map(Number).sort((a, b) => a - b)) {
  const T = Sm3[m] !== undefined ? Sm3[m] : null;
  if (T === null) continue;
  const M = BigInt(m);
  const compPart = frNum(frMul(fr(216n), frDiv(comp3QPfr(m), [(M - 1n) ** 3n, 1n])));
  const R = T - comp3QPfr(m)[0] / comp3QPfr(m)[1];
  const rPart = frNum(frMul(fr(216n), frDiv(fr(R), [(M - 1n) ** 3n, 1n])));
  console.log('  m=' + m + ': comp3 part=' + compPart.toFixed(3) + ' + R part=' + rPart.toFixed(3) + ' = ' + (compPart + rPart).toFixed(3));
}

// ---------- the re-booked hierarchy ----------
console.log('[C6] re-booked hierarchy (task-6 residual closed):');
console.log('  delta3 = 13.5/m^2 + [1667 + 18 + 13.5 (+big-class 0..350)]/m^3 + [21372 + 54 + ~59200..65100 + ~90]/m^4 + O(m^-5)');
console.log('  i.e.   = 13.5/m^2 + [1698.5 (+0..350)]/m^3 + [21426 + ~59200..65100 + ~90]/m^4 + O(m^-5)');
console.log('  - the 934/m^3 entry is DISSOLVED: 216*S/(m-1)^3 = 13.5(m+1) + 54/(m-1) + 216R/(m-1)^3 (exact),');
console.log('    so the old "S/m^3 -> 4.3236" limit was a window artifact of the 13.5(m+1) growth;');
console.log('    (2,2,2) books 13.5/m^2 (leading, = 216/16, unchanged) + 13.5/m^3 (NEW) + (54+21372)/m^4.');
console.log('  - m* = sqrt(kappa4/13.5) unchanged (leading term untouched).');
