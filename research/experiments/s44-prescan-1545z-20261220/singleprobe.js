'use strict';
// singleprobe.js — standalone: single-atom achieved forms at one rational spot, any k.
// Uses model.js points/box5 (same primitives as the xcheck lane). Enumerates all
// 5-subsets, intersects the achieved value set with the single-atom universe
// {±1,±2}·atom. No B<=20 limit: any reduced rational t = A/B works, cost depends
// only on k (n = 4k+2 points), not on B.
const { model_points, box5 } = require('./model.js');
const K = parseInt(process.env.PK || '20', 10);
const A = parseInt(process.env.PA || '293', 10);
const B = parseInt(process.env.PB || '12', 10);
function atoms(A, B) {
  const N = BigInt(A * A + B * B);
  const names = [], vals = [];
  for (let r = 1; r <= K; r++) {
    const z = [BigInt(A), BigInt(B)]; let x = 1n, y = 0n;
    for (let i = 0; i < 2 * r; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; }
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    names.push('f' + (2 * r)); vals.push(np * (y - x));
    names.push('g' + (2 * r)); vals.push(np * (y + x));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  names.push('1'); vals.push(nk);
  return { names, vals };
}
function main() {
  const at = atoms(A, B);
  const single = new Map(); // value -> form name
  for (let i = 0; i < at.names.length; i++) {
    for (const c of [1n, 2n, -1n, -2n]) {
      const v = at.vals[i] * c;
      const nm = (c > 0n ? '+' : '-') + (c === 2n || c === -2n ? '2' : '1') + at.names[i];
      if (!single.has(v)) single.set(v, nm);
    }
  }
  const pts = model_points(K, A, B);
  const n = pts.length;
  const idx = [];
  const achieved = new Set();
  let total = 0;
  function rec(start, depth) {
    if (depth === 5) {
      const b = box5(pts, idx);
      const nm = single.get(b);
      if (nm !== undefined) achieved.add(nm);
      total++;
      return;
    }
    for (let i = start; i < n; i++) { idx.push(i); rec(i + 1, depth + 1); idx.pop(); }
  }
  rec(0, 0);
  const list = [...achieved].sort();
  console.log(JSON.stringify({ K, A, B, t: A / B, totalSubsets: total, singleAtomAchieved: list.length, list }));
}
main();
