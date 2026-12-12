// indep_xcheck_1915z.js — 第三者検証（2026-12-12・長期レーン 2020zセッション）
// 対象: research/experiments/2d-window-restriction-complete-baseline-1915z-20261212
// 完全独立実装: 出版キットscripts（windowlib.js/reaudit.js/reaudit2.js）とコード共有ゼロ。
//  - 独自パーサ（face表7種・box源・窓表・証人族）
//  - 独自窓機械: clampなし・transformごとの bbox サイズで配置域を正確に掃引
//    （出版実装は WW=min(w,W0) クランプで非正方形族の回転orientationを過小評価し得る;
//      本実装はそれを検出するのが一目的）
//  - 独立述語: BigInt Bareiss（主）+ float64 余因子展開（副）の2系統
//  - 独自 baseline 構成 + 全候補スキャン（59族 × w=1..64, b=w..64）
"use strict";
const fs = require("fs");
const path = require("path");
// paths (override via env; defaults assume repo layout, run from <kit>/scripts/)
const PUB = process.env.KY_PUB || path.join(__dirname, "..", "pub");
const OUT = process.env.KY_OUT || path.join(__dirname, "..", "output");
const KIT1915Z = process.env.KY_KIT1915Z
  || path.join(__dirname, "..", "..", "2d-window-restriction-complete-baseline-1915z-20261212");
fs.mkdirSync(OUT, { recursive: true });
const J = (p) => JSON.parse(fs.readFileSync(p, "utf8"));

// ---------------- baseline sources ----------------
const srcs = [];
const addSrc = (w, b, T, src) => { if (T > 0) srcs.push({ w, b, T, src }); };
{
  // face tables (own per-schema parsers)
  for (const f of J(PUB + "/faces/faces_1520z_83.json").faces) addSrc(f.face[0], f.face[1], f.newLower, "1520z");
  for (const f of J(PUB + "/faces/faces_1555z_44.json").faces) addSrc(f.face[0], f.face[1], f.newLower, "1555z");
  for (const r of J(PUB + "/faces/faces_1645z_218.json").results) addSrc(r.face[0], r.face[1], r.T, "1645z");
  for (const f of J(PUB + "/faces/faces_1710z_28.json").faces) addSrc(f.face[0], f.face[1], f.newLower, "1710z");
  const t1735 = J(PUB + "/faces/faces_1735z_298.json");
  for (const f of t1735.faces) addSrc(f.face[0], f.face[1], f.newLower, "1735z");
  for (const f of t1735.diagonal) addSrc(f.face[0], f.face[1], f.newLower, "1735z");
  for (const r of J(PUB + "/faces/faces_1805z_30.json").results) addSrc(r.face[0], r.face[1], r.windowMax, "1805z");
  for (const f of J(PUB + "/faces/faces_1830z_334.json").faces) addSrc(f.w, f.b, f.newLower, "1830z");
  // box sources
  for (const e of J(PUB + "/boxes/boxes_1520z_36.json").witnesses)
    for (const t of e.tightBoxes) addSrc(t[0], t[1], e.T, "box:" + e.source);
  for (const [a, e] of Object.entries(J(PUB + "/boxes/boxes_29to51.json")))
    for (const t of e.boxes) addSrc(t[0], t[1], e.T, "box:chain" + a);
  for (const [a, e] of Object.entries(J(PUB + "/boxes/boxes_52to58.json")))
    for (const t of e.boxes) addSrc(t[0], t[1], e.T, "box:chain" + a);
  addSrc(7, 9, 16, "box:base77_9"); addSrc(7, 12, 18, "box:base77_12"); addSrc(8, 9, 17, "box:base88_9");
  // K2160 row6 (verified against K2177 published completion table row a=6, b=6..14)
  const row6 = [11, 13, 13, 14, 15, 16, 17, 18, 18];
  for (let i = 0; i < 9; i++) addSrc(6, 6 + i, row6[i], "K2160row6");
  // K2177 rows 1..6 completion table (verified against published K2177 item §2)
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
  // a7-row-precision SAT witnesses
  addSrc(7, 10, 16, "box:a7row_7x10"); addSrc(7, 11, 17, "box:a7row_7x11");
  // window tables
  for (const [k, v] of Object.entries(J(PUB + "/tables/sw58_table.json"))) {
    const [w, b] = k.split(",").map(Number); addSrc(w, b, v[0], "sw58");
  }
  for (const [k, v] of Object.entries(J(PUB + "/tables/sw64_table.json"))) {
    const [w, b] = k.split(",").map(Number); addSrc(w, b, v[0], "sw64");
  }
}
// chain 59..64 tight boxes from witnesses (own tight-box enumeration)
const tightBoxes = (pts) => {
  const W0 = Math.max(...pts.map(p => p[0])) + 1, B0 = Math.max(...pts.map(p => p[1])) + 1;
  const T = [
    (x, y) => [x, y], (x, y) => [B0 - 1 - y, x], (x, y) => [W0 - 1 - x, B0 - 1 - y], (x, y) => [y, W0 - 1 - x],
    (x, y) => [W0 - 1 - x, y], (x, y) => [x, B0 - 1 - y], (x, y) => [y, x], (x, y) => [B0 - 1 - y, W0 - 1 - x],
  ];
  const set = new Set();
  for (const t of T) {
    const q = pts.map(p => t(p[0], p[1]));
    const w = Math.max(...q.map(p => p[0])) - Math.min(...q.map(p => p[0])) + 1;
    const b = Math.max(...q.map(p => p[1])) - Math.min(...q.map(p => p[1])) + 1;
    set.add(Math.min(w, b) + "," + Math.max(w, b));
  }
  return [...set].map(s => s.split(",").map(Number));
};
const idxToPts = (idx, boardB) => idx.map(i => [Math.floor(i / boardB), i % boardB]);
for (let a = 59; a <= 64; a++) {
  const d = J(PUB + "/witnesses/extdiag_" + a + "x" + a + "_" + (a + 7) + ".json");
  for (const t of tightBoxes(idxToPts(d.witness, d.b))) addSrc(t[0], t[1], d.T, "box:chain" + a);
}

// baseline: box-fit with transpose
const baselineOf = (list) => (W, B) => {
  let m = 0, arg = null;
  for (const s of list) if ((s.w <= W && s.b <= B) || (s.w <= B && s.b <= W)) if (s.T > m) { m = s.T; arg = s; }
  return { max: m, arg };
};
const baseline = baselineOf(srcs);

// ---------------- window machinery (independent, no clamp) ----------------
// transform list identical as a group (dihedral of the source board), own construction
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
  // per-transform: shifted point lists and prefix grids over their own bbox
  const views = transformsOf(W0, B0).map(t => {
    const q = pts.map(p => t(p[0], p[1]));
    const Xd = Math.max(...q.map(p => p[0])) + 1, Yd = Math.max(...q.map(p => p[1])) + 1;
    // prefix grid, (Xd+1) x (Yd+1), row-major over x
    const g = new Int32Array((Xd + 1) * (Yd + 1));
    for (const [X, Y] of q) g[(X + 1) * (Yd + 1) + (Y + 1)] = 1;
    for (let i = 1; i <= Xd; i++) for (let j = 1; j <= Yd; j++)
      g[i * (Yd + 1) + j] += g[(i - 1) * (Yd + 1) + j] + g[i * (Yd + 1) + (j - 1)] - g[(i - 1) * (Yd + 1) + (j - 1)];
    return { q, Xd, Yd, g };
  });
  return {
    W0, B0, T: pts.length,
    wm(w, b) { // max points in any axis-aligned w x b window over all 8 transforms + translations
      // per-transform extents; window edges clipped to the transform's own bbox
      // (window wider/taller than the bbox simply covers the whole bbox in that axis)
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
    extract(d, x0, y0, w, b) { // points of transform d inside window, shifted to origin
      const { q, Xd, Yd } = views[d];
      return q.filter(([X, Y]) => X >= x0 && X < x0 + w && Y >= y0 && Y < y0 + b)
        .map(([X, Y]) => [X - x0, Y - y0]);
    },
  };
}

// ---------------- witness families (59) ----------------
const fams = [];
const addFam = (name, pts) => fams.push({ name, pts, m: windowMachine(pts) });
{
  const base = [
    ["base_77_14", "base_cal_77_14.json"], ["base_7x9_16", "base_cp5_7x9_16.json"],
    ["base_7x12_18", "base_cp5_7x12_18.json"], ["base_8x8_15", "base_ext88_8x8_15.json"],
    ["base_8x9_17", "base_cp5_8x9_17.json"], ["base_9x9_16", "base_extdiag_9x9_16.json"],
  ];
  for (const [nm, f] of base) { const d = J(PUB + "/witnesses/" + f); addFam(nm, idxToPts(d.witness, d.b)); }
  for (let a = 10; a <= 17; a++) { const d = J(PUB + "/witnesses/extdiag_" + a + "x" + a + "_" + (a + 7) + ".json"); addFam("chain" + a, idxToPts(d.witness, d.b)); }
  for (let a = 15; a <= 40; a++) { const d = J(PUB + "/witnesses/extras_" + a + "x" + a + ".json"); addFam("extras" + a, d.witnessXY.map(p => [p[0], p[1]])); }
  for (const f of J(PUB + "/witnesses/frontier_witnesses_1520z.json").frontier)
    addFam("fw1520_" + f.face[0] + "x" + f.face[1], idxToPts(f.witness, f.box[1]));
  for (let a = 18; a <= 28; a++) { const d = J(PUB + "/witnesses/extdiag_" + a + "x" + a + "_" + (a + 7) + ".json"); addFam("chain" + a, idxToPts(d.witness, d.b)); }
}

// ---------------- predicates (2 independent systems) ----------------
// primary: BigInt Bareiss fraction-free elimination (exact, no floating point)
function det4BigInt(m) {
  const M = m.map(r => r.map(BigInt));
  const n = 4;
  let sign = 1n, prev = 1n;
  for (let k = 0; k < n - 1; k++) {
    if (M[k][k] === 0n) {
      let piv = -1;
      for (let i = k + 1; i < n; i++) if (M[i][k] !== 0n) { piv = i; break; }
      if (piv < 0) return 0n;
      [M[k], M[piv]] = [M[piv], M[k]]; sign = -sign;
    }
    for (let i = k + 1; i < n; i++) {
      for (let j = k + 1; j < n; j++)
        M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) / prev;
    }
    prev = M[k][k];
  }
  return sign * M[n - 1][n - 1];
}
// secondary: float64 cofactor expansion along row 0 (exact: |det| < 2^53 for coords <= 64)
function det4Float(m) {
  const d3 = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
  return m[0][0] * d3([m[1][1], m[1][2], m[1][3]], [m[2][1], m[2][2], m[2][3]], [m[3][1], m[3][2], m[3][3]])
    - m[0][1] * d3([m[1][0], m[1][2], m[1][3]], [m[2][0], m[2][2], m[2][3]], [m[3][0], m[3][2], m[3][3]])
    + m[0][2] * d3([m[1][0], m[1][1], m[1][3]], [m[2][0], m[2][1], m[2][3]], [m[3][0], m[3][1], m[3][3]])
    - m[0][3] * d3([m[1][0], m[1][1], m[1][2]], [m[2][0], m[2][1], m[2][2]], [m[3][0], m[3][1], m[3][2]]);
}
const rowsOf = (pts) => pts.map(([x, y]) => [x * x + y * y, x, y, 1]);
function verifyQuads(pts) { // returns {violBigInt, violFloat, checked}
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

// ---------------- self-tests ----------------
{
  const sq = [[0, 0], [1, 0], [0, 1], [1, 1]].map(([x, y]) => [x * x + y * y, x, y, 1]);
  const col = [[0, 0], [1, 0], [2, 0], [3, 0]].map(([x, y]) => [x * x + y * y, x, y, 1]);
  const gen = [[0, 0], [1, 0], [0, 1], [2, 3]].map(([x, y]) => [x * x + y * y, x, y, 1]);
  const okP = det4BigInt(sq) === 0n && det4BigInt(col) === 0n && det4BigInt(gen) !== 0n
    && det4Float(sq) === 0 && det4Float(col) === 0 && det4Float(gen) !== 0;
  console.log("self-test predicates:", okP ? "PASS" : "FAIL");
  if (!okP) process.exit(1);
  const brute = (pts, w, b) => {
    const W0 = Math.max(...pts.map(p => p[0])) + 1, B0 = Math.max(...pts.map(p => p[1])) + 1;
    let best = 0;
    for (const t of transformsOf(W0, B0)) {
      const q = pts.map(p => t(p[0], p[1]));
      const Xd = Math.max(...q.map(p => p[0])) + 1, Yd = Math.max(...q.map(p => p[1])) + 1;
      for (let x0 = -3; x0 <= Xd + 2; x0++) for (let y0 = -3; y0 <= Yd + 2; y0++) {
        let c = 0;
        for (const [X, Y] of q) if (X >= x0 && X < x0 + w && Y >= y0 && Y < y0 + b) c++;
        if (c > best) best = c;
      }
    }
    return best;
  };
  const testPts = [[0, 0], [1, 0], [2, 0], [0, 1], [1, 1], [0, 2], [5, 5], [6, 5], [5, 6], [10, 3], [3, 10], [7, 7], [8, 8]];
  let mm = 0;
  const mach = windowMachine(testPts);
  for (let w = 1; w <= 14; w++) for (let b = w; b <= 14; b++) {
    const mine = mach.wm(w, b).max, bf = brute(testPts, w, b);
    if (mine !== bf) { mm++; console.log("machine brute mismatch", w, b, mine, bf); }
  }
  const fw = fams.find(f => f.name.startsWith("fw1520"));
  const mfw = windowMachine(fw.pts);
  for (let w = 1; w <= 20; w++) for (let b = w; b <= 30; b++) {
    const mine = mfw.wm(w, b).max, bf = brute(fw.pts, w, b);
    if (mine !== bf) { mm++; console.log("fw machine brute mismatch", w, b, mine, bf); }
  }
  const ex32 = fams.find(f => f.name === "extras32");
  const m32 = windowMachine(ex32.pts);
  for (let w = 1; w <= 32; w++) for (let b = w; b <= 33; b++) {
    const mine = m32.wm(w, b).max, bf = brute(ex32.pts, w, b);
    if (mine !== bf) { mm++; console.log("extras32 machine brute mismatch", w, b, mine, bf); }
  }
  console.log("self-test window machine vs brute (incl. negative placements):", mm === 0 ? "PASS" : "FAIL", "mismatches=" + mm);
  if (mm) process.exit(1);
}

// ---------------- X2: sw58 / sw64 table reproduction ----------------
{
  const s58 = J(PUB + "/witnesses/extdiag_58x58_65.json");
  const s64 = J(PUB + "/witnesses/extdiag_64x64_71.json");
  const res = {};
  for (const [nm, d, tbl] of [["sw58", s58, "/tables/sw58_table.json"], ["sw64", s64, "/tables/sw64_table.json"]]) {
    const m = windowMachine(idxToPts(d.witness, d.b));
    let n = 0, mm = 0, over = 0, under = 0; const ex = [];
    for (const [k, v] of Object.entries(J(PUB + tbl))) {
      const [w, b] = k.split(",").map(Number);
      const mine = m.wm(w, b).max; n++;
      if (mine !== v[0]) {
        mm++; if (mine > v[0]) over++; else under++;
        if (ex.length < 8) ex.push({ face: [w, b], pub: v[0], mine, dir: mine > v[0] ? "PUB-UNDERCOUNT" : "MINE-LOW" });
      }
    }
    res[nm] = { n, valMismatch: mm, pubUndercount: over, mineLow: under, examples: ex };
  }
  fs.writeFileSync(OUT + "/x2_tables_check.json", JSON.stringify(res, null, 1));
  console.log("X2 sw58/sw64 reproduction:", JSON.stringify(res));
}

// ---------------- X3: full candidate scan (59 families x w=1..64) ----------------
const RANGE = 64;
const candidates = [];
for (const f of fams) {
  for (let w = 1; w <= RANGE; w++) for (let b = w; b <= RANGE; b++) {
    const r = f.m.wm(w, b);
    if (r.max > 0) {
      const bl = baseline(w, b);
      if (r.max > bl.max) candidates.push({ family: f.name, face: [w, b], windowMax: r.max, arg: r.arg, baseline: bl.max, baselineSrc: bl.arg && bl.arg.src });
    }
  }
}
const byFace = {};
for (const c of candidates) {
  const k = c.face[0] + "," + c.face[1];
  if (!byFace[k] || c.windowMax > byFace[k].windowMax) byFace[k] = c;
}
const myFaces = Object.values(byFace);
const myClaims = myFaces.filter(f => f.face[0] >= 7);
const myReportOnly = myFaces.filter(f => f.face[0] < 7);
fs.writeFileSync(OUT + "/x3_scan.json", JSON.stringify({
  nCandidates: candidates.length, nFaces: myFaces.length, nClaims: myClaims.length, nReportOnly: myReportOnly.length,
  claims: myClaims, reportOnly: myReportOnly,
}, null, 1));
console.log("X3 scan: candidates(family,face)=", candidates.length, " distinct faces=", myFaces.length,
  " claims(w>=7)=", myClaims.length, " reportOnly(w<7)=", myReportOnly.length);

// ---------------- X4: compare with published 81 claims ----------------
const pub = JSON.parse(fs.readFileSync(path.join(KIT1915Z, "newfaces_1915z.json"), "utf8"));
const pubClaims = pub.claims;
const key = (f) => f.face[0] + "," + f.face[1];
const myByKey = {}; for (const c of myClaims) myByKey[key(c)] = c;
const diffs = [];
for (const p of pubClaims) {
  const c = myByKey[key(p)];
  if (!c) { diffs.push({ face: p.face, issue: "MISSING in independent scan" }); continue; }
  if (c.windowMax !== p.newLower) diffs.push({ face: p.face, issue: "windowMax", pub: p.newLower, mine: c.windowMax });
  if (c.baseline !== p.baseline) diffs.push({ face: p.face, issue: "baseline", pub: p.baseline, mine: c.baseline });
  if (c.family !== p.family) diffs.push({ face: p.face, issue: "family(tie?)", pub: p.family, mine: c.family });
}
const pubByKey = {}; for (const p of pubClaims) pubByKey[key(p)] = p;
const extra = myClaims.filter(c => !pubByKey[key(c)]);
fs.writeFileSync(OUT + "/x4_claim_compare.json", JSON.stringify({
  pubN: pubClaims.length, myN: myClaims.length, diffs, extraFaces: extra,
}, null, 1));
console.log("X4 claim comparison: pub=81 mine=", myClaims.length, " diffs=", diffs.length, " extraFaces=", extra.length);
if (diffs.length) console.log("X4 DIFFS:", JSON.stringify(diffs.slice(0, 10)));
if (extra.length) console.log("X4 EXTRA:", JSON.stringify(extra.map(e => ({ face: e.face, windowMax: e.windowMax, baseline: e.baseline, family: e.family }))));
console.log("X4 reportOnly(w<7) faces:", JSON.stringify(myReportOnly.map(f => ({ face: f.face, windowMax: f.windowMax, family: f.family }))));

// ---------------- X5: witness verification (81 published witnesses) ----------------
{
  let allOK = true; const bad = [];
  let totalQuads = 0;
  for (const p of pubClaims) {
    const [w, b] = p.face;
    const xy = p.witnessXY;
    const rec = { face: p.face };
    // a. count / in-bounds / no-dup
    rec.count = xy.length; rec.countEqT = xy.length === p.newLower;
    let inb = true, dup = false; const seen = new Set();
    for (const [x, y] of xy) {
      if (!(x >= 0 && x < w && y >= 0 && y < b)) inb = false;
      const k = x + "," + y; if (seen.has(k)) dup = true; seen.add(k);
    }
    rec.inBounds = inb; rec.noDup = !dup;
    // b. provenance: witness == (some transform of family) ∩ [0,w)×[0,b) after shift
    //    (window-subset regeneration semantics, order-insensitive set comparison)
    const fam = fams.find(f => f.name === p.family);
    let prov = false;
    if (fam) {
      const wset = new Set(xy.map(q => q.join(",")));
      const [x1, y1] = xy[0];
      const W0 = fam.m.W0, B0 = fam.m.B0;
      for (const t of transformsOf(W0, B0)) {
        const q = fam.pts.map(pt => t(pt[0], pt[1]));
        for (const [qx, qy] of q) {
          const ox = qx - x1, oy = qy - y1;
          if (ox < 0 || oy < 0) continue;
          const inWin = q.filter(([X, Y]) => X >= ox && X < ox + w && Y >= oy && Y < oy + b)
            .map(([X, Y]) => [X - ox, Y - oy]);
          if (inWin.length !== xy.length) continue;
          let eq = true;
          for (const z of inWin) if (!wset.has(z.join(","))) { eq = false; break; }
          if (eq) { prov = true; break; }
        }
        if (prov) break;
      }
    }
    rec.provenanceFromFamily = prov;
    // c. predicates (BigInt Bareiss primary + float64 secondary)
    const vq = verifyQuads(xy);
    totalQuads += vq.checked;
    rec.quads = vq.checked; rec.violBigInt = vq.violBigInt; rec.violFloat = vq.violFloat;
    // d. improvement over complete baseline + lemma S
    const bl = baseline(w, b);
    rec.myBaseline = bl.max; rec.improvement = p.newLower > bl.max;
    rec.lemmaS = Math.floor((3 * w + 2 * b - 3) / 2); rec.lemaSok = p.newLower <= rec.lemmaS;
    const ok = rec.countEqT && rec.inBounds && rec.noDup && prov && vq.violBigInt === 0 && vq.violFloat === 0 && rec.improvement && rec.lemaSok;
    if (!ok) { allOK = false; bad.push({ face: p.face, rec, firstBad: vq.firstBad }); }
  }
  fs.writeFileSync(OUT + "/x5_witness_verify.json", JSON.stringify({ n: pubClaims.length, allOK, totalQuads, bad }, null, 1));
  console.log("X5 witness verification: n=", pubClaims.length, " allOK=", allOK, " totalQuads=", totalQuads, " bad=", bad.length);
  if (bad.length) console.log("X5 BAD:", JSON.stringify(bad.slice(0, 5)));
}

// ---------------- X6: overclaim check reproduction ----------------
{
  const CHAIN59_64 = new Set([59, 60, 61, 62, 63, 64].map(a => "box:chain" + a));
  const inc = (pred) => baselineOf(srcs.filter(pred));
  const B1735 = inc(s => ["1520z", "1555z", "1645z", "1710z"].includes(s.src) ||
    (s.src.startsWith("box:") && !CHAIN59_64.has(s.src)) || s.src === "K2160row6" || s.src.startsWith("K2177"));
  const B1805 = inc(s => ["1520z", "1555z", "1645z", "1710z", "1735z", "sw58"].includes(s.src) ||
    (s.src.startsWith("box:") && !CHAIN59_64.has(s.src)) || s.src === "K2160row6" || s.src.startsWith("K2177"));
  const B1830 = inc(s => ["1520z", "1555z", "1645z", "1710z", "1735z", "sw58", "1805z"].includes(s.src) ||
    s.src.startsWith("box:") || s.src === "K2160row6" || s.src.startsWith("K2177"));
  const res = [];
  {
    const t = J(PUB + "/faces/faces_1735z_298.json");
    const list = t.faces.concat(t.diagonal);
    let oc = 0, mn = 1e9; const ex = [];
    for (const f of list) { if (f.newLower < mn) mn = f.newLower; const B = B1735(f.face[0], f.face[1]); if (f.newLower <= B.max) { oc++; if (ex.length < 3) ex.push({ face: f.face, v: f.newLower, B: B.max }); } }
    res.push({ label: "1735z_298", n: list.length, overclaims: oc, minNewLower: mn, ex });
  }
  {
    const list = J(PUB + "/faces/faces_1805z_30.json").results;
    let oc = 0, mn = 1e9; const ex = [];
    for (const r of list) { if (r.windowMax < mn) mn = r.windowMax; const B = B1805(r.face[0], r.face[1]); if (r.windowMax <= B.max) { oc++; if (ex.length < 3) ex.push({ face: r.face, v: r.windowMax, B: B.max }); } }
    res.push({ label: "1805z_30", n: list.length, overclaims: oc, minNewLower: mn, ex });
  }
  {
    const list = J(PUB + "/faces/faces_1830z_334.json").faces;
    let oc = 0, mn = 1e9; const ex = [];
    for (const f of list) { if (f.newLower < mn) mn = f.newLower; const B = B1830(f.w, f.b); if (f.newLower <= B.max) { oc++; if (ex.length < 3) ex.push({ face: [f.w, f.b], v: f.newLower, B: B.max }); } }
    res.push({ label: "1830z_334", n: list.length, overclaims: oc, minNewLower: mn, ex });
  }
  fs.writeFileSync(OUT + "/x6_overclaim.json", JSON.stringify(res, null, 1));
  console.log("X6 overclaim:", JSON.stringify(res.map(r => ({ label: r.label, n: r.n, overclaims: r.overclaims, minNewLower: r.minNewLower }))));
}

// ---------------- X7: 1805z 30-face crosscheck ----------------
{
  const list = J(PUB + "/faces/faces_1805z_30.json").results;
  const ex = fams.filter(f => /^extras(19|2\d|3\d|40)$/.test(f.name));
  let mm = 0; const det = [];
  for (const r of list) {
    let best = 0, arg = null;
    for (const f of ex) { const m = f.m.wm(r.face[0], r.face[1]); if (m.max > best) { best = m.max; arg = f.name; } }
    if (best !== r.windowMax) mm++;
    det.push({ face: r.face, pub: r.windowMax, mine: best, mineArg: arg });
  }
  fs.writeFileSync(OUT + "/x7_crosscheck_1805z.json", JSON.stringify({ n: list.length, valMismatch: mm, details: det }, null, 1));
  console.log("X7 1805z crosscheck: n=", list.length, " valMismatch=", mm);
}
console.log("DONE indep_xcheck_1915z.js");
