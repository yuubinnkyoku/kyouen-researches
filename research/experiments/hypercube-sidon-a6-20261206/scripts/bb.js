'use strict';
// Exact branch-and-bound for the maximum Sidon (B_2) subset of {0,1}^d
// (equivalently the circle-4 / coplanar-4 capacity a(d) of the binary
// hypercube, per K1742 Proposition D).
//
// Symmetry reductions (both soundness-preserving):
//  (1) 0 in S: for any v in S the xor-translate S xor v is again Sidon,
//      because (p^v)-(q^v) = D_v(p-q) flips signs exactly on supp(v), so the
//      difference-class multiset is preserved.  Hence some optimum contains 0.
//  (2) min-weight branching: let w = min Hamming weight of S\{0}; a coordinate
//      permutation maps the min-weight point to canon(w) = (1<<w)-1 and keeps
//      every other point at weight >= w.  Branching over w = 1..d with the
//      candidate pool restricted to weight >= w is therefore complete.
//
// Search: candidates in increasing index order; branch include/exclude on the
// smallest alive (compatible) candidate; prune when |S| + #alive <= target-1
// (decision mode: target m, prune if |S| + #alive < m).
//
// Usage: node bb.js <d> <mode: max|dec> <target> <timelimit_s> [wfilter]

const { buildCls, isSidonDirect } = require('./sidon_common.js');

const d = parseInt(process.argv[2] || '6');
const MODE = process.argv[3] || 'dec';
const TARGET = parseInt(process.argv[4] || '0');
const TL = parseFloat(process.argv[5] || '250');
const WFILTER = process.argv[6] ? parseInt(process.argv[6]) : 0; // 0 = all w

const { cls, nCls, N } = buildCls(d);
const t0 = Date.now();

function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }
const weight = new Int8Array(N);
for (let p = 0; p < N; p++) weight[p] = popcount(p);

// budget bound: max m with m(m-1)/2 <= nCls
let maxByBudget = 1;
while ((maxByBudget + 1) * maxByBudget / 2 <= nCls) maxByBudget++;

let nodes = 0;
let found = null; // witness of size >= TARGET in decision mode
let bestS = [];
let bestLen = 0;

function elapsed() { return (Date.now() - t0) / 1000; }

// alive: sorted array of candidate indices compatible with S and > cur
function search(S, used, alive, wMin) {
  nodes++;
  if (TL && elapsed() > TL) throw { timeout: true };
  if (MODE === 'dec') {
    if (S.length >= TARGET) { found = S.slice(); throw { found: true }; }
    if (S.length + alive.length < TARGET) return;
  } else {
    if (S.length > bestLen) { bestLen = S.length; bestS = S.slice(); }
    if (S.length + alive.length <= bestLen) return;
    if (Math.min(S.length + alive.length, maxByBudget) <= bestLen) return;
  }
  if (alive.length === 0) return;
  const c = alive[0];
  // include c
  {
    const newClasses = [];
    let ok = true;
    for (const s of S) { const cl = cls[c][s]; if (used[cl]) { ok = false; break; } newClasses.push(cl); }
    if (ok) {
      for (const cl of newClasses) used[cl] = 1;
      const S2 = S.concat(c);
      // filter alive: keep a in alive[1..] with used[cls[a][c]] == 0
      const alive2 = [];
      for (let i = 1; i < alive.length; i++) {
        const a = alive[i];
        if (!used[cls[a][c]]) alive2.push(a);
      }
      search(S2, used, alive2, wMin);
      for (const cl of newClasses) used[cl] = 0;
    }
  }
  // exclude c
  search(S, used, alive.slice(1), wMin);
}

let wLo = 1, wHi = d;
if (WFILTER) { wLo = WFILTER; wHi = WFILTER; }

const wResults = [];
try {
  for (let w = wLo; w <= wHi; w++) {
    const canon = (1 << w) - 1;
    const used = new Uint8Array(nCls);
    const S0 = [0, canon];
    used[cls[0][canon]] = 1;
    const alive0 = [];
    for (let p = 1; p < N; p++) {
      if (p === canon) continue;
      if (weight[p] < w) continue;
      if (!used[cls[p][0]] && !used[cls[p][canon]]) alive0.push(p);
    }
    const nodesBefore = nodes;
    search(S0, used, alive0, w);
    wResults.push({ w, nodes: nodes - nodesBefore, done: true });
  }
} catch (e) {
  if (e && (e.timeout || e.found)) {
    // handled below
  } else throw e;
}

const out = {
  d, mode: MODE, target: TARGET, nCls, maxByBudget,
  wRange: [wLo, wHi], wResults,
  nodes, elapsed_s: +elapsed().toFixed(1), timeout: elapsed() > TL,
  foundSize: found ? found.length : null,
  foundWitness: found ? found.slice().sort((a, b) => a - b) : null,
  bestLen: MODE === 'max' ? bestLen : null,
  bestWitness: MODE === 'max' ? bestS.slice().sort((a, b) => a - b) : null,
};
if (out.foundWitness) out.directCheck = isSidonDirect(d, out.foundWitness);
if (out.bestWitness && out.bestWitness.length > 1) out.directCheckBest = isSidonDirect(d, out.bestWitness);
console.log(JSON.stringify(out, null, 1));
