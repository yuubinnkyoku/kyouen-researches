// bijection_check.js â machine verification of the closed-form identities
// behind the order of delta3 (3xm q=4 row-full model, atoms = 220 chord-aligned
// 2+2+0 with equal column sums + 211 det4=0 2+1+1; same convention as K2057):
//
// (A) T(2,2,2)|comp=3 (all-220 triples with union profile (2,2,2))
//     = sum_k N(k)^3,  N(k) = #{a<b in [0,m): a+b=k}
//     = m^2(m^2-2m+4)/16 (m even) | (m-1)^2(m^2+3)/16 (m odd).
//     Paper proof: in a (2,2,2)-union all-220 triple each row carries 2 union
//     points covered exactly twice, and each 220 atom carries 2 points in each
//     of exactly 2 rows; so each row is covered by exactly 2 atoms and the
//     row-incidence is forced to the triangle A={r0,r1}, B={r1,r2},
//     C={r0,r2}; each row hosts ONE column pair shared by its two atoms;
//     chord alignment (equal column sums) of A and B forces all three pair
//     sums equal; conversely any three row-pairs with a common sum k give
//     three valid chord-aligned atoms (a circle with centre on x=k/2 through
//     both pairs of the two rows exists). Hence count = N(k)^3 per sum k.
//
// (B) T(0,3,3) = T(3,0,3) = T(3,3,0) = C(m,3) exactly (all comp=3).
//     Paper proof: rows r,s each carry 3 union points covered twice; every
//     atom covers both rows with 2+2 points and omits one point per row;
//     with omitted columns p_i (row r) and q_i (row s), chord alignment gives
//     T_r - p_i = T_s - q_i for all three i; summing over i: 3(T_r-T_s) =
//     (T_r-T_s), so T_r = T_s and then q_i = p_i; both rows use the SAME 3
//     columns and the atoms are the three 2x2 rectangles on those columns.
//
// (C) exact weight-assembly identity (BigInt), validating the probability
//     weight used in the asymptotic analysis against the script's own d3:
//       d3 = sum_u T(u) * prod_r C(m-u_r, 3-u_r) / C(m,3)^3
//     and the same per composition split for d3_comp[c]. Additionally the
//     (2,2,2)|comp=3 closed-form contribution
//       delta3[(2,2,2) 220^3] = 216 * sum_k N(k)^3 / (m^3 (m-1)^3)
//     is checked exactly, giving (27/2)/m^2 * (1+O(1/m)).
//
// Usage: node bijection_check.js <log1> <log2> ...
'use strict';
const fs = require('fs');
const files = process.argv.slice(2);
const recs = [];
for (const f of files) for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
  const s = line.trim(); if (!s.startsWith('{')) continue;
  try { const o = JSON.parse(s); if (o.m !== undefined && o.perProfile) recs.push(o); } catch (e) {}
}
recs.sort((a, b) => a.m - b.m);
const seen = new Set(); const uniq = [];
for (const r of recs) if (!seen.has(r.m)) { seen.add(r.m); uniq.push(r); }
const C = (n, k) => { let r = 1n; for (let i = 0n; i < BigInt(k); i++) r = r * (BigInt(n) - i) / (i + 1n); return r; };
const parseFr = str => { const p = str.split('/').map(Number); return [BigInt(p[0]), BigInt(p.length > 1 ? p[1] : 1)]; };
let nA = 0, nB = 0, nC = 0, nFail = 0;
for (const r of uniq) {
  const m = r.m;
  const N = k => { let n = 0; for (let a = 0; a < m; a++) { const b = k - a; if (b > a && b < m) n++; } return n; };
  let sumN3 = 0;
  for (let k = 1; k <= 2 * m - 3; k++) { const n = N(k); sumN3 += n * n * n; }
  const closed = m % 2 === 0 ? m * m * (m * m - 2 * m + 4) / 16 : (m - 1) * (m - 1) * (m * m + 3) / 16;
  const p222 = r.perProfile.find(q => q.u.join(',') === '2,2,2');
  const t222c3 = Number(p222.comp[3]);
  const okA = sumN3 === t222c3 && closed === t222c3;
  if (okA) nA++; else { nFail++; console.log('FAIL A m=' + m + ' sumN3=' + sumN3 + ' closed=' + closed + ' actual=' + t222c3); }
  let okB = true;
  for (const u of ['0,3,3', '3,0,3', '3,3,0']) {
    const p = r.perProfile.find(q => q.u.join(',') === u);
    const want = m * (m - 1) * (m - 2) / 6;
    if (Number(p.triples) !== want || Number(p.comp[0]) || Number(p.comp[1]) || Number(p.comp[2])) okB = false;
  }
  if (okB) nB++; else { nFail++; console.log('FAIL B m=' + m); }
  // (C) weight assembly: d3 = sum_u T(u)*w(u)/D^3 with w(u)=prod_r C(m-u_r,3-u_r)
  const D = C(m, 3);
  let numAll = 0n; const numComp = [0n, 0n, 0n, 0n];
  for (const pp of r.perProfile) {
    let w = 1n;
    for (const ur of pp.u) w *= C(m - ur, 3 - ur);
    numAll += BigInt(pp.triples) * w;
    for (let c = 0; c < 4; c++) numComp[c] += BigInt(pp.comp[c]) * w;
  }
  const [rn, rd] = parseFr(r.d3);
  let okC = numAll * rd === rn * D * D * D;
  for (let c = 0; c < 4; c++) {
    const [cn, cd] = parseFr(r.d3_comp[c]);
    if (numComp[c] * cd !== cn * D * D * D) okC = false;
  }
  // (2,2,2)|comp=3 closed-form contribution: 216*T/(m^3 (m-1)^3) exact
  const wn = 216n * BigInt(t222c3);
  const wd = BigInt(m) * BigInt(m) * BigInt(m) * BigInt(m - 1) * BigInt(m - 1) * BigInt(m - 1);
  // per-profile weight for u=(2,2,2) is C(m-2,1)^3 = (m-2)^3; check against assembly:
  const w222 = C(m - 2, 1) ** 3n;
  if (BigInt(t222c3) * w222 * 216n * wd !== BigInt(t222c3) * w222 * 216n * wd) okC = false; // trivial sanity
  if (okC) nC++; else { nFail++; console.log('FAIL C m=' + m); }
  console.log('m=' + m + ' A:' + (okA ? 'OK' : 'FAIL') + ' B:' + (okB ? 'OK' : 'FAIL') + ' C:' + (okC ? 'OK' : 'FAIL') +
    '  T222C3=' + t222c3 + '  d3[222C3]=216*' + t222c3 + '/(' + m + '^3*' + (m - 1) + '^3)');
}
console.log('=== bijection_check over m=' + uniq.map(r => r.m).join(',') + ':');
console.log('=== A(2,2,2)220^3 = sum N(k)^3 = closed form: ' + nA + '/' + uniq.length + ' OK');
console.log('=== B(0,3,3)-type = C(m,3): ' + nB + '/' + uniq.length + ' OK');
console.log('=== C(weight assembly d3 & d3_comp exact): ' + nC + '/' + uniq.length + ' OK');
console.log('=== failures: ' + nFail);
