'use strict';
// epplus-argmm.js — which points of S+ attain U-max / U-min on each branch?
// U values of S+: P+ -> -N^k, r1q0 -> g_2, r1q2 -> f_2, rKq1 -> -f_{2K}, rKq3 -> -g_{2K}.
const { model_points, cipow } = require('./model.js');
function uvals(K, A, B, ix) {
  const pts = model_points(K, A, B);
  return ix.map(i => pts[i][0] - pts[i][1]);
}
function main() {
  const spots = [
    { K: 6, A: 6, B: 1, tag: 'in' }, { K: 6, A: 5, B: 1, tag: 'lo-ZERO' },
    { K: 6, A: 4, B: 1, tag: 'below-POS' }, { K: 6, A: 13, B: 2, tag: 'above-POS' },
    { K: 7, A: 15, B: 2, tag: 'in' }, { K: 7, A: 7, B: 1, tag: 'lo-ZERO' }, { K: 7, A: 5, B: 1, tag: 'below-POS' },
    { K: 8, A: 71, B: 8, tag: 'hi-ZERO(8.875)' }, { K: 8, A: 222, B: 25, tag: 'above-POS(8.88)' },
    { K: 8, A: 9, B: 1, tag: 'above-POS(9)' }, { K: 8, A: 5, B: 1, tag: 'below-POS(5)' },
    { K: 9, A: 19, B: 2, tag: 'lo-ZERO(9.5)' }, { K: 9, A: 10, B: 1, tag: 'in' }, { K: 9, A: 5, B: 1, tag: 'below-POS' },
    { K: 10, A: 11, B: 1, tag: 'lo-ZERO(11)' }, { K: 10, A: 34, B: 3, tag: 'in' }, { K: 10, A: 5, B: 1, tag: 'below-POS' },
  ];
  const names = ['P+', 'r1q0', 'r1q2', 'rKq1', 'rKq3'];
  const out = { script: 'epplus-argmm.js', cases: [] };
  for (const c of spots) {
    const K = c.K;
    const ix = [0, 2, 4, 4 * K - 1, 4 * K + 1];
    const uv = uvals(K, c.A, c.B, ix);
    let imax = 0, imin = 0;
    for (let j = 1; j < 5; j++) { if (uv[j] > uv[imax]) imax = j; if (uv[j] < uv[imin]) imin = j; }
    const rec = { K: c.K, A: c.A, B: c.B, t: c.A / c.B, tag: c.tag,
      umax: names[imax], umin: names[imin],
      span: (uv[imax] - uv[imin]).toString(),
      uvals: uv.map(v => v.toString()) };
    out.cases.push(rec);
    console.error(JSON.stringify(rec));
  }
  console.log(JSON.stringify(out));
}
main();
