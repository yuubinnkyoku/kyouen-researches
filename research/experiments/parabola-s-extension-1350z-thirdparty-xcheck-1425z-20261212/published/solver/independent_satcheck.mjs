// INDEPENDENT saturated-set checker — structurally different from
// solver/satsearch.mjs (which ports the published Go solver):
//   * BigInt single-word masks (no two-word split),
//   * reverse lexicographic DFS (candidates descend from m-1 to 0),
//   * excluded-point feasibility pruning re-derived from the quad table.
// Same mathematical claim: existence of a safe saturated set of size exactly k
// on the parabola zero-sum board. Node counts are NOT comparable with the
// forward-order solver (different tree); agreement of (found, exhausted) is
// the independent check.
//
// Usage: node independent_satcheck.mjs <instance.json> <k> <node_limit>

import { readFileSync } from "node:fs";

const [instPath, kArg, limitArg] = process.argv.slice(2);
const targetK = parseInt(kArg, 10);
const limit = BigInt(limitArg);

const inst = JSON.parse(readFileSync(instPath, "utf8"));
const points = inst.points;
const quads = inst.quads;
const m = points.length;

// quadsOf[p] = list of BigInt masks of the OTHER three points in quads containing p
const quadsOf = new Array(m);
for (let p = 0; p < m; p++) quadsOf[p] = [];
for (const q of quads) {
  for (const p of q) {
    let t = 0n;
    for (const r of q) if (r !== p) t |= 1n << BigInt(r);
    quadsOf[p].push(t);
  }
}

let found = false;
let exceeded = false;
let nodes = 0n;
let witness = 0n;

// canAdd: no quad containing p has its other three points already in mask
function canAdd(mask, p) {
  for (const t of quadsOf[p]) {
    if ((mask & t) === t) return false;
  }
  return true;
}

// saturated: every point outside mask is blocked
function saturated(mask) {
  for (let p = 0; p < m; p++) {
    const bit = 1n << BigInt(p);
    if ((mask & bit) !== 0n) continue;
    if (canAdd(mask, p)) return false;
  }
  return true;
}

// Reverse-order DFS: choose next point as the largest index < bound.
// Points with index >= bound are "excluded"; for each excluded point not in
// mask, some quad partner-triple must avoid all other excluded points,
// otherwise it can never be blocked and the branch cannot be saturated.
function rec(mask, bound, size) {
  if (found || exceeded) return;
  nodes++;
  if (nodes > limit) { exceeded = true; return; }
  if (size === targetK) {
    if (saturated(mask)) { found = true; witness = mask; }
    return;
  }
  if (size + bound < targetK) return;
  if (bound < m) {
    let excluded = 0n;
    for (let p = bound; p < m; p++) excluded |= 1n << BigInt(p);
    excluded &= ~mask;
    // for every excluded point, a blockable triple must remain
    for (let p = bound; p < m; p++) {
      const bit = 1n << BigInt(p);
      if ((excluded & bit) === 0n) continue;
      let ok = false;
      for (const t of quadsOf[p]) {
        if ((t & excluded) === 0n) { ok = true; break; }
      }
      if (!ok) return;
    }
  }
  for (let nxt = bound - 1; nxt >= 0; nxt--) {
    if (size + (nxt + 1) < targetK) break;
    if (canAdd(mask, nxt)) {
      rec(mask | (1n << BigInt(nxt)), nxt, size + 1);
      if (found || exceeded) return;
    }
  }
}

rec(0n, m, 0);

const witnessIdx = [];
if (found) {
  for (let p = 0; p < m; p++) {
    if ((witness & (1n << BigInt(p))) !== 0n) witnessIdx.push(p);
  }
}
console.log(JSON.stringify({
  k: targetK,
  found,
  exhausted: !exceeded,
  nodes: nodes.toString(),
  witness_idx: witnessIdx,
  order: "reverse-lex",
  impl: "independent-bigint",
}));
