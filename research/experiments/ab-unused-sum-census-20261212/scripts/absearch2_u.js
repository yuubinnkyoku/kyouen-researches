#!/usr/bin/env node
// absearch2.js — column-full saturation search for the (a,b)-box, q=4.
// Rebuild of the K2151 kit engine with three soundness/pruning upgrades over
// the published absearch.js:
//   FIX-1 (soundness): the hot-quad pair-mask list `pairs` is now a dfs-local
//     variable. In the published engine it is module-level and refilled in
//     place at every node, so after a child recursion returns, the parent's
//     option loop tests against the CHILD's pair list (corrupted). Both
//     false accepts (invalid witnesses) and false rejects (lost
//     completeness) were possible. All K2151 published verdicts are
//     unaffected: lower bounds come from paper proofs, upper bounds from
//     independently verified witnesses; the engine's calibration lines
//     ("463 nodes / 120789 nodes complete UNSAT") are superseded by this
//     engine's numbers.
//   NEW-2 (pruning, 0-node): forward column-parity structure check derived
//     mechanically from K2151 theorem 1. Every column (k=3, distinct
//     heights) contributes exactly 0 or 2 odd pair sums (heights of one
//     parity class (e,e,e)/(o,o,o) give 0, mixed classes give 2), so the
//     number of USED odd sum values must be even. With W = 2m-3 values
//     1..W, nOdd = ceil(W/2)... see below; slack-0 needs nOdd even,
//     slack-1 needs nOdd - (u odd ? 1 : 0) even, where the parity of the
//     single unused value u is forced: sum of all used values is even
//     (each column's pair sums total 2*(z1+z2+z3)), so u ≡ W(W+1)/2 (mod 2).
//   NEW-3 (pruning): budget exit by K2150 theorem A1 (Σ C(k_i,2) ≤ 2m-3):
//     3ab > W means UNSAT immediately (disable with ABSEARCH2_RAWBUDGET=1).
//   NEW-4 (pruning): sum-coverage completion. At the LAST column the 3 pair
//     sums must be exactly the remaining values (slack-0), or a 3-subset
//     leaving one value u of forced parity (slack-1); both directions are
//     a bijection sum-triple ↔ height-triple, so the leaf looks the triple
//     up instead of scanning options. The second-to-last column gets a
//     lookahead: an option is only descended into if at least one legal
//     completion exists for the last column.
// usage: node absearch2.js <a> <b> <m> [maxsec] [witnessOut.json]
//   env ABSEARCH_SEED (>0 → shuffle option order with xorshift32; restarts help)
//   env ABSEARCH_PREFIX (comma-separated decimal column masks — force a prefix,
//     used for witness-replay sanity calibration)
//   env ABSEARCH2_RAWBUDGET (=1 → disable the budget exit; keep raw search)
'use strict';
const fs = require('fs');
const { allExplicitQuads } = require('./ablib.js');

const a = +process.argv[2], b = +process.argv[3], m = +process.argv[4];
const maxsec = process.argv[5] !== undefined ? +process.argv[5] : 60;
const outPath = process.argv[6] || null;
const seed = +(process.env.ABSEARCH_SEED || 0);
const rawBudget = process.env[process.env.ABSEARCH2_RAWBUDGET ? 'ABSEARCH2_RAWBUDGET' : ''] === '1';
if (!(a >= 1 && b >= 1 && m >= 3)) { console.error('usage: node absearch2.js <a> <b> <m> [maxsec] [out.json]'); process.exit(2); }
const ab = a * b;
const t0 = Date.now();
const deadline = t0 + maxsec * 1000;

// ---- sum-value budget ----
const W = 2 * m - 3;              // pair-sum value range is exactly [1, 2m-3]
const slack = W - 3 * ab;         // unused values if every column is k=3
const uParity = ((W * (W + 1) / 2) % 2); // forced parity of the single unused value
const coverageLeaf = (slack === 0 || slack === 1);
// ---- FORCE-U mode: prescribe the single unused pair-sum value (slack-1 only) ----
const forceU = process.env.ABSEARCH_FORCE_U ? +process.env.ABSEARCH_FORCE_U : 0;
const forcedU = forceU > 0;
if (forcedU && (slack !== 1 || forceU < 1 || forceU > W)) {
  const result = { a, b, m, found: false, slack, uParity, forcedU: forceU, reason: 'FORCE-U requires slack-1 and 1 <= u <= W=2m-3', nodes: 0, trials: 0, timeout: false, ms: Date.now() - t0, seed, prefixLen: 0 };
  const s2 = JSON.stringify(result);
  if (outPath) fs.writeFileSync(outPath, s2 + "\n"); else console.log(s2);
  process.exit(0);
}
if (forcedU && (forceU % 2) !== uParity) {
  const result = { a, b, m, found: false, slack, uParity, forcedU: forceU, reason: 'UNSAT: forced u parity != uParity (K2151 theorem 2 slack-1 parity)', nodes: 0, trials: 0, timeout: false, ms: Date.now() - t0, seed, prefixLen: 0 };
  const s2 = JSON.stringify(result);
  if (outPath) fs.writeFileSync(outPath, s2 + "\n"); else console.log(s2);
  process.exit(0);
}

if (!rawBudget && slack < 0) {
  const result = { a, b, m, found: false, slack, uParity, reason: 'UNSAT by budget: 3ab=' + (3 * ab) + ' > 2m-3=' + W + ' (K2150 theorem A1)', nodes: 0, trials: 0, timeout: false, ms: Date.now() - t0, seed, prefixLen: 0 };
  const s = JSON.stringify(result);
  if (outPath) fs.writeFileSync(outPath, s + '\n'); else console.log(s);
  process.exit(0);
}

// ---- NEW-2: forward column-parity structure check ----
if (slack === 0 || slack === 1) {
  const nOdd = Math.floor((W + 1) / 2);   // number of odd values in 1..W
  const oddsUsed = forcedU ? (nOdd - (forceU % 2)) : (nOdd - (slack === 1 && uParity === 1 ? 1 : 0));
  if (oddsUsed % 2 !== 0) {
    const result = { a, b, m, found: false, slack, uParity, reason: 'UNSAT by column-parity structure (K2151 T1 mechanism): odd sums used = ' + oddsUsed + ' is odd', nOdd, nodes: 0, trials: 0, timeout: false, ms: Date.now() - t0, seed, prefixLen: 0 };
    const s = JSON.stringify(result);
    if (outPath) fs.writeFileSync(outPath, s + '\n'); else console.log(s);
    process.exit(0);
  }
}

// ---- prefix (witness-replay sanity) ----
const prefix = process.env.ABSEARCH_PREFIX ? process.env.ABSEARCH_PREFIX.split(',').map(Number) : null;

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
        opts.push({ mask, lo, hi, hmin: z1, hmax: z3, sums });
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
// sum-triple -> option index (bijection over feasible triples).
// MUST be built AFTER the seed shuffle: a pre-shuffle map stores stale
// indices into the shuffled options array, corrupting lastColumnOptions()
// in seed mode (this exact bug existed in the first rebuild of this engine).
const tripleToOpt = new Map();
for (let i = 0; i < options.length; i++) {
  tripleToOpt.set(options[i].sums.join(','), i);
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
  qMaxCol[q] = quad[quad.length - 1][0];
  qMaxMask[q] = quad[quad.length - 1][1];
}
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
if (forcedU) { if (forceU <= 31) gLo |= (1 << forceU); else gHi |= (1 << (forceU - 32)); }
let nodes = 0, trials = 0, timedOut = false, found = false;

function assign(i, opt) {
  chosen[i] = opt.mask;
  gLo |= opt.lo; gHi |= opt.hi;
  for (let e = eStart[i]; e < eStart[i + 1]; e++) {
    const q = eQuad[e], Q = eMask[e];
    if ((opt.mask & Q) === Q) {
      if (++qSat[q] === qN[q] - 1) {
        const c = qMaxCol[q], Qm = qMaxMask[q];
        if ((Qm & (Qm - 1)) === 0) {
          const h = 31 - Math.clz32(Qm);
          if (banCnt[c * m + h]++ === 0) banMask[c] |= Qm;
        } else {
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
      if (qSat[q] === qN[q] - 1) {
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

function remainingValues() {
  const rem = [];
  for (let v = 1; v <= W; v++) {
    if (v <= 31) { if (!((gLo >>> v) & 1)) rem.push(v); }
    else if (!((gHi >>> (v - 32)) & 1)) rem.push(v);
  }
  return rem;
}

// LAST column candidates by coverage: the remaining values must be exactly
// consumed (slack-0) or leave exactly one value of forced parity (slack-1).
function lastColumnOptions() {
  const rem = remainingValues();
  const out = [];
  if (forcedU) {
    // u is pre-marked used, so the last column must consume exactly the 3 remaining values
    if (rem.length !== 3) return out;
    const oi = tripleToOpt.get(rem.join(','));
    if (oi >= 0) out.push(oi);
  } else if (slack === 0) {
    if (rem.length !== 3) return out;
    const oi = tripleToOpt.get(rem.join(','));
    if (oi !== undefined) out.push(oi);
  } else {
    if (rem.length !== 4) return out;
    for (let k = 0; k < 4; k++) {
      const u = rem[k];
      if (u % 2 !== uParity) continue;
      const tri = rem.filter((_, i) => i !== k);
      const oi = tripleToOpt.get(tri.join(','));
      if (oi !== undefined) out.push(oi);
    }
  }
  return out;
}

let lastProgress = 0;
function progress() {
  const now = Date.now();
  if (now - lastProgress > 30000) {
    lastProgress = now;
    console.error('PROGRESS t=' + Math.floor((now - t0) / 1000) + 's nodes=' + nodes + ' trials=' + trials);
  }
}

const LAST = ab - 1;
function dfs(i) {
  if (i === ab) { found = true; return true; }
  nodes++;
  progress();
  const pairs = [];                      // FIX-1: dfs-local
  for (let k = 0; k < hot[i].length; k++) pairs.push(qMaxMask[hot[i][k]]);
  const bm = banMask[i];
  if (i === LAST && coverageLeaf) {
    // coverage-driven leaf: only completions consuming the remaining values
    const cand = lastColumnOptions();
    for (const oi of cand) {
      const opt = options[oi];
      trials++;
      if (Date.now() > deadline) { timedOut = true; return false; }
      if (opt.mask & bm) continue;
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
  for (let oi = 0; oi < options.length; oi++) {
    const opt = options[oi];
    trials++;
    if ((trials & 0xfffff) === 0 && Date.now() > deadline) { timedOut = true; return false; }
    if (prefix && i < prefix.length) {
      if (opt.mask !== prefix[i]) continue;
    }
    if (opt.mask & bm) continue;
    if (i === 0 && opt.hmin + opt.hmax > m - 1) continue;
    if ((opt.lo & gLo) || (opt.hi & gHi)) continue;
    let bad = false;
    for (let k = 0; k < pairs.length; k++) { const Q = pairs[k]; if ((opt.mask & Q) === Q) { bad = true; break; } }
    if (bad) continue;
    assign(i, opt);
    // NEW-4 lookahead: the second-to-last column must leave a legal completion
    if (i === LAST - 1 && coverageLeaf) {
      const candLast = lastColumnOptions();
      let any = false;
      for (const lj of candLast) {
        const lopt = options[lj];
        if (lopt.mask & banMask[LAST]) continue;
        let b2 = false;
        for (let k = 0; k < hot[LAST].length; k++) { const Q = qMaxMask[hot[LAST][k]]; if ((lopt.mask & Q) === Q) { b2 = true; break; } }
        if (!b2) { any = true; break; }
      }
      if (!any) { undoAssign(i, opt); continue; }
    }
    if (dfs(i + 1)) return true;
    undoAssign(i, opt);
    if (timedOut) return false;
  }
  return false;
}

dfs(0);
const result = {
  a, b, m, found, slack, uParity, forcedU: forcedU ? forceU : 0,
  witness: found ? { k: 3, cols: Array.from(chosen) } : null,
  nodes, trials, timeout: timedOut,
  ms: Date.now() - t0,
  quadCount: nQ, lineCount: lines.length, q4count,
  seed, prefixLen: prefix ? prefix.length : 0,
};
const s = JSON.stringify(result);
if (outPath) fs.writeFileSync(outPath, s + '\n'); else console.log(s);
