'use strict';
// q0struct-epplus.js — structure of the ep+ q0-subsets (box = box_q0 = +f_{2K}+g_{2K}
// = 2Im(z^{2K})). K2694/K2709/K2710 observed q0count(ep+) = 2 as a window constant
// for s=8..18. Identify the 2 subsets and their index structure at k=6..10.
const { model_points, cipow } = require('./model.js');

function atoms(K, A, B) {
  const N = BigInt(A * A + B * B);
  const vals = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    vals.push(np * (im - re)); // f_{2r} at 2r-2
    vals.push(np * (im + re)); // g_{2r} at 2r-1
  }
  return vals;
}

function q0subsets(K, A, B, boxq0) {
  const pts = model_points(K, A, B);
  const n = 4 * K + 2;
  const U = pts.map(p => p[0] - p[1]);
  const V = pts.map(p => p[0] + p[1]);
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

function describe(i) {
  if (i === 0) return 'P+';
  if (i === 1) return 'P-';
  const r = Math.floor((i + 2) / 4);
  const q = (i + 2) % 4;
  return 'r' + r + 'q' + q; // q0:(+x,+H) q1:(+x,-H) q2:(-x,+H) q3:(-x,-H)
}

function main() {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  // ep+ window: t in (cot(pi/(2s-1)), cot(pi/(2s))), s = 2K-2
  const win = (K) => [cot(pi / (4 * K - 5)), cot(pi / (4 * K - 4))];
  const spots = {
    6: [[31, 5], [25, 4], [6, 1]],      // s=10 ep+ window ~ (6.0059?, 6.3138)
    7: [[15, 2], [37, 5], [7, 1]],      // s=12
    8: [[43, 5], [26, 3], [9, 1]],      // s=14
    9: [[10, 1], [99, 10], [19, 2]],    // s=16
    10: [[34, 3], [45, 4], [11, 1]],    // s=18
  };
  const out = { script: 'q0struct-epplus.js', cases: [] };
  let allOK = true;
  for (const K of [6, 7, 8, 9, 10]) {
    const w = win(K);
    for (const [A, B] of spots[K]) {
      const t = A / B;
      const inWin = t > w[0] && t < w[1];
      let g = A, h = B; while (h) { const x = g % h; g = h; h = x; }
      const at = atoms(K, A, B);
      const boxq0 = at[2 * K - 2] + at[2 * K - 1]; // +f_{2K}+g_{2K}
      const found = q0subsets(K, A, B, boxq0);
      const res = {
        K, A, B, t, inWindow: inWin, reduced: g === 1, window: w,
        count: found.length,
        subsets: found.map(ix => ix.map(describe).join(' ')),
        indices: found,
      };
      res.countOK = inWin ? res.count === 2 : true;
      if (inWin && res.count !== 2) allOK = false;
      out.cases.push(res);
      console.error('K=' + K + ' spot ' + A + '/' + B + ' inWin=' + inWin +
        ' count=' + res.count + ' subsets=' + JSON.stringify(res.subsets));
    }
  }
  out.allOK = allOK;
  console.log(JSON.stringify(out));
}
main();
