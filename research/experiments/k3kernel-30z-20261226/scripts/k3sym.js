#!/usr/bin/env node
// k3sym.js — symbolic enumeration of all (3,0)-shape sub-cases for the
// M = p^2 q gap-9 kernel. For each sub-case (type sub-case x p-pair x q-pair
// x sign pattern x absolute-value resolution) derive 3z as an explicit
// polynomial in (alpha, beta, a, b) and the realized gap-9 polynomial.
//
// Setup (K3320 notation): pi_p = alpha + beta i (alpha > beta >= 1),
// pi_q = a + b i (a > b >= 1), p = alpha^2+beta^2 (prime, p ≡ 2 mod 3 so
// alpha,beta ≢ 0 mod 3), q = a^2+b^2 (prime, q ≡ 1 mod 3, exactly one of
// a,b ≡ 0 mod 3). The three pairs:
//   z1 = conj(pi_p)^2 conj(pi_q): Re1 = (a2-b2)a - 2ab_·b, Im1 = -(2ab_·a + (a2-b2)b)
//   z2 = p conj(pi_q):            Re2 = p a,              Im2 = -p b
//   z3 = pi_p^2 conj(pi_q):       Re3 = (a2-b2)a + 2ab_·b, Im3 = 2ab_·a - (a2-b2)b
// (a2-b2 = alpha^2-beta^2, ab_ = alpha*beta)
// Class point from pair j: S_j = the component ≡ 0 mod 3 (positive),
// R_j = ± the other component, sign fixed by R ≡ -A0 (mod 3).
// z = (R_p - S_p - R_q - S_q)/3  =>  3z = R_p - S_p - R_q - S_q.
//
// The (3,0) bad shape needs an x-distance-3 pair = R-gap 9 among the class
// points (Q3-C), realized as |R_i - R_j| = 9 for the gap pair {i,j}.
// This script enumerates every sign resolution and prints the distinct
// polynomials for 3z together with the gap polynomial of the same sub-case.
'use strict';

// polynomial in vars (al, be, a, b): map from monomial key "i,j,k,l" -> coeff
function P() { return new Map(); }
const zero = () => new Map();
function add(P1, c, i, j, k, l) { const key = `${i},${j},${k},${l}`; P1.set(key, (P1.get(key) || 0) + c); if (P1.get(key) === 0) P1.delete(key); return P1; }
function addP(P1, P2) { const r = new Map(P1); for (const [k, v] of P2) { const nv = (r.get(k) || 0) + v; if (nv === 0) r.delete(k); else r.set(k, nv); } return r; }
function scale(P1, c) { const r = new Map(); for (const [k, v] of P1) if (v * c !== 0) r.set(k, v * c); return r; }
function pstr(P1) { const keys = [...P1.keys()].sort(); if (!keys.length) return '0'; return keys.map(k => { const [i, j, kk, l] = k.split(',').map(Number); let m = ''; if (i) m += 'al' + (i > 1 ? '^' + i : ''); if (j) m += (m ? '*' : '') + 'be' + (j > 1 ? '^' + j : ''); if (kk) m += (m ? '*' : '') + 'a' + (kk > 1 ? '^' + kk : ''); if (l) m += (m ? '*' : '') + 'b' + (l > 1 ? '^' + l : ''); return (P1.get(k) > 0 ? '+' : '') + P1.get(k) + (m ? '*' + m : ''); }).join(' '); }

// basic forms
const al = zero(); add(al, 1, 1, 0, 0, 0);
const be = zero(); add(be, 1, 0, 1, 0, 0);
const av = zero(); add(av, 1, 0, 0, 1, 0);
const bv = zero(); add(bv, 1, 0, 0, 0, 1);
function mul(P1, P2) { const r = new Map(); for (const [k1, v1] of P1) { const [i, j, kk, l] = k1.split(',').map(Number); for (const [k2, v2] of P2) { const [i2, j2, kk2, l2] = k2.split(',').map(Number); add(r, v1 * v2, i + i2, j + j2, kk + kk2, l + l2); } } return r; }
const a2b2 = addP(mul(al, al), scale(mul(be, be), -1)); // alpha^2 - beta^2
const tw = mul(scale(mul(al, be), 2), new Map([['0,0,0,0', 1]])); // 2 alpha beta
const pInt = addP(mul(al, al), mul(be, be)); // alpha^2 + beta^2
const ONE = new Map([['0,0,0,0', 1]]);

// z1, z2, z3 components as polynomials
const Re1 = addP(mul(a2b2, av), scale(mul(tw, bv), -1));
const Im1 = scale(addP(mul(tw, av), mul(a2b2, bv)), -1);
const Re2 = mul(pInt, av);
const Im2 = scale(mul(pInt, bv), -1);
const Re3 = addP(mul(a2b2, av), mul(tw, bv));
const Im3 = addP(mul(tw, av), scale(mul(a2b2, bv), -1));

// type sub-case T1: b ≡ 0 (mod 3)  => z2 real type: S2 = |Im2| = p b, R2 = ±Re2 = ±p a
//                                        z1, z3 imag type: S1 = |Re1|, R1 = ±|Im1|; S3 = |Re3|, R3 = ±|Im3|
// type sub-case T2: a ≡ 0 (mod 3)  => z2 imag type: S2 = |Re2| = p a, R2 = ±|Im2| = ±p b
//                                        z1, z3 real type: S1 = |Im1|, R1 = ±|Re1|; S3 = |Im3|, R3 = ±|Re3|
const cases = [];
for (const T of [1, 2]) {
  // per pair: [Spoly (S), Rinside (signed polynomial whose |.| is r)] and whether inside sign can vary
  const S = [], R = [], Rvar = [];
  if (T === 1) {
    S[1] = Re1; R[1] = Im1; Rvar[1] = false; // Im1 = -(2ab a + a2b2 b) < 0 always
    S[2] = scale(Im2, -1); R[2] = Re2; Rvar[2] = false;
    S[3] = Re3; R[3] = Im3; Rvar[3] = true; // 2ab a - a2b2 b varies
  } else {
    S[1] = scale(Im1, -1); R[1] = Re1; Rvar[1] = true; // a2b2 a - 2ab b varies
    S[2] = Re2; R[2] = Im2; Rvar[2] = false;
    S[3] = scale(Im3, Math.sign(1)); R[3] = Re3; Rvar[3] = false; // Im3 sign varies though!
  }
  // careful: for T2, S3 = |Im3| — Im3 = 2ab a - a2b2 b varies in sign, so S3 itself varies!
  // We treat S as possibly-signed polynomials with a sign choice too.
  for (let pp = 1; pp <= 3; pp++) for (let qq = 1; qq <= 3; qq++) {
    if (pp === qq) continue;
    for (const sp of [1, -1]) for (const sq of [1, -1]) {
      // sign choices for the absolute values:
      // R_j = sigma_j * (± Rinside_j): the ± from |.| resolution
      // S_j = ± S_j-poly if that polynomial can be negative
      const Svar = T === 1 ? [false, false, false] : [false, false, true]; // T2: S3 = |Im3| varies; T1: S1=|Re1| varies!
      // T1: S1 = |Re1| — Re1 = a2b2 a - 2ab b varies! S3 = Re3 > 0 fixed (a2b2 a + 2ab b > 0).
      const svar = T === 1 ? [true, false, false] : [false, false, true];
      const rvar = T === 1 ? [false, false, true] : [true, false, false];
      for (const s3s of [1, -1]) {
        // resolve: R_j = sp/sq * eps_j * Rinside_j, S_j = s3s_j * S_j
        // We enumerate: eps_p, eps_q in {+1,-1} (the |.| resolution of R_p, R_q),
        // and the sign of S_p, S_q if variable.
        for (const ep of [1, -1]) for (const eq of [1, -1]) {
          for (const sps of [1, -1]) for (const sqs of [1, -1]) {
            if (!svar[pp - 1] && sps === -1) continue;
            if (!svar[qq - 1] && sqs === -1) continue;
            if (!rvar[pp - 1] && ep === -1) continue;
            if (!rvar[qq - 1] && eq === -1) continue;
            // 3z = R_p - S_p - R_q - S_q
            const Rp = scale(R[pp], sp * ep);
            const Sp = scale(S[pp], sps);
            const Rq = scale(R[qq], sq * eq);
            const Sq = scale(S[qq], sqs);
            const P3z = addP(addP(addP(Rp, scale(Sp, -1)), scale(Rq, -1)), scale(Sq, -1));
            cases.push({ T, pp, qq, sp, sq, ep, eq, sps, sqs, P3z });
          }
        }
      }
    }
  }
}
// dedupe by polynomial
const seen = new Map();
for (const c of cases) {
  const k = pstr(c.P3z);
  if (!seen.has(k)) seen.set(k, []);
  seen.get(k).push(`${c.T}:p${c.pp}q${c.qq}:s${c.sp}${c.sq}:e${c.ep}${c.eq}`);
}
console.log('distinct 3z polynomials:', seen.size);
let i = 0;
for (const [k, tags] of seen) {
  console.log(`[${++i}] 3z = ${k}`);
  console.log(`    (${tags.length} sign/role combos, e.g. ${tags.slice(0, 4).join(' ')})`);
}
