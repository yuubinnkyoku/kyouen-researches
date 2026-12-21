'use strict';
// Exact B&B v2 for max Sidon (B_2) subsets of {0,1}^d  (a(d), K1742 Prop. D).
//
// Symmetry (sound):
//  (1) 0 in S via xor-translation (difference classes preserved).
//  (2) min-weight w branching with canonical first point canon(w)=(1<<w)-1.
//  (3) second point restricted to orbit representatives under Stab(canon)
//      (permutations preserving supp(canon)); complete because any solution
//      maps by some g to one containing a rep, with redundancy |S & REPS|.
//
// Bounds at each node (k=|S|, A=alive candidates, target m):
//  b0 = k + |A|
//  b1 = budget: m(m-1)/2 <= nCls  => m <= maxByBudget
//  b2 = D-bound: t more points need t*k distinct requirement classes,
//      all inside U(R(c), c in A) => t <= floor(D/k), D = |U R(c)|.
//  b3 = coloring: jointly-addable candidates form a clique in the strong
//      compatibility graph (R-disjoint + fresh mutual class); greedy coloring
//      of that graph gives #colors >= clique => t <= #colors.
// Prune when min(b0..b3) < m (decision) or <= best (max mode).
//
// Usage: node bb2.js <d> <mode max|dec> <target> <timelimit_s> [w]

const { buildCls, isSidonDirect } = require('./sidon_common.js');

const d = parseInt(process.argv[2] || '6');
const MODE = process.argv[3] || 'dec';
const TARGET = parseInt(process.argv[4] || '0');
const TL = parseFloat(process.argv[5] || '250');
const W = process.argv[6] ? parseInt(process.argv[6]) : 0;

const { cls, nCls, N } = buildCls(d);
const t0 = Date.now();

function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }
const weight = new Int8Array(N);
for (let p = 0; p < N; p++) weight[p] = popcount(p);

let maxByBudget = 1;
while ((maxByBudget + 1) * maxByBudget / 2 <= nCls) maxByBudget++;

// bitset over classes: W64 words
const WORDS = Math.ceil(nCls / 64);
function newBits() { return new Float64Array(WORDS); } // 64-bit via f64 is tricky; use Uint32 pairs
// simpler: Uint8Array(nCls) flags for D counting; for R-bitmasks use Uint32Array(2*ceil(nCls/32))
const RW = Math.ceil(nCls / 32);
function newR() { return new Uint32Array(RW); }
function rOr(r, cl) { r[cl >> 5] |= 1 << (cl & 31); }
function rAndEmpty(r1, r2) {
  for (let i = 0; i < RW; i++) if (r1[i] & r2[i]) return false;
  return true;
}

let nodes = 0, found = null, bestLen = 0, bestS = [];
let statB2 = 0, statB3 = 0;
const markTmp = new Uint8Array(nCls);

function elapsed() { return (Date.now() - t0) / 1000; }

// scratch
const reqR = []; // R bitmasks for alive candidates (rebuilt per node when needed)
const colorArr = [];

function search(S, used, alive) {
  nodes++;
  if (TL && elapsed() > TL) throw { timeout: true };
  const k = S.length;
  if (MODE === 'dec') {
    if (k >= TARGET) { found = S.slice(); throw { found: true }; }
  } else {
    if (k > bestLen) { bestLen = k; bestS = S.slice(); }
  }
  const ref = MODE === 'dec' ? TARGET - 1 : bestLen;
  let bound = k + alive.length;
  if (bound <= ref) return;
  if (maxByBudget <= ref) return;

  // D-bound
  if (k > 0) {
    const seen = new Uint8Array(nCls);
    let D = 0;
    for (const c of alive) {
      for (const s of S) {
        const cl = cls[c][s];
        if (!seen[cl]) { seen[cl] = 1; D++; }
      }
    }
    const tMax = Math.floor(D / k);
    if (k + tMax <= ref) { statB2++; return; }
    if (bound > k + tMax) bound = k + tMax;
  }

  // coloring bound on strong compatibility graph
  if (alive.length >= 2 && bound > ref) {
    const a = alive.length;
    // build R bitmasks
    const Rs = new Array(a);
    for (let i = 0; i < a; i++) {
      const r = newR();
      for (const s of S) rOr(r, cls[alive[i]][s]);
      Rs[i] = r;
    }
    // strong compat adjacency: R-disjoint and mutual class fresh
    const adj = new Array(a);
    for (let i = 0; i < a; i++) adj[i] = new Uint8Array(a);
    for (let i = 0; i < a; i++) {
      for (let j = i + 1; j < a; j++) {
        const ci = alive[i], cj = alive[j];
        const mutual = cls[ci][cj];
        let ok = rAndEmpty(Rs[i], Rs[j]) && !used[mutual];
        if (ok) {
          // mutual class must not be in R(ci) or R(cj)
          const mb = mutual >> 5, mm = 1 << (mutual & 31);
          if ((Rs[i][mb] & mm) || (Rs[j][mb] & mm)) ok = false;
        }
        adj[i][j] = adj[j][i] = ok ? 1 : 0;
      }
    }
    // greedy coloring (several orders, take min); #colors >= max strong-clique
    let nColors = Infinity;
    const orders = [null, null]; // natural, reverse
    for (let o = 0; o < 2; o++) {
      const idx = new Array(a);
      for (let i = 0; i < a; i++) idx[i] = o === 0 ? i : a - 1 - i;
      const color = new Int32Array(a).fill(-1);
      let nc = 0;
      for (const i of idx) {
        const forbidden = new Uint8Array(a + 1);
        for (let j = 0; j < a; j++) if (j !== i && adj[i][j] && color[j] >= 0) forbidden[color[j]] = 1;
        let cc = 0; while (forbidden[cc]) cc++;
        color[i] = cc;
        if (cc + 1 > nc) nc = cc + 1;
      }
      if (nc < nColors) nColors = nc;
    }
    if (k + nColors <= ref) { statB3++; return; }
    if (bound > k + nColors) bound = k + nColors;
  }

  if (alive.length === 0) return;
  const c = alive[0];
  // include c
  {
    let ok = true;
    const newClasses = [];
    for (const s of S) { const cl = cls[c][s]; if (used[cl]) { ok = false; break; } newClasses.push(cl); }
    if (ok) {
      for (const cl of newClasses) used[cl] = 1;
      for (const cl of newClasses) markTmp[cl] = 1;
      const alive2 = [];
      for (let i = 1; i < alive.length; i++) {
        const a2 = alive[i];
        if (used[cls[a2][c]]) continue;
        let dead = false;
        for (const s of S) { if (markTmp[cls[a2][s]]) { dead = true; break; } }
        if (!dead) alive2.push(a2);
      }
      for (const cl of newClasses) markTmp[cl] = 0;
      search(S.concat(c), used, alive2);
      for (const cl of newClasses) used[cl] = 0;
    }
  }
  // exclude c
  search(S, used, alive.slice(1));
}

// orbit reps under Stab(canon): orbit determined by (|p & supp(canon)|, |p & comp|)
function orbitReps(canon, w) {
  const supp = canon, comp = ((1 << d) - 1) & ~canon;
  const key = (p) => popcount(p & supp) * 100 + popcount(p & comp);
  const seenKey = new Set();
  const reps = [];
  for (let p = 1; p < N; p++) {
    if (p === canon) continue;
    if (weight[p] < w) continue;
    const kk = key(p);
    if (!seenKey.has(kk)) { seenKey.add(kk); reps.push(p); }
  }
  return reps;
}

let wLo = W || 1, wHi = W || d;
const wResults = [];
try {
  for (let w = wLo; w <= wHi; w++) {
    const canon = (1 << w) - 1;
    const reps = orbitReps(canon, w);
    for (const r of reps) {
      const used = new Uint8Array(nCls);
      const S0 = [0, canon, r];
      used[cls[0][canon]] = 1; used[cls[0][r]] = 1; used[cls[canon][r]] = 1;
      const alive0 = [];
      for (let p = 1; p < N; p++) {
        if (p === canon || p === r) continue;
        if (weight[p] < w) continue;
        if (!used[cls[p][0]] && !used[cls[p][canon]] && !used[cls[p][r]]) alive0.push(p);
      }
      const nodesBefore = nodes;
      search(S0, used, alive0);
      wResults.push({ w, rep: r, nodes: nodes - nodesBefore, done: true });
    }
  }
} catch (e) {
  if (!(e && (e.timeout || e.found))) throw e;
}

const out = {
  d, mode: MODE, target: TARGET, nCls, maxByBudget, wRange: [wLo, wHi],
  wResults, nodes, statB2, statB3,
  elapsed_s: +elapsed().toFixed(1), timeout: TL && elapsed() > TL,
  foundSize: found ? found.length : null,
  foundWitness: found ? found.slice().sort((x, y) => x - y) : null,
  bestLen: MODE === 'max' ? bestLen : null,
  bestWitness: MODE === 'max' ? bestS.slice().sort((x, y) => x - y) : null,
};
if (out.foundWitness) out.directCheck = isSidonDirect(d, out.foundWitness);
if (MODE === 'max' && out.bestWitness && out.bestWitness.length > 1) out.directCheckBest = isSidonDirect(d, out.bestWitness);
console.log(JSON.stringify(out, null, 1));
