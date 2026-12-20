'use strict';
// atomid-general.js — coordinate-atom identity for general k (fast lane s11, 0730z task 7)
// Claim: for model_points(k,A,B), the u = x-y (resp. v = x+y) coordinates of the 4k+2 points
// are exactly the 2k+1 signed atoms (+/- a_i, i=0..2k), where the atoms at game scale N^k are
//   a_{2r-2} = f_{2r} = N^{k-r}(Im-Re)((A+Bi)^{2r}), a_{2r-1} = g_{2r} = N^{k-r}(Im+Re)((A+Bi)^{2r}) (r=1..k),
//   a_{2k}   = N^k ("1").
// Machine check: for k=1..8 and several (A,B), the multiset of u-coords (resp. v-coords)
// equals the multiset of the 2(2k+1) signed atom values, exactly (BigInt).
const { model_points, cipow } = require('./model.js');
function atomsK(k, A, B) {
  const N = BigInt(A * A + B * B);
  const out = [];
  for (let r = 1; r <= k; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < k - r; i++) np *= N;
    out.push(np * (im - re)); out.push(np * (im + re));
  }
  let nk = 1n; for (let i = 0; i < k; i++) nk *= N;
  out.push(nk);
  return out;
}
function main() {
  const out = { generated: new Date().toISOString(), script: 'atomid-general.js', checks: [], allOK: true };
  const spots = [[13, 2], [19, 3], [6, 1], [25, 4], [32, 5], [7, 3], [5, 0], [3, 3], [4, 3], [1, 1]];
  for (let k = 1; k <= 9; k++) {
    for (const [A, B] of spots) {
      const pts = model_points(k, A, B);
      if (pts.length !== 4 * k + 2) { out.allOK = false; out.checks.push({ k, A, B, fail: 'point count' }); continue; }
      const atoms = atomsK(k, A, B);
      const signed = [];
      for (const a of atoms) { signed.push(a); signed.push(-a); }
      const U = pts.map(p => p[0] - p[1]);
      const V = pts.map(p => p[0] + p[1]);
      const srt = (arr) => [...arr].sort((x, y) => (x < y ? -1 : x > y ? 1 : 0)).map(String);
      const okU = JSON.stringify(srt(U)) === JSON.stringify(srt(signed));
      const okV = JSON.stringify(srt(V)) === JSON.stringify(srt(signed));
      if (!okU || !okV) { out.allOK = false; out.checks.push({ k, A, B, okU, okV }); }
    }
    out.checks.push({ k, spotsChecked: spots.length, ok: out.allOK });
  }
  console.log(JSON.stringify(out));
}
main();
