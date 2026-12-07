// brute.js — INDEPENDENT brute-force k-subset safety enumeration for a small a×m box.
// No column-structure assumptions: enumerates ALL C(N,k) k-subsets and tests every
// C(k,4) quad against the forbidden-quad catalog bitmap. Cross-checks the structural
// enumerators (pack_enum3/pack_enum4 P/2P/S modes) on small instances.
//
// Usage: node brute.js <a> <m> <catalog.json> <k> [--all]
// Output: JSON {a,m,k,safe_count,witness(first or null),all_witnesses?(if --all),nodes,wall_ms}
//   --all: collect every safe subset (memory permitting) for membership cross-checks.
'use strict';
const fs = require('fs');
const a = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const quads = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
const k = parseInt(process.argv[5], 10);
const all = process.argv[6] === '--all';
const N = a * m;
const t0 = Date.now();

// bitmap: key = ((i*N + j)*N + kk)*N + l  (i<j<kk<l), size N^4
const bit = new Uint8Array(N * N * N * N);
for (const q of quads) {
  const [i, j, kk, l] = q;
  bit[((i * N + j) * N + kk) * N + l] = 1;
}

// combination enumeration with early abort on first forbidden quad
const idx = new Int32Array(k);
for (let i = 0; i < k; i++) idx[i] = i;
let nodes = 0, safeCount = 0, witness = null;
const allW = [];
while (true) {
  nodes++;
  // test all quads of the current subset
  let ok = true;
  for (let i0 = 0; i0 < k - 3 && ok; i0++) {
    const p0 = idx[i0];
    for (let i1 = i0 + 1; i1 < k - 2 && ok; i1++) {
      const p1 = idx[i1];
      for (let i2 = i1 + 1; i2 < k - 1 && ok; i2++) {
        const p2 = idx[i2];
        const base = (p0 * N + p1) * N + p2;
        for (let i3 = i2 + 1; i3 < k; i3++) {
          if (bit[base * N + idx[i3]]) { ok = false; break; }
        }
      }
    }
  }
  if (ok) {
    safeCount++;
    const w = Array.from(idx);
    if (witness === null) witness = w;
    if (all) allW.push(w);
  }
  // next combination (lexicographic)
  let p = k - 1;
  while (p >= 0 && idx[p] === N - k + p) p--;
  if (p < 0) break;
  idx[p]++;
  for (let q2 = p + 1; q2 < k; q2++) idx[q2] = idx[q2 - 1] + 1;
}
const out = { a, m, k, safe_count: safeCount, witness, nodes, wall_ms: Date.now() - t0 };
if (all) out.all_witnesses = allW;
console.log(JSON.stringify(out));
