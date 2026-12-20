'use strict';
// xcheck11.js — independent re-implementation (recursive combination enumeration
// + model.js box5) cross-checking 4 spots of k11-anchor-final.js.
const { model_points, box5, cipow } = require('./model.js');
function atoms(K, A, B) {
  const N = BigInt(A * A + B * B);
  const vals = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    vals.push(np * (im - re)); vals.push(np * (im + re));
  }
  return vals;
}
function xcheck(K, A, B, side) {
  const at = atoms(K, A, B);
  const pin = side === 'ep+' ? at[2 * K - 2] + at[2 * K - 1] : at[1] + at[2 * K - 1];
  const pts = model_points(K, A, B);
  const n = 4 * K + 2;
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
  const cur = [], res = { min: null, minCount: 0, minSubs: [], pinCount: 0 };
  const distinct = new Set();
  function rec(start, depth) {
    if (depth === 5) {
      const box = box5(pts, cur);   // model.js box5 (shared, different code path)
      distinct.add(box);
      if (res.min === null || box < res.min) { res.min = box; res.minCount = 1; res.minSubs = [cur.slice()]; }
      else if (box === res.min) { res.minCount++; res.minSubs.push(cur.slice()); }
      if (box === pin) res.pinCount++;
      return;
    }
    for (let i = start; i < n; i++) { cur.push(i); rec(i + 1, depth + 1); cur.pop(); }
  }
  rec(0, 0);
  return { K, A, B, side, min: res.min.toString(), minCount: res.minCount,
    pinCount: res.pinCount, distinct: distinct.size,
    minSubs: res.minSubs.map(ix => ix.join(',')) };
}
function main() {
  const out = [
    xcheck(10, 23, 2, 'ep-'),
    xcheck(11, 25, 2, 'ep+'),
    xcheck(11, 51, 4, 'ep-'),
    xcheck(11, 13, 1, 'ep-'),
  ];
  console.log(JSON.stringify(out));
}
main();
