'use strict';
// Exact B&B v3 for max Sidon (B_2) subsets of {0,1}^d  (a(d), K1742 Prop. D).
//
// Same symmetry as bb2 (0 in S via xor-translation; min-weight w branching with
// canon(w); second point from Stab(canon)-orbit reps).
// v3: the strong compatibility graph on alive candidates is built at EVERY node
// and reused for (a) the greedy-coloring upper bound, (b) the include-branch
// alive filter (exact), and (c) branching: we branch on the candidate with the
// FEWEST strong-compatible partners (most constrained first).
//
// Usage: node bb3.js <d> <mode max|dec> <target> <timelimit_s> [w] [outfile]

const { buildCls, isSidonDirect } = require('./sidon_common.js');
const fs = require('fs');

const d = parseInt(process.argv[2] || '6');
const MODE = process.argv[3] || 'dec';
const TARGET = parseInt(process.argv[4] || '0');
const TL = parseFloat(process.argv[5] || '250');
const W = process.argv[6] && /^\d+$/.test(process.argv[6]) ? parseInt(process.argv[6]) : 0;
const OUT = (() => { for (const a of process.argv.slice(6)) if (a.endsWith('.json')) return a; return null; })();

const { cls, nCls, N } = buildCls(d);
const t0 = Date.now();

function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }
const weight = new Int8Array(N);
for (let p = 0; p < N; p++) weight[p] = popcount(p);

let maxByBudget = 1;
while ((maxByBudget + 1) * maxByBudget / 2 <= nCls) maxByBudget++;

const RW = Math.ceil(nCls / 32);
function rOr(r, cl) { r[cl >> 5] |= 1 << (cl & 31); }

let nodes = 0, found = null, bestLen = 0, bestS = [];
let statB2 = 0, statB3 = 0, statB0 = 0;
const markTmp = new Uint8Array(nCls);

function elapsed() { return (Date.now() - t0) / 1000; }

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
  const a = alive.length;
  let bound = k + a;
  if (bound <= ref) { statB0++; return; }
  if (maxByBudget <= ref) return;

  // D-bound
  if (k > 0) {
    const seen = markTmp; // reuse as class-seen marks (reset below)
    // careful: markTmp is also used elsewhere but not concurrently
    let D = 0;
    for (const c of alive) for (const s of S) { const cl = cls[c][s]; if (!seen[cl]) { seen[cl] = 1; D++; } }
    for (const c of alive) for (const s of S) seen[cls[c][s]] = 0;
    const tMax = Math.floor(D / k);
    if (k + tMax <= ref) { statB2++; return; }
    if (bound > k + tMax) bound = k + tMax;
  }

  if (a === 0) return;

  // strong compatibility graph
  const Rs = new Array(a);
  for (let i = 0; i < a; i++) {
    const r = new Uint32Array(RW);
    for (const s of S) rOr(r, cls[alive[i]][s]);
    Rs[i] = r;
  }
  const adj = new Array(a);
  for (let i = 0; i < a; i++) adj[i] = new Uint8Array(a);
  const deg = new Int32Array(a);
  for (let i = 0; i < a; i++) {
    for (let j = i + 1; j < a; j++) {
      const ci = alive[i], cj = alive[j];
      const mutual = cls[ci][cj];
      const mb = mutual >> 5, mm = 1 << (mutual & 31);
      let ok = !used[mutual] && !((Rs[i][mb] & mm) || (Rs[j][mb] & mm));
      if (ok) {
        for (let wq = 0; wq < RW; wq++) if (Rs[i][wq] & Rs[j][wq]) { ok = false; break; }
      }
      if (ok) { adj[i][j] = adj[j][i] = 1; deg[i]++; deg[j]++; }
    }
  }
  // coloring bound (two orders)
  {
    let nColors = Infinity;
    for (let o = 0; o < 2; o++) {
      const color = new Int32Array(a).fill(-1);
      let nc = 0;
      for (let ii = 0; ii < a; ii++) {
        const i = o === 0 ? ii : a - 1 - ii;
        const forbidden = new Uint8Array(a + 1);
        for (let j = 0; j < a; j++) if (adj[i][j] && color[j] >= 0) forbidden[color[j]] = 1;
        let cc = 0; while (forbidden[cc]) cc++;
        color[i] = cc;
        if (cc + 1 > nc) nc = cc + 1;
      }
      if (nc < nColors) nColors = nc;
    }
    if (k + nColors <= ref) { statB3++; return; }
    if (bound > k + nColors) bound = k + nColors;
  }

  // branch on most constrained (min degree); tie-break by index
  let bi = 0;
  for (let i = 1; i < a; i++) if (deg[i] < deg[bi] || (deg[i] === deg[bi] && alive[i] < alive[bi])) bi = i;
  const c = alive[bi];

  // include c: alive2 = strong neighbors of bi
  {
    let ok = true;
    const newClasses = [];
    for (const s of S) { const cl = cls[c][s]; if (used[cl]) { ok = false; break; } newClasses.push(cl); }
    if (ok) {
      for (const cl of newClasses) used[cl] = 1;
      const alive2 = [];
      for (let j = 0; j < a; j++) if (adj[bi][j]) alive2.push(alive[j]);
      search(S.concat(c), used, alive2);
      for (const cl of newClasses) used[cl] = 0;
    }
  }
  // exclude c
  const aliveX = alive.slice(0, bi).concat(alive.slice(bi + 1));
  search(S, used, aliveX);
}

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
      if (OUT) fs.writeFileSync(OUT + '.progress', JSON.stringify({ w, rep: r, nodes, elapsed_s: +elapsed().toFixed(1) }) + '\n');
    }
  }
} catch (e) {
  if (!(e && (e.timeout || e.found))) throw e;
}

const out = {
  d, mode: MODE, target: TARGET, nCls, maxByBudget, wRange: [wLo, wHi],
  wResults, nodes, statB0, statB2, statB3,
  elapsed_s: +elapsed().toFixed(1), timeout: TL && elapsed() > TL,
  foundSize: found ? found.length : null,
  foundWitness: found ? found.slice().sort((x, y) => x - y) : null,
  bestLen: MODE === 'max' ? bestLen : null,
  bestWitness: MODE === 'max' ? bestS.slice().sort((x, y) => x - y) : null,
};
if (out.foundWitness) out.directCheck = isSidonDirect(d, out.foundWitness);
if (MODE === 'max' && out.bestWitness && out.bestWitness.length > 1) out.directCheckBest = isSidonDirect(d, out.bestWitness);
const s = JSON.stringify(out, null, 1);
console.log(s);
if (OUT) fs.writeFileSync(OUT, s + '\n');
