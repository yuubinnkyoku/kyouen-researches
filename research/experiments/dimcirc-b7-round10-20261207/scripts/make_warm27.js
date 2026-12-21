// make_warm27.js — generalized Sum2-perfect warm starts for b=7 (and b=6)
// budget-cap targets whose unique full-cover profile (n3 triples + n2 pairs
// + n1 singles, 3*n3 + n2 == U exactly) cannot be built by random sequential
// fill (initRandom in anneal_2bm_any2.js "almost never" completes a perfect
// cover). Generalizes make_warm28.js (which handled only the (0,U,R-U)
// all-pairs profile) to mixed triple/pair profiles.
//
// Method: enumerate all realizable triple masks (z1<z2<z3 in [0,m), the three
// pair sums are distinct automatically), then exact-cover DFS over [1..U]:
//   - 3*n3 + n2 = U (full cover, each sum used exactly once)
//   - 3*n3 + 2*n2 + n1 = T, n3+n2+n1 <= R
// The unique (n3,n2,n1) full-cover profile is solved from these equations.
// Pairs: for sum s use (floor((s-1)/2), s - floor((s-1)/2)) [always distinct,
// in range]; variant pairs (0,s) when s < m-1 for warm-seed variety.
// Rows receive the groups in a seeded permutation (warm-seed variety).
// The warm state satisfies the hard constraints (row sizes 0..3, Sum2
// disjoint full cover) but generally has violated quads — SA starts there.
//
// Usage: node make_warm27.js <b> <m> <T> <warmseed> <outfile>
'use strict';
const fs = require('fs');
const [bS, mS, tS, seedS, out] = process.argv.slice(2);
const B = +bS, M = +mS, T = +tS, SEED = +seedS;
const R = 2 * B, U = 2 * M - 3;
function mulberry32(s) {
  return function () {
    s |= 0; s = (s + 0x6D2B79F5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rnd = mulberry32(SEED);

// solve the full-cover profile: 3n3+n2=U, 3n3+2n2+n1=T, n3+n2+n1<=R
let n3 = -1, n2 = -1, n1 = -1;
for (let k = 0; 3 * k <= U; k++) {
  const p2 = U - 3 * k;              // pairs
  const p1 = T - 3 * k - 2 * p2;    // singles
  if (p1 < 0 || p2 < 0) continue;
  if (k + p2 + p1 > R) continue;
  n3 = k; n2 = p2; n1 = p1;
}
if (n3 < 0) throw new Error('no full-cover profile for b=' + B + ' m=' + M + ' T=' + T);
if (3 * n3 + 2 * n2 + n1 !== T) throw new Error('profile mismatch');

// realizable triple masks
const tripleMasks = []; // {mask, zs}
{
  const seen = new Set();
  for (let z1 = 0; z1 < M; z1++) for (let z2 = z1 + 1; z2 < M; z2++) for (let z3 = z2 + 1; z3 < M; z3++) {
    const s12 = z1 + z2, s13 = z1 + z3, s23 = z2 + z3; // s12 < s13 < s23, distinct
    const mask = (1 << s12) | (1 << s13) | (1 << s23);
    if (seen.has(mask)) continue;
    seen.add(mask);
    tripleMasks.push({ mask, zs: [z1, z2, z3] });
  }
}
// triples containing each sum
const bySum = Array.from({ length: U + 1 }, () => []);
for (const t of tripleMasks) for (let s = 1; s <= U; s++) if (t.mask & (1 << s)) bySum[s].push(t);
for (let s = 1; s <= U; s++) bySum[s].sort((a, b) => (a.mask - b.mask));

// exact-cover DFS: lowest uncovered sum -> triple containing it, or a pair
let full = 0; for (let s = 1; s <= U; s++) full |= (1 << s);
function pairFor(s) {
  if (SEED % 2 === 1 && s >= 2 && s < M - 1) return [0, s];   // odd warmseed variant
  const z1 = Math.floor((s - 1) / 2), z2 = s - z1;
  if (z1 !== z2 && z1 >= 0 && z2 < M) return [z1, z2];
  return [0, s];
}
const chosenTriples = [], chosenPairs = [];
function dfs(remaining, tLeft, pLeft) {
  if (remaining === 0) return (tLeft === 0 && pLeft === 0);
  if (tLeft === 0 && pLeft === 0) return false;
  let v = 1; while (!(remaining & (1 << v))) v++;
  if (v > U) return false;
  // option 1: a triple containing v
  if (tLeft > 0) {
    for (const t of bySum[v]) {
      if ((remaining & t.mask) !== t.mask) continue;
      chosenTriples.push(t.zs);
      if (dfs(remaining & ~t.mask, tLeft - 1, pLeft)) return true;
      chosenTriples.pop();
    }
  }
  // option 2: a pair for v
  if (pLeft > 0) {
    const pr = pairFor(v);
    if (pr[0] !== pr[1] && pr[0] >= 0 && pr[1] < M) {
      chosenPairs.push(pr);
      if (dfs(remaining & ~(1 << v), tLeft, pLeft - 1)) return true;
      chosenPairs.pop();
    }
  }
  return false;
}
if (!dfs(full, n3, n2)) throw new Error('no exact cover found for b=' + B + ' m=' + M + ' T=' + T);

// assemble rows: groups (triples first, then pairs, then singles), seeded permute
const groups = [];
for (const zs of chosenTriples) groups.push({ size: 3, zs });
for (const pr of chosenPairs) groups.push({ size: 2, zs: pr });
for (let i = 0; i < n1; i++) groups.push({ size: 1, zs: [0] });
if (groups.length !== n3 + n2 + n1) throw new Error('group count mismatch');
for (let i = groups.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); const t = groups[i]; groups[i] = groups[j]; groups[j] = t; }
const pid = (x, y, z) => x + 2 * (y + B * z);
const ids = [];
for (let r = 0; r < groups.length; r++) {
  const x = Math.floor(r / B), y = r % B;
  for (const z of groups[r].zs) ids.push(pid(x, y, z));
}
ids.sort((p, q) => p - q);
if (ids.length !== T) throw new Error('size mismatch ' + ids.length);
if (new Set(ids).size !== T) throw new Error('duplicate ids');
// verify Sum2 full cover + disjointness
{
  const seen = new Set();
  for (const g of groups) {
    for (let a = 0; a < g.zs.length; a++) for (let c = a + 1; c < g.zs.length; c++) {
      const s = g.zs[a] + g.zs[c];
      if (s < 1 || s > U) throw new Error('sum out of range');
      if (seen.has(s)) throw new Error('duplicate sum ' + s);
      seen.add(s);
    }
  }
  if (seen.size !== U) throw new Error('not a full cover: ' + seen.size + '/' + U);
}
fs.writeFileSync(out, JSON.stringify({ box: [2, B, M], target: T, warm: 'sum2-perfect-full-cover seed=' + SEED, profile: [n3, n2, n1], witness: ids }, null, 1));
console.log(JSON.stringify({ file: out, box: [2, B, M], T, profile: [n3, n2, n1], seed: SEED, groups: groups.map(g => g.zs) }));
