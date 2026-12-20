'use strict';
// q0struct.js — structural analysis of the q0-subsets (box == box_q0 = +g2+g_{2k})
// in the ep- window at one rational spot per k (s = 2k-2, k = 6..10).
// Goal: explain q0count(ep-) = 4*C(k-1,3)+2 structurally (K2709/K2710 law).
// Records the index structure of every q0-subset and groups by
// (pole usage, rung multiset, sign pattern family).
const { model_points, cipow } = require('./model.js');

function atoms(K, A, B) {
  const N = BigInt(A * A + B * B);
  const vals = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    vals.push(np * (im - re)); // f_{2r} at index 2r-2
    vals.push(np * (im + re)); // g_{2r} at index 2r-1
  }
  return vals;
}

function q0subsets(K, A, B) {
  const pts = model_points(K, A, B);
  const at = atoms(K, A, B);
  const boxq0 = at[1] + at[2 * K - 1]; // +g2+g_{2k}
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
  return { found, n };
}

// point i -> descriptor: pole+ / pole- / (rung r, quadrant q in 0..3)
// rung r points at indices 4r-2 .. 4r+1: (xr,Hr),(xr,-Hr),(-xr,Hr),(-xr,-Hr)
function describe(i) {
  if (i === 0) return 'P+'; // (0, R0)
  if (i === 1) return 'P-'; // (0, -R0)
  const r = Math.floor((i + 2) / 4); // rung
  const q = (i + 2) % 4;      // quadrant slot
  return 'r' + r + 'q' + q;
}

function analyze(K, A, B) {
  const { found } = q0subsets(K, A, B);
  const groups = new Map(); // key: sorted rung multiset + pole usage
  const poleBoth = [], poleOne = [], poleNone = [];
  for (const idx of found) {
    const has0 = idx.includes(0), has1 = idx.includes(1);
    if (has0 && has1) poleBoth.push(idx);
    else if (has0 || has1) poleOne.push(idx);
    else poleNone.push(idx);
  }
  // for poleNone: group by rung multiset
  const rungGroups = new Map();
  for (const idx of poleNone) {
    const rungs = idx.map(i => Math.floor((i + 2) / 4)).sort((a, b) => a - b);
    const key = rungs.join(',');
    if (!rungGroups.has(key)) rungGroups.set(key, []);
    rungGroups.get(key).push(idx);
  }
  return {
    K, A, B, total: found.length,
    expected: 4 * comb(K - 1, 3) + 2,
    poleBoth: poleBoth.length, poleOne: poleOne.length, poleNone: poleNone.length,
    poleBothIdx: poleBoth, poleOneIdx: poleOne,
    rungGroupKeys: [...rungGroups.keys()].sort(),
    rungGroupSizes: Object.fromEntries([...rungGroups.entries()].map(([k, v]) => [k, v.length])),
    sample: found.slice(0, 10).map(idx => idx.map(describe).join(' ')),
  };
}

function comb(n, r) { if (r < 0 || r > n) return 0; let x = 1; for (let i = 0; i < r; i++) x = x * (n - i) / (i + 1); return Math.round(x); }

function main() {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const cases = [
    { K: 6, A: 13, B: 2 },   // s=10, ep- window (cot(pi/20), cot(pi/21))
    { K: 7, A: 23, B: 3 },   // s=12
    { K: 8, A: 9, B: 1 },    // s=14
    { K: 9, A: 41, B: 4 },   // s=16
    { K: 10, A: 23, B: 2 },  // s=18
  ];
  const win = (K) => [cot(pi / (4 * K - 4)), cot(pi / (4 * K - 3))]; // ep- window (t in (cot(pi/(2s)), cot(pi/(2s+1))), s = 2K-2
  const out = { script: 'q0struct.js', windows: {}, cases: [] };
  for (const c of cases) {
    const w = win(c.K);
    const t = c.A / c.B;
    const inWin = t > w[0] && t < w[1];
    const res = analyze(c.K, c.A, c.B);
    res.t = t; res.inWindow = inWin; res.window = w;
    out.cases.push(res);
    console.error('K=' + c.K + ' spot ' + c.A + '/' + c.B + ' inWin=' + inWin +
      ' total=' + res.total + ' expected=' + res.expected +
      ' match=' + (res.total === res.expected) +
      ' poleBoth=' + res.poleBoth + ' poleOne=' + res.poleOne + ' poleNone=' + res.poleNone +
      ' rungGroups=' + res.rungGroupKeys.length);
  }
  console.log(JSON.stringify(out));
}
main();
