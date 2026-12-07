#!/usr/bin/env node
// indep_verify_closure.js — independent catalog-free re-verification of the three
// 3a witnesses underlying the universal closures K_2D(5,m)=15 (m>=12),
// K_2D(6,m)=18 (m>=13), K_2D(7,m)=21 (m>=16).
//
// Method: exact BigInt 4x4 determinant |x^2+y^2, x, y, 1| for every 4-subset.
// det == 0  <=>  the 4 points are concyclic OR collinear (standard criterion).
// No circumcenter computation, no circle catalog, no floating point.
// Code-shared with NOTHING in K1783/K1784/K1790's verifier stacks.
//
// Self-tests (must all pass before any witness is checked):
//   S1: 4 points on x^2+y^2=25  -> det 0
//   S2: 4 collinear points      -> det 0
//   S3: 4 generic points       -> det != 0
//
// Usage: node indep_verify_closure.js   (runs the three built-in cases, prints JSON)
// Output: single JSON report (deterministic: no timestamps).
'use strict';

function det4(rows) {
  // cofactor expansion along the last column (all entries 1)
  const minor = (r) => {
    const res = [];
    for (let i = 0; i < 4; i++) if (i !== r) res.push([rows[i][0], rows[i][1], rows[i][2]]);
    return res;
  };
  const det3 = (m) =>
    m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
    - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
    + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
  let d = 0n;
  for (let r = 0; r < 4; r++) {
    const sign = ((r + 3) % 2 === 0) ? 1n : -1n;
    d += sign * det3(minor(r));
  }
  return d;
}

function selfTests() {
  const s1 = det4([[25n, 5n, 0n, 1n], [25n, 3n, 4n, 1n], [25n, 0n, 5n, 1n], [25n, -4n, -3n, 1n]]);
  const s2 = det4([[0n, 0n, 0n, 1n], [2n, 1n, 1n, 1n], [8n, 2n, 2n, 1n], [18n, 3n, 3n, 1n]]);
  const s3 = det4([[0n, 0n, 0n, 1n], [1n, 1n, 0n, 1n], [1n, 0n, 1n, 1n], [13n, 2n, 3n, 1n]]);
  return {
    circle_quad_zero: s1 === 0n,
    collinear_quad_zero: s2 === 0n,
    generic_quad_nonzero: s3 !== 0n,
    pass: s1 === 0n && s2 === 0n && s3 !== 0n,
  };
}

function verify(a, m, ids, label, source) {
  const N = a * m;
  if (ids.length !== 3 * a) return { label, source, error: 'size != 3a' };
  const seen = new Set(ids);
  if (seen.size !== ids.length) return { label, source, error: 'duplicate ids' };
  for (const id of ids) if (id < 0 || id >= N) return { label, source, error: 'id out of box' };
  const pts = ids.map((id) => [id % a, Math.floor(id / a)]);
  const colCnt = new Array(a).fill(0);
  for (const p of pts) colCnt[p[0]]++;
  let quads = 0;
  const violations = [];
  for (let i = 0; i < pts.length; i++)
    for (let j = i + 1; j < pts.length; j++)
      for (let k = j + 1; k < pts.length; k++)
        for (let l = k + 1; l < pts.length; l++) {
          const q = [pts[i], pts[j], pts[k], pts[l]];
          const rows = q.map((p) => [BigInt(p[0] * p[0] + p[1] * p[1]), BigInt(p[0]), BigInt(p[1]), 1n]);
          if (det4(rows) === 0n) violations.push([ids[i], ids[j], ids[k], ids[l]]);
          quads++;
        }
  return {
    label, source, box: [a, m, 1], id_convention: 'x + a*y', k: ids.length,
    quads_checked: quads, violations, violation_count: violations.length,
    safe: violations.length === 0, column_counts: colCnt,
    every_column_exactly_3: colCnt.every((c) => c === 3),
  };
}

const CASES = [
  { a: 5, m: 12, ids: [0, 3, 4, 5, 6, 10, 23, 26, 32, 36, 49, 52, 53, 57, 59],
    label: 'K1783 (5,12) k=15 3a witness', source: 'K1783 wit (m_stab(5)=12)' },
  { a: 6, m: 13, ids: [0, 2, 11, 14, 18, 28, 32, 40, 45, 47, 51, 54, 61, 63, 64, 67, 73, 77],
    label: 'K1784 (6,13) k=18 3a witness', source: 'K1784 wit (m_stab(6)=13)' },
  { a: 7, m: 16, ids: [0, 1, 4, 8, 18, 26, 29, 38, 47, 49, 52, 60, 69, 72, 80, 90, 93, 103, 105, 107, 111],
    label: 'K1790 (7,16) k=21 3a witness', source: 'K1790 wit_7x16_k21_s2 (m_stab(7)=16)' },
];

const st = selfTests();
if (!st.pass) { console.error('SELF-TEST FAIL'); process.exit(1); }
const results = CASES.map((c) => verify(c.a, c.m, c.ids, c.label, c.source));
const report = {
  experiment: 'planar-k2d-universal-closures-20261207',
  purpose: 'independent re-verification of the 3a witnesses for universal closures K_2D(a,m)=3a for m>=m_stab(a), a=5,6,7',
  method: 'exact BigInt 4x4 determinant |x^2+y^2,x,y,1| per 4-subset; det==0 <=> concyclic-or-collinear; catalog-free; circumcenter-free; no code sharing with K1783/K1784/K1790 verifiers',
  date: '2026-12-07',
  self_tests: st,
  results,
  all_safe: results.every((r) => r.safe),
  all_columns_exactly_3: results.every((r) => r.every_column_exactly_3),
};
console.log(JSON.stringify(report, null, 1));
