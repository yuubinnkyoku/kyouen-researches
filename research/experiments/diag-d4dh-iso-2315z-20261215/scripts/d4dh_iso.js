#!/usr/bin/env node
// ============================================================================
// diag-d4dh-iso-2315z-20261215 — D4DH-ISO kit
// ============================================================================
// THEOREM (universal, machine-proved).  Let H4 be the 4x4 Hadamard matrix
//   H4 = [[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]
// and phi = H4/2.  phi is an orthogonal involution (phi*phi = phi*phi^T = I).
// Let (ambient Z^4 coordinates)
//   Lambda^H_m = m*D4 + Z*(1,1,1,1)
//             = <(m,-m,0,0),(0,m,-m,0),(0,0,m,-m),(0,0,m,m),(1,1,1,1)>
//   ("D4dH_m": the Hermite superlattice variant of the D4D-ALLM census; the
//    generator [1,2,1,2] in D4 coordinates is the ambient vector (1,1,1,1))
// and (T coordinates of the D4D-ALLM / K2423 / K2427 census lattice D4d_m)
//   Lambda^T_m = <(2,0,0,0),(m,-m,0,0),(0,m,-m,0),(0,0,m,-m)>.
// Then phi(Lambda^H_m) = Lambda^T_m for ALL m, witnessed by the identities
//   phi(g1) = m*t1 - 2*t2 - 2*t3 - t4,  phi(g2) = t3,  phi(g3) = t4,
//   phi(g4) = t2,  phi(g5) = t1,
// which hold as coefficient identities in m (degree <= 1; the degree-2 parts
// of the witness products cancel).  Hence D4dH_m and D4d_m are the same
// lattice up to the explicit orthogonal involution phi, and every
// isometry-invariant universal theorem established for D4d_m (K2423 odd
// rel/rho2, K2427 parity and even structure, K2469 faces, K2471/K2472/K2473
// true projection odd, K2474 true projection even) transfers verbatim to
// D4dH_m.  The D4dH variant adds no new structure: K2423(e) and K2427(c)
// close by collapse.
//
// Verification layers (all exact; BigInt rational and BigInt integer
// arithmetic; the only float operations are range estimates for the window
// enumeration, whose candidates are re-tested exactly):
//  H  phi orthogonal + involution (16+16 integer checks; det4/adj4 self-test).
//  I  the 5 witness identities: symbolic in m (coefficient checks) and
//     evaluated at all 20 census values (integer vector equalities).
//  B  per m: the reduced basis B_H = <(1,1,1,1),(0,m,-m,0),(0,0,m,-m),
//     (0,0,0,2m)> equals the 5-generator lattice (membership identities both
//     directions), det(B_H) = 2m^3; for m in {2,4,8,3,9} the published
//     D4D-ALLM census bases generate the same lattice (mutual membership).
//  P  phi maps the published D4d_m relevant sets onto the published D4dH_m
//     relevant sets (m in {2,4,8,3,9}; set equality of ambient keys).
//  N  minNorm2(Lambda^H_m) = 4 for all m >= 2 (2-case proof; the integer
//     identity "sum of squares = 0 iff all zero" box-verified on [-2,2]^3;
//     per-m window minimum = 4).
//  R  independent ambient census for 20 values (even 2..20, odd 3..21):
//     window |W|^2 <= 4m^2; relevant vectors via the coset criterion
//     (v is Voronoi-relevant iff v is a strict minimum of the coset v+2L:
//      v.u + |u|^2 > 0 for all u in L with 0 < |u|^2 < |v|^2);
//     Voronoi vertices = feasible solutions of all C(rel,4) exact Cramer
//     systems; edges = vertex pairs whose tight-set intersection has rank
//     exactly 3; 2-faces = rel pairs of rank 2 whose tight vertex set has
//     affine rank 2 (deduplicated by vertex set; F_{a,b} = conv(vert(F_{a,b})));
//     facets = rel; f-vector; Euler; facet_sizes; rho^2 = max |vertex|^2;
//     barycenter on-set histograms (K2469 relint convention: c_F = average
//     of the face's vertices; on-set = argmin over the lattice window);
//     ach; Delaunay cell types (per vertex v: S(v) = {w : |v-w|^2 = |v|^2};
//     |S|=5 with affine rank 4 -> 4-simplex (5,10,10,5); |S|=8 centrally
//     symmetric with 4 independent pair generators -> cross-polytope
//     (8,24,32,16); |S|=16 with 4 offsets of rank 4 whose signed sums give
//     the offset set -> invertible linear image of the 4-cube
//     (16,32,24,8)).
//     Pins: all published D4dH{2,4,8,3,9} census fields; universal
//     predictions (K2423/K2427/K2469, transferred) for all 20 values.
//
// Deterministic; no Date/Math.random in output; self-sha256.
// ============================================================================
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const SELF_SHA256 = crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex');

let CHECKS = 0;
const FAILURES = [];
function check(cond, label) {
  CHECKS++;
  if (!cond) FAILURES.push(label);
  return !!cond;
}
function checkEqStr(a, b, label) {
  CHECKS++;
  if (String(a) !== String(b)) FAILURES.push(label + ' got=' + String(a) + ' want=' + String(b));
}

// ---------------- exact rational (BigInt) ----------------
function bg(x) { return BigInt(x); }
function bgAbs(a) { return a < 0n ? -a : a; }
function bgcd(a, b) { a = bgAbs(a); b = bgAbs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function fr(n, d) {
  if (d === 0n) throw new Error('fr: zero denominator');
  if (d < 0n) { n = -n; d = -d; }
  const g = bgcd(n, d) || 1n;
  return [n / g, d / g];
}
const frInt = (n) => fr(BigInt(n), 1n);
function frAdd(a, b) { return fr(a[0] * b[1] + b[0] * a[1], a[1] * b[1]); }
function frSub(a, b) { return fr(a[0] * b[1] - b[0] * a[1], a[1] * b[1]); }
function frMul(a, b) { return fr(a[0] * b[0], a[1] * b[1]); }
function frDiv(a, b) { return fr(a[0] * b[1], a[1] * b[0]); }
function frNeg(a) { return [-a[0], a[1]]; }
function frCmp(a, b) { const l = a[0] * b[1], r = b[0] * a[1]; return l < r ? -1 : l > r ? 1 : 0; }
function frEq(a, b) { return a[0] * b[1] === b[0] * a[1]; }
function frStr(a) { return a[1] === 1n ? a[0].toString() : a[0].toString() + '/' + a[1].toString(); }
function strToFr(s) {
  const i = s.indexOf('/');
  return i < 0 ? fr(BigInt(s), 1n) : fr(BigInt(s.slice(0, i)), BigInt(s.slice(i + 1)));
}

// ---------------- integer vector helpers (Number; exact, |values| < 2^53) ----------------
function dot4(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]; }
function n2(a) { return dot4(a, a); }
function vkey(v) { return v.join(','); }
function vadd(a, b) { return [a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3]]; }
function vsub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3]]; }
function vscale(a, s) { return [a[0] * s, a[1] * s, a[2] * s, a[3] * s]; }

function det4(M) {
  let s = 0;
  for (let c0 = 0; c0 < 4; c0++) {
    const sub = [];
    for (let i = 1; i < 4; i++) { const r = []; for (let j = 0; j < 4; j++) if (j !== c0) r.push(M[i][j]); sub.push(r); }
    const d3 = sub[0][0] * (sub[1][1] * sub[2][2] - sub[1][2] * sub[2][1])
             - sub[0][1] * (sub[1][0] * sub[2][2] - sub[1][2] * sub[2][0])
             + sub[0][2] * (sub[1][0] * sub[2][1] - sub[1][1] * sub[2][0]);
    s += (c0 % 2 === 0 ? 1 : -1) * M[0][c0] * d3;
  }
  return s;
}
function adj4(M) {
  // adj[r][c] = cofactor(c, r) = (-1)^(c+r) * det(M without row c, col r)
  const out = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]];
  for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) {
    const rows = [];
    for (let i = 0; i < 4; i++) { if (i === c) continue; const rr = []; for (let j = 0; j < 4; j++) { if (j === r) continue; rr.push(M[i][j]); } rows.push(rr); }
    const d3 = rows[0][0] * (rows[1][1] * rows[2][2] - rows[1][2] * rows[2][1])
             - rows[0][1] * (rows[1][0] * rows[2][2] - rows[1][2] * rows[2][0])
             + rows[0][2] * (rows[1][0] * rows[2][1] - rows[1][1] * rows[2][0]);
    out[r][c] = ((r + c) % 2 === 0 ? 1 : -1) * d3;
  }
  return out;
}
(function detAdjSelfTest() {
  const I4 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]];
  check(det4(I4) === 1, 'H: det4(I)=1');
  const A = adj4(I4);
  let okA = true;
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if (A[i][j] !== (i === j ? 1 : 0)) okA = false;
  check(okA, 'H: adj4(I)=I');
  const T1 = [[2, 1, 0, 3], [0, -1, 2, 1], [1, 4, -2, 0], [5, 0, 1, 2]];
  const D1 = det4(T1);
  const A1 = adj4(T1);
  let okM = D1 !== 0;
  for (let i = 0; i < 4 && okM; i++) for (let j = 0; j < 4 && okM; j++) {
    let s = 0;
    for (let k = 0; k < 4; k++) s += T1[i][k] * A1[k][j];
    if (s !== (i === j ? D1 : 0)) okM = false;
  }
  check(okM, 'H: M*adj(M)=det(M)*I');
})();

// ---------------- rank (BigInt; exact) ----------------
function rankRows(rows) {
  const M = rows.map(r => r.map(x => (typeof x === 'bigint' ? x : BigInt(x))));
  const nR = M.length;
  let rk = 0, row = 0;
  for (let col = 0; col < 4 && row < nR; col++) {
    let piv = -1;
    for (let i = row; i < nR; i++) { if (M[i][col] !== 0n) { piv = i; break; } }
    if (piv < 0) continue;
    const t = M[piv]; M[piv] = M[row]; M[row] = t;
    for (let i = row + 1; i < nR; i++) {
      if (M[i][col] === 0n) continue;
      const a = M[i][col], b = M[row][col];
      for (let j = col; j < 4; j++) M[i][j] = M[i][j] * b - a * M[row][j];
    }
    row++; rk++;
  }
  return rk;
}

// ---------------- Hadamard phi ----------------
const H4 = [[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]];
(function partH() {
  const mul = (A, B) => {
    const C = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]];
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) for (let k = 0; k < 4; k++) C[i][j] += A[i][k] * B[k][j];
    return C;
  };
  const Ht = [[H4[0][0], H4[1][0], H4[2][0], H4[3][0]], [H4[0][1], H4[1][1], H4[2][1], H4[3][1]], [H4[0][2], H4[1][2], H4[2][2], H4[3][2]], [H4[0][3], H4[1][3], H4[2][3], H4[3][3]]];
  const P1 = mul(H4, Ht), P2 = mul(H4, H4);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    const want = (i === j ? 4 : 0);
    check(P1[i][j] === want, 'H: H4*H4^T=4I [' + i + '][' + j + ']');
    check(P2[i][j] === want, 'H: H4*H4=4I [' + i + '][' + j + ']');
  }
})();
function phiInt(v) { // phi(v) = H4*v/2; asserts integrality
  const out = [];
  for (let i = 0; i < 4; i++) {
    const s = dot4(H4[i], v);
    check(s % 2 === 0, 'H: phi integrality');
    out.push(s / 2);
  }
  return out;
}

// ---------------- Part I: universal witness identities ----------------
function lin(cs, ms) { return [[cs[0], ms[0]], [cs[1], ms[1]], [cs[2], ms[2]], [cs[3], ms[3]]]; }
function linH(lv) {
  const out = [[0, 0], [0, 0], [0, 0], [0, 0]];
  for (let i = 0; i < 4; i++) {
    let c = 0, t = 0;
    for (let j = 0; j < 4; j++) { c += H4[i][j] * lv[j][0]; t += H4[i][j] * lv[j][1]; }
    check(c % 2 === 0 && t % 2 === 0, 'I: phi lin integral');
    out[i][0] = c / 2; out[i][1] = t / 2;
  }
  return out;
}
const G_LIN = [lin([0, 0, 0, 0], [1, -1, 0, 0]),
               lin([0, 0, 0, 0], [0, 1, -1, 0]),
               lin([0, 0, 0, 0], [0, 0, 1, -1]),
               lin([0, 0, 0, 0], [0, 0, 1, 1]),
               lin([1, 1, 1, 1], [0, 0, 0, 0])];
const T_LIN = [lin([2, 0, 0, 0], [0, 0, 0, 0]),
               lin([0, 0, 0, 0], [1, -1, 0, 0]),
               lin([0, 0, 0, 0], [0, 1, -1, 0]),
               lin([0, 0, 0, 0], [0, 0, 1, -1])];
const W_IJ = [
  [[0, 1], [-2, 0], [-2, 0], [-1, 0]],
  [[0, 0], [0, 0], [1, 0], [0, 0]],
  [[0, 0], [0, 0], [0, 0], [1, 0]],
  [[0, 0], [1, 0], [0, 0], [0, 0]],
  [[1, 0], [0, 0], [0, 0], [0, 0]],
];
(function partI_symbolic() {
  for (let i = 0; i < 5; i++) {
    const lhs = linH(G_LIN[i]);
    const rhs = [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]];
    for (let j = 0; j < 4; j++) {
      const wc = W_IJ[i][j][0], wt = W_IJ[i][j][1];
      for (let k = 0; k < 4; k++) {
        rhs[k][0] += wc * T_LIN[j][k][0];
        rhs[k][1] += wc * T_LIN[j][k][1] + wt * T_LIN[j][k][0];
        rhs[k][2] += wt * T_LIN[j][k][1];
      }
    }
    for (let k = 0; k < 4; k++) {
      check(rhs[k][2] === 0, 'I: witness deg2=0 g' + (i + 1) + ' comp' + k);
      check(lhs[k][0] === rhs[k][0] && lhs[k][1] === rhs[k][1], 'I: witness identity g' + (i + 1) + ' comp' + k);
    }
  }
})();

// ---------------- census values ----------------
const EVEN_MS = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20];
const ODD_MS = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21];
const ALL_MS = EVEN_MS.concat(ODD_MS);

function gensH(m) {
  return [[m, -m, 0, 0], [0, m, -m, 0], [0, 0, m, -m], [0, 0, m, m], [1, 1, 1, 1]];
}
function basisH(m) {
  return [[1, 1, 1, 1], [0, m, -m, 0], [0, 0, m, -m], [0, 0, 0, 2 * m]];
}
function gensT(m) {
  return [[2, 0, 0, 0], [m, -m, 0, 0], [0, m, -m, 0], [0, 0, m, -m]];
}
(function partI_perM_partB() {
  for (const m of ALL_MS) {
    const G = gensH(m), T = gensT(m), B = basisH(m);
    for (let i = 0; i < 5; i++) {
      const lhs = phiInt(G[i]);
      const rhs = [0, 0, 0, 0];
      for (let j = 0; j < 4; j++) {
        const c = W_IJ[i][j][0] + m * W_IJ[i][j][1];
        for (let k = 0; k < 4; k++) rhs[k] += c * T[j][k];
      }
      for (let k = 0; k < 4; k++) check(lhs[k] === rhs[k], 'I: witness@m=' + m + ' g' + (i + 1) + ' comp' + k);
    }
    const [r1, r2, r3, r4] = B;
    checkEqStr(vkey(r1), vkey(G[4]), 'B: r1=g5 m=' + m);
    checkEqStr(vkey(r2), vkey(G[1]), 'B: r2=g2 m=' + m);
    checkEqStr(vkey(r3), vkey(G[2]), 'B: r3=g3 m=' + m);
    checkEqStr(vkey(vsub(G[3], G[2])), vkey(r4), 'B: r4=g4-g3 m=' + m);
    checkEqStr(vkey(vadd(r3, r4)), vkey(G[3]), 'B: g4=r3+r4 m=' + m);
    checkEqStr(vkey(vadd(vadd(vadd(vscale(r1, m), vscale(r2, -2)), vscale(r3, -3)), vscale(r4, -2))), vkey(G[0]), 'B: g1=m r1-2r2-3r3-2r4 m=' + m);
    check(det4(B) === 2 * m * m * m, 'B: det(B_H)=2m^3 m=' + m);
  }
})();

// rational membership: integer x with sum_i x_i rows[i] = v, or null
function solveMembership(rows, v) {
  const M = [];
  for (let j = 0; j < 4; j++) M.push([fr(BigInt(rows[0][j]), 1n), fr(BigInt(rows[1][j]), 1n), fr(BigInt(rows[2][j]), 1n), fr(BigInt(rows[3][j]), 1n), fr(BigInt(v[j]), 1n)]);
  for (let col = 0; col < 4; col++) {
    let piv = -1;
    for (let i = col; i < 4; i++) if (M[i][col][0] !== 0n) { piv = i; break; }
    if (piv < 0) return null;
    const t = M[piv]; M[piv] = M[col]; M[col] = t;
    for (let i = 0; i < 4; i++) {
      if (i === col || M[i][col][0] === 0n) continue;
      const f = frDiv(M[i][col], M[col][col]);
      for (let j = col; j < 5; j++) M[i][j] = frSub(M[i][j], frMul(f, M[col][j]));
    }
  }
  const x = [];
  for (let i = 0; i < 4; i++) {
    const s = frDiv(M[i][4], M[i][i]);
    if (s[1] !== 1n) return null;
    x.push(s[0]);
  }
  for (let j = 0; j < 4; j++) {
    let s = 0n;
    for (let i = 0; i < 4; i++) s += x[i] * BigInt(rows[i][j]);
    if (s !== BigInt(v[j])) return null;
  }
  return x.map(Number);
}

// ---------------- Part N: minNorm2 = 4 (universal case analysis) ----------------
(function partN() {
  let boxOK = true;
  for (let b = -2; b <= 2; b++) for (let c = -2; c <= 2; c++) for (let d = -2; d <= 2; d++) {
    const s = (b - c) * (b - c) + (c - d) * (c - d) + d * d;
    const isZero = (b === c && c === d && d === 0);
    if (isZero !== (s === 0)) boxOK = false;
    if (!isZero && s < 1) boxOK = false;
  }
  check(boxOK, 'N: sum-of-3-squares box check (zero iff all zero; else >=1)');
  let boxAOK = true;
  for (let a = -2; a <= 2; a++) { if ((a !== 0) !== (a * a >= 1)) boxAOK = false; }
  check(boxAOK, 'N: single-square box check');
  // per-m window minimum = 4 is checked in the census loop (Part N per m).
})();

// ---------------- window enumeration ----------------
function windowVectors(m) {
  const bound = 4 * m * m;
  const out = [];
  for (let d = -6; d <= 6; d++) {
    for (let c = -8; c <= 8; c++) {
      for (let b = -4; b <= 4; b++) {
        const F = [0, b * m, (c - b) * m, (2 * d - c) * m];
        const S = 2 * d * m;
        const Q = n2(F);
        const disc = bound - Q + (S * S) / 4;
        if (disc < 0) continue;
        const w = Math.sqrt(disc) / 2;
        const ctr = -S / 4;
        const lo = Math.ceil(ctr - w) - 2, hi = Math.floor(ctr + w) + 2;
        for (let a = lo; a <= hi; a++) {
          const W = [a, a + b * m, a + (c - b) * m, a + (2 * d - c) * m];
          if (n2(W) <= bound) out.push(W);
        }
      }
    }
  }
  out.sort((p, q) => n2(p) - n2(q) || p[0] - q[0] || p[1] - q[1] || p[2] - q[2] || p[3] - q[3]);
  return out;
}

// ---------------- relevant vectors (coset criterion) ----------------
function relevantVectors(win) {
  const nn = win.map(n2);
  const rel = [];
  for (let i = 0; i < win.length; i++) {
    if (nn[i] === 0) continue;
    const v = win[i];
    let ok = true;
    for (let j = 0; j < i; j++) {
      if (nn[j] === 0 || nn[j] >= nn[i]) continue;
      if (dot4(v, win[j]) + nn[j] <= 0) { ok = false; break; }
    }
    if (ok) rel.push(v);
  }
  return rel;
}

// ---------------- Voronoi vertices ----------------
function gcdN(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function voronoiVertices(rel) {
  const nR = rel.length;
  const seen = new Map();
  for (let a = 0; a < nR; a++) for (let b = a + 1; b < nR; b++) for (let c = b + 1; c < nR; c++) for (let d = c + 1; d < nR; d++) {
    const W = [rel[a], rel[b], rel[c], rel[d]];
    const D = det4(W);
    if (D === 0) continue;
    const cP = W.map(n2);
    const A = adj4(W);
    const num = [0, 0, 0, 0];
    for (let r = 0; r < 4; r++) for (let k = 0; k < 4; k++) num[r] += A[r][k] * cP[k];
    const den = 2 * D;
    let feas = true;
    const tight = [];
    for (let ri = 0; ri < nR; ri++) {
      const r = rel[ri];
      const lhs = 2 * dot4(r, num);
      const rhs = den * n2(r);
      const ok = den > 0 ? lhs <= rhs : lhs >= rhs;
      if (!ok) { feas = false; break; }
      if (lhs === rhs) tight.push(ri);
    }
    if (!feas) continue;
    let g = Math.abs(den);
    for (let r = 0; r < 4; r++) { g = gcdN(g, Math.abs(num[r])); if (g === 1) break; }
    let nn = num.map(x => x / g), dd = den / g;
    if (dd < 0) { dd = -dd; nn = nn.map(x => -x); }
    const key = nn.join(',') + '/' + dd;
    if (!seen.has(key)) seen.set(key, { num: nn, den: dd, tight });
  }
  const verts = [];
  for (const [key, v] of seen) verts.push({ key, num: v.num, den: v.den, tight: v.tight });
  verts.sort((p, q) => p.key < q.key ? -1 : p.key > q.key ? 1 : 0);
  return verts;
}

// ---------------- helpers ----------------
function intersectSorted(a, b) {
  const out = []; let i = 0, j = 0;
  while (i < a.length && j < b.length) { if (a[i] === b[j]) { out.push(a[i]); i++; j++; } else if (a[i] < b[j]) i++; else j++; }
  return out;
}
function hasIdx(arr, x) { let lo = 0, hi = arr.length - 1; while (lo <= hi) { const mid = (lo + hi) >> 1; if (arr[mid] === x) return true; if (arr[mid] < x) lo = mid + 1; else hi = mid - 1; } return false; }
function barycenter(verts, list) {
  const c = [fr(0n, 1n), fr(0n, 1n), fr(0n, 1n), fr(0n, 1n)];
  for (const vi of list) {
    const v = verts[vi];
    for (let comp = 0; comp < 4; comp++) c[comp] = frAdd(c[comp], fr(BigInt(v.num[comp]), BigInt(v.den)));
  }
  const k = fr(BigInt(list.length), 1n);
  return c.map(x => frDiv(x, k));
}
function onsetCount(c, win) {
  const D = c.map(x => x[1]).reduce((a, b) => (a * b) / bgcd(a, b));
  const C = c.map((x, i) => x[0] * (D / x[1]));
  let minV = null;
  const vals = new Array(win.length);
  for (let i = 0; i < win.length; i++) {
    const w = win[i];
    let s = 0n;
    for (let comp = 0; comp < 4; comp++) { const dd = C[comp] - BigInt(w[comp]) * D; s += dd * dd; }
    vals[i] = s;
    if (minV === null || s < minV) minV = s;
  }
  let cnt = 0;
  for (let i = 0; i < win.length; i++) if (vals[i] === minV) cnt++;
  return cnt;
}
function cellSet(v, win) {
  const N = v.num.map(BigInt), D = BigInt(v.den);
  const n2N = N[0] * N[0] + N[1] * N[1] + N[2] * N[2] + N[3] * N[3];
  const S = [];
  for (const w of win) {
    let s = 0n;
    for (let comp = 0; comp < 4; comp++) { const dd = N[comp] - BigInt(w[comp]) * D; s += dd * dd; }
    if (s === n2N) S.push(w);
  }
  return S;
}
function barycenterFromInts(S) {
  const c = [fr(0n, 1n), fr(0n, 1n), fr(0n, 1n), fr(0n, 1n)];
  for (const w of S) for (let comp = 0; comp < 4; comp++) c[comp] = frAdd(c[comp], frInt(w[comp]));
  return c.map(x => frDiv(x, frInt(S.length)));
}
// Delaunay cell classification: exact boundary f-vector of conv(S).
// Facets: hyperplanes through 4-subsets of affinely independent points,
// valid iff all of S lies on one closed side; deduplicated by tight set.
// f0: points whose incident facet normals span rank 4 (normal cone full).
// f1: vertex pairs whose common facet normals have rank exactly 3.
// f2: facet pairs with independent normals whose common tight point set
//     has affine rank exactly 2; deduplicated by point set.
// All arithmetic integer (4D cross products of 3 integer difference
// vectors; entries |.| < 2^53 for all census values).
function cellFVector(S) {
  const k = S.length;
  const idx = [];
  for (let i = 0; i < k; i++) idx.push(i);
  const facets = []; // {tight: [point indices], n: normal}
  const facetKeys = new Map();
  for (let a = 0; a < k; a++) for (let b = a + 1; b < k; b++) for (let c = b + 1; c < k; c++) for (let d = c + 1; d < k; d++) {
    const p0 = S[a];
    const r1 = vsub(S[b], p0), r2 = vsub(S[c], p0), r3 = vsub(S[d], p0);
    // 4D cross product n of r1,r2,r3: n_j = (-1)^j * det(minor_j)
    const n = [0, 0, 0, 0];
    let nz = false;
    for (let j = 0; j < 4; j++) {
      const M = [];
      for (const r of [r1, r2, r3]) {
        const row = [];
        for (let t = 0; t < 4; t++) if (t !== j) row.push(r[t]);
        M.push(row);
      }
      const dj = M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
               - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
               + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
      n[j] = (j % 2 === 0 ? 1 : -1) * dj;
      if (n[j] !== 0) nz = true;
    }
    if (!nz) continue;
    const c0 = dot4(n, p0);
    let pos = 0, neg = 0;
    const tight = [];
    for (let i = 0; i < k; i++) {
      const s = dot4(n, S[i]) - c0;
      if (s > 0) { pos++; if (neg > 0) break; }
      else if (s < 0) { neg++; if (pos > 0) break; }
      else tight.push(i);
    }
    if (pos > 0 && neg > 0) continue;
    const key = tight.join(',');
    if (!facetKeys.has(key)) { facetKeys.set(key, facets.length); facets.push({ tight, n }); }
  }
  const f3 = facets.length;
  // incidence: facets containing each point
  const incFacets = Array.from({ length: k }, () => []);
  for (let fi = 0; fi < f3; fi++) for (const p of facets[fi].tight) incFacets[p].push(fi);
  // vertices: incident facet normals span rank 4
  const isVert = [];
  let f0 = 0;
  for (let p = 0; p < k; p++) {
    const rows = incFacets[p].map(fi => facets[fi].n);
    const v = rows.length >= 4 && rankRows(rows) === 4;
    isVert.push(v);
    if (v) f0++;
  }
  // edges: vertex pairs with common facet normal rank exactly 3
  let f1 = 0;
  for (let p = 0; p < k; p++) {
    if (!isVert[p]) continue;
    for (let q = p + 1; q < k; q++) {
      if (!isVert[q]) continue;
      const common = intersectSorted(incFacets[p], incFacets[q]);
      if (common.length < 3) continue;
      if (rankRows(common.map(fi => facets[fi].n)) === 3) f1++;
    }
  }
  // 2-faces: facet pairs with rank-2 normals, common tight set affine rank 2
  const seen2 = new Set();
  let f2 = 0;
  for (let i = 0; i < f3; i++) for (let j = i + 1; j < f3; j++) {
    if (rankRows([facets[i].n, facets[j].n]) !== 2) continue;
    const pts = intersectSorted(facets[i].tight, facets[j].tight);
    if (pts.length < 3) continue;
    const rows = [];
    for (let t = 1; t < pts.length; t++) rows.push(vsub(S[pts[t]], S[pts[0]]));
    if (rankRows(rows) !== 2) continue;
    const key = pts.join(',');
    if (!seen2.has(key)) { seen2.add(key); f2++; }
  }
  return { f: [f0, f1, f2, f3], allVertices: f0 === k };
}
function classifyCell(S) {
  const { f, allVertices } = cellFVector(S);
  check(allVertices, 'R: cell all points are vertices f=' + f.join(','));
  check(f[0] - f[1] + f[2] - f[3] === 0, 'R: cell Euler f=' + f.join(','));
  return f.join(',');
}

// ---------------- per-m census ----------------
function census(m, win) {
  const B = basisH(m);
  const rel = relevantVectors(win);
  const relKeys = rel.map(vkey).sort();
  let minN = Infinity;
  for (const w of win) { const x = n2(w); if (x > 0 && x < minN) minN = x; }
  const detB = det4(B);
  const m2b = BigInt(m) * BigInt(m);
  const detGramTrue = fr(BigInt(detB * detB), m2b * m2b * m2b * m2b);
  const minNorm2True = fr(BigInt(minN), m2b);

  const verts = voronoiVertices(rel);
  const f0 = verts.length;
  let rho2L = null;
  for (const v of verts) {
    const q = fr(BigInt(n2(v.num)), BigInt(v.den) * BigInt(v.den));
    if (rho2L === null || frCmp(q, rho2L) > 0) rho2L = q;
  }
  check(rho2L !== null, 'R: rho2 defined m=' + m);
  const rho2True = frDiv(rho2L, fr(m2b, 1n));

  let f1 = 0;
  const edges = [];
  for (let i = 0; i < verts.length; i++) for (let j = i + 1; j < verts.length; j++) {
    const S = intersectSorted(verts[i].tight, verts[j].tight);
    if (S.length < 3) continue;
    if (rankRows(S.map(k => rel[k])) === 3) { f1++; edges.push([i, j]); }
  }

  const f2Map = new Map();
  for (let a = 0; a < rel.length; a++) for (let b = a + 1; b < rel.length; b++) {
    if (rankRows([rel[a], rel[b]]) !== 2) continue;
    const filt = [];
    for (let vi = 0; vi < verts.length; vi++) {
      if (hasIdx(verts[vi].tight, a) && hasIdx(verts[vi].tight, b)) filt.push(vi);
    }
    if (filt.length < 3) continue;
    const v0 = verts[filt[0]];
    const rows = [];
    for (let t = 1; t < filt.length; t++) {
      const vt = verts[filt[t]];
      const row = [];
      for (let comp = 0; comp < 4; comp++) row.push(BigInt(vt.num[comp]) * BigInt(v0.den) - BigInt(v0.num[comp]) * BigInt(vt.den));
      rows.push(row);
    }
    if (rankRows(rows) !== 2) continue;
    const key = filt.join(',');
    if (!f2Map.has(key)) f2Map.set(key, filt);
  }
  const f2 = f2Map.size;
  const f3 = rel.length;

  const facetSizes = {};
  const facesDim3 = [];
  for (let ri = 0; ri < rel.length; ri++) {
    const list = [];
    for (let vi = 0; vi < verts.length; vi++) if (hasIdx(verts[vi].tight, ri)) list.push(vi);
    const kk = String(list.length);
    facetSizes[kk] = (facetSizes[kk] || 0) + 1;
    facesDim3.push(list);
  }

  const onset = { facet: {}, face2: {}, edge: {}, vertex: {} };
  const cellTypes = {};
  const achSet = new Set();
  const dims = [['facet', facesDim3], ['face2', Array.from(f2Map.values())], ['edge', edges], ['vertex', verts.map((_, i) => [i])]];
  for (const [name, lists] of dims) {
    const hist = {};
    for (const list of lists) {
      const c = barycenter(verts, list);
      const sz = onsetCount(c, win);
      hist[String(sz)] = (hist[String(sz)] || 0) + 1;
      achSet.add(sz);
      if (name === 'vertex') {
        const S = cellSet(verts[list[0]], win);
        check(sz === S.length, 'R: onset(vertex)==|S(v)| m=' + m + ' v=' + list[0]);
        const ct = classifyCell(S);
        cellTypes[ct] = (cellTypes[ct] || 0) + 1;
      }
    }
    onset[name] = hist;
  }
  const ach = Array.from(achSet).sort((a, b) => a - b);

  return {
    m, parity: m % 2 === 0 ? 'even' : 'odd',
    window_count: win.length,
    rel_count: rel.length,
    rel_keys: relKeys,
    min_norm2: frStr(minNorm2True),
    det_gram: frStr(detGramTrue),
    f_vector: [f0, f1, f2, f3],
    facet_sizes: facetSizes,
    rho2: frStr(rho2True),
    rho2_lambda: frStr(rho2L),
    onset_hist: onset,
    ach,
    cell_types: cellTypes,
  };
}

// ---------------- published pins ----------------
const D4DH_PINS = {
  '2': { basis: [[1,1,1,1],[0,2,-2,0],[0,0,2,-2],[0,0,0,4]], detGram: '1', minNorm2: '1', f: [16,32,24,8], facetSizes: { '8': 8 }, relCount: 8,
    relSet: ['-1,-1,-1,-1','-1,-1,1,1','-1,1,-1,1','-1,1,1,-1','1,-1,-1,1','1,-1,1,-1','1,1,-1,-1','1,1,1,1'],
    rho2: '1', ach: [2,4,8,16], onset: { facet: { '2': 8 }, face2: { '4': 24 }, edge: { '8': 32 }, vertex: { '16': 16 } }, cells: { '16,32,24,8': 16 } },
  '4': { basis: [[1,1,1,1],[0,4,-4,0],[0,0,4,-4],[0,0,0,8]], detGram: '1/4', minNorm2: '1/4', f: [16,32,24,8], facetSizes: { '8': 8 }, relCount: 8,
    relSet: ['-1,-1,-1,-1','-2,-2,2,2','-2,2,-2,2','-2,2,2,-2','1,1,1,1','2,-2,-2,2','2,-2,2,-2','2,2,-2,-2'],
    rho2: '13/16', ach: [2,4,8,16], onset: { facet: { '2': 8 }, face2: { '4': 24 }, edge: { '8': 32 }, vertex: { '16': 16 } }, cells: { '16,32,24,8': 16 } },
  '8': { basis: [[1,1,1,1],[0,8,-8,0],[0,0,8,-8],[0,0,0,16]], detGram: '1/16', minNorm2: '1/16', f: [16,32,24,8], facetSizes: { '8': 8 }, relCount: 8,
    relSet: ['-1,-1,-1,-1','-4,-4,4,4','-4,4,-4,4','-4,4,4,-4','1,1,1,1','4,-4,-4,4','4,-4,4,-4','4,4,-4,-4'],
    rho2: '49/64', ach: [2,4,8,16], onset: { facet: { '2': 8 }, face2: { '4': 24 }, edge: { '8': 32 }, vertex: { '16': 16 } }, cells: { '16,32,24,8': 16 } },
  '3': { basis: [[1,1,1,1],[0,3,-3,0],[0,0,3,-3],[0,0,0,6]], detGram: '4/9', minNorm2: '4/9', f: [56,144,114,26], facetSizes: { '8': 14, '12': 12 }, relCount: 26,
    relSet: ['-1,-1,-1,-1','-1,-1,2,2','-1,2,-1,2','-1,2,2,-1','-2,-2,1,1','-2,1,-2,1','-2,1,1,-2','-3,0,0,3','-3,0,3,0','-3,3,0,0','0,-3,0,3','0,-3,3,0','0,0,-3,3','0,0,3,-3','0,3,-3,0','0,3,0,-3','1,-2,-2,1','1,-2,1,-2','1,1,-2,-2','1,1,1,1','2,-1,-1,2','2,-1,2,-1','2,2,-1,-1','3,-3,0,0','3,0,-3,0','3,0,0,-3'],
    rho2: '7/9', ach: [2,3,4,5,8], onset: { facet: { '2': 26 }, face2: { '3': 114 }, edge: { '4': 144 }, vertex: { '5': 40, '8': 16 } }, cells: { '5,10,10,5': 40, '8,24,32,16': 16 } },
  '9': { basis: [[1,1,1,1],[0,9,-9,0],[0,0,9,-9],[0,0,0,18]], detGram: '4/81', minNorm2: '4/81', f: [56,144,114,26], facetSizes: { '8': 14, '12': 12 }, relCount: 26,
    relSet: ['-1,-1,-1,-1','-4,-4,5,5','-4,5,-4,5','-4,5,5,-4','-5,-5,4,4','-5,4,-5,4','-5,4,4,-5','-9,0,0,9','-9,0,9,0','-9,9,0,0','0,-9,0,9','0,-9,9,0','0,0,-9,9','0,0,9,-9','0,9,-9,0','0,9,0,-9','1,1,1,1','4,-5,-5,4','4,-5,4,-5','4,4,-5,-5','5,-4,-4,5','5,-4,5,-4','5,5,-4,-4','9,-9,0,0','9,0,-9,0','9,0,0,-9'],
    rho2: '61/81', ach: [2,3,4,5,8], onset: { facet: { '2': 26 }, face2: { '3': 114 }, edge: { '4': 144 }, vertex: { '5': 40, '8': 16 } }, cells: { '5,10,10,5': 40, '8,24,32,16': 16 } },
};
const D4D_PINS = {
  '2': ['-2,0,0,0','0,-2,0,0','0,0,-2,0','0,0,0,-2','0,0,0,2','0,0,2,0','0,2,0,0','2,0,0,0'],
  '4': ['-2,0,0,0','0,-4,0,0','0,0,-4,0','0,0,0,-4','0,0,0,4','0,0,4,0','0,4,0,0','2,0,0,0'],
  '8': ['-2,0,0,0','0,-8,0,0','0,0,-8,0','0,0,0,-8','0,0,0,8','0,0,8,0','0,8,0,0','2,0,0,0'],
  '3': ['-1,-3,0,0','-1,0,-3,0','-1,0,0,-3','-1,0,0,3','-1,0,3,0','-1,3,0,0','-2,0,0,0','0,-3,-3,0','0,-3,0,-3','0,-3,0,3','0,-3,3,0','0,0,-3,-3','0,0,-3,3','0,0,3,-3','0,0,3,3','0,3,-3,0','0,3,0,-3','0,3,0,3','0,3,3,0','1,-3,0,0','1,0,-3,0','1,0,0,-3','1,0,0,3','1,0,3,0','1,3,0,0','2,0,0,0'],
  '9': ['-1,-9,0,0','-1,0,-9,0','-1,0,0,-9','-1,0,0,9','-1,0,9,0','-1,9,0,0','-2,0,0,0','0,-9,-9,0','0,-9,0,-9','0,-9,0,9','0,-9,9,0','0,0,-9,-9','0,0,-9,9','0,0,9,-9','0,0,9,9','0,9,-9,0','0,9,0,-9','0,9,0,9','0,9,9,0','1,-9,0,0','1,0,-9,0','1,0,0,-9','1,0,0,9','1,0,9,0','1,9,0,0','2,0,0,0'],
};

function expectPattern(m) {
  const even = m % 2 === 0;
  if (even) {
    return {
      rel: 8, f: [16, 32, 24, 8], facetSizes: { '8': 8 },
      rho2L: fr(BigInt(3 * m * m + 4), 4n),
      onset: { facet: { '2': 8 }, face2: { '4': 24 }, edge: { '8': 32 }, vertex: { '16': 16 } },
      ach: [2, 4, 8, 16], cells: { '16,32,24,8': 16 },
    };
  }
  return {
    rel: 26, f: [56, 144, 114, 26], facetSizes: { '8': 14, '12': 12 },
    rho2L: fr(BigInt(3 * m * m + 1), 4n),
    onset: { facet: { '2': 26 }, face2: { '3': 114 }, edge: { '4': 144 }, vertex: { '5': 40, '8': 16 } },
    ach: [2, 3, 4, 5, 8], cells: { '5,10,10,5': 40, '8,24,32,16': 16 },
  };
}
function canon(x) {
  if (Array.isArray(x)) return x.map(canon);
  if (x && typeof x === 'object') { const o = {}; for (const k of Object.keys(x).sort()) o[k] = canon(x[k]); return o; }
  return x;
}
function objEq(a, b) { return JSON.stringify(canon(a)) === JSON.stringify(canon(b)); }

// ---------------- main census loop ----------------
const censusResults = [];
for (const m of ALL_MS) {
  const win = windowVectors(m);
  const c = census(m, win);
  const exp = expectPattern(m);
  check(c.rel_count === exp.rel, 'R: rel_count m=' + m + ' got=' + c.rel_count);
  check(objEq(c.f_vector, exp.f), 'R: f_vector m=' + m + ' got=' + JSON.stringify(c.f_vector));
  check(objEq(c.facet_sizes, exp.facetSizes), 'R: facet_sizes m=' + m + ' got=' + JSON.stringify(c.facet_sizes));
  check(c.rho2_lambda === frStr(exp.rho2L), 'R: rho2_lambda m=' + m + ' got=' + c.rho2_lambda);
  check(c.rho2 === frStr(frDiv(exp.rho2L, fr(BigInt(m * m), 1n))), 'R: rho2 m=' + m + ' got=' + c.rho2);
  check(c.min_norm2 === frStr(fr(4n, BigInt(m * m))), 'R: minNorm2 m=' + m + ' got=' + c.min_norm2);
  check(c.det_gram === frStr(fr(4n, BigInt(m * m))), 'R: detGram m=' + m + ' got=' + c.det_gram);
  check(objEq(c.onset_hist, exp.onset), 'R: onset_hist m=' + m + ' got=' + JSON.stringify(c.onset_hist));
  check(objEq(c.ach, exp.ach), 'R: ach m=' + m + ' got=' + JSON.stringify(c.ach));
  check(objEq(c.cell_types, exp.cells), 'R: cell_types m=' + m + ' got=' + JSON.stringify(c.cell_types));
  const eul = c.f_vector[0] - c.f_vector[1] + c.f_vector[2] - c.f_vector[3];
  check(eul === 0, 'R: Euler m=' + m);
  let mn = Infinity;
  for (const w of win) { const x = n2(w); if (x > 0 && x < mn) mn = x; }
  check(mn === 4, 'N: window min=4 m=' + m + ' got=' + mn);

  const pin = D4DH_PINS[String(m)];
  if (pin) {
    checkEqStr(JSON.stringify(c.rel_keys), JSON.stringify(pin.relSet.slice().sort()), 'P: rel_set m=' + m);
    checkEqStr(c.rel_count, pin.relCount, 'P: rel_count m=' + m);
    checkEqStr(JSON.stringify(c.f_vector), JSON.stringify(pin.f), 'P: f_vector m=' + m);
    check(objEq(c.facet_sizes, pin.facetSizes), 'P: facet_sizes m=' + m);
    checkEqStr(c.rho2, pin.rho2, 'P: rho2 m=' + m);
    checkEqStr(c.min_norm2, pin.minNorm2, 'P: minNorm2 m=' + m);
    checkEqStr(c.det_gram, pin.detGram, 'P: detGram m=' + m);
    check(objEq(c.ach, pin.ach), 'P: ach m=' + m);
    check(objEq(c.onset_hist, pin.onset), 'P: onset m=' + m);
    check(objEq(c.cell_types, pin.cells), 'P: cells m=' + m);
    const B = basisH(m);
    for (const row of pin.basis) {
      check(solveMembership(B, row) !== null, 'P: pub basis row in B_H m=' + m + ' row=' + row.join(','));
    }
    for (const row of B) {
      check(solveMembership(pin.basis, row) !== null, 'P: B_H row in pub basis m=' + m + ' row=' + row.join(','));
    }
    check(det4(pin.basis) === det4(B), 'P: det equality m=' + m);
  }
  censusResults.push(c);
}

// ---------------- Part P: phi maps published D4d rel sets to D4dH rel sets ----------------
(function partP() {
  for (const ms of Object.keys(D4D_PINS)) {
    const src = D4D_PINS[ms];
    const dst = D4DH_PINS[ms].relSet;
    const mapped = src.map(k => vkey(phiInt(k.split(',').map(Number))));
    checkEqStr(JSON.stringify(mapped.slice().sort()), JSON.stringify(dst.slice().sort()), 'P: phi(D4d rel)==D4dH rel m=' + ms);
    check(src.length === dst.length, 'P: rel count match m=' + ms);
  }
})();

// ---------------- output ----------------
const LOG = {
  kit: 'diag-d4dh-iso-2315z-20261215',
  scope: 'D4dH_m = m*D4 + Z*(1,1,1,1) is the Hadamard image of D4d_m: phi=H4/2 is an orthogonal involution with phi(Lambda^H_m)=Lambda^T_m for ALL m (witness identities in m). Universal transfer of all D4d_m theorems; independent ambient census cross-check for 20 values; pins against the published D4D-ALLM census.',
  script_sha256: SELF_SHA256,
  even_ms: EVEN_MS,
  odd_ms: ODD_MS,
  isometry: {
    hadamard: 'H4 = [[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]',
    phi: 'H4/2',
    orthogonal: true,
    involution: true,
    witnesses: ['phi(g1)=m*t1-2*t2-2*t3-t4', 'phi(g2)=t3', 'phi(g3)=t4', 'phi(g4)=t2', 'phi(g5)=t1'],
    symbolic_in_m: true,
    per_m_evaluated: ALL_MS.length,
  },
  minnorm2_universal: 'minNorm2(Lambda^H_m)=4 for all m>=2 (2-case proof: (b,c,d)!=0 -> m^2*((b-c)^2+(c-d)^2+d^2)>=m^2>=4; else 4a^2>=4)',
  census: censusResults,
  checks: CHECKS,
  failures: FAILURES.length,
  failure_labels: FAILURES.slice(0, 50),
};

const outPath = process.argv[2] || 'output/d4dhiso-log.json';
fs.mkdirSync(path.dirname(outPath), { recursive: true });
fs.writeFileSync(outPath, JSON.stringify(LOG, null, 1) + '\n');

console.log('D4DHISO kit diag-d4dh-iso-2315z-20261215');
console.log('script sha256: ' + SELF_SHA256);
console.log('census values: ' + ALL_MS.length + ' (even ' + EVEN_MS.length + ', odd ' + ODD_MS.length + ')');
for (const c of censusResults) {
  console.log('m=' + c.m + ' (' + c.parity + ') win=' + c.window_count + ' rel=' + c.rel_count + ' f=[' + c.f_vector.join(',') + '] rho2=' + c.rho2 + ' minNorm2=' + c.min_norm2 + ' detGram=' + c.det_gram + ' cells=' + JSON.stringify(c.cell_types));
}
console.log('checks=' + CHECKS + ' failures=' + FAILURES.length);
if (FAILURES.length > 0) {
  for (const f of FAILURES.slice(0, 50)) console.log('FAIL: ' + f);
  process.exit(1);
}
console.log('D4DHISO_OK');
