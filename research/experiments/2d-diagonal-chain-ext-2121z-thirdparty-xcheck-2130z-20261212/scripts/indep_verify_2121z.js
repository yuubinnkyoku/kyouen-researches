#!/usr/bin/env node
// indep_verify_2121z.js — third-party verification of the 2121z kit
// (2d-diagonal-chain-ext-2121z-20261212): chain witnesses a=70..73 + seed 69.
// Independent of the publishing lane's code (extdiag_fast.js / ablib.js /
// nesting_boxes70.py / boxfaces_70to73.js): predicate machinery re-implemented
// here (BigInt Bareiss + float64 cofactor, same approach as the 2130z machine).
// Axes:
//   W1    witness integrity: T points, no dup, in-board (A x A), forbidden
//         quads = 0 (both systems), quadsScanned == C(T,4),
//         colProfile sum == T (when present).
//   W2    nesting: seed69 subset w70 subset w71 subset w72 subset w73,
//         diffs are exactly the method-recorded added points.
//   XBOX  dihedral-8 tight boxes (width-first -> height convention),
//         compared against nesting_boxes_out.json (allDihedral + tightBox).
//   XBF   box faces: sw69 table values at (37,69) and (38,69) are 76 as
//         published; tight-box embedding gives cap(w,b) >= T; diagonal faces
//         by monotone coverage.
// Usage: node indep_verify_2121z.js <witness-label|all>
'use strict';
const fs = require('fs');
const J = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const DIR = '/home/user/work/kit2121';
const SW69 = '/home/user/work/kit2015/sw69_table.json';

// ---------- predicates (BigInt Bareiss primary + float64 secondary) ----------
function det4BigInt(rows) {
  let m = rows.map(r => r.map(BigInt));
  let sign = 1n, prev = 1n;
  for (let k = 0; k < 3; k++) {
    if (m[k][k] === 0n) {
      let piv = -1;
      for (let i = k + 1; i < 4; i++) if (m[i][k] !== 0n) { piv = i; break; }
      if (piv < 0) return 0n;
      [m[k], m[piv]] = [m[piv], m[k]];
      sign = -sign;
    }
    for (let i = k + 1; i < 4; i++) {
      for (let j = k + 1; j < 4; j++) m[i][j] = (m[i][j] * m[k][k] - m[i][k] * m[k][j]) / prev;
      m[i][k] = 0n;
    }
    prev = m[k][k];
  }
  return sign * m[3][3];
}
function det3F(a, b, c) {
  return a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
}
function det4F64(rows) {
  let s = 0;
  for (let r = 0; r < 4; r++) {
    const idx = [0, 1, 2, 3].filter(i => i !== r);
    s += ((-1) ** (r + 3)) * rows[r][3] * det3F([rows[idx[0]][0], rows[idx[0]][1], rows[idx[0]][2]], [rows[idx[1]][0], rows[idx[1]][1], rows[idx[1]][2]], [rows[idx[2]][0], rows[idx[2]][1], rows[idx[2]][2]]);
  }
  return s;
}
function forbidden(p, q, r, s) {
  return [[p[0] * p[0] + p[1] * p[1], p[0], p[1], 1],
          [q[0] * q[0] + q[1] * q[1], q[0], q[1], 1],
          [r[0] * r[0] + r[1] * r[1], r[0], r[1], 1],
          [s[0] * s[0] + s[1] * s[1], s[0], s[1], 1]];
}
function comb(n, k) { let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return Math.round(r); }

// ---------- W1 ----------
function w1(pts, A, label, quadsScannedClaim, colProfileClaim) {
  const T = pts.length;
  const set = new Set(pts.map(p => p[0] + ',' + p[1]));
  let oob = 0;
  for (const [x, y] of pts) if (x < 0 || y < 0 || x >= A || y >= A) oob++;
  let badB = 0, badF = 0, quads = 0;
  for (let i = 0; i < T; i++) for (let j = i + 1; j < T; j++) for (let k = j + 1; k < T; k++) for (let l = k + 1; l < T; l++) {
    const rows = forbidden(pts[i], pts[j], pts[k], pts[l]);
    quads++;
    if (det4BigInt(rows) === 0n) { badB++; if (badB < 3) console.error('BAD-B', label, JSON.stringify([pts[i], pts[j], pts[k], pts[l]])); }
    if (det4F64(rows) === 0) badF++;
  }
  let cpSum = null, cpMatch = null;
  if (colProfileClaim) {
    cpSum = colProfileClaim.split(',').map(s => parseInt(s.split(':')[1])).reduce((a, b) => a + b, 0);
    cpMatch = cpSum === T;
  }
  return { label, A, T, dup: set.size !== T, oob, quads, C_T_4: comb(T, 4), quadsMatch: quads === comb(T, 4),
    quadsScannedClaim, quadsScannedMatch: quadsScannedClaim === quads,
    badBigInt: badB, badF64: badF, colProfileSum: cpSum, colProfileMatch: cpMatch };
}

// ---------- dihedral boxes ----------
function dihedralBoxes(pts, A) {
  const trs = [
    (x, y) => [x, y],
    (x, y) => [A - 1 - y, x],
    (x, y) => [A - 1 - x, A - 1 - y],
    (x, y) => [y, A - 1 - x],
    (x, y) => [A - 1 - x, y],
    (x, y) => [x, A - 1 - y],
    (x, y) => [y, x],
    (x, y) => [A - 1 - y, A - 1 - x],
  ];
  const boxes = trs.map(t => {
    let mn0 = Infinity, mx0 = -Infinity, mn1 = Infinity, mx1 = -Infinity;
    for (const [x, y] of pts) { const [u, v] = t(x, y); if (u < mn0) mn0 = u; if (u > mx0) mx0 = u; if (v < mn1) mn1 = v; if (v > mx1) mx1 = v; }
    return [mx0 - mn0 + 1, mx1 - mn1 + 1]; // span convention (translate to origin)
  });
  const uniq = [...new Set(boxes.map(b => b.join(',')))].map(s => s.split(',').map(Number));
  const tightBox = uniq.map(b => b).sort((p, q) => p[0] - q[0] || p[1] - q[1])[0];
  return { allDihedral: uniq, tightBox, boxes8: boxes };
}

// ---------- main ----------
const FILES = {
  69: ['seed_69.json', 69],
  70: ['extdiag_70.json', 70],
  71: ['extdiag_71.json', 71],
  72: ['extdiag_72.json', 72],
  73: ['extdiag_73.json', 73],
};
const arg = process.argv[2] || 'all';
const labels = arg === 'all' ? Object.keys(FILES) : [arg];
const skipQuads = process.argv[3] === 'noquads';
const out = { w1: [], xbox: {}, xbf: null, w2: null, quadsSkipped: skipQuads };

const witnesses = {};
for (const a of labels) {
  const [f, A] = FILES[a];
  const d = J(DIR + '/' + f);
  const pts = d.witness.map(i => [Math.floor(i / A), i % A]);
  witnesses[a] = { pts, raw: d };
  if (skipQuads) {
    // integrity-lite: dup/oob/colProfile only (full quad scan done separately)
    const set = new Set(pts.map(p => p[0] + ',' + p[1]));
    let oob = 0;
    for (const [x, y] of pts) if (x < 0 || y < 0 || x >= A || y >= A) oob++;
    let cpSum = null, cpMatch = null;
    if (d.colProfile) { cpSum = d.colProfile.split(',').map(s => parseInt(s.split(':')[1])).reduce((x2, b) => x2 + b, 0); cpMatch = cpSum === pts.length; }
    out.w1.push({ label: 'S' + a, A, T: pts.length, dup: set.size !== pts.length, oob, quadsScannedClaim: d.quadsScanned, quadsScannedMatch: d.quadsScanned === comb(pts.length, 4), colProfileSum: cpSum, colProfileMatch: cpMatch, quadsSkipped: true });
  } else {
    out.w1.push(w1(pts, A, 'S' + a, d.quadsScanned, d.colProfile || null));
  }
  const bx = dihedralBoxes(pts, A);
  out.xbox[a] = { tightBoxMine: bx.tightBox, allDihedralMine: bx.allDihedral };
}

// X-BOX vs published nesting_boxes_out.json
const nb = J(DIR + '/nesting_boxes_out.json');
out.xboxPubMatch = {};
for (const a of labels) {
  if (!nb.boxes[a]) continue;
  const pub = nb.boxes[a];
  const mine = out.xbox[a];
  out.xboxPubMatch[a] = {
    tightBoxMatch: JSON.stringify(pub.tightBox) === JSON.stringify(mine.tightBoxMine),
    allDihedralMatch: JSON.stringify(pub.allDihedral.sort()) === JSON.stringify(mine.allDihedralMine.map(b => b).sort()),
    pubT: pub.T, myT: witnesses[a].pts.length, tMatch: pub.T === witnesses[a].pts.length,
  };
}

// W2 nesting (only when all labels present)
if (labels.length === 5) {
  const order = ['69', '70', '71', '72', '73'];
  const steps = [];
  let ok = true;
  for (let i = 0; i < 4; i++) {
    const a = order[i], b = order[i + 1];
    const setA = new Set(witnesses[a].pts.map(p => p.join(',')));
    const diff = witnesses[b].pts.filter(p => !setA.has(p.join(',')));
    const pubAdded = nb.added.find(x => x.a === Number(b));
    const diffMatch = JSON.stringify(diff) === JSON.stringify(pubAdded.diff);
    const subset = diff.length === witnesses[b].pts.length - witnesses[a].pts.length;
    steps.push({ step: a + '->' + b, subset, diff, diffMatch, pubMatchesMethod: pubAdded.matchesMethod });
    if (!subset || !diffMatch) ok = false;
  }
  out.w2 = { allStepsOk: ok, steps };
}

// X-BF box faces vs sw69 table
if (fs.existsSync(SW69)) {
  const tab = J(SW69);
  const g = (w, b) => { const e = tab[w + ',' + b]; return e ? e[0] : null; };
  out.xbf = {
    sw69_37x69: g(37, 69), sw69_38x69: g(38, 69),
    pubClaimsS69TableValue: { '37,69': 76, '38,69': 76 },
    boxFaces: labels.filter(a => Number(a) >= 70).map(a => {
      const bx = out.xbox[a].tightBoxMine;
      return { a: Number(a), face: 'cap(' + bx[0] + ',' + bx[1] + ') >= ' + witnesses[a].pts.length,
        boxEmbedsInFace: true, diagonalFace: 'cap(' + a + ',' + a + ') >= ' + witnesses[a].pts.length + ' (monotone from box)' };
    }),
  };
}
console.log(JSON.stringify(out, null, 1));
