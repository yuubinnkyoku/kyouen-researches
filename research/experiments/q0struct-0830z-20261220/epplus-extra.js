'use strict';
// epplus-extra.js — (1) is box5(S+) = f_{2K}+g_{2K} an identity in t, or window-limited?
// Evaluate box5(S+), box5(S-) at out-of-window spots and compare with f_{2K}+g_{2K}.
// (2) verify in-window equality sign (box5(S) - (f+g) === 0) exactly, per spot.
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
function box5(K, A, B, ix) {
  const pts = model_points(K, A, B);
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
  let ul = U[ix[0]], uh = ul, vl = V[ix[0]], vh = vl;
  for (const i of ix.slice(1)) {
    if (U[i] < ul) ul = U[i]; if (U[i] > uh) uh = U[i];
    if (V[i] < vl) vl = V[i]; if (V[i] > vh) vh = V[i];
  }
  const us = uh - ul, vs = vh - vl;
  return us > vs ? us : vs;
}
function main() {
  const cases = [
    // in-window: expect box5(S+)=box5(S-)=f+g exactly
    { K: 6, A: 31, B: 5, tag: 'in' }, { K: 6, A: 25, B: 4, tag: 'in' },
    { K: 7, A: 15, B: 2, tag: 'in' }, { K: 7, A: 37, B: 5, tag: 'in' },
    { K: 8, A: 43, B: 5, tag: 'in' }, { K: 8, A: 26, B: 3, tag: 'in' },
    { K: 9, A: 10, B: 1, tag: 'in' }, { K: 9, A: 99, B: 10, tag: 'in' },
    { K: 10, A: 34, B: 3, tag: 'in' }, { K: 10, A: 45, B: 4, tag: 'in' },
    // out-of-window contrasts
    { K: 7, A: 7, B: 1, tag: 'out-below' },   // t=7 < 7.2755 (count was 2)
    { K: 8, A: 9, B: 1, tag: 'out-above' },   // t=9 in ep- window (count was 0)
    { K: 9, A: 19, B: 2, tag: 'out-below' },  // t=9.5 (count was 2)
    { K: 10, A: 11, B: 1, tag: 'out-below' }, // t=11 (count was 2)
  ];
  const out = { script: 'epplus-extra.js', cases: [] };
  for (const c of cases) {
    const K = c.K, A = c.A, B = c.B;
    const at = atoms(K, A, B);
    const fg = at[2 * K - 2] + at[2 * K - 1];
    const Sp = [0, 2, 4, 4 * K - 1, 4 * K + 1];
    const Sm = [1, 3, 5, 4 * K - 2, 4 * K];
    const bp = box5(K, A, B, Sp), bm = box5(K, A, B, Sm);
    out.cases.push({ K, A, B, tag: c.tag, fg: fg.toString(), boxSp: bp.toString(), boxSm: bm.toString(),
      eqP: bp === fg, eqM: bm === fg,
      diffP: (bp - fg).toString(), diffM: (bm - fg).toString() });
    console.error(JSON.stringify(out.cases[out.cases.length - 1]));
  }
  console.log(JSON.stringify(out));
}
main();
