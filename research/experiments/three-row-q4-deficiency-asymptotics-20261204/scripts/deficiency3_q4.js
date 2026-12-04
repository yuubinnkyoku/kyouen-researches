// deficiency3_q4.js — exact IE terms delta1/delta2 for F(3,4,m) with pair-overlap
// breakdown. Key lemma: for any cell set S with per-row counts c_r,
//   #row-full configs containing S = prod_r C(m-c_r, 3-c_r)  (=0 if c_r>3),
// so P[S stoned] = N(S)/C(m,3)^3 depends ONLY on per-row counts.
// delta2 is split by |A cap B| in {0,1,2,3} (two circles share <=2 points, so
// overlap 3 only occurs within one circle; overlap 4 = identical atom).
// All sums are exact integers below 2^53. Bonferroni: d1-d2 <= delta <= d1.
// Usage: node deficiency3_q4.js <catalogs.json> <m1,m2,...>
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))['three_row_q4'];
const ms = process.argv[3].split(',').map(Number);
const F = { 5: 0, 6: 0, 7: 64, 8: 976, 9: 7672, 10: 40464, 11: 176142, 12: 616932, 13: 1893812, 14: 5008216, 15: 12101634, 16: 26963000, 17: 56234638, 18: 110171692, 19: 205503226, 20: 368238420 };

function binom(n, k) { if (k < 0 || k > n) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }
function popcount(x) { x = x - ((x >> 1) & 0x55555555); x = (x & 0x33333333) + ((x >> 2) & 0x33333333); x = (x + (x >> 4)) & 0x0f0f0f0f; return (x * 0x01010101) >> 24; }

const out = [];
for (const m of ms) {
  const t0 = Date.now();
  const circles = CAT[String(m)].circles;
  const atoms = [];
  for (const cir of circles) {
    const pts = [];
    for (let r = 0; r < 3; r++) for (const x of cir[r]) pts.push([r, 1 << x]);
    const n = pts.length;
    for (let a = 0; a < n - 3; a++)
      for (let b = a + 1; b < n - 2; b++)
        for (let c = b + 1; c < n - 1; c++)
          for (let d = c + 1; d < n; d++) {
            const mk = [0, 0, 0];
            for (const p of [pts[a], pts[b], pts[c], pts[d]]) mk[p[0]] |= p[1];
            atoms.push(mk);
          }
  }
  const C3 = binom(m, 3);
  const total = C3 * C3 * C3;
  const Ntab = [];
  for (let c = 0; c <= 6; c++) Ntab[c] = binom(m - c, 3 - c);
  let d1 = 0;
  for (const mk of atoms) d1 += Ntab[popcount(mk[0])] * Ntab[popcount(mk[1])] * Ntab[popcount(mk[2])];
  let d2 = 0;
  const d2ov = [0, 0, 0, 0]; // by overlap size 0..3
  const A = atoms.length;
  for (let i = 0; i < A; i++) {
    const a0 = atoms[i][0], a1 = atoms[i][1], a2 = atoms[i][2];
    for (let j = i + 1; j < A; j++) {
      const b = atoms[j];
      const ov = popcount(a0 & b[0]) + popcount(a1 & b[1]) + popcount(a2 & b[2]);
      const t = Ntab[popcount(a0 | b[0])] * Ntab[popcount(a1 | b[1])] * Ntab[popcount(a2 | b[2])];
      d2 += t;
      d2ov[ov] += t;
    }
  }
  const rec = { m, atoms: A, delta1: d1 / total, delta2: d2 / total, d2_ov: d2ov.map(x => x / total), corr: d2 / (d1 * d1 / 2) };
  const f = F[m];
  if (f !== undefined) {
    const delta = 1 - f / total;
    rec.F = f;
    rec.delta = delta;
    rec.bonf_lower = (d1 - d2) / total;
    rec.ratio = delta / (d1 / total);
  }
  rec.ms_elapsed = Date.now() - t0;
  out.push(rec);
  console.error(JSON.stringify(rec));
}
console.log(JSON.stringify(out));
