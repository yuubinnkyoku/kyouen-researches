// fit_q4_kappa3.js â quasipolynomial identification for T(v) (triple counts by
// union profile) and per-composition splits, from exact enumeration records.
//
// Input: JSON lines (one per m) produced by verify_q4_delta3_fast.js, read
// from the log files given as arguments (or 'output/q4_delta3_fast_*.json').
// Model: T(m) = sum_{j=0..d} a_j[m mod p] * m^j  (quasipolynomial, period p).
// Method: for each (profile, comp) series over m = 4..MMAX:
//   for p in [1,2,3,6]: for d in 0..9:
//     per residue class r: Lagrange-interpolate a degree-d polynomial in m
//     through the first d+1 points of that class (exact BigInt fractions),
//     then verify EXACTLY against every remaining point of the class.
//     Accept the first (p,d) that verifies all points; record leading coeffs
//     a_d[r] per residue and whether they coincide.
// Output: per-series fit table + assembled kappa3 estimate:
//   contribution of profile v to delta3*m^3 is 216 * lim T(v)/m^(|v|-3) / prod(3-v_r)!.
//
// All arithmetic exact (BigInt fractions). No floating point in the fit.
'use strict';
const fs = require('fs');
const MAXDEG = parseInt(process.env.MAXDEG || '9', 10);

// ---------- exact fractions ----------
function fr(n, d = 1n) { return [BigInt(n), BigInt(d)]; }
function frAdd(a, b) { const d = a[1] * b[1]; return [a[0] * b[1] + b[0] * a[1], d]; }
function frSub(a, b) { const d = a[1] * b[1]; return [a[0] * b[1] - b[0] * a[1], d]; }
function frMul(a, b) { return [a[0] * b[0], a[1] * b[1]]; }
function frDiv(a, b) { return [a[0] * b[1], a[1] * b[0]]; }
function frNeg(a) { return [-a[0], a[1]]; }
function frIsZero(a) { return a[0] === 0n; }
function frCmp(a, b) { const l = a[0] * b[1], r = b[0] * a[1]; return l < r ? -1 : (l > r ? 1 : 0); }
function frEq(a, b) { return a[0] * b[1] === b[0] * a[1]; }
function frStr(a) { const g = (x, y) => { if (x === 0n) return y; return g(y % x, x); }; const d = a[0] === 0n ? 1n : (a[1] === 0n ? 1n : (a[0] < 0n ? g(-a[0], a[1]) : g(a[0], a[1]))); const s = a[1] < 0n ? -1n : 1n; return `${a[0] / d * s}/${a[1] / d * s}`; }
function frNum(a) { const g = (x, y) => { if (x === 0n) return y; return g(y % x, x); }; const d = a[0] === 0n ? 1n : (a[0] < 0n ? g(-a[0], a[1]) : g(a[0], a[1])); return Number(a[0] / d) / Number(a[1] / d); }

// Lagrange interpolation through points (xs, ys) exact; returns coefficient
// list [a_0..a_d] (ascending powers) as fractions.
function polyInterp(xs, ys) {
  const n = xs.length;
  // build system: sum_j a_j x_i^j = y_i
  let coeffs = new Array(n).fill(null).map(() => fr(0n));
  // Gaussian elimination with fractions on the Vandermonde matrix
  const A = [];
  for (let i = 0; i < n; i++) {
    const row = [];
    let xp = fr(1n);
    for (let j = 0; j < n; j++) { row.push(xp); xp = frMul(xp, fr(BigInt(xs[i]))); }
    row.push(fr(BigInt(ys[i])));
    A.push(row);
  }
  for (let col = 0; col < n; col++) {
    let piv = -1;
    for (let r = col; r < n; r++) if (!frIsZero(A[r][col])) { piv = r; break; }
    if (piv < 0) return null; // singular (should not happen for distinct xs)
    const t = A[col]; A[col] = A[piv]; A[piv] = t;
    for (let r = 0; r < n; r++) {
      if (r === col || frIsZero(A[r][col])) continue;
      const f = frDiv(A[r][col], A[col][col]);
      for (let c2 = col; c2 <= n; c2++) A[r][c2] = frSub(A[r][c2], frMul(f, A[col][c2]));
    }
  }
  for (let i = 0; i < n; i++) coeffs[i] = frDiv(A[i][n], A[i][i]);
  return coeffs;
}
function polyEvalExact(coeffs, x) {
  let s = fr(0n), xp = fr(1n);
  for (let j = 0; j < coeffs.length; j++) { s = frAdd(s, frMul(coeffs[j], xp)); xp = frMul(xp, fr(BigInt(x))); }
  return s;
}

// fit series {m -> value} as quasipolynomial; returns {p, d, lead[r], leadCommon, verified} or null
function fitQuasi(series, maxDeg = MAXDEG) {
  const ms = Object.keys(series).map(Number).sort((a, b) => a - b);
  for (const p of [1, 2, 3, 6]) {
    for (let d = 0; d <= maxDeg; d++) {
      // per residue class
      const classes = new Map();
      for (const m of ms) { const r = m % p; if (!classes.has(r)) classes.set(r, []); classes.get(r).push(m); }
      let ok = true;
      const leads = [];
      for (const [r, cm] of classes) {
        if (cm.length < d + 1) { ok = false; break; }
        const xs = cm.slice(0, d + 1);
        const ys = xs.map(m => series[m]);
        const coeffs = polyInterp(xs, ys);
        if (!coeffs) { ok = false; break; }
        // verify all points in class
        for (const m of cm) {
          const v = polyEvalExact(coeffs, m);
          if (!frEq(v, fr(BigInt(series[m])))) { ok = false; break; }
        }
        if (!ok) break;
        leads.push({ r, lead: coeffs[d], deg: d });
      }
      if (!ok) continue;
      // leading coefficients must be equal across residues for a limit to exist
      let common = leads.length > 0;
      for (let i = 1; i < leads.length; i++) if (!frEq(leads[i].lead, leads[0].lead)) common = false;
      return { p, d, leads, leadCommon: common, npts: ms.length };
    }
  }
  return null;
}

// ---------- main ----------
function main() {
  const files = process.argv.slice(2);
const MAXDEG = process.env.MAXDEG ? parseInt(process.env.MAXDEG, 10) : 9;
  const recs = [];
  for (const f of files) {
    const txt = fs.readFileSync(f, 'utf8');
    for (const line of txt.split('\n')) {
      const s = line.trim();
      if (!s.startsWith('{')) continue;
      try { const o = JSON.parse(s); if (o.m !== undefined && o.perProfile) recs.push(o); } catch (e) { }
    }
  }
  recs.sort((a, b) => a.m - b.m);
  const seen = new Set();
  for (const r of recs) { if (seen.has(r.m)) throw new Error('dup m ' + r.m); seen.add(r.m); }
  const ms = recs.map(r => r.m);
  console.log('records: m = ' + ms.join(','));
  // build series per (profileKey, comp) and per profile total
  const series = new Map(); // key -> {m: value}
  const add = (key, m, v) => { if (!series.has(key)) series.set(key, {}); series.get(key)[m] = v; };
  for (const r of recs) {
    for (const pp of r.perProfile) {
      const [u0, u1, u2] = pp.u;
      const key = u0 * 16 + u1 * 4 + u2;
      let tot = 0n;
      for (let c = 0; c < 4; c++) { const v = BigInt(pp.comp[c]); add(`P${key}C${c}`, r.m, v); tot += v; }
      add(`P${key}`, r.m, tot);
    }
  }
  const out = [];
  for (const [key, s] of [...series.entries()].sort((a, b) => a[0] < b[0] ? -1 : 1)) {
    const fit = fitQuasi(s);
    out.push({ key, fit });
  }
  // report
  const fact = [1n, 1n, 2n, 6n];
  let kappa220 = fr(0n); let kappaTot = fr(0n);
  const report = [];
  for (const { key, fit } of out) {
    const isComp = key.includes('C');
    const pk = parseInt(key.replace(/^P/, '').replace(/C.*$/, ''), 10);
    const u0 = (pk / 16) | 0, u1 = ((pk / 4) | 0) % 4, u2 = pk % 4;
    const vv = u0 + u1 + u2;
    const denom = fact[3 - u0] * fact[3 - u1] * fact[3 - u2];
    if (!fit) {
      report.push({ key, u: [u0, u1, u2], status: 'NO-FIT' });
      continue;
    }
    const lead = fit.leads[0].lead;
    // contribution to delta3*m^3: 216 * lim T/m^(|v|-3) / denom
    const dExp = vv - 3;
    const contrib = frDiv(frMul(fr(216n), lead), fr(BigInt(10) ** 0n * BigInt(denom)));
    report.push({ key, u: [u0, u1, u2], status: 'FIT', p: fit.p, d: fit.d, deg_exp: dExp, fit_d: fit.d, leadCommon: fit.leadCommon, lead: frStr(lead), contrib: fit.d === dExp ? frStr(contrib) : null, contrib_num: fit.d === dExp ? +frNum(contrib).toFixed(6) : null });
    if (fit.d === dExp && fit.leadCommon) {
      if (!isComp) kappaTot = frAdd(kappaTot, contrib);
      if (key.endsWith('C3')) kappa220 = frAdd(kappa220, contrib);
    }
  }
  for (const r of report) console.log(JSON.stringify(r));
  console.log('KAPPA3_TOTAL_FIT ' + frStr(kappaTot) + ' = ' + frNum(kappaTot));
  console.log('KAPPA3_220PART_FIT ' + frStr(kappa220) + ' = ' + frNum(kappa220));
}
main();
