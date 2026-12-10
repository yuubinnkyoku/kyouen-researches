// extrapolate_test.js â out-of-sample test of quasipolynomial fits.
// Fits each (profile,comp) series on m = 4..FITMAX, then predicts the next
// available m values and compares exactly (BigInt fractions).
// A fit that verified in-sample but fails out-of-sample is an overfit
// artifact, not a true quasipolynomial.
// Usage: node extrapolate_test.js <fitmax> <log1> <log2> ...
'use strict';
const fs = require('fs');
function fr(n, d = 1n) { return [BigInt(n), BigInt(d)]; }
function frAdd(a, b) { const d = a[1] * b[1]; return [a[0] * b[1] + b[0] * a[1], d]; }
function frSub(a, b) { const d = a[1] * b[1]; return [a[0] * b[1] - b[0] * a[1], d]; }
function frMul(a, b) { return [a[0] * b[0], a[1] * b[1]]; }
function frDiv(a, b) { return [a[0] * b[1], b[0] * a[1]]; }
function frEq(a, b) { return a[0] * b[1] === b[0] * a[1]; }
function frStr(a) { return `${a[0]}/${a[1]}`; }
function polyInterp(xs, ys) {
  const n = xs.length; const A = [];
  for (let i = 0; i < n; i++) {
    const row = []; let xp = fr(1n);
    for (let j = 0; j < n; j++) { row.push(xp); xp = frMul(xp, fr(BigInt(xs[i]))); }
    row.push(fr(BigInt(ys[i]))); A.push(row);
  }
  for (let col = 0; col < n; col++) {
    let piv = -1;
    for (let r = col; r < n; r++) if (A[r][col][0] !== 0n) { piv = r; break; }
    if (piv < 0) return null;
    const t = A[col]; A[col] = A[piv]; A[piv] = t;
    for (let r = 0; r < n; r++) {
      if (r === col || A[r][col][0] === 0n) continue;
      const f = frDiv(A[r][col], A[col][col]);
      for (let c2 = col; c2 <= n; c2++) A[r][c2] = frSub(A[r][c2], frMul(f, A[col][c2]));
    }
  }
  const coeffs = [];
  for (let i = 0; i < n; i++) coeffs.push(frDiv(A[i][n], A[i][i]));
  return coeffs;
}
function polyEval(coeffs, x) {
  let s = fr(0n), xp = fr(1n);
  for (let j = 0; j < coeffs.length; j++) { s = frAdd(s, frMul(coeffs[j], xp)); xp = frMul(xp, fr(BigInt(x))); }
  return s;
}
function fitQuasi(series, maxDeg = 9) {
  const ms = Object.keys(series).map(Number).sort((a, b) => a - b);
  for (const p of [1, 2, 3, 6]) {
    for (let d = 0; d <= maxDeg; d++) {
      const classes = new Map();
      for (const m of ms) { const r = m % p; if (!classes.has(r)) classes.set(r, []); classes.get(r).push(m); }
      let ok = true; const fits = [];
      for (const [r, cm] of classes) {
        if (cm.length < d + 1) { ok = false; break; }
        const xs = cm.slice(0, d + 1); const ys = xs.map(m => series[m]);
        const coeffs = polyInterp(xs, ys);
        if (!coeffs) { ok = false; break; }
        for (const m of cm) if (!frEq(polyEval(coeffs, m), fr(BigInt(series[m])))) { ok = false; break; }
        if (!ok) break;
        fits.push({ r, coeffs });
      }
      if (!ok) continue;
      let common = fits.length > 0;
      for (let i = 1; i < fits.length; i++) if (!frEq(fits[i].coeffs[d], fits[0].coeffs[d])) common = false;
      return { p, d, fits, leadCommon: common };
    }
  }
  return null;
}
const FITMAX = parseInt(process.argv[2], 10);
const files = process.argv.slice(3);
const recs = [];
for (const f of files) for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
  const s = line.trim(); if (!s.startsWith('{')) continue;
  try { const o = JSON.parse(s); if (o.m !== undefined && o.perProfile) recs.push(o); } catch (e) {}
}
recs.sort((a, b) => a.m - b.m);
const seen = new Set(); const uniq = [];
for (const r of recs) { if (!seen.has(r.m)) { seen.add(r.m); uniq.push(r); } }
const train = uniq.filter(r => r.m <= FITMAX);
const test = uniq.filter(r => r.m > FITMAX);
console.log(`train m=${train.map(r => r.m).join(',')} test m=${test.map(r => r.m).join(',')}`);
const series = new Map(); const testMap = new Map();
const add = (map, key, m, v) => { if (!map.has(key)) map.set(key, {}); map.get(key)[m] = v; };
for (const r of train) for (const pp of r.perProfile) {
  const key = pp.u.join(',');
  for (let c = 0; c < 4; c++) add(series, key + '|C' + c, r.m, BigInt(pp.comp[c]));
  add(series, key, r.m, BigInt(pp.triples));
}
for (const r of test) for (const pp of r.perProfile) {
  const key = pp.u.join(',');
  for (let c = 0; c < 4; c++) add(testMap, key + '|C' + c, r.m, BigInt(pp.comp[c]));
  add(testMap, key, r.m, BigInt(pp.triples));
}
let nPass = 0, nFail = 0;
for (const [key, s] of [...series.entries()].sort((a, b) => a[0] < b[0] ? -1 : 1)) {
  const fit = fitQuasi(s);
  if (!fit) { console.log(`${key}\tNO-FIT(train)`); continue; }
  const tm = testMap.get(key) || {};
  const tms = Object.keys(tm).map(Number).sort((a, b) => a - b);
  if (tms.length === 0) { console.log(`${key}\tFIT p=${fit.p} d=${fit.d}\t(no test data)`); continue; }
  let allOk = true; const det = [];
  for (const m of tms) {
    const f = fit.fits.find(q => q.r === m % fit.p);
    const pred = polyEval(f.coeffs, m);
    const ok = frEq(pred, fr(tm[m]));
    det.push(`m=${m}:${ok ? 'OK' : 'FAIL(pred=' + frStr(pred) + ' actual=' + tm[m] + ')'}`);
    if (!ok) allOk = false;
  }
  if (allOk) { nPass++; console.log(`${key}\tFIT p=${fit.p} d=${fit.d}\tEXTRAP-OK ${det.join(' ')}`); }
  else { nFail++; console.log(`${key}\tFIT p=${fit.p} d=${fit.d}\tEXTRAP-FAIL ${det.join(' ')}`); }
}
console.log(`extrapolation: ${nPass} pass, ${nFail} fail`);
