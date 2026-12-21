#!/usr/bin/env node
// impl A (Node): exhaustive enumeration of ALL caps of AG(2,q) for q=4 and q=8.
// Point id: i = y*q + x (repo convention). Lines: q per slope m in GF(q) plus q vertical.
// Outputs (to stdout as JSON): total caps (incl. empty), per-size counts,
// per-size complete counts (sizes >= 3), u-histograms for size q and size q+1,
// joint (u, complete) counts for size q and size q+1.
// Usage: node enum_caps.js <e>   (e = 2 -> q=4, e = 3 -> q=8)

'use strict';

const e = parseInt(process.argv[2], 10);
if (!(e === 2 || e === 3)) { console.error('only e=2,3 supported'); process.exit(1); }
const q = 1 << e;

// GF(2^e) tables. Modulus (repo convention):
//   e=2: x^2+x+1, e=3: x^3+x+1, e=4: x^4+x+1, e=5: x^5+x^2+1
const MODS = { 2: 0x7, 3: 0xb, 4: 0x13, 5: 0x25 };
const mod = MODS[e];
function gfmul(a, b) {
  let r = 0;
  while (b) {
    if (b & 1) r ^= a;
    b >>= 1;
    a <<= 1;
    if (a & q) a ^= mod;
  }
  return r;
}
// direction of pair (p,q) points: slope in GF(q) or VERT (represented as q)
// line through two points -> mask (BigInt-free: two 32-bit halves for q=8, single for q=4)
const N = q * q;
const W = (N <= 32) ? 1 : 2; // words
const lo = (i) => (i < 32 ? 1 << i : 0);
const hi = (i) => (i < 32 ? 0 : 1 << (i - 32));

// LINE_MASK[p][r] = mask (as [lo,hi]) of the affine line through p,r (p != r)
const LINE = Array.from({ length: N }, () => new Array(N).fill(null));
// DIR[p][r] = direction index 0..q (0..q-1 slopes, q = vertical)
const DIR = Array.from({ length: N }, () => new Array(N).fill(-1));
// per direction d: list of lines; LID[p][d] = line index of p in direction d
const LID = Array.from({ length: N }, () => new Array(q + 1).fill(-1));
// build lines
const lines = []; // each: {dir, maskLo, maskHi, pts: []}
for (let d = 0; d <= q; d++) {
  for (let c = 0; c < q; c++) {
    const pts = [];
    for (let v = 0; v < q; v++) {
      let x, y;
      if (d < q) { x = v; y = gfmul(d, v) ^ c; } // y = d*x + c
      else { x = c; y = v; } // vertical
      pts.push(y * q + x);
    }
    const idx = lines.length;
    for (const p of pts) LID[p][d] = idx;
    let ml = 0, mh = 0;
    for (const p of pts) { ml |= lo(p); mh |= hi(p); }
    lines.push({ dir: d, maskLo: ml, maskHi: mh, pts });
  }
}
// LINE[p][r] and DIR[p][r]
for (let p = 0; p < N; p++) {
  for (let r = 0; r < N; r++) {
    if (p === r) continue;
    const d = (p % q === r % q) ? q : (function () {
      // slope = (y_p - y_r)/(x_p - x_r)
      const xp = p % q, yp = (p - xp) / q, xr = r % q, yr = (r - xr) / q;
      const dx = xp ^ xr, dy = yp ^ yr;
      // find m with dy = m*dx
      for (let m = 0; m < q; m++) if (gfmul(m, dx) === dy) return m;
      throw new Error('slope not found');
    })();
    DIR[p][r] = d;
    LINE[p][r] = lines[LID[p][d]];
  }
}

// stats
const sizeCount = new Array(N + 1).fill(0);
const sizeComplete = new Array(N + 1).fill(0);
// u-hist and joint for target sizes
const TGT = [q, q + 1];
const uHist = {}; // size -> array counts by u
const joint = {}; // size -> {u: {complete, incomplete}}
for (const t of TGT) { uHist[t] = new Array(q + 2).fill(0); joint[t] = {}; }

// attacked-set computation (for completeness) given cap array S
function completeOf(S) {
  let ml = 0, mh = 0;
  for (let a = 0; a < S.length; a++)
    for (let b = a + 1; b < S.length; b++) {
      const L = LINE[S[a]][S[b]];
      ml |= L.maskLo; mh |= L.maskHi;
    }
  const fullL = (W === 1) ? (q * q === 32 ? -1 : (1 << N) - 1) : -1 >>> 0;
  const fullH = (W === 1) ? 0 : (N === 64 ? -1 >>> 0 : (1 << (N - 32)) - 1);
  // JS shifts are signed int32: normalize both sides to unsigned before compare
  return ((ml >>> 0) === (fullL >>> 0)) && ((mh >>> 0) === (fullH >>> 0));
}
// u computation
function uOf(S) {
  // count directions having at least one secant
  const dirHit = new Array(q + 1).fill(false);
  for (let a = 0; a < S.length; a++)
    for (let b = a + 1; b < S.length; b++) dirHit[DIR[S[a]][S[b]]] = true;
  let D = 0;
  for (let d = 0; d <= q; d++) if (dirHit[d]) D++;
  return (q + 1) - D;
}

function record(S) {
  const k = S.length;
  sizeCount[k]++;
  if (k >= 3) {
    const comp = completeOf(S);
    if (comp) sizeComplete[k]++;
    if (TGT.includes(k)) {
      const u = uOf(S);
      uHist[k][u]++;
      if (!joint[k][u]) joint[k][u] = { complete: 0, incomplete: 0 };
      joint[k][u][comp ? 'complete' : 'incomplete']++;
    }
  }
}

// DFS over caps in increasing point order. forbidden mask = union of secant lines of S.
const S = [];
let nodes = 0;
function dfs(last, mLo, mHi) {
  record(S);
  for (let p = last + 1; p < N; p++) {
    const blo = lo(p), bhi = hi(p);
    if ((mLo & blo) || (mHi & bhi)) continue;
    // new forbidden = m | union of lines through p and each s in S
    let nl = mLo | blo, nh = mHi | bhi;
    for (const s of S) { const L = LINE[p][s]; nl |= L.maskLo; nh |= L.maskHi; }
    S.push(p);
    dfs(p, nl, nh);
    S.pop();
    nodes++;
  }
}
dfs(-1, 0, 0);

const out = {
  impl: 'node-enum-a',
  e, q, N,
  modulus: mod.toString(16),
  total_caps_incl_empty: sizeCount.reduce((a, b) => a + b, 0),
  total_caps_nonempty: sizeCount.reduce((a, b) => a + b, 0) - sizeCount[0],
  size_count: sizeCount,
  size_complete: sizeComplete,
  target_sizes: TGT,
  u_hist: { [q]: uHist[q], [q + 1]: uHist[q + 1] },
  joint_u_complete: { [q]: joint[q], [q + 1]: joint[q + 1] },
  dfs_edges: nodes,
};
console.log(JSON.stringify(out));
