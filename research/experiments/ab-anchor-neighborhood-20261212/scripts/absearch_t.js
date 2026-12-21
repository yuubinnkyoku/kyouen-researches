#!/usr/bin/env node
// absearch_t.js — absearch3 + ABSEARCH_TEMPLATE: per-column fixed masks or '-' (free).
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
//   env ABSEARCH_TEMPLATE (comma list of ab entries: decimal column mask or
//     '-' for a free column. Fixed columns are locked as-is; free columns are
//     searched exhaustively. Template-mode adjustments: (a) maskToOpt runs
//     after option construction; (b) with LAST fixed, the LAST-1 lookahead
//     uses a fixed-column-aware sum-coverage check; (c) the column-0 flip
//     WLOG check (hmin+hmax <= m-1) is disabled under a template because
//     fixed columns break the flip symmetry. CALIBRATION: with the 11
//     m=23-legal columns of the published (2,7)@24 witness fixed and
//     positions {1,10,12} free at m=24, this finds the published witness
//     itself in 909 nodes (output/pc_r24_t.json, full re-verification ok).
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

if (!rawBudget && slack < 0) {
  const result = { a, b, m, found: false, slack, uParity, reason: 'UNSAT by budget: 3ab=' + (3 * ab) + ' > 2m-3=' + W + ' (K2150 theorem A1)', nodes: 0, trials: 0, timeout: false, ms: Date.now() - t0, seed, prefixLen: 0 };
  const s = JSON.stringify(result);
  if (outPath) fs.writeFileSync(outPath, s + '\n'); else console.log(s);
  process.exit(0);
}

// ---- NEW-2: forward column-parity structure check ----
if (slack === 0 || slack === 1) {
  const nOdd = Math.floor((W + 1) / 2);   // number of odd values in 1..W
  const oddsUsed = nOdd - (slack === 1 && uParity === 1 ? 1 : 0);
  if (oddsUsed % 2 !== 0) {
    const result = { a, b, m, found: false, slack, uParity, reason: 'UNSAT by column-parity structure (K2151 T1 mechanism): odd sums used = ' + oddsUsed + ' is odd', nOdd, nodes: 0, trials: 0, timeout: false, ms: Date.now() - t0, seed, prefixLen: 0 };
    const s = JSON.stringify(result);
    if (outPath) fs.writeFileSync(outPath, s + '\n'); else console.log(s);
    process.exit(0);
  }
}

// ---- prefix (witness-replay sanity) ----
const prefix = process.env.ABSEARCH_PREFIX ? process.env.ABSEARCH_PREFIX.split(',').map(Number) : null;
// ---- template: per-column fixed masks ('-' = free) ----
const tmpl = process.env.ABSEARCH_TEMPLATE ? process.env.ABSEARCH_TEMPLATE.split(',').map(s => s.trim() === '-' ? null : Number(s)) : null;
if (tmpl) {
  if (tmpl.length !== ab) { console.error('ABSEARCH_TEMPLATE must have exactly ' + ab + ' entries'); process.exit(2); }
  for (let i = 0; i < ab; i++) if (tmpl[i] !== null && (tmpl[i] <= 0 || tmpl[i] >= (1 << m))) { console.error('bad mask at ' + i); process.exit(2); }
}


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
// numeric sum-triple -> option index (flat Int32Array; O(1) lookups in R-enum)
const W1 = W + 2;
const optIdx = new Int32Array(W1 * W1 * W1).fill(-1);
for (let i = 0; i < options.length; i++) {
  const s = options[i].sums;
  optIdx[(s[0] * W1 + s[1]) * W1 + s[2]] = i;
}
const maskToOpt = new Map();
for (let i = 0; i < options.length; i++) maskToOpt.set(options[i].mask, i);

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
  if (slack === 0) {
    if (rem.length !== 3) return out;
    const oi = optIdx[(rem[0] * W1 + rem[1]) * W1 + rem[2]];
    if (oi >= 0) out.push(oi);
  } else {
    if (rem.length !== 4) return out;
    for (let k = 0; k < 4; k++) {
      const u = rem[k];
      if (u % 2 !== uParity) continue;
      const tri = rem.filter((_, i) => i !== k);
      const oi = optIdx[(tri[0] * W1 + tri[1]) * W1 + tri[2]];
      if (oi >= 0) out.push(oi);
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
  if (tmpl && tmpl[i] !== null) {
    // template-fixed column: accept only if it survives all checks
    trials++;
    if (Date.now() > deadline) { timedOut = true; return false; }
    const opt = options[maskToOpt.get(tmpl[i])];
    if (opt === undefined) return false;       // not a valid 3-subset mask
    if (opt.mask & bm) return false;
    if ((opt.lo & gLo) || (opt.hi & gHi)) return false;
    for (let k = 0; k < pairs.length; k++) { const Q = pairs[k]; if ((opt.mask & Q) === Q) return false; }
    assign(i, opt);
    if (dfs(i + 1)) return true;
    undoAssign(i, opt);
    return false;
  }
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
  // ---- R-enum: with few remaining values, enumerate sum-triples directly ----
  // Every future pair sum must come from the unused values, so the next
  // column's candidate triples are exactly C(|R|,3) triples of R (each feasible
  // triple bijects to an option). Below |R|=14 this is far cheaper than scanning
  // all options with the P1 mask test. Disabled under ABSEARCH_PREFIX replay.
  if (!prefix && !tmpl) {
    const rlo = (~gLo) >>> 0, rhi = (~gHi) >>> 0;
    const vals = [];
    for (let v = 1; v <= W; v++) {
      if (v <= 31) { if ((rlo >>> v) & 1) vals.push(v); }
      else if ((rhi >>> (v - 32)) & 1) vals.push(v);
    }
    if (vals.length <= 14) {
      let vv = vals;
      if (seed > 0) {
        // per-node deterministic shuffle of the CURRENT ordering (diversity)
        let x = (seed * 2654435761 + i * 40503) | 0;
        const rng = () => { x ^= x << 13; x |= 0; x ^= x >>> 17; x ^= x << 5; x |= 0; return x >>> 0; };
        vv = vals.slice();
        for (let k = vv.length - 1; k > 0; k--) { const j = rng() % (k + 1); const t = vv[k]; vv[k] = vv[j]; vv[j] = t; }
      }
      const nV = vv.length;
      for (let ai = 0; ai < nV; ai++) {
        const s1 = vv[ai];
        for (let bi = ai + 1; bi < nV; bi++) {
          const s2 = vv[bi];
          for (let ci = bi + 1; ci < nV; ci++) {
            const s3 = vv[ci];
            trials++;
            if ((trials & 0xfffff) === 0 && Date.now() > deadline) { timedOut = true; return false; }
            if (((s1 + s2 + s3) & 1) === 1) continue;
            let t1 = s1, t2 = s2, t3 = s3;      // sort (needed when shuffled)
            if (t1 > t2) { const t = t1; t1 = t2; t2 = t; }
            if (t2 > t3) { const t = t2; t2 = t3; t3 = t; }
            if (t1 > t2) { const t = t1; t1 = t2; t2 = t; }
            if (t3 > t1 + t2) continue;             // z1 >= 0
            if (t2 + t3 - t1 > 2 * (m - 1)) continue; // z3 <= m-1
            const z1 = (t1 + t2 - t3) >> 1, z2 = (t1 + t3 - t2) >> 1, z3 = (t2 + t3 - t1) >> 1;
            if (i === 0 && z1 + z3 > m - 1) continue;  // column-0 flip symmetry
            const mask = (1 << z1) | (1 << z2) | (1 << z3);
            if (mask & bm) continue;
            let bad = false;
            for (let k = 0; k < pairs.length; k++) { const Q = pairs[k]; if ((mask & Q) === Q) { bad = true; break; } }
            if (bad) continue;
            const opt = options[optIdx[(t1 * W1 + t2) * W1 + t3]];
            if (opt === undefined) continue;
            assign(i, opt);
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
        }
      }
      return false;
    }
  }
  for (let oi = 0; oi < options.length; oi++) {
    const opt = options[oi];
    trials++;
    if ((trials & 0xfffff) === 0 && Date.now() > deadline) { timedOut = true; return false; }
    if (prefix && i < prefix.length) {
      if (opt.mask !== prefix[i]) continue;
    }
    if (opt.mask & bm) continue;
    if (i === 0 && !tmpl && opt.hmin + opt.hmax > m - 1) continue;
    if ((opt.lo & gLo) || (opt.hi & gHi)) continue;
    let bad = false;
    for (let k = 0; k < pairs.length; k++) { const Q = pairs[k]; if ((opt.mask & Q) === Q) { bad = true; break; } }
    if (bad) continue;
    assign(i, opt);
    // NEW-4 lookahead: the second-to-last column must leave a legal completion
    if (i === LAST - 1 && coverageLeaf) {
      let any = false;
      if (tmpl && tmpl[LAST] !== null) {
        // template-fixed LAST column: its sums must consume 3 of the remaining
        // 4 values, leaving u of the forced parity (ban/hot are checked when
        // the template branch assigns LAST itself).
        const lidx = maskToOpt.get(tmpl[LAST]);
        if (lidx !== undefined) {
          const lopt = options[lidx];
          const rem = remainingValues();
          if (rem.length === 4) {
            let cnt = 0;
            for (const s of lopt.sums) if (rem.indexOf(s) >= 0) cnt++;
            if (cnt === 3) {
              const u = rem.filter(v => lopt.sums.indexOf(v) < 0)[0];
              if (u !== undefined && u % 2 === uParity) any = true;
            }
          }
        }
      } else {
        const candLast = lastColumnOptions();
        for (const lj of candLast) {
          const lopt = options[lj];
          if (lopt.mask & banMask[LAST]) continue;
          let b2 = false;
          for (let k = 0; k < hot[LAST].length; k++) { const Q = qMaxMask[hot[LAST][k]]; if ((lopt.mask & Q) === Q) { b2 = true; break; } }
          if (!b2) { any = true; break; }
        }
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
  a, b, m, found, slack, uParity,
  witness: found ? { k: 3, cols: Array.from(chosen) } : null,
  nodes, trials, timeout: timedOut,
  ms: Date.now() - t0,
  quadCount: nQ, lineCount: lines.length, q4count,
  seed, prefixLen: prefix ? prefix.length : 0, templateLen: tmpl ? tmpl.filter(x => x !== null).length : 0,
};
const s = JSON.stringify(result);
if (outPath) fs.writeFileSync(outPath, s + '\n'); else console.log(s);
