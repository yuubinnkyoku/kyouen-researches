#!/usr/bin/env node
// q4_delta_limit.js — 3xm q=4 deficiency limit theorem verification.
// Claim: delta(m) = 18/m + O(1/m^2), i.e. lim delta(m)*m = 18, where
//   delta(m) = 1 - F(m)/C(m,3)^3  (row-full 9-stone unsafe probability).
// Synthesis: K1671 (Bonferroni delta1-delta2 <= delta <= delta1, delta2=O(1/m^2))
//   + K2054 (N211 = Theta(m^2) unconditional; N220 = T22 exact quasipolynomial)
//   + elementary: delta1*m = 36*N220/(m(m-1)^2) + 54*N211/(m^2(m-1)) -> 18.
// This script: (A) brute-force atom census m=4..14 vs template method + N220 form;
// (B) exact delta1 for m=7..23 vs K1671 published table;
// (C) delta*m from published F(m) m=5..23 (K1658/K1670) vs 18, Bonferroni sandwich;
// (D) extended series delta1*m, split 220/211, up to m=2000.
'use strict';
const { execFileSync } = require('child_process');

// ---------- exact integer helpers ----------
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
class Frac {
  constructor(n, d) { if (d === 0n) throw new Error('zero denom'); if (d < 0n) { n = -n; d = -d; } const g = gcd(n < 0n ? -n : n, d) || 1n; this.n = n / g; this.d = d / g; }
  add(o) { return new Frac(this.n * o.d + o.n * this.d, this.d * o.d); }
  mul(o) { return new Frac(this.n * o.n, this.d * o.d); }
  toNumber() { return Number(this.n) / Number(this.d); }
}
const B = (x) => BigInt(x);
function C_big(n, k) { // binomial BigInt
  if (k < 0 || k > n) return 0n;
  let r = 1n; for (let i = 0; i < k; i++) r = r * B(n - i) / B(i + 1); return r;
}

// ---------- geometry: 4x4 determinant (concyclic-or-collinear) ----------
function det4(rows) { // rows: [[x2y2,x,y,1],...]
  const det3 = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
  let s = 0;
  for (let r = 0; r < 4; r++) {
    const minor = [];
    for (let i = 0; i < 4; i++) if (i !== r) minor.push([rows[i][0], rows[i][1], rows[i][2]]);
    s += ((r % 2 === 0) ? 1 : -1) * rows[r][3] * det3(minor[0], minor[1], minor[2]);
  }
  return s;
}
function concyclic(pts) { // 4 pts, true iff on common circle or line
  const rows = pts.map(([x, y]) => [x * x + y * y, x, y, 1]);
  return det4(rows) === 0;
}

// ---------- A. brute-force atom census (m <= 14) ----------
function bruteCensus(m) {
  const cells = [];
  for (let y = 0; y < 3; y++) for (let x = 0; x < m; x++) cells.push([x, y]);
  let n220 = 0, n211 = 0, nOther = 0, nCollinear4 = 0;
  const N = cells.length;
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) for (let l = k + 1; l < N; l++) {
    const pts = [cells[i], cells[j], cells[k], cells[l]];
    const rc = [0, 0, 0];
    for (const [, y] of pts) rc[y]++;
    if (rc[0] === 4 || rc[1] === 4 || rc[2] === 4) { nCollinear4++; continue; } // 4-in-a-row: line, not circle-atom
    if (rc.some(c => c > 2)) continue; // (3,1,0) etc: 3 in a row -> not concyclic (line meets circle <=2) -> det!=0 anyway; skip early
    if (!concyclic(pts)) continue;
    const mx = Math.max(...rc), mn = Math.min(...rc);
    if (mx === 2 && mn === 0) n220++;
    else if (rc.includes(2) && mx === 2) n211++;
    else nOther++;
  }
  return { m, n220, n211, nOther, nCollinear4 };
}

// ---------- N220 closed form: 3 * sum_sigma f(sigma)^2 ----------
function n220Closed(m) {
  const f = new Array(2 * m - 1).fill(0);
  for (let x = 0; x < m; x++) for (let y = x + 1; y < m; y++) f[x + y]++;
  let s = 0;
  for (const v of f) s += v * v;
  return 3 * s;
}

// ---------- N211 template method ----------
// templates (g0,g1,g2) >= 0 with 2*g1^2 = g0^2 + g2^2 + 8 (row codes = 2|x-h|).
// For 2-point row r (g_r >= 1), u = a+b in [g_r, 2m-2-g_r], u === g_r (mod 2)
// (all codes share parity); other rows: point x = (u +- g_y)/2 in range.
function n211Template(m) {
  const isSq = (v) => { const s = Math.sqrt(v); return Number.isInteger(s) ? s : -1; };
  let total = 0;
  const templates = [];
  const G = 2 * m - 2;
  for (let g1 = 1; g1 <= G; g1++) {
    const t = 2 * g1 * g1 - 8;
    for (let g0 = 0; g0 <= G; g0++) {
      const v = t - g0 * g0;
      if (v < 0) break;
      const g2 = isSq(v);
      if (g2 < 0 || g2 > G) continue;
      templates.push([g0, g1, g2]);
    }
  }
  for (const [g0, g1, g2] of templates) {
    for (let r = 0; r < 3; r++) {
      const g = [g0, g1, g2];
      const U = g[r];
      if (U < 1) continue;
      const s = (r === 0) ? 1 : 0; // other rows
      const t2 = (r === 2) ? 1 : 2;
      const gs = g[s], gt = g[t2];
      const n = (u, gy) => {
        if (gy === 0) { const x = u / 2; return (x >= 0 && x <= m - 1) ? 1 : 0; }
        let c = 0;
        for (const sg of [1, -1]) { const x = (u + sg * gy) / 2; if (x >= 0 && x <= m - 1) c++; }
        return c;
      };
      for (let u = U; u <= 2 * m - 2 - U; u += 2) {
        const ns = n(u, gs), nt = n(u, gt);
        if (ns && nt) total += ns * nt;
      }
    }
  }
  return { total, nTemplates: templates.length };
}

// ---------- delta1 exact (Frac) ----------
function delta1Exact(m, n220, n211) {
  const C3 = C_big(m, 3);
  const D = C3 * C3 * C3;
  // p220 = 36/(m^2 (m-1)^2); p211 = 54/(m^3 (m-1))
  const p220n = B(n220) * 36n * D / (B(m) * B(m) * B(m - 1) * B(m - 1));
  const p211n = B(n211) * 54n * D / (B(m) * B(m) * B(m) * B(m - 1));
  const num = p220n + p211n;
  return new Frac(num, D);
}

// ---------- published tables ----------
const F_PUB = { 5: 0, 6: 0, 7: 64, 8: 976, 9: 7672, 10: 40464, 11: 176142, 12: 616932, 13: 1893812, 14: 5008216, 15: 12101634, 16: 26963000, 17: 56234638, 18: 110171692, 19: 205503226, 20: 368238420, 21: 638505962, 22: 1067600836, 23: 1739360778 };
const K1671_DELTA1 = { 7: 5.7376, 10: 3.4453, 13: 2.3630, 16: 1.7764, 18: 1.5183, 20: 1.3289, 21: 1.2475, 23: 1.1144 };
const K1671_DELTA2 = { 7: 18.262, 10: 6.564, 13: 3.112, 16: 1.746, 18: 1.269, 20: 0.967, 21: 0.851, 23: 0.678 };
const K1671_ATOMS = { 7: 250, 10: 687, 13: 1427, 16: 2562, 18: 3579, 20: 4850, 21: 5575, 23: 7254 };

// ---------- main ----------
const out = { partA: [], partB: [], partC: [], partD: [] };

// A: brute vs template vs closed form, m=4..14
for (let m = 4; m <= 14; m++) {
  const br = bruteCensus(m);
  const tp = n211Template(m);
  const cf = n220Closed(m);
  out.partA.push({
    m, bruteN220: br.n220, bruteN211: br.n211, bruteOther: br.nOther,
    templateN211: tp.total, closedN220: cf,
    n220Match: br.n220 === cf, n211Match: br.n211 === tp.total,
    totalAtoms: br.n220 + br.n211,
    k1671Atoms: K1671_ATOMS[m] !== undefined ? K1671_ATOMS[m] : null,
    atomsMatchK1671: K1671_ATOMS[m] !== undefined ? (br.n220 + br.n211) === K1671_ATOMS[m] : null,
  });
}

// B: exact delta1 m=7..23 vs K1671
for (let m = 7; m <= 23; m++) {
  const n220 = n220Closed(m);
  const n211 = n211Template(m).total;
  const d1 = delta1Exact(m, n220, n211);
  const pub = K1671_DELTA1[m];
  out.partB.push({
    m, n220, n211, totalAtoms: n220 + n211,
    atomsMatchK1671: K1671_ATOMS[m] !== undefined ? (n220 + n211) === K1671_ATOMS[m] : null,
    delta1: d1.toNumber(), delta1Num: `${d1.n}/${d1.d}`,
    k1671Delta1: pub ?? null,
    delta1MatchK1671: pub !== undefined ? Math.abs(d1.toNumber() - pub) < 5e-5 : null,
    delta1m: d1.toNumber() * m,
    d220: Number(36 * n220) / (m * m * (m - 1) * (m - 1)),
    d211: Number(54 * n211) / (m * m * m * (m - 1)),
  });
}

// C: delta from published F, Bonferroni sandwich
for (let m = 5; m <= 23; m++) {
  const C3 = Number(C_big(m, 3));
  const D = C3 * C3 * C3;
  const delta = 1 - F_PUB[m] / D;
  const row = { m, F: F_PUB[m], delta, deltam: delta * m };
  if (K1671_DELTA1[m] !== undefined) {
    row.d1 = K1671_DELTA1[m]; row.d2 = K1671_DELTA2[m];
    row.sandwichOK = (K1671_DELTA1[m] - K1671_DELTA2[m] <= delta + 1e-9) && (delta <= K1671_DELTA1[m] + 1e-9);
  }
  out.partC.push(row);
}

// D: extended series
for (const m of [24, 30, 40, 60, 100, 200, 500, 1000, 2000]) {
  const n220 = n220Closed(m);
  const tp = n211Template(m);
  const d1m = Number(36n * B(n220)) / (m * (m - 1) * (m - 1)) + Number(54n * B(tp.total)) / (m * m * m * (m - 1)) * m;
  // careful: delta1*m = 36*N220/(m(m-1)^2) + 54*N211/(m^2(m-1))
  const d1m_correct = Number(36n * B(n220)) / (m * (m - 1) * (m - 1)) + Number(54n * B(tp.total)) / (m * m * (m - 1));
  out.partD.push({ m, n220, n211: tp.total, nTemplates: tp.nTemplates, delta1m: d1m_correct, minus18: d1m_correct - 18, n211_over_m2: tp.total / (m * m) });
}

console.log(JSON.stringify(out, null, 1));
