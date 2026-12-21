// brute_3xm_q4.js â brute-force count of row-full (3 stones/row) safe configs
// on 3 x m, q = 4. Direct enumeration of all C(m,3)^3 configs; a config is
// safe iff every catalog circle (>= 4 grid points) holds <= 3 stones.
// Definitionally independent of the IE and vector methods (no IE, no
// grouping): the safety check is the direct circle-membership count.
//
// Usage: node brute_3xm_q4.js <catalogs.json> <m1,m2,...>
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))['three_row_q4'];
const ms = process.argv[3].split(',').map(Number);

function subsets3(m) {
  const res = [];
  for (let a = 0; a < m - 2; a++) for (let b = a + 1; b < m - 1; b++) for (let c = b + 1; c < m; c++) res.push([a, b, c]);
  return res;
}

for (const m of ms) {
  const circles = CAT[String(m)].circles;
  const subs = subsets3(m);
  const K = subs.length;
  // masks per circle per row
  const circ = circles.map(c => {
    const mk = [0, 0, 0];
    for (let r = 0; r < 3; r++) for (const x of c[r]) mk[r] |= (1 << x);
    return mk;
  });
  // per-row per-subset stone counts on each circle: cnt[r][si][ci]
  const cnt = [0, 1, 2].map(r => subs.map(sub => {
    let mask = 0;
    for (const x of sub) mask |= (1 << x);
    const v = new Uint8Array(circ.length);
    for (let ci = 0; ci < circ.length; ci++) {
      let k = 0, mm = mask & circ[ci][r];
      while (mm) { k += mm & 1; mm >>= 1; }
      v[ci] = k;
    }
    return v;
  }));
  let F = 0;
  const NC = circ.length;
  for (let i0 = 0; i0 < K; i0++) {
    const c0 = cnt[0][i0];
    for (let i1 = 0; i1 < K; i1++) {
      const c1 = cnt[1][i1];
      for (let i2 = 0; i2 < K; i2++) {
        const c2 = cnt[2][i2];
        let safe = true;
        for (let ci = 0; ci < NC; ci++) {
          if (c0[ci] + c1[ci] + c2[ci] >= 4) { safe = false; break; }
        }
        if (safe) F++;
      }
    }
  }
  console.log(JSON.stringify({ m, brute: F }));
}
