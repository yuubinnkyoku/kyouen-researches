'use strict';
// epplus-spans.js — decompose box5(S±) into uspan/vspan; test the hypothesis
// vspan(S±) = f_{2K}+g_{2K} as a branch identity, with uspan taking over at large t.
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
function spans(K, A, B, ix) {
  const pts = model_points(K, A, B);
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
  let ul = U[ix[0]], uh = ul, vl = V[ix[0]], vh = vl;
  for (const i of ix.slice(1)) {
    if (U[i] < ul) ul = U[i]; if (U[i] > uh) uh = U[i];
    if (V[i] < vl) vl = V[i]; if (V[i] > vh) vh = V[i];
  }
  return { us: uh - ul, vs: vh - vl, ulo: ul, uhi: uh, vlo: vl, vhi: vh };
}
function main() {
  const cases = [
    { K: 6, A: 31, B: 5, tag: 'in' }, { K: 6, A: 6, B: 1, tag: 'in' },
    { K: 7, A: 15, B: 2, tag: 'in' }, { K: 7, A: 7, B: 1, tag: 'out-below' },
    { K: 8, A: 43, B: 5, tag: 'in' }, { K: 8, A: 9, B: 1, tag: 'out-above' },
    { K: 9, A: 10, B: 1, tag: 'in' }, { K: 9, A: 19, B: 2, tag: 'out-below' },
    { K: 10, A: 34, B: 3, tag: 'in' }, { K: 10, A: 11, B: 1, tag: 'out-below' },
  ];
  const out = { script: 'epplus-spans.js', cases: [] };
  for (const c of cases) {
    const K = c.K, A = c.A, B = c.B;
    const at = atoms(K, A, B);
    const fg = at[2 * K - 2] + at[2 * K - 1];
    const Sp = [0, 2, 4, 4 * K - 1, 4 * K + 1];
    const Sm = [1, 3, 5, 4 * K - 2, 4 * K];
    for (const [nm, ix] of [['S+', Sp], ['S-', Sm]]) {
      const s = spans(K, A, B, ix);
      const rec = {
        K, A, B, tag: c.tag, sub: nm,
        us: s.us.toString(), vs: s.vs.toString(), fg: fg.toString(),
        vsEqFG: s.vs === fg, usEqFG: s.us === fg,
        active: s.us > s.vs ? 'U' : 'V',
        box: (s.us > s.vs ? s.us : s.vs).toString(),
        boxEqFG: (s.us > s.vs ? s.us : s.vs) === fg,
        vlo: s.vlo.toString(), vhi: s.vhi.toString(),
      };
      out.cases.push(rec);
      console.error(JSON.stringify(rec));
    }
  }
  console.log(JSON.stringify(out));
}
main();
