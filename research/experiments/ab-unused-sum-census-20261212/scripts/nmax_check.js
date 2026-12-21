#!/usr/bin/env node
// nmax_check.js — general combinatorial budget ceiling for (a,b) boxes and
// machine cross-check against every published capacity curve.
//
// Ceiling (corollary of K2150 theorem A): any safe set S in B(a,b,m) has
// per-column counts k_i <= 3 (4 collinear vertical) and sum C(k_i,2) <= 2m-3.
// Maximizing sum k_i under these constraints (greedy/exchange: the marginal
// cost of the j-th stone in a column is j-1, nondecreasing) gives
//   N_max(m; C) = min(3C, C + min(C,B) + max(0, floor((B-C)/2)))
// with C = ab, B = max(0, 2m-3).
// Tight-regime closed form (B >= C): N_max = min(3C, m + C + ceil(C/2) - 2).
//
// The check asserts capacity <= N_max for every published point and reports
// the deficit D = N_max - capacity plus the per-box stabilization threshold
// m_tight' = smallest m such that capacity == N_max for all m' >= m (published).
'use strict';

function nmax(m, C) {
  const B = Math.max(0, 2 * m - 3);
  return Math.min(3 * C, C + Math.min(C, B) + Math.max(0, Math.floor((B - C) / 2)));
}
function nmaxTightForm(m, C) { // valid when 2m-3 >= C
  return Math.min(3 * C, m + C + Math.ceil(C / 2) - 2);
}

// published capacity curves (source: K2155 (2,2); K1744/K2151 (2,3);
// K2151 (2,4),(2,5),(2,6),(3,4); K2150 (3,3); K2151-parity single points)
const curves = [
  { a: 2, b: 2, m0: 1, cap: [3, 5, 6, 8, 9, 10, 11, 12], src: 'K2155' },
  { a: 2, b: 3, m0: 5, cap: [12, 13, 14, 15, 16, 17, 18], src: 'K1744/K2151' },
  { a: 2, b: 4, m0: 1, cap: [5, 8, 10, 12, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24], src: 'K2151' },
  { a: 2, b: 5, m0: 1, cap: [6, 9, 12, 14, 16, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], src: 'K2151' },
  { a: 2, b: 6, m0: 1, cap: [6, 10, 13, 16, 18, 20, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36], src: 'K2151' },
  { a: 3, b: 3, m0: 1, cap: [5, 8, 10, 13, 15, 16, 18, 20, 21, 22, 23, 24, 25, 26, 27, 27, 27, 27, 27], src: 'K2150' },
  { a: 3, b: 4, m0: 1, cap: [6, 10, 13, 15, 18, 20, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36], src: 'K2151/K2152' },
];
const points = [
  { a: 4, b: 4, m: 26, cap: 48, src: 'K2151-parity (m_sat=26, cap=3ab)' },
  { a: 3, b: 5, m: 25, cap: 45, src: 'K2151-parity (m_sat=25, cap=3ab)' },
  { a: 2, b: 7, m: 24, cap: 42, src: 'K2151-parity (witness@24, cap=3ab)' },
];

let bad = 0;
const rows = [];
for (const cv of curves) {
  const C = cv.a * cv.b;
  let mtight = null;
  const perM = [];
  for (let i = 0; i < cv.cap.length; i++) {
    const m = cv.m0 + i;
    const N = nmax(m, C);
    const cap = cv.cap[i];
    if (cap > N) { bad++; console.error('VIOLATION: capacity > N_max at (' + cv.a + ',' + cv.b + ',' + m + '): ' + cap + ' > ' + N); }
    perM.push({ m, cap, nmax: N, deficit: N - cap });
  }
  // m_tight' : smallest m such that all published m' >= m are tight
  let t = null;
  for (let i = perM.length - 1; i >= 0; i--) {
    if (perM[i].deficit === 0) t = perM[i].m; else break;
  }
  // tighten: verify all m >= t are tight
  mtight = t;
  rows.push({ a: cv.a, b: cv.b, src: cv.src, mtightPrime: mtight, perM });
}
for (const p of points) {
  const C = p.a * p.b;
  const N = nmax(p.m, C);
  if (p.cap > N) { bad++; console.error('VIOLATION at point (' + p.a + ',' + p.b + ',' + p.m + ')'); }
  rows.push({ a: p.a, b: p.b, src: p.src, point: { m: p.m, cap: p.cap, nmax: N, deficit: N - p.cap } });
}
// sanity of the two closed forms against each other
for (let C = 1; C <= 64; C++) for (let m = 1; m <= 200; m++) {
  if (2 * m - 3 >= C && nmax(m, C) !== nmaxTightForm(m, C)) { bad++; console.error('FORMULA MISMATCH C=' + C + ' m=' + m); }
}
const summary = rows.map(r => r.mtightPrime !== undefined
  ? { box: r.a + 'x' + r.b, mtightPrime: r.mtightPrime, deficits: r.perM.filter(x => x.deficit > 0).map(x => 'm' + x.m + ':D' + x.deficit) }
  : { box: r.a + 'x' + r.b, point: r.point });
console.log(JSON.stringify({ bad, summary, rows }, null, 1));
process.exit(bad ? 1 : 0);
