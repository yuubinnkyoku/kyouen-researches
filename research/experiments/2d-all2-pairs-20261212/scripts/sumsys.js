'use strict';
// sumsys.js — sum-system relaxation of the column-full boundary family.
//
// Column-full SAT(a,b)@3a requires 3a distinct pair sums in [1, 2b-3]
// (Lemma S). At the boundary 3a = 2b-3 ALL values are used. This script
// counts partitions of [1, 2b-3] into a triples {u<v<w} that are
// column-realizable (u=y1+y2, v=y1+y3, w=y2+y3 for integers 0<=y1<y2<y3<=b-1):
//   - u < v < w (automatic from y's),
//   - u+v >= w        (y1 >= 0),
//   - u+v+w even      (integrality of y's; y1+y2+y3 = (u+v+w)/2),
//   - (v+w-u)/2 <= b-1 (y3 <= b-1).
// If the count is 0, the boundary case is UNSAT already at the sum-system
// level (no geometry needed). If the count is large, any UNSAT proof must
// use geometry (circles/lines), not just pair sums.
//
// K2166 parity theorem (a = 3 mod 4 <=> b even): total sum (2b-3)(b-1) is
// odd when b is even, but each triple sums to 2(y1+y2+y3) (even) -> count 0.
// This script verifies that numerically and measures the b-odd side.
//
// REIMPLEMENTATION NOTE: a sumsys.js existed in the pre-reset session
// (09:50Z env reset) with results b=6:0, b=9:126/122, b=12:0, b=15:>=100k
// (the second b=9 number was with an extra row-usage constraint). That
// script was lost; this is a clean reimplementation of the pure count.
// Usage: node sumsys.js <b> <cap>
const b = +process.argv[2], cap = +(process.argv[3] || 1000000);
const a = (2 * b - 3) / 3; // must be integer at the boundary
if (!Number.isInteger(a)) { console.error('not a boundary: 3a != 2b-3'); process.exit(1); }
const W = 2 * b - 3;
const used = new Array(W + 1).fill(false);
let count = 0, capped = false;
const t0 = Date.now();

function y3ok(u, v, w) { return (v + w - u) / 2 <= b - 1; }
function tripleOK(u, v, w) {
  return u + v >= w && ((u + v + w) & 1) === 0 && y3ok(u, v, w);
}
function dfs() {
  if (capped) return;
  if (count >= cap) { capped = true; return; }
  // find smallest unused value; it must be the u of its triple
  let s = -1;
  for (let v = 1; v <= W; v++) if (!used[v]) { s = v; break; }
  if (s === -1) { count++; return; }
  used[s] = true;
  for (let v = s + 1; v <= W && !capped; v++) {
    if (used[v]) continue;
    for (let w = v + 1; w <= W; w++) {
      if (used[w]) continue;
      if (!tripleOK(s, v, w)) { if (s + v < w) break; continue; }
      used[v] = used[w] = true;
      dfs();
      used[v] = used[w] = false;
      if (capped) break;
    }
  }
  used[s] = false;
}
dfs();
const out = {
  b, a, boundary: '3a = 2b-3', values: W, status: capped ? 'SAT (>cap)' : (count > 0 ? 'SAT' : 'UNSAT'),
  count: capped ? '>' + cap : count, cap, parityCheck: ((W * (W + 1) / 2) % 2 === 0) ? 'total even (parity silent)' : 'total odd (parity forbids)',
  ms: Date.now() - t0,
};
console.log(JSON.stringify(out));
