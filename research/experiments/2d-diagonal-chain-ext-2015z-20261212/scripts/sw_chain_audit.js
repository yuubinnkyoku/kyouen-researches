// sw_chain_audit.js — S_a sliding-window restriction audit for the diagonal
// chain witness(a) (2015z fastlane session; a = 65 or 66, extensible).
// Usage: node sw_chain_audit.js <a>
//   SW_PUB (default /home/user/work/pub): baseline input dir (published files,
//     see README) + newfaces_1915z.json
//   SW_KIT (default /home/user/work/kit1830): kit dir; witness(a) read from
//     $SW_KIT/chain65/extdiag_<a>x<a>_<a+7>.json, witnesses 59..a-1 from
//     $SW_KIT/output/
//   SW_OUT (default /home/user/work/out<a>): output dir
// Window machinery = the 1915z lane's independent implementation (windowlib.js
// structure, calibrated 0-mismatch vs the published sw58/sw64 tables).
// Baseline = 1915z complete published baseline + 1915z 81 faces + chain boxes
// 59..<a> (computed from witnesses). Claims restricted to w>=7 (w<=6
// report-only: K2177 rows 1..6 completion table dominates).
// Checks: calibration S_64 machine vs published sw64_table (0 mismatch
// required), monotonicity S_a >= S_(a-1) tables when available, improved faces
// vs baseline, window witnesses written per improved face.
'use strict';
const fs = require('fs');
const PUB = process.env.SW_PUB || '/home/user/work/pub';
const KIT = process.env.SW_KIT || '/home/user/work/kit1830';
const A = Number(process.argv[2]);
const OUT = process.env.SW_OUT || ('/home/user/work/out' + A);
const J = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
fs.mkdirSync(OUT, { recursive: true });

// ---------- baseline sources ----------
const srcs = [];
function addSrc(w, b, T, src) { if (!(T > 0)) return; srcs.push({ w, b, T, src }); }
{
  const f83 = J(PUB + '/faces_1520z_83.json');
  for (const f of f83.faces) addSrc(f.face[0], f.face[1], f.newLower, '1520z');
  const f44 = J(PUB + '/faces_1555z_44.json');
  for (const f of f44.faces) addSrc(f.face[0], f.face[1], f.newLower, '1555z');
  const f218 = J(PUB + '/faces_1645z_218.json');
  for (const r of f218.faces) addSrc(r.face[0], r.face[1], r.newLower, '1645z');
  const f28 = J(PUB + '/faces_1710z_28.json');
  for (const f of f28.faces) addSrc(f.face[0], f.face[1], f.newLower, '1710z');
  const f298 = J(PUB + '/faces_1735z_298.json');
  for (const f of f298.faces.concat(f298.diagonal)) addSrc(f.face[0], f.face[1], f.newLower, '1735z');
  const f30 = J(PUB + '/faces_1805z_30.json');
  for (const r of f30.results) addSrc(r.face[0], r.face[1], r.windowMax, '1805z');
  const f334 = J(PUB + '/faces_1830z_334.json');
  for (const f of f334.faces) addSrc(f.w, f.b, f.newLower, '1830z');
  const f81 = J(PUB + '/newfaces_1915z.json');
  for (const c of f81.claims) addSrc(c.face[0], c.face[1], c.newLower, '1915z');
  const bx = J(PUB + '/boxes_1520z_36.json');
  for (const e of bx.witnesses) for (const t of e.tightBoxes) addSrc(t[0], t[1], e.T, 'box:' + e.source);
  const b2951 = J(PUB + '/boxes_29to51.json');
  for (const [a, e] of Object.entries(b2951)) for (const t of e.boxes) addSrc(t[0], t[1], e.T, 'box:chain' + a);
  const b5258 = J(PUB + '/boxes_52to58.json');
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
  const sw58 = J(PUB + '/sw58_table.json');
  for (const [k, v] of Object.entries(sw58)) { const [w, b] = k.split(',').map(Number); addSrc(w, b, v[0], 'sw58'); }
  const sw64 = J(PUB + '/sw64_table.json');
  for (const [k, v] of Object.entries(sw64)) { const [w, b] = k.split(',').map(Number); addSrc(w, b, v[0], 'sw64'); }
  // S_65..S_{a-1} window tables (published in the 2015z kit) as baseline when auditing larger a
  for (let p = 65; p < A; p++) {
    const dir = OUT.replace(new RegExp('out\\d+$'), 'out' + p);
    const tp = dir + '/sw' + p + '_table.json';
    if (fs.existsSync(tp)) {
      const swp = J(tp);
      for (const [k, v] of Object.entries(swp)) { const [w, b] = k.split(',').map(Number); addSrc(w, b, v[0], 'sw' + p); }
    }
  }
}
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
const chainBoxes = {};
for (let a = 59; a <= A; a++) {
  const d = a >= 65 ? J(KIT + '/chain65/extdiag_' + a + 'x' + a + '_' + (a + 7) + '.json')
                   : J(KIT + '/output/extdiag_' + a + 'x' + a + '_' + (a + 7) + '.json');
  const pts = idxToPts(d.witness, d.b);
  const tbs = tightBoxesOf(pts);
  chainBoxes[a] = { tightBoxes: tbs, T: d.T };
  for (const t of tbs) addSrc(t[0], t[1], d.T, 'box:chain' + a);
}
function baseline(W, B) {
  let m = 0, arg = null;
  for (const s of srcs) {
    if ((s.w <= W && s.b <= B) || (s.w <= B && s.b <= W)) { if (s.T > m) { m = s.T; arg = s; } }
  }
  return { max: m, arg };
}

// ---------- window machinery (1915z independent implementation) ----------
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

// ---------- calibration: S_64 machine vs published sw64_table ----------
const w64 = J(KIT + '/output/extdiag_64x64_71.json');
const m64 = makeWindowMax(idxToPts(w64.witness, w64.b));
const pub64 = J(PUB + '/sw64_table.json');
let calN = 0, calMismatch = 0;
for (const [k, v] of Object.entries(pub64)) {
  const [w, b] = k.split(',').map(Number);
  const r = m64.wm(w, b);
  calN++;
  if (r.max !== v[0]) calMismatch++;
}
console.log('calibration sw64:', JSON.stringify({ n: calN, valMismatch: calMismatch }));
if (calMismatch !== 0) { console.error('CALIBRATION FAILED'); process.exit(1); }

// ---------- S_a full table ----------
const wa = J(KIT + '/chain65/extdiag_' + A + 'x' + A + '_' + (A + 7) + '.json');
const ptsA = idxToPts(wa.witness, wa.b);
const mA = makeWindowMax(ptsA);
const RANGE = A;
const tab = {};
for (let w = 1; w <= RANGE; w++) for (let b = w; b <= RANGE; b++) {
  const r = mA.wm(w, b);
  tab[w + ',' + b] = [r.max, r.arg[0], r.arg[1], r.arg[2]];
}
fs.writeFileSync(OUT + '/sw' + A + '_table.json', JSON.stringify(tab, null, 0));

// monotonicity vs previous table (sw64 published; sw65 = this session's kit)
const prevTbl = A === 65 ? pub64 : (fs.existsSync(OUT.replace(/out\d+$/, 'out' + (A - 1)) + '/sw' + (A - 1) + '_table.json')
  ? J(OUT.replace(/out\d+$/, 'out' + (A - 1)) + '/sw' + (A - 1) + '_table.json') : pub64);
let monoN = 0, monoViol = 0;
for (const [k, v] of Object.entries(prevTbl)) {
  const [w, b] = k.split(',').map(Number);
  if (w <= A && b <= A) {
    monoN++;
    if (tab[w + ',' + b][0] < v[0]) monoViol++;
  }
}
console.log('monotonicity sw' + A + '>=prev:', JSON.stringify({ n: monoN, violations: monoViol }));
if (monoViol !== 0) { console.error('MONOTONICITY VIOLATION'); process.exit(1); }

// ---------- improved faces vs complete baseline ----------
const improved = [];
const reportOnly = [];
for (let w = 1; w <= RANGE; w++) for (let b = w; b <= RANGE; b++) {
  const m = tab[w + ',' + b][0];
  const bl = baseline(w, b);
  if (m > bl.max) {
    const rec = { w, b, newLower: m, baseline: bl.max, baselineSrc: bl.arg && bl.arg.src };
    if (w >= 7) improved.push(rec); else reportOnly.push(rec);
  }
}
console.log('improved faces (w>=7):', improved.length, '| report-only (w<=6):', reportOnly.length);
fs.writeFileSync(OUT + '/sw' + A + '_newfaces.json', JSON.stringify({ count: improved.length, faces: improved }, null, 1));
fs.writeFileSync(OUT + '/sw' + A + '_report_only.json', JSON.stringify({ count: reportOnly.length, faces: reportOnly }, null, 1));

// ---------- window witnesses for improved faces ----------
fs.mkdirSync(OUT + '/swfaces' + A, { recursive: true });
for (const f of improved) {
  const { w, b } = f;
  const [m, d, x0, y0] = tab[w + ',' + b];
  const q = [];
  for (const [x, y] of ptsA) {
    const [u, v] = mA.trs[d](x, y);
    if (x0 <= u && u < x0 + w && y0 <= v && v < y0 + b) q.push([u - x0, v - y0]);
  }
  if (q.length !== m) { console.error('WITNESS COUNT MISMATCH', w, b, m, q.length); process.exit(1); }
  const out = { w, b, T: m, baseline: f.baseline, window: [d, x0, y0], witness: q.map(([u, v]) => u * b + v).sort((p, r) => p - r) };
  fs.writeFileSync(OUT + '/swfaces' + A + '/fw_' + w + 'x' + b + '_' + m + '.json', JSON.stringify(out, null, 1));
}
const diag = improved.filter(f => f.w === f.b);
console.log('diagonal improvements:', JSON.stringify(diag.map(f => [f.w, f.baseline + '->' + f.newLower])));
const band = improved.filter(f => f.b >= 59);
console.log('new-band b>=59:', band.length, '| old-band b<=58:', improved.length - band.length);
console.log('chainBoxes ' + A + ':', JSON.stringify(chainBoxes[A]));
