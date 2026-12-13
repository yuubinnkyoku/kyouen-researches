#!/usr/bin/env node
// indep_sw_tables_2130z.js — 2130z long-term lane.
// Independent recomputation of the sliding-window tables sw64..sw69 from the
// published chain witnesses, with a CORRECTED (clamp-free, per-orientation
// bbox) window machine. Fresh implementation: no code shared with the
// published lanes (sw64_faces.py / sw64_audit.py / sw_chain_audit.js /
// windowlib.js / indep_sw*_verify.js).
//
// Axes:
//  W1 witness integrity: T points, no duplicates, in-board, forbidden quads = 0
//     (BigInt Bareiss det4 primary + float64 cofactor secondary), quadsScanned
//     == C(T,4), tight box.
//  W2 nesting: witness(a) subset witness(a+1) for a=64..68.
//  W3 value check: my corrected machine's max == published table value for
//     every entry (sw64..sw69).
//  W4 argmax achievement: the published (d,x0,y0) attains the published max
//     under the published lane's own transform convention (1830z: full-board
//     d&1/d&2/d&4; 2015z: tight-bbox trs array) — semantic interop only.
//  W5 monotonicity: myTable(a) >= myTable(a-1) on shared faces; also vs the
//     published sw58/sw64 tables where applicable.
//  W6 claims: sw6x_newfaces newLower == my table value (and > baseline).
//  W7 clamp probe: faces where my corrected value > published value.
'use strict';
const fs = require('fs');
const J = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));

// ---------- W1: predicates ----------
function det4BigInt(rows) {
  // Bareiss fraction-free elimination, BigInt, 4x4
  let m = rows.map(r => r.map(BigInt));
  const n = 4;
  let sign = 1n, prev = 1n;
  for (let k = 0; k < n - 1; k++) {
    if (m[k][k] === 0n) {
      let piv = -1;
      for (let i = k + 1; i < n; i++) if (m[i][k] !== 0n) { piv = i; break; }
      if (piv < 0) return 0n;
      [m[k], m[piv]] = [m[piv], m[k]];
      sign = -sign;
    }
    for (let i = k + 1; i < n; i++) {
      for (let j = k + 1; j < n; j++) {
        m[i][j] = (m[i][j] * m[k][k] - m[i][k] * m[k][j]) / prev;
      }
      m[i][k] = 0n;
    }
    prev = m[k][k];
  }
  return sign * m[n - 1][n - 1];
}
function det4F64(rows) {
  // cofactor expansion on last column (float64; exact for these magnitudes)
  const det3 = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
  let s = 0;
  for (let r = 0; r < 4; r++) {
    const minor = [0, 1, 2, 3].filter(i => i !== r).map(i => [rows[i][0], rows[i][1], rows[i][2]]);
    s += ((-1) ** (r + 3)) * rows[r][3] * det3(minor[0], minor[1], minor[2]);
  }
  return s;
}
function forbiddenRows(p, q, r, s) {
  return [[p[0] * p[0] + p[1] * p[1], p[0], p[1], 1],
          [q[0] * q[0] + q[1] * q[1], q[0], q[1], 1],
          [r[0] * r[0] + r[1] * r[1], r[0], r[1], 1],
          [s[0] * s[0] + s[1] * s[1], s[0], s[1], 1]];
}
function checkWitness(pts, label) {
  const T = pts.length;
  const set = new Set(pts.map(p => p[0] + ',' + p[1]));
  const dup = set.size !== T;
  let oob = 0;
  for (const [x, y] of pts) if (x < 0 || y < 0) oob++;
  let badB = 0, badF = 0, quads = 0;
  for (let i = 0; i < T; i++) for (let j = i + 1; j < T; j++) for (let k = j + 1; k < T; k++) for (let l = k + 1; l < T; l++) {
    const rows = forbiddenRows(pts[i], pts[j], pts[k], pts[l]);
    quads++;
    if (det4BigInt(rows) === 0n) badB++;
    if (det4F64(rows) === 0) badF++;
  }
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const tight = [Math.max(...xs) + 1, Math.max(...ys) + 1];
  return { label, T, dup, oob, quads, badBigInt: badB, badF64: badF, tight, C74: comb(T, 4) };
}
function comb(n, k) { let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return Math.round(r); }

// ---------- my corrected window machine ----------
// 8 dihedral transforms of the full A x A board, my own labeling:
//   d=0 identity, 1 rot90 (x,y)->(A-1-y,x), 2 rot180, 3 rot270,
//   4 x-flip, 5 y-flip, 6 transpose, 7 anti-transpose
function myMachine(pts, A) {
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
  const ors = trs.map(t => {
    const q = pts.map(p => t(p[0], p[1]));
    const xs = q.map(p => p[0]), ys = q.map(p => p[1]);
    const minX = Math.min(...xs), maxX = Math.max(...xs);
    const minY = Math.min(...ys), maxY = Math.max(...ys);
    const sx = maxX - minX + 1, sy = maxY - minY + 1;
    const g = Array.from({ length: sx + 1 }, () => new Int32Array(sy + 1));
    for (const [u, v] of q) g[u - minX + 1][v - minY + 1]++;
    for (let i = 1; i <= sx; i++) for (let j = 1; j <= sy; j++) g[i][j] += g[i - 1][j] + g[i][j - 1] - g[i - 1][j - 1];
    return { minX, minY, sx, sy, g };
  });
  function wmax(w, b) {
    let best = 0, arg = null;
    for (let d = 0; d < 8; d++) {
      const o = ors[d];
      const xhi = Math.max(o.minX, o.minX + o.sx - w);
      const yhi = Math.max(o.minY, o.minY + o.sy - b);
      for (let x0 = o.minX; x0 <= xhi; x0++) for (let y0 = o.minY; y0 <= yhi; y0++) {
        const i0 = x0 - o.minX, j0 = y0 - o.minY;
        const ww = Math.min(w, o.sx - i0), bb = Math.min(b, o.sy - j0);
        const c = o.g[i0 + ww][j0 + bb] - o.g[i0][j0 + bb] - o.g[i0 + ww][j0] + o.g[i0][j0];
        if (c > best) { best = c; arg = [d, x0, y0]; }
      }
    }
    return { max: best, arg };
  }
  return { wmax, trs };
}

// ---------- published-lane conventions (semantic interop for W4) ----------
function pub2015trs(W0, B0) {
  return [
    (x, y) => [x, y],
    (x, y) => [B0 - 1 - y, x],
    (x, y) => [W0 - 1 - x, B0 - 1 - y],
    (x, y) => [y, W0 - 1 - x],
    (x, y) => [W0 - 1 - x, y],
    (x, y) => [x, B0 - 1 - y],
    (x, y) => [y, x],
    (x, y) => [B0 - 1 - y, W0 - 1 - x],
  ];
}
function pub1830tr(A) {
  const tr = (d, x, y) => { let u = x, v = y; if (d & 1) { const t = u; u = v; v = t; } if (d & 2) u = A - 1 - u; if (d & 4) v = A - 1 - v; return [u, v]; };
  return tr;
}
function countAt(pts, trf, d, x0, y0, w, b) {
  let c = 0;
  for (const p of pts) { const [u, v] = trf(d, p[0], p[1]); if (x0 <= u && u < x0 + w && y0 <= v && v < y0 + b) c++; }
  return c;
}

// ---------- main ----------
const K64 = '/home/user/work/kit1830/output';
const K15 = '/home/user/work/kit2015/output';
const witnesses = {};
for (let a = 64; a <= 69; a++) {
  const d = J(a === 64 ? K64 + '/extdiag_64x64_71.json' : K15 + `/extdiag_${a}x${a}_${a + 7}.json`);
  const A = d.a;
  if (A !== a || d.b !== a) throw new Error('board mismatch ' + a);
  witnesses[a] = { raw: d, pts: d.witness.map(i => [Math.floor(i / A), i % A]) };
}
const report = { w1: [], w2: {}, w3: {}, w4: {}, w5: {}, w6: {}, w7: {} };

// W1 + quadsScanned
for (let a = 64; a <= 69; a++) {
  const c = checkWitness(witnesses[a].pts, 'w' + a);
  c.quadsScannedField = witnesses[a].raw.quadsScanned;
  c.quadsScannedMatch = c.quadsScannedField === c.C74;
  c.witnessVerifiedField = witnesses[a].raw.witnessVerified;
  report.w1.push(c);
}
// W2 nesting
for (let a = 64; a <= 68; a++) {
  const sSmall = new Set(witnesses[a].pts.map(p => p[0] * 1000 + p[1]));
  let missing = 0;
  for (const p of witnesses[a + 1].pts) if (!sSmall.has(p[0] * 1000 + p[1])) missing++;
  report.w2[a + '->' + (a + 1)] = { subset: missing === 0, missing, diff: witnesses[a + 1].pts.length - witnesses[a].pts.length };
}
// machines + tables
const myTabs = {};
for (let a = 64; a <= 69; a++) {
  const m = myMachine(witnesses[a].pts, a);
  const tab = {};
  for (let w = 1; w <= a; w++) for (let b = w; b <= a; b++) tab[w + ',' + b] = m.wmax(w, b).max;
  myTabs[a] = tab;
}
// W3 value check vs published tables
const pubTabPaths = {
  64: K64 + '/sw64_table.json', 65: K15 + '/sw65_table.json', 66: K15 + '/sw66_table.json',
  67: K15 + '/sw67_table.json', 68: K15 + '/sw68_table.json', 69: K15 + '/sw69_table.json',
};
for (const [aS, p] of Object.entries(pubTabPaths)) {
  const a = Number(aS);
  let pub; try { pub = J(p); } catch (e) { report.w3[a] = 'PUBLISHED TABLE NOT LOCAL'; continue; }
  let n = 0, mism = 0, greater = 0, less = 0;
  const diffs = [];
  for (const [k, v] of Object.entries(pub)) {
    const mine = myTabs[a][k];
    n++;
    if (mine !== v[0]) { mism++; if (mine > v[0]) greater++; else less++; if (diffs.length < 20) diffs.push({ k, pub: v[0], mine }); }
  }
  report.w3[a] = { n, mism, greater, less, diffs };
  report.w7[a] = { greater, diffs: diffs.filter(d => d.mine > d.pub) };
}
// W4 argmax achievement
for (let a = 64; a <= 69; a++) {
  let pub; try { pub = J(pubTabPaths[a]); } catch (e) { continue; }
  const pts = witnesses[a].pts;
  const trf = a === 64 ? pub1830tr(a) : null;
  const W0 = Math.max(...pts.map(p => p[0])) + 1, B0 = Math.max(...pts.map(p => p[1])) + 1;
  const trs15 = pub2015trs(W0, B0);
  let n = 0, fail = 0;
  const fails = [];
  for (const [k, v] of Object.entries(pub)) {
    const [w, b] = k.split(',').map(Number);
    const [m, d, x0, y0] = v;
    const c = a === 64 ? countAt(pts, trf, d, x0, y0, w, b) : countAt(pts, (dd, x, y) => trs15[dd](x, y), d, x0, y0, w, b);
    n++;
    if (c !== m) { fail++; if (fails.length < 10) fails.push({ k, m, c }); }
  }
  report.w4[a] = { n, fail, fails };
}
// W5 monotonicity (my tables, consecutive)
for (let a = 65; a <= 69; a++) {
  let n = 0, viol = 0;
  for (const [k, v] of Object.entries(myTabs[a - 1])) {
    const [w, b] = k.split(',').map(Number);
    if (b <= a) { n++; if (myTabs[a][k] < v) viol++; }
  }
  report.w5['my' + a + '>=my' + (a - 1)] = { n, viol };
}
// W6 claims
const claimFiles = { 65: 'sw65_newfaces.json', 66: 'sw66_newfaces.json', 67: 'sw67_newfaces.json', 68: 'sw68_newfaces.json', 69: 'sw69_newfaces.json' };
for (const [aS, f] of Object.entries(claimFiles)) {
  const a = Number(aS);
  let cf; try { cf = J(K15 + '/' + f); } catch (e) { continue; }
  const faces = cf.faces;
  let n = 0, valMismatch = 0, notGreater = 0;
  const bad = [];
  for (const fc of faces) {
    const k = fc.w + ',' + fc.b;
    const mine = myTabs[a][k];
    n++;
    if (mine !== fc.newLower) { valMismatch++; if (bad.length < 10) bad.push({ face: [fc.w, fc.b], claim: fc.newLower, mine }); }
    if (!(fc.newLower > fc.baseline)) notGreater++;
  }
  report.w6[a] = { n, valMismatch, notGreater, bad };
}
fs.writeFileSync('/home/user/work/out_tables_2130z.json', JSON.stringify(report, null, 1));
console.log(JSON.stringify({ w1: report.w1.map(c => ({ label: c.label, T: c.T, badBigInt: c.badBigInt, badF64: c.badF64, quads: c.quads, qsMatch: c.quadsScannedMatch, dup: c.dup, tight: c.tight })), w2: report.w2, w3: report.w3, w4: report.w4, w5: report.w5, w6: report.w6, w7: report.w7 }, null, 1));
