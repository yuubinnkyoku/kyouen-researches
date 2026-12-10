// coeffs_222C3.js â exact full coefficient extraction for confirmed quasipoly
// series, with out-of-sample check against the latest records.
'use strict';
const fs = require('fs');
function fr(n, d = 1n) { return [BigInt(n), BigInt(d)]; }
function frAdd(a, b) { const d = a[1] * b[1]; return [a[0] * b[1] + b[0] * a[1], d]; }
function frSub(a, b) { const d = a[1] * b[1]; return [a[0] * b[1] - b[0] * a[1], d]; }
function frMul(a, b) { return [a[0] * b[0], a[1] * b[1]]; }
function frDiv(a, b) { return [a[0] * b[1], b[0] * a[1]]; }
function frEq(a, b) { return a[0] * b[1] === b[0] * a[1]; }
function frNorm(a) { if (a[0] === 0n) return [0n, 1n]; let x = a[0] < 0n ? -a[0] : a[0], y = a[1]; while (y) { const t = y; y = x % y; x = t; } return [a[0] / x, a[1] / x]; }
function frStr(a) { const n = frNorm(a); return n[1] === 1n ? `${n[0]}` : `${n[0]}/${n[1]}`; }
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
const files = process.argv.slice(2);
const recs = [];
for (const f of files) for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
  const s = line.trim(); if (!s.startsWith('{')) continue;
  try { const o = JSON.parse(s); if (o.m !== undefined && o.perProfile) recs.push(o); } catch (e) {}
}
recs.sort((a, b) => a.m - b.m);
const seen = new Set(); const uniq = [];
for (const r of recs) { if (!seen.has(r.m)) { seen.add(r.m); uniq.push(r); } }
const targets = process.env.TARGETS ? process.env.TARGETS.split(';') : ['2,2,2|C3', '0,3,3|C3', '1,2,3|C1', '3,2,1|C1', '2,2,2|C2', '2,2,2|C3'];
for (const tgt of targets) {
  const [uprof, comp] = tgt.split('|');
  const cIdx = comp ? parseInt(comp.slice(1), 10) : null;
  const series = {};
  for (const r of uniq) {
    const pp = r.perProfile.find(p => p.u.join(',') === uprof);
    if (!pp) continue;
    series[r.m] = cIdx === null ? BigInt(pp.triples) : BigInt(pp.comp[cIdx]);
  }
  const ms = Object.keys(series).map(Number).sort((a, b) => a - b);
  // fit minimal quasipoly on ALL available points
  let found = null;
  outer: for (const p of [1, 2, 3, 6]) for (let d = 0; d <= 9; d++) {
    const classes = new Map();
    for (const m of ms) { const r = m % p; if (!classes.has(r)) classes.set(r, []); classes.get(r).push(m); }
    let ok = true; const fits = [];
    for (const [r, cm] of classes) {
      if (cm.length < d + 1) { ok = false; break; }
      const xs = cm.slice(0, d + 1); const ys = xs.map(m => series[m]);
      const coeffs = polyInterp(xs, ys);
      if (!coeffs) { ok = false; break; }
      let ok2 = true;
      for (const m of cm) if (!frEq(polyEval(coeffs, m), fr(series[m]))) { ok2 = false; break; }
      if (!ok2) { ok = false; break; }
      fits.push({ r, coeffs });
    }
    if (ok) { found = { p, d, fits, npts: ms.length, spare: ms.length - (p * (d + 1)) }; break outer; }
  }
  if (!found) { console.log(`${tgt}\tNO-FIT (m=${ms[0]}..${ms[ms.length - 1]}, ${ms.length} pts)`); continue; }
  console.log(`${tgt}\tp=${found.p} d=${found.d} pts=${found.npts} spare=${found.spare} m=${ms[0]}..${ms[ms.length - 1]}`);
  for (const f of found.fits) {
    const cs = f.coeffs.map(frStr).reverse(); // descending
    console.log(`  r=${f.r}: ${cs.join(' ')}`);
  }
}
