'use strict';
// Count all Sidon (B_2) subsets of {0,1}^d that contain 0, by size.
// Simple DFS in index order with the exact incremental feasibility check
// (no symmetry reduction, no fancy bounds) -- used to size the two-half
// independent verifier. Usage: node count_subsets.js <d> [maxsize]
const { buildCls } = require('./sidon_common.js');
const d = parseInt(process.argv[2] || '5');
const { cls, nCls, N } = buildCls(d);
const counts = {};
let total = 0;
const used = new Uint8Array(nCls);
const S = [0];
function dfs(minIdx) {
  const k = S.length;
  counts[k] = (counts[k] || 0) + 1;
  total++;
  for (let p = minIdx + 1; p < N; p++) {
    let ok = true;
    const nc = [];
    for (const s of S) { const c = cls[p][s]; if (used[c]) { ok = false; break; } nc.push(c); }
    if (!ok) continue;
    for (const c of nc) used[c] = 1;
    S.push(p);
    dfs(p);
    S.pop();
    for (const c of nc) used[c] = 0;
  }
}
dfs(0);
const out = { d, nCls, total, counts };
console.log(JSON.stringify(out));
