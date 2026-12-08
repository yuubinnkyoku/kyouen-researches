// verify_surgery_2719.js — INDEPENDENT brute-force re-enumeration of all
// 38-point states of B(2,7,19) reachable from a published 37pt T=37 witness by
// (0 deletions + 1 addition, or 1 deletion + 2 additions) that satisfy the
// K1755 necessary conditions
// (row sizes <= 3, all within-row pair sums distinct across rows, <= U = 2m-3).
//
// Unlike the route-based enumeration (routes A/B/E/F in the r35 session
// scripts), this has NO route logic: it iterates over every deletion point
// and every unordered pair of add points from the complement, and filters.
// Cross-check: the set of passing states must equal the route enumeration's
// 6 states (4 from route A + 2 from route F, all m=19 base; 0 from m=18 base),
// and each state's violation count (catalog-free) must match.
//
// Usage: node verify_surgery_2719.js <witness37.json> [witness37b.json ...]
'use strict';
const fs = require('fs');
const b = 7, m = 19, T = 38, U = 2 * m - 3; // U = 35
const N = 2 * b * m; // 266 points in B(2,7,19)

const rowOf = (p) => (p % 2) * b + ((p >> 1) % b);
const zOf = (p) => Math.floor(p / (2 * b));

function passes(ids) {
  const rows = Array.from({ length: 2 * b }, () => []);
  for (const p of ids) rows[rowOf(p)].push(zOf(p));
  const seen = new Set();
  for (const zs of rows) {
    if (zs.length > 3 || zs.length === 0) return false;
    for (let x = 0; x < zs.length; x++) {
      for (let y = x + 1; y < zs.length; y++) {
        const s = zs[x] + zs[y];
        if (s > U || seen.has(s)) return false;
        seen.add(s);
      }
    }
  }
  return true;
}

function enumerate(baseIds) {
  const inBase = new Uint8Array(N);
  for (const p of baseIds) inBase[p] = 1;
  const passing = [];
  // Case 0: no deletion + ONE addition (37 + 1 = 38)
  for (let a = 0; a < N; a++) {
    if (inBase[a]) continue;
    const ids = baseIds.concat([a]);
    if (passes(ids)) passing.push(ids.slice().sort((x, y) => x - y));
  }
  // Case 1: no deletion + two additions impossible (37 + 2 = 39 != 38)
  // Case 2: one deletion + two additions
  for (let d = 0; d < N; d++) {
    if (!inBase[d]) continue;
    const rest = [];
    for (let p = 0; p < N; p++) if (inBase[p] && p !== d) rest.push(p);
    const comp = [];
    for (let p = 0; p < N; p++) if (!inBase[p]) comp.push(p);
    for (let i = 0; i < comp.length; i++) {
      for (let j = i + 1; j < comp.length; j++) {
        const ids = rest.concat([comp[i], comp[j]]);
        if (passes(ids)) passing.push(ids.slice().sort((x, y) => x - y));
      }
    }
  }
  return passing;
}

const files = process.argv.slice(2);
const all = [];
for (const f of files) {
  const w = JSON.parse(fs.readFileSync(f, 'utf8')).witness;
  const passing = enumerate(w);
  console.error(`${f}: ${passing.length} passing states`);
  for (const ids of passing) all.push({ base: f, ids });
}
console.log(JSON.stringify({ b, m, T, U, bases: files.length, passing_total: all.length, states: all }, null, 1));
