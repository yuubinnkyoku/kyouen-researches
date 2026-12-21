#!/usr/bin/env node
// absearch.js — column-full saturation search for the (a,b)-box, q=4.
//
// usage: node absearch.js <a> <b> <m> [maxsec] [witnessOut.json]
//   env ABSEARCH_SEED (>0 → shuffle option order with xorshift32; restarts help)
//
// Engine (see kit README for the underlying structural lemmas):
//  - columns are assigned in order 0..ab-1; each column gets a 3-subset of
//    heights (column-full, k=3);
//  - P1 (pair-sum injectivity): the 3 pair sums z_i+z_j of every column must
//    be globally distinct — this excludes ALL 2+2 quads (2+2 is coplanar
//    always, and cyclic iff equal pair sums);
//  - explicit quad set = in-wall quads (>= 3 distinct feet on a grid line)
//    plus 4-column quads with non-collinear feet (coplanarity is the linear
//    condition z1*K1+z2*K2+z3*K3+z4*K4=0);
//  - incremental hot-quad bookkeeping: per quad satCount of satisfied
//    entries; a quad whose only pending entry is (c,Q) is "hot at c":
//      Q 1-bit  → refcounted height ban at column c (banCnt/banMask),
//      Q 2-bit  → listed in hot[c]; dfs extracts those pair masks and
//                 rejects any option containing Q;
//  - column 0 is restricted by the height-flip symmetry z ↦ m-1-z to options
//    with hmin + hmax <= m-1 (w.l.o.g. — the flip is a box isometry).
// Only the LAST column (maxCol) of a quad can complete it, so entriesAt
// (CSR) indexes non-maxCol entries per column for the satCount updates.
'use strict';
const fs = require('fs');
const { allExplicitQuads } = require('./ablib.js');

const a = +process.argv[2], b = +process.argv[3], m = +process.argv[4];
const maxsec = process.argv[5] !== undefined ? +process.argv[5] : 60;
const outPath = process.argv[6] || null;
const seed = +(process.env.ABSEARCH_SEED || 0);
if (!(a >= 1 && b >= 1 && m >= 3)) { console.error('usage: node absearch.js <a> <b> <m> [maxsec] [out.json]'); process.exit(2); }
const ab = a * b;
const t0 = Date.now();
const deadline = t0 + maxsec * 1000;

// ---- options: 3-subsets of heights ----
function subsetOptions(m) {
  const opts = [];
  for (let z1 = 0; z1 < m; z1++)
    for (let z2 = z1 + 1; z2 < m; z2++)
      for (let z3 = z2 + 1; z3 < m; z3++) {
        const mask = (1 << z1) | (1 << z2) | (1 << z3);
        let lo = 0, hi = 0;
        const sums = [z1 + z2, z1 + z3, z2 + z3];
        for (const s of sums) { if (s <= 31) lo |= (1 << s); else hi |= (1 << (s - 32)); }
        opts.push({ mask, lo, hi, hmin: z1, hmax: z3 });
      }
  return opts;
}
const options = subsetOptions(m);
if (seed > 0) {
  let x = seed | 0;
  const rng = () => { x ^= x << 13; x |= 0; x ^= x >>> 17; x ^= x << 5; x |= 0; return x >>> 0; };
  for (let i = options.length - 1; i > 0; i--) {
    const j = rng() % (i + 1);
    const t = options[i]; options[i] = options[j]; options[j] = t;
  }
}

// ---- explicit quad structure ----
const { quads, lines, q4count } = allExplicitQuads(a, b, m);
const nQ = quads.length;
const qN = new Int32Array(nQ);
const qMaxCol = new Int32Array(nQ);
const qMaxMask = new Int32Array(nQ);
for (let q = 0; q < nQ; q++) {
  const quad = quads[q];
  qN[q] = quad.length;
  qMaxCol[q] = quad[quad.length - 1][0];   // entries are sorted by column
  qMaxMask[q] = quad[quad.length - 1][1];
}
// entriesAt CSR: non-maxCol entries indexed by column
const eStart = new Int32Array(ab + 1);
for (let q = 0; q < nQ; q++) for (let i = 0; i < qN[q] - 1; i++) eStart[quads[q][i][0] + 1]++;
for (let c = 0; c < ab; c++) eStart[c + 1] += eStart[c];
const eQuad = new Int32Array(eStart[ab]);
const eMask = new Int32Array(eStart[ab]);
{
  const ptr = new Int32Array(ab);
  for (let q = 0; q < nQ; q++) for (let i = 0; i < qN[q] - 1; i++) {
    const c = quads[q][i][0], p = eStart[c] + ptr[c]++;
    eQuad[p] = q; eMask[p] = quads[q][i][1];
  }
}

// ---- engine state ----
const qSat = new Int32Array(nQ);
const qHotPos = new Int32Array(nQ).fill(-1);
const hot = []; for (let c = 0; c < ab; c++) hot.push([]);
const banCnt = new Int32Array(ab * m);
const banMask = new Int32Array(ab);
const chosen = new Int32Array(ab);
let gLo = 0, gHi = 0;
let nodes = 0, trials = 0, timedOut = false, found = false;
let staleTrials = 0;
const staleByDepth = new Int32Array(ab);
const pairs = [];

function assign(i, opt) {
  chosen[i] = opt.mask;
  gLo |= opt.lo; gHi |= opt.hi;
  for (let e = eStart[i]; e < eStart[i + 1]; e++) {
    const q = eQuad[e], Q = eMask[e];
    if ((opt.mask & Q) === Q) {
      if (++qSat[q] === qN[q] - 1) {           // quad becomes hot at its maxCol
        const c = qMaxCol[q], Qm = qMaxMask[q];
        if ((Qm & (Qm - 1)) === 0) {           // 1-bit pending: height ban
          const h = 31 - Math.clz32(Qm);
          if (banCnt[c * m + h]++ === 0) banMask[c] |= Qm;
        } else {                               // 2-bit pending: hot list
          qHotPos[q] = hot[c].length; hot[c].push(q);
        }
      }
    }
  }
}
function undoAssign(i, opt) {
  for (let e = eStart[i]; e < eStart[i + 1]; e++) {
    const q = eQuad[e], Q = eMask[e];
    if ((opt.mask & Q) === Q) {
      if (qSat[q] === qN[q] - 1) {             // was hot: remove
        const c = qMaxCol[q], Qm = qMaxMask[q];
        if ((Qm & (Qm - 1)) === 0) {
          const h = 31 - Math.clz32(Qm);
          if (--banCnt[c * m + h] === 0) banMask[c] &= ~Qm;
        } else {
          const lst = hot[c], p = qHotPos[q];
          const last = lst[lst.length - 1];
          lst[p] = last; qHotPos[last] = p; lst.pop(); qHotPos[q] = -1;
        }
      }
      qSat[q]--;
    }
  }
  gLo &= ~opt.lo; gHi &= ~opt.hi;
}

function dfs(i) {
  if (i === ab) { found = true; return true; }
  nodes++;
  pairs.length = 0;
  for (let k = 0; k < hot[i].length; k++) pairs.push(qMaxMask[hot[i][k]]);
  const bm = banMask[i];
  for (let oi = 0; oi < options.length; oi++) {
    const opt = options[oi];
    trials++;
    { // CORRUPTION METER: is `pairs` still this depth's list?
      let stale = false;
      if (pairs.length !== hot[i].length) stale = true;
      else for (let k = 0; k < pairs.length; k++) if (pairs[k] !== qMaxMask[hot[i][k]]) { stale = true; break; }
      if (stale) staleTrials++;
      staleByDepth[i] += stale ? 1 : 0;
    }
    if ((trials & 0xfffff) === 0 && Date.now() > deadline) { timedOut = true; return false; }
    if (opt.mask & bm) continue;
    if (i === 0 && opt.hmin + opt.hmax > m - 1) continue;
    if ((opt.lo & gLo) || (opt.hi & gHi)) continue;
    let bad = false;
    for (let k = 0; k < pairs.length; k++) { const Q = pairs[k]; if ((opt.mask & Q) === Q) { bad = true; break; } }
    if (bad) continue;
    assign(i, opt);
    if (dfs(i + 1)) return true;
    undoAssign(i, opt);
    if (timedOut) return false;
  }
  return false;
}

dfs(0);
const result = {
  a, b, m, found,
  witness: found ? { k: 3, cols: Array.from(chosen) } : null,
  nodes, trials, staleTrials, staleByDepth: Array.from(staleByDepth), timeout: timedOut,
  ms: Date.now() - t0,
  quadCount: nQ, lineCount: lines.length, q4count,
  seed,
};
const s = JSON.stringify(result);
if (outPath) fs.writeFileSync(outPath, s + '\n'); else console.log(s);
