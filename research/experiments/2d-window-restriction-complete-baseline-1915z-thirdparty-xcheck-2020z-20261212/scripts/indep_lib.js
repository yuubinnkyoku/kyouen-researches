// indep_lib.js — 独立検証ライブラリ（2020z 第三者検証用・出版キットとコード共有ゼロ）
// windowMachine: transformごとの bbox で窓配置域を正確に掃引（クランプなし・はみ出し窓はbboxに切る）
"use strict";
const fs = require("fs");
const path = require("path");
// pub inputs dir (override via KY_PUB; default assumes repo layout, run from <kit>/scripts/)
const PUB = process.env.KY_PUB || path.join(__dirname, "..", "pub");
const J = (p) => JSON.parse(fs.readFileSync(p, "utf8"));

const transformsOf = (W0, B0) => [
  (x, y) => [x, y],
  (x, y) => [B0 - 1 - y, x],
  (x, y) => [W0 - 1 - x, B0 - 1 - y],
  (x, y) => [y, W0 - 1 - x],
  (x, y) => [W0 - 1 - x, y],
  (x, y) => [x, B0 - 1 - y],
  (x, y) => [y, x],
  (x, y) => [B0 - 1 - y, W0 - 1 - x],
];
function windowMachine(pts) {
  const W0 = Math.max(...pts.map(p => p[0])) + 1, B0 = Math.max(...pts.map(p => p[1])) + 1;
  const views = transformsOf(W0, B0).map(t => {
    const q = pts.map(p => t(p[0], p[1]));
    const Xd = Math.max(...q.map(p => p[0])) + 1, Yd = Math.max(...q.map(p => p[1])) + 1;
    const g = new Int32Array((Xd + 1) * (Yd + 1));
    for (const [X, Y] of q) g[(X + 1) * (Yd + 1) + (Y + 1)] = 1;
    for (let i = 1; i <= Xd; i++) for (let j = 1; j <= Yd; j++)
      g[i * (Yd + 1) + j] += g[(i - 1) * (Yd + 1) + j] + g[i * (Yd + 1) + (j - 1)] - g[(i - 1) * (Yd + 1) + (j - 1)];
    return { q, Xd, Yd, g };
  });
  return {
    W0, B0, T: pts.length, views,
    wm(w, b) {
      let best = 0, hit = null;
      for (let d = 0; d < 8; d++) {
        const { Xd, Yd, g } = views[d];
        const xmax = Math.max(0, Xd - w), ymax = Math.max(0, Yd - b);
        for (let x0 = 0; x0 <= xmax; x0++) {
          const x1 = Math.min(x0 + w, Xd), base0 = x0 * (Yd + 1), base1 = x1 * (Yd + 1);
          for (let y0 = 0; y0 <= ymax; y0++) {
            const y1 = Math.min(y0 + b, Yd);
            const c = g[base1 + y1] - g[base0 + y1] - g[base1 + y0] + g[base0 + y0];
            if (c > best) { best = c; hit = { d, x0, y0 }; }
          }
        }
      }
      return { max: best, arg: hit };
    },
    extract(d, x0, y0, w, b) {
      const { q } = views[d];
      return q.filter(([X, Y]) => X >= x0 && X < x0 + w && Y >= y0 && Y < y0 + b)
        .map(([X, Y]) => [X - x0, Y - y0]);
    },
  };
}
function det4BigInt(m) {
  const M = m.map(r => r.map(BigInt));
  const n = 4; let sign = 1n, prev = 1n;
  for (let k = 0; k < n - 1; k++) {
    if (M[k][k] === 0n) {
      let piv = -1;
      for (let i = k + 1; i < n; i++) if (M[i][k] !== 0n) { piv = i; break; }
      if (piv < 0) return 0n;
      [M[k], M[piv]] = [M[piv], M[k]]; sign = -sign;
    }
    for (let i = k + 1; i < n; i++) for (let j = k + 1; j < n; j++)
      M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) / prev;
    prev = M[k][k];
  }
  return sign * M[n - 1][n - 1];
}
function det4Float(m) {
  const d3 = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
  return m[0][0] * d3([m[1][1], m[1][2], m[1][3]], [m[2][1], m[2][2], m[2][3]], [m[3][1], m[3][2], m[3][3]])
    - m[0][1] * d3([m[1][0], m[1][2], m[1][3]], [m[2][0], m[2][2], m[2][3]], [m[3][0], m[3][2], m[3][3]])
    + m[0][2] * d3([m[1][0], m[1][1], m[1][3]], [m[2][0], m[2][1], m[2][3]], [m[3][0], m[3][1], m[3][3]])
    - m[0][3] * d3([m[1][0], m[1][1], m[1][2]], [m[2][0], m[2][1], m[2][2]], [m[3][0], m[3][1], m[3][2]]);
}
const rowsOf = (pts) => pts.map(([x, y]) => [x * x + y * y, x, y, 1]);
function verifyQuads(pts) {
  const R = rowsOf(pts); const n = pts.length;
  let checked = 0, vB = 0, vF = 0, firstBad = null;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    const m = [R[i], R[j], R[k], R[l]];
    const db = det4BigInt(m) === 0n; const df = det4Float(m) === 0;
    checked++;
    if (db) vB++; if (df) vF++;
    if (db && !firstBad) firstBad = [pts[i], pts[j], pts[k], pts[l]];
  }
  return { checked, violBigInt: vB, violFloat: vF, firstBad };
}
const idxToPts = (idx, boardB) => idx.map(i => [Math.floor(i / boardB), i % boardB]);
const tightBoxes = (pts) => {
  const W0 = Math.max(...pts.map(p => p[0])) + 1, B0 = Math.max(...pts.map(p => p[1])) + 1;
  const set = new Set();
  for (const t of transformsOf(W0, B0)) {
    const q = pts.map(p => t(p[0], p[1]));
    const w = Math.max(...q.map(p => p[0])) - Math.min(...q.map(p => p[0])) + 1;
    const b = Math.max(...q.map(p => p[1])) - Math.min(...q.map(p => p[1])) + 1;
    set.add(Math.min(w, b) + "," + Math.max(w, b));
  }
  return [...set].map(s => s.split(",").map(Number));
};
function buildSrcs() {
  const srcs = [];
  const addSrc = (w, b, T, src) => { if (T > 0) srcs.push({ w, b, T, src }); };
  for (const f of J(PUB + "/faces/faces_1520z_83.json").faces) addSrc(f.face[0], f.face[1], f.newLower, "1520z");
  for (const f of J(PUB + "/faces/faces_1555z_44.json").faces) addSrc(f.face[0], f.face[1], f.newLower, "1555z");
  for (const r of J(PUB + "/faces/faces_1645z_218.json").results) addSrc(r.face[0], r.face[1], r.T, "1645z");
  for (const f of J(PUB + "/faces/faces_1710z_28.json").faces) addSrc(f.face[0], f.face[1], f.newLower, "1710z");
  const t1735 = J(PUB + "/faces/faces_1735z_298.json");
  for (const f of t1735.faces) addSrc(f.face[0], f.face[1], f.newLower, "1735z");
  for (const f of t1735.diagonal) addSrc(f.face[0], f.face[1], f.newLower, "1735z");
  for (const r of J(PUB + "/faces/faces_1805z_30.json").results) addSrc(r.face[0], r.face[1], r.windowMax, "1805z");
  for (const f of J(PUB + "/faces/faces_1830z_334.json").faces) addSrc(f.w, f.b, f.newLower, "1830z");
  for (const e of J(PUB + "/boxes/boxes_1520z_36.json").witnesses)
    for (const t of e.tightBoxes) addSrc(t[0], t[1], e.T, "box:" + e.source);
  for (const [a, e] of Object.entries(J(PUB + "/boxes/boxes_29to51.json")))
    for (const t of e.boxes) addSrc(t[0], t[1], e.T, "box:chain" + a);
  for (const [a, e] of Object.entries(J(PUB + "/boxes/boxes_52to58.json")))
    for (const t of e.boxes) addSrc(t[0], t[1], e.T, "box:chain" + a);
  addSrc(7, 9, 16, "box:base77_9"); addSrc(7, 12, 18, "box:base77_12"); addSrc(8, 9, 17, "box:base88_9");
  const row6 = [11, 13, 13, 14, 15, 16, 17, 18, 18];
  for (let i = 0; i < 9; i++) addSrc(6, 6 + i, row6[i], "K2160row6");
  const rows = {
    1: [1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3],
    2: [2, 3, 4, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6],
    3: [3, 4, 5, 6, 7, 8, 9, 9, 9, 9, 9, 9, 9, 9],
    4: [3, 5, 6, 7, 9, 9, 10, 11, 12, 12, 12, 12, 12, 12],
    5: [3, 6, 7, 9, 9, 10, 11, 12, 13, 14, 14, 15, 15, 15],
    6: [3, 6, 8, 9, 10, 11, 13, 13, 14, 15, 16, 17, 18, 18],
  };
  const pos = { 1: 3, 2: 5, 3: 7, 4: 9, 5: 12, 6: 13 };
  for (const [a, vals] of Object.entries(rows)) {
    for (let b = 1; b <= 14; b++) addSrc(Number(a), b, vals[b - 1], "K2177row" + a);
    addSrc(Number(a), pos[Number(a)], 3 * Number(a), "K2177strip" + a);
  }
  addSrc(7, 10, 16, "box:a7row_7x10"); addSrc(7, 11, 17, "box:a7row_7x11");
  for (const [k, v] of Object.entries(J(PUB + "/tables/sw58_table.json"))) {
    const [w, b] = k.split(",").map(Number); addSrc(w, b, v[0], "sw58");
  }
  for (const [k, v] of Object.entries(J(PUB + "/tables/sw64_table.json"))) {
    const [w, b] = k.split(",").map(Number); addSrc(w, b, v[0], "sw64");
  }
  for (let a = 59; a <= 64; a++) {
    const d = J(PUB + "/witnesses/extdiag_" + a + "x" + a + "_" + (a + 7) + ".json");
    for (const t of tightBoxes(idxToPts(d.witness, d.b))) addSrc(t[0], t[1], d.T, "box:chain" + a);
  }
  return srcs;
}
module.exports = { transformsOf, windowMachine, det4BigInt, det4Float, verifyQuads, idxToPts, tightBoxes, buildSrcs, PUB, J };
