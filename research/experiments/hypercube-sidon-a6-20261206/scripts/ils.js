'use strict';
// Iterated local search for large Sidon (B_2) subsets of {0,1}^d.
// Usage: node ils.js <d> <iters> <seed> [outfile]
const { buildCls, isSidonDirect } = require('./sidon_common.js');

const d = parseInt(process.argv[2] || '6');
const ITERS = parseInt(process.argv[3] || '200000');
const SEED = parseInt(process.argv[4] || '12345');
const OUT = process.argv[5] || null;

// xorshift RNG (deterministic)
let rngState = (SEED | 0) || 1;
function rnd() {
  rngState ^= rngState << 13; rngState |= 0;
  rngState ^= rngState >>> 17;
  rngState ^= rngState << 5; rngState |= 0;
  return ((rngState >>> 0) % 0x100000000) / 0x100000000;
}
function rndInt(n) { return Math.floor(rnd() * n); }

const { cls, nCls, N } = buildCls(d);

function greedyBuild(order, used, S) {
  // used: Uint8Array(nCls) all zero on entry; S pre-seeded
  for (const c of order) {
    if (S.includes(c)) continue;
    let ok = true;
    for (const s of S) { if (used[cls[c][s]]) { ok = false; break; } }
    if (!ok) continue;
    for (const s of S) used[cls[c][s]] = 1;
    S.push(c);
  }
  return S;
}

function clearUsed(used) { used.fill(0); }

let best = [];
let bestLen = -1;
const used = new Uint8Array(nCls);
const all = Array.from({ length: N }, (_, i) => i);

for (let restart = 0; restart < ITERS; restart++) {
  // perturbation size grows with restart index modulo pattern
  const order = all.slice();
  for (let i = order.length - 1; i > 0; i--) { const j = rndInt(i + 1); const t = order[i]; order[i] = order[j]; order[j] = t; }
  clearUsed(used);
  let S = greedyBuild(order, used, []);
  if (S.length > bestLen) { best = S.slice(); bestLen = S.length; }
  // local search: destroy k random points, rebuild greedily with random order
  for (let ls = 0; ls < 12; ls++) {
    const k = 1 + rndInt(3);
    clearUsed(used);
    const keep = S.slice();
    for (let i = 0; i < k && keep.length > 0; i++) keep.splice(rndInt(keep.length), 1);
    for (let i = 1; i < keep.length; i++) used[cls[keep[i]][keep[0]]] = 1; // wrong: mark all pairs
    clearUsed(used);
    for (let i = 0; i < keep.length; i++) for (let j = i + 1; j < keep.length; j++) used[cls[keep[i]][keep[j]]] = 1;
    const order2 = all.slice();
    for (let i = order2.length - 1; i > 0; i--) { const j = rndInt(i + 1); const t = order2[i]; order2[i] = order2[j]; order2[j] = t; }
    const S2 = greedyBuild(order2, used, keep);
    if (S2.length >= S.length) S = S2;
    if (S.length > bestLen) { best = S.slice(); bestLen = S.length; }
  }
}

const chk = isSidonDirect(d, best);
const result = {
  d,
  iters: ITERS,
  seed: SEED,
  nClasses: nCls,
  bestSize: best.length,
  witness: best.slice().sort((a, b) => a - b),
  witnessHex: best.slice().sort((a, b) => a - b).map(x => x.toString(2).padStart(d, '0')),
  directCheck: chk,
};
console.log(JSON.stringify(result, null, 1));
if (OUT) require('fs').writeFileSync(OUT, JSON.stringify(result, null, 1) + '\n');
