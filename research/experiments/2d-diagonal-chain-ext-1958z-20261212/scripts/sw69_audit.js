// sw69_audit.js — S_69 sliding-window restriction audit (1958z fastlane session).
// Machinery and complete-baseline construction copied from the published 1915z
// kit windowlib.js (2d-window-restriction-complete-baseline-1915z-20261212,
// whose tables_check found 0 mismatches vs the published sw58/sw64 tables).
// Additions vs 1915z baseline:
//   * the 1915z kit's own 81 published new faces (commit e9082c55),
//   * chain 65..69 tight boxes (this kit's witnesses, nesting_boxes_out.json).
// Candidate family: window maxima of S_69 = witness(69) (76 points, 69x69).
// Outputs:
//   out/calib_sw64.json     — machinery calibration vs published sw64 table
//   out/sw69_table.json     — full table "w,b" -> [max, d, x0, y0], 1<=w<=b<=69
//   out/mono_sw64.json      — monotonicity vs sw64 (S_64 subset S_69)
//   out/sw69_newfaces.json  — faces where sw69 max > complete baseline
//   out/swfaces69/fw_*.json — per-new-face window witnesses
'use strict';
const fs = require('fs');
const PUB = '/home/user/kit_wr1915z/pub';
const OUT = '/home/user/kit65/out';
fs.mkdirSync(OUT + '/swfaces69', { recursive: true });
const J = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));

// ---------- baseline sources (1915z complete baseline, verbatim) ----------
const srcs = [];
function addSrc(w, b, T, src) { if (!(T > 0)) return; srcs.push({ w, b, T, src }); }
{
  const f83 = J(PUB + '/faces/faces_1520z_83.json');
  for (const f of f83.faces) addSrc(f.face[0], f.face[1], f.newLower, '1520z');
  const f44 = J(PUB + '/faces/faces_1555z_44.json');
  for (const f of f44.faces) addSrc(f.face[0], f.face[1], f.newLower, '1555z');
  const f218 = J(PUB + '/faces/faces_1645z_218.json');
  for (const f of f218.faces) addSrc(f.face[0], f.face[1], f.newLower, '1645z');
  const f28 = J(PUB + '/faces/faces_1710z_28.json');
  for (const f of f28.faces) addSrc(f.face[0], f.face[1], f.newLower, '1710z');
  const f298 = J(PUB + '/faces/faces_1735z_298.json');
  // sw_improvements.json format: faces = [[w,b,newLower,baseline],...]; diag = [[a,newLower,baseline],...]
  for (const f of f298.faces) addSrc(f[0], f[1], f[2], '1735z');
  for (const x of f298.diag) addSrc(x[0], x[0], x[1], '1735zdiag');
  const f30 = J(PUB + '/faces/faces_1805z_30.json');
  for (const r of f30.results) addSrc(r.face[0], r.face[1], r.windowMax, '1805z');
  const f334 = J(PUB + '/faces/faces_1830z_334.json');
  for (const f of f334.faces) addSrc(f.w, f.b, f.newLower, '1830z');
  // 1915z complete-baseline re-audit 81 faces (published, commit e9082c55)
  const nf1915 = J('/home/user/kit1915/newfaces_1915z.json');
  for (const c of nf1915.claims) addSrc(c.face[0], c.face[1], c.newLower, '1915z');
  // boxes
  const bx = J(PUB + '/boxes/boxes_1520z_36.json');
  for (const e of bx.witnesses) for (const t of e.tightBoxes) addSrc(t[0], t[1], e.T, 'box:' + e.source);
  const b2951 = J(PUB + '/boxes/boxes_29to51.json');
  for (const [a, e] of Object.entries(b2951)) for (const t of e.boxes) addSrc(t[0], t[1], e.T, 'box:chain' + a);
  const b5258 = J(PUB + '/boxes/boxes_52to58.json');
  for (const [a, e] of Object.entries(b5258)) for (const t of e.boxes) addSrc(t[0], t[1], e.T, 'box:chain' + a);
  addSrc(7, 9, 16, 'box:base77_9'); addSrc(7, 12, 18, 'box:base77_12'); addSrc(8, 9, 17, 'box:base88_9');
  const row6 = [11, 13, 13, 14, 15, 16, 17, 18, 18];
  for (let i = 0; i < 9; i++) addSrc(6, 6 + i, row6[i], 'K2160row6');
  {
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
      for (let b = 1; b <= 14; b++) addSrc(Number(a), b, vals[b - 1], 'K2177row' + a);
      addSrc(Number(a), pos[Number(a)], 3 * Number(a), 'K2177strip' + a);
    }
  }
  addSrc(7, 10, 16, 'box:a7row_7x10');
  addSrc(7, 11, 17, 'box:a7row_7x11');
  const sw58 = J(PUB + '/tables/sw58_table.json');
  for (const [k, v] of Object.entries(sw58)) { const [w, b] = k.split(',').map(Number); addSrc(w, b, v[0], 'sw58'); }
  const sw64 = J(PUB + '/tables/sw64_table.json');
  for (const [k, v] of Object.entries(sw64)) { const [w, b] = k.split(',').map(Number); addSrc(w, b, v[0], 'sw64'); }
}
// chain 59..64 tight boxes from published witnesses (1830z kit, README-cross-checked)
function tightBoxesOf(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const W0 = Math.max(...xs) + 1, B0 = Math.max(...ys) + 1;
  const boxes = new Set();
  const trs = [
    (x, y) => [x, y], (x, y) => [B0 - 1 - y, x], (x, y) => [W0 - 1 - x, B0 - 1 - y], (x, y) => [y, W0 - 1 - x],
    (x, y) => [W0 - 1 - x, y], (x, y) => [x, B0 - 1 - y], (x, y) => [y, x], (x, y) => [B0 - 1 - y, W0 - 1 - x],
  ];
  for (const t of trs) {
    const q = pts.map(p => t(p[0], p[1]));
    const qx = q.map(p => p[0]), qy = q.map(p => p[1]);
    const w = Math.max(...qx) - Math.min(...qx) + 1, b = Math.max(...qy) - Math.min(...qy) + 1;
    boxes.add(Math.min(w, b) + ',' + Math.max(w, b));
  }
  return [...boxes].map(s => s.split(',').map(Number));
}
function idxToPts(witnessIdx, boardB) { return witnessIdx.map(i => [Math.floor(i / boardB), i % boardB]); }
{
  for (let a = 59; a <= 64; a++) {
    const d = J(PUB + '/witnesses/extdiag_' + a + 'x' + a + '_' + (a + 7) + '.json');
    const pts = idxToPts(d.witness, d.b);
    const tbs = tightBoxesOf(pts);
    for (const t of tbs) addSrc(t[0], t[1], d.T, 'box:chain' + a);
  }
  // this kit: chain 65..69 tight boxes (nesting_boxes_out.json)
  const nb = J('/home/user/kit65/nesting_boxes_out.json');
  for (const [a, e] of Object.entries(nb.boxes)) {
    if (Number(a) < 65) continue;
    addSrc(e.tightBox[0], e.tightBox[1], e.T, 'box:chain' + a);
  }
}
function baseline(W, B) {
  let m = 0, arg = null;
  for (const s of srcs) {
    if ((s.w <= W && s.b <= B) || (s.w <= B && s.b <= W)) { if (s.T > m) { m = s.T; arg = s; } }
  }
  return { max: m, arg };
}

// ---------- window machinery (1915z verbatim) ----------
function makeWindowMax(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const W0 = Math.max(...xs) + 1, B0 = Math.max(...ys) + 1;
  const G = Math.max(W0, B0);
  const trs = [
    (x, y) => [x, y], (x, y) => [B0 - 1 - y, x], (x, y) => [W0 - 1 - x, B0 - 1 - y], (x, y) => [y, W0 - 1 - x],
    (x, y) => [W0 - 1 - x, y], (x, y) => [x, B0 - 1 - y], (x, y) => [y, x], (x, y) => [B0 - 1 - y, W0 - 1 - x],
  ];
  const grids = trs.map(t => {
    const g = Array.from({ length: G + 1 }, () => new Array(G + 1).fill(0));
    for (const [x, y] of pts) { const [X, Y] = t(x, y); g[X + 1][Y + 1]++; }
    for (let i = 1; i <= G; i++) for (let j = 1; j <= G; j++) g[i][j] += g[i - 1][j] + g[i][j - 1] - g[i - 1][j - 1];
    return g;
  });
  return { W0, B0, G, T: pts.length, trs, wm(w, b) {
    const WW = Math.min(w, W0), BB = Math.min(b, B0);
    let best = -1, arg = null;
    for (let d = 0; d < 8; d++) {
      const g = grids[d];
      for (let x0 = 0; x0 + WW <= G; x0++) for (let y0 = 0; y0 + BB <= G; y0++) {
        const c = g[x0 + WW][y0 + BB] - g[x0][y0 + BB] - g[x0 + WW][y0] + g[x0][y0];
        if (c > best) { best = c; arg = [d, x0, y0]; }
      }
    }
    return { max: best, arg };
  } };
}

// ---------- calibration: sw64 table from witness(64) ----------
{
  const s64 = J(PUB + '/witnesses/seed_extdiag_64x64_71.json');
  const m = makeWindowMax(idxToPts(s64.witness, s64.b));
  const pubTbl = J(PUB + '/tables/sw64_table.json');
  let n = 0, valMismatch = 0, argMismatch = 0;
  const examples = [];
  for (const [k, v] of Object.entries(pubTbl)) {
    const [w, b] = k.split(',').map(Number);
    const r = m.wm(w, b);
    n++;
    if (r.max !== v[0]) { valMismatch++; if (examples.length < 5) examples.push({ face: [w, b], pub: v[0], mine: r.max }); }
    else if (v.length >= 4 && (r.arg[0] !== v[1] || r.arg[1] !== v[2] || r.arg[2] !== v[3])) argMismatch++;
  }
  const cal = { n, valMismatch, argMismatch, examples };
  fs.writeFileSync(OUT + '/calib_sw64.json', JSON.stringify(cal, null, 1));
  console.log('calib_sw64:', JSON.stringify(cal));
  if (valMismatch !== 0) { console.error('CALIBRATION FAILED'); process.exit(1); }
}

// ---------- S_69 table ----------
const s69 = J(PUB + '/witnesses/extdiag_69x69_76.json');
const M = makeWindowMax(idxToPts(s69.witness, s69.b));
const RANGE = 69;
const table = {};
for (let w = 1; w <= RANGE; w++) for (let b = w; b <= RANGE; b++) {
  const r = M.wm(w, b);
  table[w + ',' + b] = [r.max, r.arg[0], r.arg[1], r.arg[2]];
}
fs.writeFileSync(OUT + '/sw69_table.json', JSON.stringify(table));
console.log('sw69_table entries:', Object.keys(table).length);

// ---------- monotonicity vs sw64 (S_64 subset S_69) ----------
{
  const sw64 = J(PUB + '/tables/sw64_table.json');
  let n = 0, eq = 0, gt = 0, viol = 0;
  const violEx = [];
  for (const [k, v] of Object.entries(sw64)) {
    const [w, b] = k.split(',').map(Number);
    const mine = table[w + ',' + b];
    if (!mine) continue;
    n++;
    if (mine[0] === v[0]) eq++;
    else if (mine[0] > v[0]) gt++;
    else { viol++; if (violEx.length < 5) violEx.push({ face: [w, b], sw64: v[0], sw69: mine[0] }); }
  }
  const mono = { n, eq, gt, viol, violEx };
  fs.writeFileSync(OUT + '/mono_sw64.json', JSON.stringify(mono, null, 1));
  console.log('mono_sw64:', JSON.stringify(mono));
  if (viol !== 0) { console.error('MONOTONICITY VIOLATION'); process.exit(1); }
}

// ---------- new faces vs complete baseline ----------
const newFaces = [];
const reportOnly = [];
for (let w = 1; w <= RANGE; w++) for (let b = w; b <= RANGE; b++) {
  const [mx, d, x0, y0] = table[w + ',' + b];
  const bl = baseline(w, b);
  if (mx > bl.max) {
    const rec = { w, b, newLower: mx, baseline: bl.max, baselineSrc: bl.arg ? bl.arg.src : null, window: [d, x0, y0] };
    if (w < 7) reportOnly.push(rec); else newFaces.push(rec);
  }
}
// extract window witnesses for claimed faces (w>=7)
for (const f of newFaces) {
  const [d, x0, y0] = f.window;
  const WW = Math.min(f.w, M.W0), BB = Math.min(f.b, M.B0);
  const t = M.trs[d];
  const loc = [];
  for (const [x, y] of idxToPts(s69.witness, s69.b)) {
    const [X, Y] = t(x, y);
    if (X >= x0 && X < x0 + WW && Y >= y0 && Y < y0 + BB) loc.push([X - x0, Y - y0]);
  }
  const idx = loc.map(([x, y]) => x * f.b + y);
  const rec = {
    face: [f.w, f.b], T: f.newLower, board: [f.w, f.b],
    window: { d, x0, y0, WW, BB }, nPoints: loc.length,
    witnessXY: loc, witness: idx,
    note: 'S_69 window witness (witness(69) intersect window, window-local coords; idx = x*b + y)'
  };
  fs.writeFileSync(OUT + '/swfaces69/fw_' + f.w + 'x' + f.b + '_' + f.newLower + '.json', JSON.stringify(rec, null, 1));
}
const summary = {
  generated: '2026-12-12T20:1xZ sw69_audit.js (1958z fastlane)',
  baselineSources: srcs.length,
  newFacesCount: newFaces.length,
  reportOnlyCount: reportOnly.length,
  faces: newFaces,
  reportOnly: reportOnly
};
fs.writeFileSync(OUT + '/sw69_newfaces.json', JSON.stringify(summary, null, 1));
console.log('newFaces:', newFaces.length, 'reportOnly(w<7):', reportOnly.length);
const deltas = {};
for (const f of newFaces) { const dd = f.newLower - f.baseline; deltas[dd] = (deltas[dd] || 0) + 1; }
console.log('deltas:', JSON.stringify(deltas));
const band = {};
for (const f of newFaces) { const k = f.b >= 59 ? 'b>=59' : (f.b >= 33 ? 'b=33..58' : 'b<=32'); band[k] = (band[k] || 0) + 1; }
console.log('bands:', JSON.stringify(band));
