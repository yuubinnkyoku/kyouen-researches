'use strict';
// epplus-boundary.js — locate the upper boundary of the region where
// box5(S+)(t) = f_{2K}+g_{2K} (branch identity). Candidate: cot(pi/(4K-4))
// = upper edge of the ep+ window. BigInt-exact at rational spots.
const { model_points, cipow } = require('./model.js');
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
function uspan(K, A, B, ix) {
  const pts = model_points(K, A, B);
  const U = pts.map(p => p[0] - p[1]);
  let ul = U[ix[0]], uh = ul;
  for (const i of ix.slice(1)) { if (U[i] < ul) ul = U[i]; if (U[i] > uh) uh = U[i]; }
  return uh - ul;
}
function main() {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const spots = {
    6: [[158,25],[127,20],[32,5],[13,2],[7,1],[5,1],[4,1],[3,1],[2,1]],
    7: [[38,5],[153,20],[77,10],[79,10],[8,1],[9,1],[5,1],[3,1],[2,1]],
    8: [[887,100],[71,8],[2219,250],[222,25],[89,10],[91,10],[5,1],[3,1],[2,1]],
    9: [[254,25],[51,5],[21,2],[11,1],[5,1],[3,1],[2,1]],
    10: [[286,25],[23,2],[12,1],[5,1],[3,1],[2,1]],
  };
  const out = { script: 'epplus-boundary.js', cases: [] };
  for (const K of [6,7,8,9,10]) {
    const top = cot(pi / (4 * K - 4));
    for (const [A, B] of spots[K]) {
      const t = A / B;
      const at = atoms(K, A, B);
      const fg = at[2 * K - 2] + at[2 * K - 1];
      const Sp = [0, 2, 4, 4 * K - 1, 4 * K + 1];
      const us = uspan(K, A, B, Sp);
      const d = us - fg;
      const rec = { K, A, B, t, windowTop: top, aboveTop: t > top,
        sign: d === 0n ? 'ZERO' : (d > 0n ? 'POS' : 'NEG'),
        diff: d.toString() };
      out.cases.push(rec);
      console.error(JSON.stringify(rec));
    }
  }
  console.log(JSON.stringify(out));
}
main();
