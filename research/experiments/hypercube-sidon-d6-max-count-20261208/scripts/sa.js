'use strict';
// Simulated annealing for max Sidon (B_2) subsets of {0,1}^d.
// State: subset S (point in/out). Energy = -|S| + lambda * violation,
// violation = sum over difference classes of max(0, cnt-1).
// Usage: node sa.js <d> <iters> <seed> <lambda> [outfile]
const { buildCls, isSidonDirect } = require('./sidon_common.js');

const d = parseInt(process.argv[2] || '6');
const ITERS = parseInt(process.argv[3] || '1000000');
const SEED = parseInt(process.argv[4] || '1');
const LAMBDA = parseFloat(process.argv[5] || '2.0');
const OUT = process.argv[6] || null;

let rngState = (SEED | 0) || 1;
function rnd() {
  rngState ^= rngState << 13; rngState |= 0;
  rngState ^= rngState >>> 17;
  rngState ^= rngState << 5; rngState |= 0;
  return (rngState >>> 0) / 0x100000000;
}

const { cls, nCls, N } = buildCls(d);
const inS = new Uint8Array(N);
const cnt = new Int32Array(nCls);
let size = 0, viol = 0;

function addPoint(p) {
  inS[p] = 1; size++;
  for (let q = 0; q < N; q++) {
    if (q === p || !inS[q]) continue;
    const c = cls[p][q];
    cnt[c]++;
    if (cnt[c] > 1) viol++;
  }
}
function removePoint(p) {
  inS[p] = 0; size--;
  for (let q = 0; q < N; q++) {
    if (q === p || !inS[q]) continue;
    const c = cls[p][q];
    if (cnt[c] > 1) viol--;
    cnt[c]--;
  }
}
function energy() { return -size + LAMBDA * viol; }

// initial: random greedy
{
  const order = Array.from({ length: N }, (_, i) => i);
  for (let i = N - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); const t = order[i]; order[i] = order[j]; order[j] = t; }
  for (const p of order) { addPoint(p); }
  // that adds everything; remove until viol small? No: greedy add only if no violation
}
// redo: proper greedy
size = 0; viol = 0; inS.fill(0); cnt.fill(0);
{
  const order = Array.from({ length: N }, (_, i) => i);
  for (let i = N - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); const t = order[i]; order[i] = order[j]; order[j] = t; }
  for (const p of order) {
    let ok = true;
    for (let q = 0; q < N; q++) if (inS[q] && q !== p && cnt[cls[p][q]] > 0) { ok = false; break; }
    if (ok) addPoint(p);
  }
}

let bestSize = size, bestViol = viol;
let bestMask = inS.slice();

const T0 = 0.6, T1 = 0.02;
for (let it = 0; it < ITERS; it++) {
  const T = T0 * Math.pow(T1 / T0, it / ITERS);
  const p = Math.floor(rnd() * N);
  const wasIn = inS[p];
  const e0 = energy();
  if (wasIn) removePoint(p); else addPoint(p);
  const e1 = energy();
  let acc = true;
  if (e1 > e0) acc = rnd() < Math.exp((e0 - e1) / T);
  if (!acc) { if (wasIn) addPoint(p); else removePoint(p); }
  else {
    if (viol === 0 && size > bestSize) { bestSize = size; bestMask = inS.slice(); }
  }
  // periodic reheat restarts from best
  if (it % 200000 === 199999) {
    inS.fill(0); cnt.fill(0); size = 0; viol = 0;
    for (let q = 0; q < N; q++) if (bestMask[q]) addPoint(q);
  }
}

const witness = [];
for (let q = 0; q < N; q++) if (bestMask[q]) witness.push(q);
const chk = isSidonDirect(d, witness);
const result = {
  d, iters: ITERS, seed: SEED, lambda: LAMBDA, nCls,
  bestSize: chk.ok ? bestSize : -1,
  witness: witness.sort((a, b) => a - b),
  directCheck: chk,
};
console.log(JSON.stringify(result, null, 1));
if (OUT) require('fs').writeFileSync(OUT, JSON.stringify(result, null, 1) + '\n');
