// Search for a safe saturated set of size exactly k on the parabola
// zero-sum board (instance JSON: points = t values, quads = index quadruples).
// Node.js port of solver/satsearch.go (parabola-zerosum-20261212), preserving
// the exact DFS order, pruning rules and node-counting semantics so that
// node counts are directly comparable with the published Go results.
// Bitmasks are split into two 32-bit halves (lo = points 0..31,
// hi = points 32..63) because JS bitwise operators are 32-bit.
//
// Usage: node satsearch.mjs <instance.json> <k> <node_limit>
// Prints one JSON line: found (bool), exhausted (bool), nodes, witness indices.

import { readFileSync } from "node:fs";

const [instPath, kArg, limitArg] = process.argv.slice(2);
const targetK = parseInt(kArg, 10);
const limit = BigInt(limitArg);

const inst = JSON.parse(readFileSync(instPath, "utf8"));
const points = inst.points;
const quads = inst.quads;
const m = points.length;

// triples[p] = array of [tLo, tHi] masks of forbidden triples containing p
const triples = new Array(m);
for (let p = 0; p < m; p++) triples[p] = [];
for (const q of quads) {
  for (const p of q) {
    let tLo = 0, tHi = 0;
    for (const r of q) {
      if (r === p) continue;
      if (r < 32) tLo |= 1 << r;
      else tHi |= 1 << (r - 32);
    }
    triples[p].push([tLo, tHi]);
  }
}

let found = false;
let exceeded = false;
let nodes = 0n;
let witnessLo = 0, witnessHi = 0;

function canAdd(maskLo, maskHi, p) {
  const ts = triples[p];
  for (let i = 0; i < ts.length; i++) {
    const t = ts[i];
    if ((maskLo & t[0]) === t[0] && (maskHi & t[1]) === t[1]) return false;
  }
  return true;
}

function saturated(maskLo, maskHi) {
  for (let p = 0; p < m; p++) {
    const inMask = p < 32 ? (maskLo & (1 << p)) !== 0 : (maskHi & (1 << (p - 32))) !== 0;
    if (inMask) continue;
    if (canAdd(maskLo, maskHi, p)) return false;
  }
  return true;
}

function rec(maskLo, maskHi, start, size) {
  if (found || exceeded) return;
  nodes++;
  if (nodes > limit) { exceeded = true; return; }
  if (size === targetK) {
    if (saturated(maskLo, maskHi)) {
      found = true;
      witnessLo = maskLo;
      witnessHi = maskHi;
    }
    return;
  }
  if (size + (m - start) < targetK) return;
  // excluded = ((1<<start)-1) &^ mask, over the two halves
  let exLo = 0, exHi = 0;
  if (start > 0) {
    const fullLo = start >= 32 ? 0xffffffff : (1 << start) - 1;
    exLo = (fullLo & ~maskLo) >>> 0;
    if (start > 32) exHi = (((1 << (start - 32)) - 1) & ~maskHi) >>> 0;
  }
  for (let x = 0; x < start; x++) {
    const inMask = x < 32 ? (maskLo & (1 << x)) !== 0 : (maskHi & (1 << (x - 32))) !== 0;
    if (inMask) continue;
    let ok = false;
    const ts = triples[x];
    for (let i = 0; i < ts.length; i++) {
      const t = ts[i];
      if ((t[0] & exLo) === 0 && (t[1] & exHi) === 0) { ok = true; break; }
    }
    if (!ok) return;
  }
  for (let nxt = start; nxt < m; nxt++) {
    if (size + (m - nxt) < targetK) break;
    if (canAdd(maskLo, maskHi, nxt)) {
      if (nxt < 32) rec((maskLo | (1 << nxt)) >>> 0, maskHi, nxt + 1, size + 1);
      else rec(maskLo, (maskHi | (1 << (nxt - 32))) >>> 0, nxt + 1, size + 1);
      if (found || exceeded) return;
    }
  }
}

rec(0, 0, 0, 0);

const witnessIdx = [];
if (found) {
  for (let p = 0; p < m; p++) {
    const inMask = p < 32 ? (witnessLo & (1 << p)) !== 0 : (witnessHi & (1 << (p - 32))) !== 0;
    if (inMask) witnessIdx.push(p);
  }
}
let pop = 0;
for (let p = 0; p < m; p++) {
  const inMask = p < 32 ? (witnessLo & (1 << p)) !== 0 : (witnessHi & (1 << (p - 32))) !== 0;
  if (inMask) pop++;
}
const out = {
  k: targetK,
  found,
  exhausted: !exceeded,
  nodes: nodes.toString(),
  witness_idx: witnessIdx,
  witness_popcount_check: pop,
};
console.log(JSON.stringify(out));
