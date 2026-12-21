// Build the summary table for the K item from deficiency3_m7_23.json.
'use strict';
const fs = require('fs');
const d3 = JSON.parse(fs.readFileSync('deficiency3_m7_23.json', 'utf8'));
const F = { 7: 64, 8: 976, 9: 7672, 10: 40464, 11: 176142, 12: 616932, 13: 1893812, 14: 5008216, 15: 12101634, 16: 26963000, 17: 56234638, 18: 110171692, 19: 205503226, 20: 368238420 };
function binom(n, k) { if (k < 0 || k > n) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }
const rows = [];
for (const r of d3) {
  const m = r.m, C3 = binom(m, 3), tot = C3 ** 3;
  const o = { m, atoms: r.atoms, delta1: +r.delta1.toFixed(6), d1m: +(r.delta1 * m).toFixed(2), delta2: +r.delta2.toFixed(6), corr: +(r.delta2 / (r.delta1 * r.delta1 / 2)).toFixed(4), bonf_lo: +(r.delta1 - r.delta2).toFixed(6) };
  if (F[m] !== undefined) {
    const d = 1 - F[m] / tot;
    o.F = F[m]; o.delta = +d.toFixed(6); o.ratio = +(d / r.delta1).toFixed(4);
    o.poisson = +(1 - Math.exp(-r.delta1)).toFixed(6); o.poisson_err = +(d - (1 - Math.exp(-r.delta1))).toFixed(6);
  }
  rows.push(o);
}
console.log(JSON.stringify(rows));
