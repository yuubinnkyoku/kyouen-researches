// Independent third-party exhaustive DFS for safe saturated sets on the
// parabola zero-sum board. Written from the mathematical definitions;
// shares no code with the kit's satsearch.mjs / independent_satcheck.mjs.
//
// Math: board = integer t in [-n, n] (m = 2n+1 points, index i <-> t = i-n).
// Forbidden quad = 4-subset with t-sum zero (concyclic on y = x^2).
// S is safe iff no forbidden quad is contained in S.
// S is saturated iff every point outside S forms a forbidden quad with
// three points of S (i.e. some partner-triple of t is inside S).
// Search: lexicographic DFS over index-ordered subsets of size exactly k.
//   Pruning (both sound, re-derived here):
//   (a) size + remaining-index-range < k  -> cut;
//   (b) any point x with index < start that is NOT in the mask is excluded
//       forever; saturation requires a forbidden quad {x,a,b,c} whose other
//       three points all avoid the excluded set; if none exists -> cut.
// Node counting: one count per call entry, except calls short-circuited
// after a witness was found (matching the semantics needed for
// node-count comparability with the published forward-lex tree).
//
// Usage: node indep_search.mjs <instance.json> <k> <node_limit>
// instance.json = {"points": [...], "quads": [[i,j,k,l], ...]}

import { readFileSync } from "node:fs";

const [instPath, kArg, limitArg] = process.argv.slice(2);
const K = parseInt(kArg, 10);
const LIMIT = BigInt(limitArg);

const inst = JSON.parse(readFileSync(instPath, "utf8"));
const m = inst.points.length;
const quads = inst.quads;

// partners[p] = list of BigInt masks over the other three points of each
// forbidden quad containing p (my own construction).
const partners = Array.from({ length: m }, () => []);
for (const q of quads) {
  for (const p of q) {
    let mask = 0n;
    for (const r of q) if (r !== p) mask |= 1n << BigInt(r);
    partners[p].push(mask);
  }
}

let nodes = 0n;
let found = false;
let exceeded = false;
let witness = 0n;

function canAdd(mask, p) {
  // adding p keeps safety iff no partner-triple of p is already inside mask
  const ps = partners[p];
  for (let i = 0; i < ps.length; i++) if ((mask & ps[i]) === ps[i]) return false;
  return true;
}

function saturated(mask) {
  for (let p = 0; p < m; p++) {
    const bit = 1n << BigInt(p);
    if ((mask & bit) !== 0n) continue;
    if (canAdd(mask, p)) return false; // outside point not blocked
  }
  return true;
}

function rec(mask, start, size) {
  if (found || exceeded) return;
  nodes++;
  if (nodes > LIMIT) { exceeded = true; return; }
  if (size === K) {
    if (saturated(mask)) { found = true; witness = mask; }
    return;
  }
  if (size + (m - start) < K) return;
  // excluded-forever set: indices < start not in mask
  let excluded = 0n;
  for (let x = 0; x < start; x++) {
    const bit = 1n << BigInt(x);
    if ((mask & bit) === 0n) excluded |= bit;
  }
  if (excluded !== 0n) {
    for (let x = 0; x < start; x++) {
      const bit = 1n << BigInt(x);
      if ((excluded & bit) === 0n) continue;
      const ps = partners[x];
      let ok = false;
      for (let i = 0; i < ps.length; i++) {
        if ((ps[i] & excluded) === 0n) { ok = true; break; }
      }
      if (!ok) return; // x can never be blocked
    }
  }
  for (let nxt = start; nxt < m; nxt++) {
    if (size + (m - nxt) < K) break;
    if (canAdd(mask, nxt)) {
      rec(mask | (1n << BigInt(nxt)), nxt + 1, size + 1);
      if (found || exceeded) return;
    }
  }
}

rec(0n, 0, 0);

const witnessIdx = [];
if (found) {
  for (let p = 0; p < m; p++) if ((witness & (1n << BigInt(p))) !== 0n) witnessIdx.push(p);
}
console.log(JSON.stringify({
  k: K, found, exhausted: !exceeded, nodes: nodes.toString(),
  witness_idx: witnessIdx, impl: "indep-forward-lex-bigint",
}));
