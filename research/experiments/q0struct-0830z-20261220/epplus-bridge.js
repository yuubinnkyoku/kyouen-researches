'use strict';
// epplus-bridge.js — verify the ep-/ep+ bridge:
// (a) box5(S+/-) = g_2 + g_{2K} (the ep- box_q0) at ep- window spots;
// (b) S+/- are members of the ep- q0-subset family (full C(n,5) enumeration,
//     boxq0 = g_2+g_{2K}), and the ep- count matches 4*C(K-1,3)+2;
// (c) fine boundary pinning for K=6 and K=10 at both ends of the identity region.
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
function box5ix(K, A, B, ix) {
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
function q0subsets(K, A, B, boxq0) {
  const pts = model_points(K, A, B);
  const n = 4 * K + 2;
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
  const found = [];
  for (let a = 0; a < n - 4; a++) {
    const ua0 = U[a], va0 = V[a];
    for (let b = a + 1; b < n - 3; b++) {
      const ub = U[b], vb = V[b];
      const ulo1 = ua0 < ub ? ua0 : ub, uhi1 = ua0 > ub ? ua0 : ub;
      const vlo1 = va0 < vb ? va0 : vb, vhi1 = va0 > vb ? va0 : vb;
      for (let c = b + 1; c < n - 2; c++) {
        const uc = U[c], vc = V[c];
        const ulo = ulo1 < uc ? ulo1 : uc, uhi = uhi1 > uc ? uhi1 : uc;
        const vlo = vlo1 < vc ? vlo1 : vc, vhi = vhi1 > vc ? vhi1 : vc;
        for (let d = c + 1; d < n - 1; d++) {
          const ud = U[d], vd = V[d];
          const ul2 = ulo < ud ? ulo : ud, uh2 = uhi > ud ? uhi : ud;
          const vl2 = vlo < vd ? vlo : vd, vh2 = vhi > vd ? vhi : vd;
          for (let e = d + 1; e < n; e++) {
            const ue = U[e], ve = V[e];
            const ul = ul2 < ue ? ul2 : ue, uh = uh2 > ue ? uh2 : ue;
            const vl = vl2 < ve ? vl2 : ve, vh = vh2 > ve ? vh2 : ve;
            const us = uh - ul, vs = vh - vl;
            const box = us > vs ? us : vs;
            if (box === boxq0) found.push([a, b, c, d, e]);
          }
        }
      }
    }
  }
  return found;
}
function main() {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const out = { script: 'epplus-bridge.js', epminus: [], boundary: [] };
  // (a)+(b): ep- window spots
  const epmSpots = { 6: [13, 2], 7: [77, 10], 8: [9, 1], 9: [51, 5], 10: [23, 2] };
  for (const K of [6, 7, 8, 9, 10]) {
    const [A, B] = epmSpots[K];
    const at = atoms(K, A, B);
    const g2 = at[1], g2K = at[2 * K - 1];
    const boxq0m = g2 + g2K; // ep- box_q0 = +g_2+g_{2K}
    const Sp = [0, 2, 4, 4 * K - 1, 4 * K + 1];
    const Sm = [1, 3, 5, 4 * K - 2, 4 * K];
    const bp = box5ix(K, A, B, Sp), bm = box5ix(K, A, B, Sm);
    const t = A / B;
    const win = [cot(pi / (4 * K - 4)), cot(pi / (4 * K - 3))];
    const inWin = t > win[0] && t < win[1];
    const found = q0subsets(K, A, B, boxq0m);
    const key = ix => ix.join(',');
    const set = new Set(found.map(key));
    const memP = set.has(key(Sp)), memM = set.has(key(Sm));
    const expect = 4 * (K - 1) * (K - 2) * (K - 3) / 6 + 2;
    const rec = { K, A, B, t, epmWindow: win, inWin,
      boxq0m: boxq0m.toString(), boxSp: bp.toString(), boxSm: bm.toString(),
      eqEpminus: bp === boxq0m && bm === boxq0m,
      count: found.length, expectCount: expect, countOK: found.length === expect,
      SpMember: memP, SmMember: memM };
    out.epminus.push(rec);
    console.error(JSON.stringify(rec));
  }
  // (c): fine boundary pinning. K=6: region t in [cot(pi/14), cot(pi/20)] = [4.38129, 6.31375]
  //      K=10: region t in [cot(pi/22), cot(pi/36)] = [6.95?, 11.43005]
  const pin = [
    { K: 6, A: 4381, B: 1000, exp: 'ZERO' }, { K: 6, A: 4382, B: 1000, exp: 'POS' },
    { K: 6, A: 6313, B: 1000, exp: 'ZERO' }, { K: 6, A: 6314, B: 1000, exp: 'POS' },
    { K: 10, A: 6951, B: 1000, exp: 'ZERO' }, { K: 10, A: 6961, B: 1000, exp: 'POS' },
    { K: 10, A: 11430, B: 1000, exp: 'ZERO' }, { K: 10, A: 11431, B: 1000, exp: 'POS' },
  ];
  for (const c of pin) {
    const K = c.K;
    const at = atoms(K, c.A, c.B);
    const fg = at[2 * K - 2] + at[2 * K - 1];
    const Sp = [0, 2, 4, 4 * K - 1, 4 * K + 1];
    const us = box5ix(K, c.A, c.B, Sp);
    const d = us - fg;
    const sign = d === 0n ? 'ZERO' : (d > 0n ? 'POS' : 'NEG');
    const rec = { K, A: c.A, B: c.B, t: c.A / c.B, sign, expected: c.exp, OK: sign === c.exp };
    out.boundary.push(rec);
    console.error(JSON.stringify(rec));
  }
  console.log(JSON.stringify(out));
}
main();
