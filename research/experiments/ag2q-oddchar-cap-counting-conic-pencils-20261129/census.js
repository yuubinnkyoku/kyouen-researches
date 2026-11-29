#!/usr/bin/env node
// K1428: independent DFS census of t-caps in AG(2,q) for q=5,7 (prime) and
// q=9 (GF(9) = GF(3)[t]/(t^2+1)). Counts caps of each size 1..5 by full
// backtracking with "forbidden" (3-collinear) masks over the true field lines.
// No randomness; deterministic.
'use strict';
const fs = require('fs');
const { primeField, gf9, affineLines } = require('./gf.js');

function census(F, tmax) {
  const q = F.q, n = q * q;
  const { lines, pairLine } = affineLines(F);
  const WORDS = Math.ceil(n / 32);
  const lineMask = lines.map(L => { const w = new Array(WORDS).fill(0); for (const p of L) w[(p / 32) | 0] |= 1 << (p % 32); return w; });
  const counts = new Array(tmax + 1).fill(0);
  counts[0] = 1; counts[1] = n;
  counts[2] = (n * (n - 1)) / 2 - q * (q + 1) * ((q * (q - 1)) / 2);
  const S = [];
  function dfs(last, depth, forb) {
    if (depth === tmax) return;
    for (let p = last + 1; p < n; p++) {
      const wi = (p / 32) | 0, bi = 1 << (p % 32);
      if (forb[wi] & bi) continue;
      const nf = forb.slice();
      for (const s of S) {
        const lw = lineMask[pairLine.get(p + ',' + s)];
        for (let k = 0; k < WORDS; k++) nf[k] |= lw[k];
      }
      S.push(p);
      counts[depth + 1]++;
      dfs(p, depth + 1, nf);
      S.pop();
    }
  }
  dfs(-1, 0, new Array(WORDS).fill(0));
  return counts;
}

function main() {
  const out = { generated_by: 'census.js', kind: 'independent DFS census of t-caps (AG(2,q), true field lines)', fields: { 5: 'GF(5)', 7: 'GF(7)', 9: 'GF(9)=GF(3)[t]/(t^2+1)' }, results: {} };
  for (const F of [primeField(5), primeField(7), gf9()]) {
    const q = F.q;
    const counts = census(F, 5);
    const C = (n, k) => { let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; };
    const direct3 = C(q * q, 3) - q * (q + 1) * C(q, 3);
    out.results['q' + q] = {
      counts_by_size: { 1: counts[1], 2: counts[2], 3: counts[3], 4: counts[4], 5: counts[5] },
      direct_formula_3caps: direct3,
      agree_3caps: counts[3] === direct3,
    };
    console.error(`q=${q}: ` + JSON.stringify(out.results['q' + q]));
  }
  fs.writeFileSync(__dirname + '/out/census_caps.json', JSON.stringify(out, null, 2) + '\n');
  console.error('WROTE out/census_caps.json');
}
main();
