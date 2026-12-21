'use strict';
// Exact counting of maximum Sidon (B_2) subsets of {0,1}^d containing 0.
//
// Exactly-once partition: every set S (0 in S, |S|=target) has a well-defined
//   w* = min Hamming weight over S\{0}, and p_w = min index among the
//   weight-w* points of S\{0}.
// Job (w,p): count sets with w*=w and p_w=p. Candidates after {0,p}:
//   points of weight > w, plus points of weight = w with index > p.
//
// Search: include/exclude branching on the most-constrained alive candidate
// (strong-compatibility graph, greedy-coloring and D upper bounds ported
// from the published bb3.js dec machinery, K1748). MODE count: count every
// set reaching target (no early stop), verify each counted set with the
// independent direct pair-sum checker (fail-closed).
//
// Usage: node count0.js <d> <target> <w> <p> [r|-] [outfile]
// Optional r: sub-partition. Job (w,p,r) counts sets whose minimum candidate
// element after p is exactly r (universe restricted to indices > r). The union
// over valid r of (w,p,r) equals job (w,p). r='-' means no split.
const { buildCls, isSidonDirect } = require('./sidon_common.js');
const fs = require('fs');

const d = parseInt(process.argv[2] || '6');
const TARGET = parseInt(process.argv[3] || '0');
const W = parseInt(process.argv[4] || '0');
const P = parseInt(process.argv[5] || '0');
const RS = (process.argv[6] === '-' || process.argv[6] === undefined) ? -1 : parseInt(process.argv[6]);
const OUT = (function () { for (const a of process.argv.slice(7)) if (a && a.endsWith('.json')) return a; return null; })();

const { cls, nCls, N } = buildCls(d);
const t0 = Date.now();

function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }
const weight = new Int8Array(N);
for (let p = 0; p < N; p++) weight[p] = popcount(p);

if (weight[P] !== W || P === 0) {
  console.error('bad (w,p) job: weight(p) must equal w, p nonzero');
  process.exit(2);
}

let maxByBudget = 1;
while ((maxByBudget + 1) * maxByBudget / 2 <= nCls) maxByBudget++;

const RW = Math.ceil(nCls / 32);
function rOr(r, cl) { r[cl >> 5] |= 1 << (cl & 31); }

let nodes = 0, count = 0, verifyFail = 0;
const sets = [];
const ref = TARGET - 1;
const markTmp = new Uint8Array(nCls);

function elapsed() { return (Date.now() - t0) / 1000; }

function search(S, used, alive) {
  nodes++;
  const k = S.length;
  if (k === TARGET) {
    const chk = isSidonDirect(d, S.slice().sort((x, y) => x - y));
    if (chk.ok) { count++; if (sets.length < 300000) sets.push(S.slice().sort((x, y) => x - y)); }
    else verifyFail++;
    return;
  }
  const a = alive.length;
  // endgame shortcut (exact): k = TARGET-1 -> each alive candidate completes
  // exactly one set; verify each fail-closed.
  if (k === TARGET - 1) {
    for (const c of alive) {
      const cand = S.concat(c).sort((x, y) => x - y);
      if (isSidonDirect(d, cand).ok) { count++; if (sets.length < 300000) sets.push(cand); }
      else verifyFail++;
    }
    return;
  }
  let bound = k + a;
  if (bound <= ref) return;
  if (maxByBudget <= ref) return;

  // D-bound (same as bb3): t new points consume >= t*k distinct classes of D
  if (k > 0) {
    const seen = markTmp;
    let D = 0;
    for (const c of alive) for (const s of S) { const cl = cls[c][s]; if (!seen[cl]) { seen[cl] = 1; D++; } }
    for (const c of alive) for (const s of S) seen[cls[c][s]] = 0;
    const tMax = Math.floor(D / k);
    if (k + tMax <= ref) return;
    if (bound > k + tMax) bound = k + tMax;
  }

  if (a === 0) return;

  // strong compatibility graph on alive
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
  // endgame shortcut (exact): k = TARGET-2 -> each strong-compatible pair
  // completes exactly one set; verify each fail-closed.
  if (k === TARGET - 2) {
    for (let i = 0; i < a; i++) for (let j = i + 1; j < a; j++) if (adj[i][j]) {
      const cand = S.concat(alive[i], alive[j]).sort((x, y) => x - y);
      if (isSidonDirect(d, cand).ok) { count++; if (sets.length < 300000) sets.push(cand); }
      else verifyFail++;
    }
    return;
  }
  // coloring bound (two orders) -> upper bound on further points (chi >= omega)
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
    if (k + nColors <= ref) return;
    if (bound > k + nColors) bound = k + nColors;
  }

  // branch on most constrained (min degree); tie-break by index
  let bi = 0;
  for (let i = 1; i < a; i++) if (deg[i] < deg[bi] || (deg[i] === deg[bi] && alive[i] < alive[bi])) bi = i;
  const c = alive[bi];

  // include c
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

// job setup: S0 = [0, P] (or [0, P, R] when split); candidates per the (w,p[,r]) rule
const used = new Uint8Array(nCls);
let S0;
if (RS > 0) {
  // r = min index of S\{0,p}: may be < p. Invalid only if r == p, r has
  // weight < w, or r is a weight-w point below p (p is min such index).
  if (RS === P || RS === 0 || weight[RS] < W || (weight[RS] === W && RS < P)) {
    console.error('bad r for (w,p) job');
    process.exit(2);
  }
  S0 = [0, P, RS];
  const c01 = cls[0][P], c02 = cls[0][RS], c12 = cls[P][RS];
  if (c01 === c02 || c01 === c12 || c02 === c12) {
    // {0,P,R} is not Sidon: no set contains it, count stays 0
    const out0 = { d, target: TARGET, w: W, p: P, r: RS, nCls, maxByBudget, candidates0: 0, count: 0, verifyFail: 0, nodes: 0, elapsed_s: 0, sets: [], note: 'root triple not Sidon' };
    const s0 = JSON.stringify(out0);
    console.log(s0);
    if (OUT) fs.writeFileSync(OUT, s0 + '\n');
    process.exit(0);
  }
  used[c01] = 1; used[c02] = 1; used[c12] = 1;
} else {
  S0 = [0, P];
  used[cls[0][P]] = 1;
}
const alive0 = [];
for (let q = 1; q < N; q++) {
  if (S0.includes(q)) continue;
  if (weight[q] < W) continue;
  if (weight[q] === W && q < P) continue;
  if (RS > 0 && q < RS) continue;
  let ok = true;
  for (const s of S0) { if (used[cls[q][s]]) { ok = false; break; } }
  if (ok) alive0.push(q);
}
search(S0, used, alive0);

const out = {
  d, target: TARGET, w: W, p: P, r: RS, nCls, maxByBudget,
  candidates0: alive0.length, count, verifyFail, nodes,
  elapsed_s: +elapsed().toFixed(1),
  sets: sets.length === count ? sets : (sets.length + ' of ' + count + ' kept'),
};
const s = JSON.stringify(out);
console.log(s);
if (OUT) fs.writeFileSync(OUT, s + '\n');
