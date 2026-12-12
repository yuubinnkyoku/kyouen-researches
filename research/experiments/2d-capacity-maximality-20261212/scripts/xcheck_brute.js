// xcheck_brute.js — independent cross-check of 2D capacities by DIRECT
// subset enumeration (no DFS): enumerate all k-subsets of the grid as
// bitmasks, test containment of forbidden quads. Counts safe subsets.
// Usage: node xcheck_brute.js <a> <b> <T>   -> prints count of safe T-subsets
'use strict';
const { genQuads2d } = require('/home/user/work/twod_capacity.js');

function countSafe(a, b, T) {
  const { P, quads } = genQuads2d(a, b);
  const n = P.length;
  const qm = quads.map(([i, j, k, l]) => (1 << i) | (1 << j) | (1 << k) | (1 << l));
  // enumerate T-subsets via Gosper's hack
  let s = (1 << T) - 1;
  const limit = 1 << n;
  let checked = 0, safe = 0, firstSafe = null;
  while (s < limit) {
    checked++;
    let ok = true;
    for (const q of qm) { if ((q & ~s) === 0) { ok = false; break; } }
    if (ok) { safe++; if (!firstSafe) firstSafe = s; }
    // next subset with T bits (Gosper)
    const c = s & -s;
    const r = s + c;
    s = (((r ^ s) >> 2) / c) | r;
  }
  return { a, b, T, checked, safe, firstSafe };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3], T = +process.argv[4];
  const t0 = Date.now();
  const r = countSafe(a, b, T);
  console.log(JSON.stringify({ ...r, ms: Date.now() - t0 }));
}
module.exports = { countSafe };
