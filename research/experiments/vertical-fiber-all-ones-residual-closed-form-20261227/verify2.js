'use strict';
// V6/V7 addendum: CF vs single-token v (K0832)
const fs = require('fs');
const { CF } = require('./cf.js');
const { v } = require('./vtoken.js');
const audit = { checks: {} };
// V6: CF(k,.,.) == v(k,.,.) for k=1,2 over a wide box (k=1,2 rows are single-token truth)
{
  let pts = 0, bad = 0; const badList = [];
  for (const k of [1, 2])
    for (let z = 0; z <= 120; z++)
      for (let R = 0; R <= 300; R++) {
        pts++;
        if (CF(k, z, R) !== v(k, z, R)) { bad++; if (badList.length < 10) badList.push({k,z,R,cf:CF(k,z,R),v:v(k,z,R)}); }
      }
  audit.checks.V6_cf_vs_v_k12 = { points: pts, bad, badList };
}
// V7: merge regime CF(k,z,.) == v(k,z,.) for ALL k, exactly when z >= k+1;
//     and at z=k (boundary row) divergence exists for k>=3 (merge threshold is exactly k+1)
{
  let pts = 0, bad = 0; const badList = [];
  for (let k = 1; k <= 20; k++)
    for (let z = k + 1; z <= 70; z++)
      for (let R = 0; R <= 200; R++) {
        pts++;
        if (CF(k, z, R) !== v(k, z, R)) { bad++; if (badList.length < 10) badList.push({k,z,R}); }
      }
  audit.checks.V7_merge_regime = { points: pts, bad, badList };
  // boundary: z=k rows must diverge from v for k>=3 (else merge would start at z=k)
  const divAtZk = [];
  for (let k = 3; k <= 20; k++) {
    let d = 0;
    for (let R = 0; R <= 200; R++) if (CF(k, k, R) !== v(k, k, R)) d++;
    divAtZk.push({ k, divergingPoints: d });
  }
  audit.checks.V7_boundary_zk_divergence = { allDiverge: divAtZk.every(e => e.divergingPoints > 0), rows: divAtZk };
}
fs.writeFileSync('output/audit2.json', JSON.stringify(audit, null, 1));
console.log(JSON.stringify({
  V6: { points: audit.checks.V6_cf_vs_v_k12.points, bad: audit.checks.V6_cf_vs_v_k12.bad },
  V7: { points: audit.checks.V7_merge_regime.points, bad: audit.checks.V7_merge_regime.bad },
  V7b: { allDiverge: audit.checks.V7_boundary_zk_divergence.allDiverge },
}));
