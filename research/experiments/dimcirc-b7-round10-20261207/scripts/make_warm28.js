// make_warm28.js — deterministic Sum2-perfect warm starts for exact-cap
// targets where initRandom fails (the cap profile forces the K within-row
// pair sums to cover [1, U] exactly, so random sequential fill almost never
// succeeds; we construct a perfect cover directly).
//
// For (2,b,m) with cap profile (n3=0, n2=U, n1=R-U) (b=8 m=8: 13 pairs +
// 3 singles; b=9 m=9: 15 pairs + 1 single): pair for sum s is
// (z1,z2) = (floor((s-1)/2), s - floor((s-1)/2))  [distinct, in [0,m)].
// Rows receive sums via a seeded permutation; singles get z=0.
// The warm state satisfies the hard constraints (row sizes, Sum2 disjoint
// full cover) but generally has violated quads — SA starts from there.
//
// Usage: node make_warm28.js <b> <m> <T> <seed> <outfile>
'use strict';
const fs = require('fs');
const [b, m, T, seed, out] = process.argv.slice(2).map((v, i) => i < 5 ? v : v);
const B = +b, M = +m, TT = +T, SEED = +seed;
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
// sanity: cap profile must be (0, U, R-U)
const n1 = R - U;
if (2 * U + n1 !== TT) throw new Error('not the (0,U,R-U) cap profile: U=' + U + ' n1=' + n1 + ' T=' + TT);
const sums = [];
for (let s = 1; s <= U; s++) sums.push(s);
for (let i = sums.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); const t = sums[i]; sums[i] = sums[j]; sums[j] = t; }
const pid = (x, y, z) => x + 2 * (y + B * z);
const ids = [];
for (let r = 0; r < R; r++) {
  const x = Math.floor(r / B), y = r % B;
  if (r < U) {
    const s = sums[r];
    const z1 = Math.floor((s - 1) / 2), z2 = s - z1;
    if (z1 === z2 || z1 < 0 || z2 < 0 || z1 >= M || z2 >= M) throw new Error('bad pair for s=' + s);
    ids.push(pid(x, y, z1), pid(x, y, z2));
  } else if (r < U + n1) {
    ids.push(pid(x, y, 0));
  }
}
ids.sort((p, q) => p - q);
if (ids.length !== TT) throw new Error('size mismatch ' + ids.length);
const uniq = new Set(ids);
if (uniq.size !== TT) throw new Error('duplicate ids');
fs.writeFileSync(out, JSON.stringify({ box: [2, B, M], target: TT, warm: 'sum2-perfect seed=' + SEED, witness: ids }, null, 1));
console.log(JSON.stringify({ file: out, box: [2, B, M], size: TT, seed: SEED }));