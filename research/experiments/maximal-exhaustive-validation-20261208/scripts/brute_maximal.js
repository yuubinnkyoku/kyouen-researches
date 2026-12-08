'use strict';
// Independent brute-force verifier for small maximal-safe rows.
// FULLY INDEPENDENT of search2.js and of the curve catalog:
//   forbidden 4-set = 4 collinear or 4 concyclic points, tested directly by
//   coordinate geometry (orientation tests + circle through a non-collinear
//   triple). No pruning, no D4 canonicity, no curve tables.
// Counts CONFIGURATIONS (not orbits) of maximal safe K-sets on the N x N grid.
// Cross-check target: published total_configurations (0 for empty rows).
//
// Safety   : no forbidden 4-set inside S.
// Maximality: every outside point p has a forbidden 4-set in S+{p}
//            (equivalently p lies on a rich curve holding exactly 3 stones).
//
// Usage: node brute_maximal.js N K [maxList]
const N = parseInt(process.argv[2]);
const K = parseInt(process.argv[3]);
const MAXLIST = parseInt(process.argv[4] || '0');
const NP = N * N;
const px = new Int32Array(NP), py = new Int32Array(NP);
for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { px[x + y * N] = x; py[x + y * N] = y; }
function orient(a, b, c) {
  return (px[b] - px[a]) * (py[c] - py[a]) - (py[b] - py[a]) * (px[c] - px[a]);
}
// forbidden(a,b,c,d): 4 distinct points collinear or concyclic.
function forbidden(a, b, c, d) {
  const o1 = orient(a, b, c), o2 = orient(a, b, d);
  if (o1 === 0 && o2 === 0) return true;              // all 4 on line ab
  if (o1 === 0 || o2 === 0 || orient(a, c, d) === 0 || orient(b, c, d) === 0) return false; // exactly-3 collinear triple: no circle through it, not 4-collinear
  // circle through non-collinear triple a,b,c: det*(x^2+y^2) - Dn*x - En*y + F = 0
  const A1 = px[b] - px[a], B1 = py[b] - py[a], C1 = px[b] * px[b] + py[b] * py[b] - px[a] * px[a] - py[a] * py[a];
  const A2 = px[c] - px[a], B2 = py[c] - py[a], C2 = px[c] * px[c] + py[c] * py[c] - px[a] * px[a] - py[a] * py[a];
  const det = A1 * B2 - A2 * B1;                       // != 0 since a,b,c non-collinear
  const Dn = C1 * B2 - C2 * B1, En = A1 * C2 - A2 * C1;
  const Fa = -(det * (px[a] * px[a] + py[a] * py[a]) - Dn * px[a] - En * py[a]);
  return det * (px[d] * px[d] + py[d] * py[d]) - Dn * px[d] - En * py[d] + Fa === 0;
}
function subsetForbidden(S, extra) { // true iff some 4-subset of S(+extra) is forbidden
  const T = extra === undefined ? S : S.concat([extra]);
  const n = T.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k2 = j + 1; k2 < n; k2++) for (let l = k2 + 1; l < n; l++)
    if (forbidden(T[i], T[j], T[k2], T[l])) return true;
  return false;
}
const S = new Int32Array(K);
let count = 0; const witnesses = [];
const t0 = Date.now();
const inS = new Uint8Array(NP);
function rec(start, depth) {
  if (depth === K) {
    if (subsetForbidden(S)) return;
    for (let p = 0; p < NP; p++) {
      if (inS[p]) continue;
      let bad = false;
      for (let i = 0; i < K && !bad; i++) for (let j = i + 1; j < K && !bad; j++) for (let k2 = j + 1; k2 < K && !bad; k2++)
        if (forbidden(S[i], S[j], S[k2], p)) bad = true;
      if (!bad) return; // p keeps S+p safe => S not maximal
    }
    count++;
    if (witnesses.length < MAXLIST) witnesses.push(Array.from(S));
    return;
  }
  for (let p = start; p < NP; p++) { S[depth] = p; inS[p] = 1; rec(p + 1, depth + 1); inS[p] = 0; }
}
rec(0, 0);
console.log(JSON.stringify({
  N, K,
  method: 'independent brute force over all C(NP,K) subsets; direct coordinate geometry; no catalog, no pruning, no D4',
  maximal_safe_configurations: count,
  witnesses_listed: witnesses,
  elapsed_ms: Date.now() - t0,
}));
