// Complete-baseline window-restriction re-audit (long-term lane 1915z, 2026-12-12)
// Independent implementation. Baseline = ALL published lower-bound sources:
//   face tables (1520z 83 / 1555z 44 / 1645z 218 / 1710z 28 / 1735z 298 / 1805z 30 / 1830z 334),
//   box sources (1520z boxes.json 37 incl. chain 8..17 + extras 15..40 + pub a=7;
//                base 3 boxes (7,9)@16,(7,12)@18,(8,9)@17; chain 29..51; chain 52..58; chain 59..64 computed;
//                K2160 a=6 row exact values b=6..14),
//   window tables (sw58 1711, sw64 2080).
// Candidates: window maxima of witness families NOT dominated by S64:
//   base 6, chain 8..17, extras 15..40, 1520z frontier 8. (chain 18..28 audited for domination check.)
// Claim range: 7 <= w <= b <= 64. w<=6 report-only.
const fs = require('fs');
const PUB = '/home/user/kit_wr1915z/pub';
const OUT = '/home/user/kit_wr1915z/out';
const J = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));

// ---------- baseline sources ----------
const srcs = []; // {w,b,T,src}
function addSrc(w, b, T, src) { if (!(T > 0)) return; srcs.push({ w, b, T, src }); }
{
  const f83 = J(PUB + '/faces/faces_1520z_83.json');
  for (const f of f83.faces) addSrc(f.face[0], f.face[1], f.newLower, '1520z');
  const f44 = J(PUB + '/faces/faces_1555z_44.json');
  for (const f of f44.faces) addSrc(f.face[0], f.face[1], f.newLower, '1555z');
  const f218 = J(PUB + '/faces/faces_1645z_218.json');
  for (const r of f218.results) addSrc(r.face[0], r.face[1], r.T, '1645z');
  const f28 = J(PUB + '/faces/faces_1710z_28.json');
  for (const f of f28.faces) addSrc(f.face[0], f.face[1], f.newLower, '1710z');
  const f298 = J(PUB + '/faces/faces_1735z_298.json');
  for (const f of f298.faces.concat(f298.diagonal)) addSrc(f.face[0], f.face[1], f.newLower, '1735z');
  const f30 = J(PUB + '/faces/faces_1805z_30.json');
  for (const r of f30.results) addSrc(r.face[0], r.face[1], r.windowMax, '1805z');
  const f334 = J(PUB + '/faces/faces_1830z_334.json');
  for (const f of f334.faces) addSrc(f.w, f.b, f.newLower, '1830z');
  // boxes
  const bx = J(PUB + '/boxes/boxes_1520z_36.json');
  for (const e of bx.witnesses) for (const t of e.tightBoxes) addSrc(t[0], t[1], e.T, 'box:' + e.source);
  const b2951 = J(PUB + '/boxes/boxes_29to51.json');
  for (const [a, e] of Object.entries(b2951)) for (const t of e.boxes) addSrc(t[0], t[1], e.T, 'box:chain' + a);
  const b5258 = J(PUB + '/boxes/boxes_52to58.json');
  for (const [a, e] of Object.entries(b5258)) for (const t of e.boxes) addSrc(t[0], t[1], e.T, 'box:chain' + a);
  // base 3 boxes not covered by boxes.json (source-board-size, 1530z A2): (7,9)@16,(7,12)@18,(8,9)@17
  addSrc(7, 9, 16, 'box:base77_9'); addSrc(7, 12, 18, 'box:base77_12'); addSrc(8, 9, 17, 'box:base88_9');
  // K2160 a=6 row exact values b=6..14 (complete enumeration, proved)
  const row6 = [11, 13, 13, 14, 15, 16, 17, 18, 18];
  for (let i = 0; i < 9; i++) addSrc(6, 6 + i, row6[i], 'K2160row6');
  // K2177 rows a=1..6 completion table (exact values + strip theorem cap(a,b)=3a for b>=position(a)).
  // position series 3,5,7,9,12,13. Finite cells b=1..14 from the published table; strip cells via (a,position(a),3a).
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
      addSrc(Number(a), pos[Number(a)], 3 * Number(a), 'K2177strip' + a); // cap(a,b)=3a for ALL b>=position(a)
    }
  }
  // a7-row-precision published SAT witnesses (2d-a7-row-precision-20261212): cap(7,10)>=16, cap(7,11)>=17
  // (board-size box-fit; (7,9)@16 and (7,12)@18 already covered by base boxes below)
  addSrc(7, 10, 16, 'box:a7row_7x10');
  addSrc(7, 11, 17, 'box:a7row_7x11');
  // window tables
  const sw58 = J(PUB + '/tables/sw58_table.json');
  for (const [k, v] of Object.entries(sw58)) { const [w, b] = k.split(',').map(Number); addSrc(w, b, v[0], 'sw58'); }
  const sw64 = J(PUB + '/tables/sw64_table.json');
  for (const [k, v] of Object.entries(sw64)) { const [w, b] = k.split(',').map(Number); addSrc(w, b, v[0], 'sw64'); }
}
// chain 59..64 tight boxes computed from witnesses (cross-checked vs 1830z README)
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
}
// baseline(W,B): max over fitting srcs; skipSet excludes named src groups
function makeBaseline(skip) {
  const list = skip ? srcs.filter(s => !skip.has(s.src)) : srcs;
  return function (W, B) {
    let m = 0, arg = null;
    for (const s of list) {
      if ((s.w <= W && s.b <= B) || (s.w <= B && s.b <= W)) { if (s.T > m) { m = s.T; arg = s; } }
    }
    return { max: m, arg };
  };
}
const baseline = makeBaseline(null);
const baselineNo1830 = makeBaseline(new Set(['1830z']));
const baselineNo1735 = makeBaseline(new Set(['1735z']));
const baselineNo1805 = makeBaseline(new Set(['1805z']));

// ---------- window machinery (independent implementation) ----------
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
  return { W0, B0, G, T: pts.length, wm(w, b) {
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

// ---------- witness families ----------
const fams = [];
function addFam(name, pts, extra) {
  const m = makeWindowMax(pts);
  fams.push(Object.assign({ name, pts, m, W0: m.W0, B0: m.B0, T: pts.length }, extra || {}));
}
{
  // base 6
  const base = [
    ['base_77_14', 'base_cal_77_14.json', 7], ['base_7x9_16', 'base_cp5_7x9_16.json', 9],
    ['base_7x12_18', 'base_cp5_7x12_18.json', 12], ['base_8x8_15', 'base_ext88_8x8_15.json', 8],
    ['base_8x9_17', 'base_cp5_8x9_17.json', 9], ['base_9x9_16', 'base_extdiag_9x9_16.json', 9],
  ];
  for (const [nm, f, bb] of base) {
    const d = J(PUB + '/witnesses/' + f);
    addFam(nm, idxToPts(d.witness, d.b), { board: [d.a, d.b] });
  }
  // chain 8..17 (a=8 = ext88, a=9 = extdiag_9x9_16 already in base; use extdiag files 10..17)
  for (let a = 10; a <= 17; a++) {
    const d = J(PUB + '/witnesses/extdiag_' + a + 'x' + a + '_' + (a + 7) + '.json');
    addFam('chain' + a, idxToPts(d.witness, d.b), { board: [d.a, d.b] });
  }
  // extras 15..40 (witnessXY direct)
  for (let a = 15; a <= 40; a++) {
    const d = J(PUB + '/witnesses/extras_' + a + 'x' + a + '.json');
    addFam('extras' + a, d.witnessXY.map(p => [p[0], p[1]]), { board: [d.a, d.b] });
  }
  // 1520z frontier 8
  const fw = J(PUB + '/witnesses/frontier_witnesses_1520z.json');
  for (const f of fw.frontier) {
    const bb = f.box[1];
    addFam('fw1520_' + f.face[0] + 'x' + f.face[1], idxToPts(f.witness, bb), { board: f.box });
  }
  // chain 18..28 (domination check family)
  for (let a = 18; a <= 28; a++) {
    const d = J(PUB + '/witnesses/extdiag_' + a + 'x' + a + '_' + (a + 7) + '.json');
    addFam('chain' + a, idxToPts(d.witness, d.b), { board: [d.a, d.b] });
  }
}

// ---------- calibration: recompute sw58 / sw64 tables ----------
{
  const s58 = J(PUB + '/witnesses/extdiag_58x58_65.json');
  const s64 = J(PUB + '/witnesses/extdiag_64x64_71.json');
  const cal = { sw58: { n: 0, valMismatch: 0, examples: [] }, sw64: { n: 0, valMismatch: 0, examples: [] } };
  for (const [nm, d, tblPath] of [['sw58', s58, '/tables/sw58_table.json'], ['sw64', s64, '/tables/sw64_table.json']]) {
    const pubTbl = J(PUB + tblPath);
    const m = makeWindowMax(idxToPts(d.witness, d.b));
    for (const [k, v] of Object.entries(pubTbl)) {
      const [w, b] = k.split(',').map(Number);
      const r = m.wm(w, b);
      cal[nm].n++;
      if (r.max !== v[0]) { cal[nm].valMismatch++; if (cal[nm].examples.length < 5) cal[nm].examples.push({ face: [w, b], pub: v[0], mine: r.max }); }
    }
  }
  fs.writeFileSync(OUT + '/tables_check.json', JSON.stringify(cal, null, 1));
  console.log('tables_check:', JSON.stringify(cal));
}

// ---------- candidate scan ----------
const candidates = []; // {family, face:[w,b], windowMax, arg, baseline, baselineSrc}
const RANGE = 64;
for (const f of fams) {
  for (let w = 1; w <= RANGE; w++) for (let b = w; b <= RANGE; b++) {
    const r = f.m.wm(w, b);
    const bl = baseline(w, b);
    if (r.max > bl.max) candidates.push({ family: f.name, face: [w, b], windowMax: r.max, arg: r.arg, baseline: bl.max, baselineSrc: bl.arg && bl.arg.src });
  }
}
// per-face best
const byFace = {};
for (const c of candidates) {
  const k = c.face[0] + ',' + c.face[1];
  if (!byFace[k] || c.windowMax > byFace[k].windowMax) byFace[k] = c;
}
const faces = Object.values(byFace);
const claim = faces.filter(f => f.face[0] >= 7);
const reportOnly = faces.filter(f => f.face[0] < 7);
console.log('candidates total (family,face) pairs:', candidates.length);
console.log('distinct faces improved:', faces.length, ' claim range w>=7:', claim.length, ' report-only w<7:', reportOnly.length);
// family breakdown
const byFam = {};
for (const c of candidates) byFam[c.family] = (byFam[c.family] || 0) + 1;
console.log('by family:', JSON.stringify(byFam));
// w-band breakdown of claims
const band = {};
for (const f of claim) { const k = f.face[0] <= 18 ? 'w7-18' : f.face[0] <= 32 ? 'w19-32' : 'w33-64'; band[k] = (band[k] || 0) + 1; }
console.log('claim band:', JSON.stringify(band));
fs.writeFileSync(OUT + '/reaudit_candidates.json', JSON.stringify({ candidates, byFace: faces }, null, 1));
// top claims
claim.sort((a, b) => (b.windowMax - b.baseline) - (a.windowMax - a.baseline));
console.log('top 25 claims by delta:');
for (const f of claim.slice(0, 25)) console.log(' ', JSON.stringify(f));
