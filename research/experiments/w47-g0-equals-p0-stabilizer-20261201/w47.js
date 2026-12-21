// w47: Theorem D' — the repo-canonical G0 := <tau_u : u canonical projective rep, u perp p0>
// equals P0 := {g in Sp(4,q) : g*p0 = p0 (exact vector)}, for EVERY prime power q.
// Consequence (with K1505 Theorem A'/B + Lemma 1 + Lemma 2): for every prime power q>=4 the
// pencil-family G0 pair-orbit decomposition has EXACTLY 2 empty orbits (P1-orbit, P2-orbit), universally.
//
// Modes:
//   node w46.js fieldcheck <q>
//   node w46.js ss <q>           : Schreier-Sims |perm(G0)| vs q^4(q^2-1)/z
//   node w46.js sl2gen <q>       : canonical W-direction transvections generate SL(2,q) (BFS over SL(2,q))
//   node w46.js decomp <q> <N>   : N random P0 elements (independent (A,psi,t) parametrization) decomposed
//                                  into G0-justified factors (h1 in Sp(W), X = H_u H_v^-1 canonical word,
//                                  tau_{p0,lambda} commutator word), full matrix equality verified
//   node w46.js buildg <q> <N>   : Lemma-2 buildG matrices for sampled P1/P2 pairs: exact-p0 vector check + decomposition
//   node w46.js comm <q>         : commutator word check: [h_A H_e2 h_A^-1, H_e0] = tau_{p0,lambda} for all lambda
//   node w46.js p12 <q>          : G0 orbit BFS on P1-pair space and P2-pair space (single-orbit check)
'use strict';
const fs = require('fs');
const path = require('path');

const mode = process.argv[2] || 'fieldcheck';
const q = parseInt(process.argv[3], 10);
const N = parseInt(process.argv[4] || '200', 10);
if (!q) throw new Error('need q');

// ---------- field ----------
let P, DEG, modpoly;
function fieldSpec(q) {
  if (q === 2) return { P: 2, DEG: 1 };
  if (q === 3) return { P: 3, DEG: 1 };
  if (q === 5) return { P: 5, DEG: 1 };
  if (q === 7) return { P: 7, DEG: 1 };
  if (q === 11) return { P: 11, DEG: 1 };
  if (q === 13) return { P: 13, DEG: 1 };
  if (q === 17) return { P: 17, DEG: 1 };
  if (q === 19) return { P: 19, DEG: 1 };
  if (q === 23) return { P: 23, DEG: 1 };
  if (q === 29) return { P: 29, DEG: 1 };
  if (q === 31) return { P: 31, DEG: 1 };
  if (q === 37) return { P: 37, DEG: 1 }; // added 2026-12-01 (fast lane w48): prime field, same DEG=1 path
  if (q === 41) return { P: 41, DEG: 1 }; // added 2026-12-01 (fast lane w48): prime field, same DEG=1 path
  if (q === 4) return { P: 2, DEG: 2, modpoly: [1, 1, 1] };
  if (q === 8) return { P: 2, DEG: 3, modpoly: [1, 1, 0, 1] };
  if (q === 9) return { P: 3, DEG: 2, modpoly: [1, 0, 1] };
  if (q === 16) return { P: 2, DEG: 4, modpoly: [1, 1, 0, 0, 1] };
  if (q === 25) return { P: 5, DEG: 2, modpoly: [2, 0, 1] };
  if (q === 27) return { P: 3, DEG: 3, modpoly: [1, 2, 0, 1] };
  if (q === 32) return { P: 2, DEG: 5, modpoly: [1, 0, 1, 0, 0, 1] };
  if (q === 49) return { P: 7, DEG: 2, modpoly: [4, 0, 1] }; // x^2+4 = x^2-3, 3 non-QR mod 7
  throw new Error('unsupported q ' + q);
}
({ P, DEG, modpoly } = fieldSpec(q));
const digits = (x) => { const d = []; for (let i = 0; i < DEG; i++) { d.push(x % P); x = Math.floor(x / P); } return d; };
const fromDigits = (d) => { let v = 0; for (let i = DEG - 1; i >= 0; i--) v = v * P + d[i]; return v; };
const addT = [], subT = [], mulT = [], negT = new Array(q).fill(0), invT = new Array(q).fill(0);
for (let a = 0; a < q; a++) { addT.push(new Array(q).fill(0)); subT.push(new Array(q).fill(0)); mulT.push(new Array(q).fill(0)); }
{
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
    const da = digits(a), db = digits(b);
    addT[a][b] = fromDigits(da.map((x, i) => (x + db[i]) % P));
    subT[a][b] = fromDigits(da.map((x, i) => (x - db[i] + P) % P));
  }
  for (let a = 0; a < q; a++) negT[a] = subT[0][a];
  if (DEG === 1) {
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = (a * b) % q;
  } else {
    const pmul = (a, b) => {
      const da = digits(a), db = digits(b);
      const r = new Array(2 * DEG).fill(0);
      for (let i = 0; i < DEG; i++) for (let j = 0; j < DEG; j++) r[i + j] = (r[i + j] + da[i] * db[j]) % P;
      for (let i = r.length - 1; i >= DEG; i--) {
        const c = r[i]; if (c === 0) continue;
        for (let j = 0; j <= DEG; j++) r[i - DEG + j] = (r[i - DEG + j] - c * modpoly[j] + c * P * P) % P;
      }
      return fromDigits(r.slice(0, DEG));
    };
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = pmul(a, b);
  }
  for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a][b] === 1) invT[a] = b; }
  for (let a = 1; a < q; a++) if (invT[a] === 0) throw new Error('no inverse ' + a);
  if (mulT[1][1] !== 1 || addT[0][1] !== 1) throw new Error('field identity broken');
}
const add = (a, b) => addT[a][b];
const sub = (a, b) => subT[a][b];
const mul = (a, b) => mulT[a][b];
const div = (a, b) => mulT[a][invT[b]];
const neg = (a) => negT[a];
const vadd = (u, w) => [add(u[0], w[0]), add(u[1], w[1]), add(u[2], w[2]), add(u[3], w[3])];
const vsub = (u, w) => [sub(u[0], w[0]), sub(u[1], w[1]), sub(u[2], w[2]), sub(u[3], w[3])];
const vscale = (c, u) => [mul(c, u[0]), mul(c, u[1]), mul(c, u[2]), mul(c, u[3])];
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), neg(add(mul(u[2], w[0]), mul(u[3], w[1]))));
const veq = (u, w) => u[0] === w[0] && u[1] === w[1] && u[2] === w[2] && u[3] === w[3];
// B on W-coords (x0,x2): x0*y2 - x2*y0
const Bq = (x, y) => sub(mul(x[0], y[1]), mul(x[1], y[0]));

// ---------- conventions ----------
// p0 = e3 = (0,0,0,1) isotropic; Bfv(p0,x) = -x1 => H = p0^perp = {x1=0} = span{e0,e2,e3}.
// W = span{e0,e2}, Bfv(e0,e2)=1, Bfv(e1,p0)=1. rad(H)=<p0>. Quotient H/<p0> basis (e0,e2).
const p0v = [0, 0, 0, 1];
const e0v = [1, 0, 0, 0], e1v = [0, 1, 0, 0], e2v = [0, 0, 1, 0];

// ---------- matrices ----------
const mId = () => [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]];
function mmul(A, B) { const C = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let k = 0; k < 4; k++) s = add(s, mul(A[i][k], B[k][j])); C[i][j] = s; } return C; }
function mapply(A, v) { const o = [0, 0, 0, 0]; for (let i = 0; i < 4; i++) { let s = 0; for (let j = 0; j < 4; j++) s = add(s, mul(A[i][j], v[j])); o[i] = s; } return o; }
const meq = (A, B) => { for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if (A[i][j] !== B[i][j]) return false; return true; };
function minv(M) {
  const A = M.map(r => r.slice()); const I = mId();
  for (let c = 0; c < 4; c++) {
    let piv = -1;
    for (let r = c; r < 4; r++) if (A[r][c] !== 0) { piv = r; break; }
    if (piv < 0) throw new Error('singular');
    [A[c], A[piv]] = [A[piv], A[c]]; [I[c], I[piv]] = [I[piv], I[c]];
    const iv = invT[A[c][c]];
    A[c] = A[c].map(x => mul(x, iv)); I[c] = I[c].map(x => mul(x, iv));
    for (let r = 0; r < 4; r++) if (r !== c && A[r][c] !== 0) {
      const f = A[r][c];
      A[r] = A[r].map((x, j) => sub(x, mul(f, A[c][j])));
      I[r] = I[r].map((x, j) => sub(x, mul(f, I[c][j])));
    }
  }
  return I;
}
// tau_u : x -> x + B(x,u)u  (symplectic for any u). tauC(u,c): x -> x + c*B(x,u)u.
function tauM(u) { const c = [u[2], u[3], neg(u[0]), neg(u[1])]; const M = mId(); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) M[i][j] = add(M[i][j], mul(u[i], c[j])); return M; }
function tauC(u, cc) { const c = [u[2], u[3], neg(u[0]), neg(u[1])]; const M = mId(); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) M[i][j] = add(M[i][j], mul(cc, mul(u[i], c[j]))); return M; }
function isSymplectic(M) {
  const E = [e0v, e1v, e2v, p0v];
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++)
    if (Bfv(mapply(M, E[i]), mapply(M, E[j])) !== Bfv(E[i], E[j])) return false;
  return true;
}
// canonical projective rep of a nonzero vector
function canon4(v) {
  let k = 0; while (v[k] === 0) k++;
  if (v[k] === 1) return v.slice();
  const iv = invT[v[k]];
  return [mul(v[0], iv), mul(v[1], iv), mul(v[2], iv), mul(v[3], iv)];
}

// ---------- induced action on H/<p0> (basis e0,e2) ----------
function induced(M) { return [[M[0][0], M[0][2]], [M[2][0], M[2][2]]]; }
const m2eq = (A, B) => A[0][0] === B[0][0] && A[0][1] === B[0][1] && A[1][0] === B[1][0] && A[1][1] === B[1][1];
const m2mul = (A, B) => [[add(mul(A[0][0], B[0][0]), mul(A[0][1], B[1][0])), add(mul(A[0][0], B[0][1]), mul(A[0][1], B[1][1]))],
                          [add(mul(A[1][0], B[0][0]), mul(A[1][1], B[1][0])), add(mul(A[1][0], B[0][1]), mul(A[1][1], B[1][1]))]];
const m2id = () => [[1, 0], [0, 1]];
const m2det = (A) => sub(mul(A[0][0], A[1][1]), mul(A[0][1], A[1][0]));
// Sp(W) element acting as A on W (det A = 1), fixing e1 and p0
function spW(A) {
  // columns: e0 -> (A00,0,A10,0); e2 -> (A01,0,A11,0); e1 -> e1; p0 -> p0
  return [[A[0][0], 0, A[0][1], 0], [0, 1, 0, 0], [A[1][0], 0, A[1][1], 0], [0, 0, 0, 1]];
}

// ---------- repo-canonical G0 generator facts ----------
// H(w) := tau_{canon(p0+w)} * tau_{canon(w)}^{-1} for w in W\{0}: equals h2(w)^{s_w}, s_w = 1/(first-nonzero w)^2
// psi(H(w)) = s_w * B(.,w) (action on H: x -> x + psi(x) p0), t(H(w)) = s_w.
function Hgen(w) { // w = [w0, w2] W-coords
  const w4 = [w[0], 0, w[1], 0];
  const pw = vadd(p0v, w4);
  const M = mmul(tauM(canon4(pw)), minv(tauM(canon4(w4))));
  return M;
}
// h2(w) = tau_{p0+w} tau_w^{-1}  (full-vector form; in G0 exactly when q even or prime, else via X-construction)
function h2full(w) { // w = [w0,w2]
  return mmul(tauM(vadd(p0v, [w[0], 0, w[1], 0])), minv(tauM([w[0], 0, w[1], 0])));
}
function psiOfHeis(M) { // M in P0 acting trivially on quotient: return [alpha0, alpha2] with M(e0)=e0+a0*p0 etc.
  const i0 = mapply(M, e0v), i2 = mapply(M, e2v);
  if (i0[0] !== 1 || i0[1] !== 0 || i0[2] !== 0) throw new Error('psiOfHeis e0');
  if (i2[0] !== 0 || i2[1] !== 0 || i2[2] !== 1) throw new Error('psiOfHeis e2');
  return [i0[3], i2[3]];
}
// t-param: M(e1) = e1 + wM + t*p0 with wM in W; return [wM0, wM2, t]
function tOfHeis(M) {
  const i1 = mapply(M, e1v);
  if (i1[1] !== 1) throw new Error('tOfHeis');
  return [i1[0], i1[2], i1[3]];
}

// ---------- Theorem D' constructive decomposition ----------
// X(w_psi): an element of G0 (explicit canonical word) with psi(X) = B(., w_psi) exactly.
// - q even or q prime: X = h2(w_psi) = tau_{p0+w} tau_w^{-1} (canonical-or-power, in G0).
// - q odd prime power (e>=2): X = H(u) H(v)^{-1} with u = mu*w, v = nu*w, (1/mu - 1/nu) = (first-nonzero w)^2
//   (psi(X) = B(., s_u u - s_v v), s_u u - s_v v = w*(1/mu - 1/nu)/w_i^2 = w).
function Xgen(w) { // w = [w0,w2] != 0; returns {M, word} with M in G0
  if (P === 2 || DEG === 1) {
    const M = h2full(w);
    return { M, kind: 'h2' };
  }
  // odd prime power
  let wi = w[0] !== 0 ? w[0] : w[1]; // first nonzero coordinate
  const wi2 = mul(wi, wi);
  let mu, nu;
  if (wi2 !== 1) { mu = 1; nu = invT[sub(1, wi2)]; }
  else { // 1 - wi^2 = 0: use mu=2, nu=-2 (1/2 - (-1/2) = 1 = wi^2 in odd char)
    mu = 2; nu = sub(0, 2); // -2
    // check: 1/mu - 1/nu = 1/2 - 1/(-2) = 1/2 + 1/2 = 1 = wi^2  (valid since char odd)
    const half = invT[2];
    if (sub(half, invT[nu]) !== 1) throw new Error('mu/nu solve');
  }
  if (sub(invT[mu], invT[nu]) !== wi2) throw new Error('mu/nu solve 2');
  const u = [mul(mu, w[0]), mul(mu, w[1])];
  const v = [mul(nu, w[0]), mul(nu, w[1])];
  if (u[0] === 0 && u[1] === 0) throw new Error('u zero');
  if (v[0] === 0 && v[1] === 0) throw new Error('v zero');
  const M = mmul(Hgen(u), minv(Hgen(v)));
  return { M, kind: 'HH' };
}
// char 2: no uniform short center construction known; decomp/buildg restricted to odd q.
// For even q, G0 = P0 is verified by SS order equality (see ss mode) and mitm word witnesses (q=4).
function center2Word(lambda) {
  throw new Error('char-2 center word not constructed (odd-q only path)');
}
// tau_{p0,lambda} commutator word (ODD q): [h_A H(e2) h_A^{-1}, H(e0)] with A = [[0,1],[-1, mu]],
// Ae2 = (1, mu), c = psi_X(w(psi_Y)) - psi_Y(w(psi_X)) = B(e0,y) - B(y,e0) = 2*mu  => mu = lambda/2.
// For q even this commutator is trivial (Heisenberg commutators die in char 2); use mitm-found word / center2.
function tauP0Word(lambda) {
  if (P === 2) return center2Word(lambda);
  const mu = div(lambda, 2);
  const A = [[0, 1], [neg(1), mu]];
  if (m2det(A) !== 1) throw new Error('A det');
  const hA = spW(A);
  const C1 = mmul(mmul(hA, Hgen([0, 1])), minv(hA)); // h_A H(e2) h_A^{-1}
  const C2 = Hgen([1, 0]); // H(e0)
  const comm = mmul(mmul(C1, C2), mmul(minv(C1), minv(C2)));
  return comm;
}
// decompose M in P0: M = h1^{-1} * X * tau_{p0,lambda}, with h1 in Sp(W) <= G0, X in G0 (explicit), tau in G0 (explicit word)
function decomposeP0(M) {
  const errs = [];
  if (!veq(mapply(M, p0v), p0v)) return { ok: false, errs: ['M moves p0'] };
  if (!isSymplectic(M)) return { ok: false, errs: ['M not symplectic'] };
  // M preserves H (it must, being in P0): check images of e0,e2 in H
  for (const v of [e0v, e2v]) if (mapply(M, v)[1] !== 0) return { ok: false, errs: ['M(H) not in H'] };
  let h1, g1, X, g2, T;
  try {
    // Step 1: h1 in Sp(W) with induced(h1) * induced(M) = I
    const A = induced(M);
    const Ainv = [[A[1][1], neg(A[0][1])], [neg(A[1][0]), A[0][0]]];
    if (!m2eq(m2mul(Ainv, A), m2id())) throw new Error('Ainv');
    h1 = spW(Ainv);
    if (!m2eq(m2mul(induced(h1), A), m2id())) throw new Error('h1 induced');
    g1 = mmul(h1, M);
    // g1 fixes p0 and acts trivially on quotient: g1(e0) = e0 + a0 p0, g1(e2) = e2 + a2 p0
    const [a0, a2] = psiOfHeis(g1);
    // psi(x0,x2) = x0*a0 + x2*a2 = B((x0,x2),(w0,w2)) = x0*w2 - x2*w0  => w2 = a0, w0 = -a2
    const w0 = neg(a2), w2 = a0;
    if (w0 === 0 && w2 === 0) { X = mId(); }
    else {
      const Xr = Xgen([w0, w2]);
      X = Xr.M;
      // verify psi(X) == psi(g1)
      const [x0, x2] = psiOfHeis(X);
      if (x0 !== a0 || x2 !== a2) throw new Error('X psi mismatch');
    }
    // Step 3: g2 = X^{-1} g1 fixes H pointwise -> g2 = tau_{p0,lambda}
    g2 = mmul(minv(X), g1);
    for (const v of [e0v, e2v, p0v]) if (!veq(mapply(g2, v), v)) throw new Error('g2 not fixing H');
    const gi = mapply(g2, e1v);
    if (gi[0] !== 0 || gi[2] !== 0 || gi[1] !== 1) throw new Error('g2(e1) not e1 + c p0');
    const lambda = gi[3];
    T = tauC(p0v, lambda);
    if (!meq(g2, T)) throw new Error('g2 != tau_{p0,lambda}');
    // verify commutator word realizes tau_{p0,lambda}
    const W = tauP0Word(lambda);
    if (!meq(W, T)) throw new Error('commutator word mismatch');
    // final: M = h1^{-1} X T
    const recon = mmul(mmul(minv(h1), X), T);
    if (!meq(recon, M)) throw new Error('reconstruction mismatch');
  } catch (e) { return { ok: false, errs: ['decomp: ' + e.message] }; }
  return { ok: true };
}

// ---------- independent random P0 element via (A, psi, t) ----------
let rngState = 12345;
function rnd() { rngState = (rngState * 1103515245 + 12345) & 0x7fffffff; return rngState % q; }
function randSL2() {
  let A = m2id();
  for (let i = 0; i < 6; i++) {
    const t = rnd();
    if (rnd() % 2) A = m2mul([[1, 0], [t, 1]], A); else A = m2mul([[1, t], [0, 1]], A);
  }
  if (m2det(A) !== 1) throw new Error('randSL2 det');
  return A;
}
function randomP0() {
  const A = randSL2();
  const a0 = rnd(), a2 = rnd(), t = rnd();
  const A00 = A[0][0], A01 = A[0][1], A10 = A[1][0], A11 = A[1][1];
  const det = sub(mul(A10, neg(A01)), mul(neg(A00), A11)); // det A = 1
  if (det !== 1) throw new Error('det mismatch ' + det);
  const idet = invT[det];
  const w0 = mul(sub(mul(neg(a0), neg(A01)), mul(neg(A00), neg(a2))), idet);
  const w2 = mul(sub(mul(A10, neg(a2)), mul(neg(a0), A11)), idet);
  const M = [[A00, w0, A01, 0], [0, 1, 0, 0], [A10, w2, A11, 0], [a0, t, a2, 1]];
  const chk1 = sub(mul(w0, A10), mul(w2, A00)); if (chk1 !== neg(a0)) throw new Error('w solve 1');
  const chk2 = sub(mul(w0, A11), mul(w2, A01)); if (chk2 !== neg(a2)) throw new Error('w solve 2');
  if (!isSymplectic(M)) throw new Error('randomP0 not symplectic');
  if (!veq(mapply(M, p0v), p0v)) throw new Error('randomP0 moves p0');
  return M;
}

// ---------- projective points ----------
function buildPoints() {
  const reps = [];
  const rec = (pos, v) => {
    if (pos === 4) { let k = 0; while (v[k] === 0) k++; if (v[k] === 1) reps.push(v.slice()); return; }
    for (let c = 0; c < q; c++) { v[pos] = c; rec(pos + 1, v); }
  };
  rec(0, [0, 0, 0, 0]);
  const NP = reps.length;
  if (NP !== q * q * q + q * q + q + 1) throw new Error('NP mismatch');
  const ridx = new Map();
  for (let i = 0; i < NP; i++) ridx.set(reps[i].join(','), i);
  const canonIdx = (vin) => {
    const v = [vin[0], vin[1], vin[2], vin[3]];
    let k = 0; while (v[k] === 0) k++;
    if (v[k] !== 1) { const iv = invT[v[k]]; for (let i = 0; i < 4; i++) v[i] = mulT[v[i]][iv]; }
    return ridx.get(v.join(','));
  };
  return { reps, NP, canonIdx };
}
function transvectionPerm(u, reps, NP, canonIdx) {
  const perm = new Int32Array(NP);
  for (let i = 0; i < NP; i++) {
    const p = reps[i], b = Bfv(p, u);
    perm[i] = b === 0 ? i : canonIdx(vadd(p, vscale(b, u)));
  }
  return perm;
}
function g0Gens(reps, NP, canonIdx) {
  const gens = [];
  for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) gens.push(transvectionPerm(reps[i], reps, NP, canonIdx));
  return gens;
}

// ---------- Schreier-Sims (deterministic, queue-based) ----------
function schreierSimsOrder(gens, n) {
  // levels[i] = { base, gens[], orbit Map(point->transversal perm), } ; transversal stored as perm arrays
  const levels = [];
  const identity = new Int32Array(n); for (let x = 0; x < n; x++) identity[x] = x;
  const permComp = (f, g) => { const r = new Int32Array(n); for (let x = 0; x < n; x++) r[x] = f[g[x]]; return r; };
  const permInv = (f) => { const r = new Int32Array(n); for (let x = 0; x < n; x++) r[f[x]] = x; return r; };
  const permEq = (f, g) => { for (let x = 0; x < n; x++) if (f[x] !== g[x]) return false; return true; };
  function buildLevel(gs) {
    let base = -1;
    outer: for (let x = 0; x < n; x++) { for (const g of gs) if (g[x] !== x) { base = x; break outer; } }
    if (base < 0) return { base: -1, gens: gs, orbit: null, trans: null };
    const orbit = new Map(); const trans = new Map(); // point -> perm u with u(base)=point
    const ubase = identity;
    orbit.set(base, true); trans.set(base, ubase);
    const queue = [base];
    while (queue.length) {
      const x = queue.shift();
      for (const g of gs) {
        const y = g[x];
        if (!orbit.has(y)) {
          const u = permComp(g, trans.get(x)); // u = g after u_x : u(base) = g(x) = y
          orbit.set(y, true); trans.set(y, u); queue.push(y);
        }
      }
    }
    return { base, gens: gs, orbit, trans };
  }
  levels.push(buildLevel(gens.slice()));
  const queue = []; // (level, schreier generator perm)
  function pushSchreiers(i) {
    const L = levels[i];
    if (!L || L.base < 0) return;
    for (const [x] of L.orbit) {
      for (const g of L.gens) {
        const y = g[x];
        const ux = L.trans.get(x), uy = L.trans.get(y);
        // sigma = uy^{-1} o g o ux  (fixes base)
        const sigma = permComp(permInv(uy), permComp(g, ux));
        queue.push([i + 1, sigma]);
      }
    }
  }
  pushSchreiers(0);
  const checkInv = () => {
    for (let l = 0; l < levels.length; l++) {
      const L = levels[l];
      if (!L) continue;
      if (L.base < 0) continue;
      for (let m = 0; m < l; m++) {
        const bm = levels[m] && levels[m].base;
        if (bm === undefined || bm < 0) continue;
        for (const g of L.gens) if (g[bm] !== bm) return 'level ' + l + ' gen moves earlier base ' + bm;
      }
      for (const g of L.gens) if (g[L.base] !== L.base && !L.orbit.has(g[L.base])) return 'level ' + l + ' gen base-orbit inconsistent';
    }
    return null;
  };
  let inv0 = checkInv();
  if (inv0) throw new Error('initial invariant broken: ' + inv0);
  let ops = 0;
  while (queue.length) {
    const [startLevel, h] = queue.shift();
    if (++ops > 50000000) throw new Error('ss ops guard');
    // sift h through levels startLevel..
    let cur = h;
    let failLevel = -1;
    for (let l = startLevel; l < levels.length; l++) {
      const L = levels[l];
      if (!L || L.base < 0) break;
      const y = cur[L.base];
      if (!L.orbit.has(y)) { failLevel = l; break; }
      cur = permComp(permInv(L.trans.get(y)), cur);
    }
    if (failLevel < 0 && permEq(cur, identity)) continue; // h already in group
    // add cur as new generator at level failLevel (or new level)
    const lv = failLevel < 0 ? levels.length : failLevel;
    while (levels.length < lv) levels.push(null);
    const oldGens = (levels[lv] && levels[lv].gens) ? levels[lv].gens.slice() : [];
    levels[lv] = buildLevel(oldGens.concat([cur]));
    // truncate deeper levels (their residues were stripped against old bases) and drop stale queue entries
    levels.length = lv + 1;
    for (let qi = queue.length - 1; qi >= 0; qi--) if (queue[qi][0] > lv + 1) queue.splice(qi, 1);
    const inv = checkInv();
    if (inv) throw new Error('invariant broken after insert at ' + lv + ': ' + inv + ' (ops=' + ops + ')');
    // re-push schreier generators for level lv (levels before unchanged)
    pushSchreiers(lv);
  }
  let order = 1n;
  const lvlInfo = [];
  for (const L of levels) {
    if (!L || L.base < 0) continue;
    order = order * BigInt(L.orbit.size);
    lvlInfo.push({ base: L.base, orbit: L.orbit.size, ngen: L.gens.length });
  }
  return { order, levels: lvlInfo };
}

// ---------- main ----------
const OUT = path.join(__dirname, 'outputs');
fs.mkdirSync(OUT, { recursive: true });
const out = [];
const say = (s) => { out.push(s); console.log(s); };

function run() {
  const z = 1; // P0 (vector stabilizer) contains no nontrivial scalars: lambda*p0 = p0 iff lambda=1
  const expectedImageOrder = BigInt(q) ** 4n * BigInt(q * q - 1);
  if (mode === 'mitm') {
    // MITM word search for tau_{p0,c} perms in canonical G0 generators (perm level)
    const { reps, NP, canonIdx } = buildPoints();
    const gens = g0Gens(reps, NP, canonIdx);
    const permOf = (M) => { const p = new Int32Array(NP); for (let i = 0; i < NP; i++) p[i] = canonIdx(mapply(M, reps[i])); return p; };
    const inv = (f) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[f[x]] = x; return r; };
    const comp = (f, g) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[x] = f[g[x]]; return r; };
    const k = parseInt(process.argv[4] || '3', 10);
    // gens with inverses
    const G = [];
    for (const g of gens) { G.push(g); G.push(inv(g)); }
    // BFS to depth k
    const map = new Map(); // key -> {perm, word}
    const idp = new Int32Array(NP); for (let x = 0; x < NP; x++) idp[x] = x;
    map.set(idp.join(','), { perm: idp, word: [] });
    let frontier = [{ perm: idp, word: [] }];
    for (let d = 0; d < k; d++) {
      const nf = [];
      for (const el of frontier) for (let gi = 0; gi < G.length; gi++) {
        const c = comp(G[gi], el.perm);
        const key = c.join(',');
        if (!map.has(key)) { const w = { perm: c, word: el.word.concat([gi]) }; map.set(key, w); nf.push(w); }
      }
      frontier = nf;
      say('depth ' + (d + 1) + ': ' + map.size + ' elements');
    }
    // targets
    for (let c = 1; c < q; c++) {
      const t = permOf(tauC(p0v, c));
      const tk = t.join(',');
      let found = null;
      for (const [key, el] of map) {
        // need el.perm o r = t  => r = el.perm^{-1} o t
        const r = comp(inv(el.perm), t);
        if (map.has(r.join(','))) { found = el.word.concat(map.get(r.join(',')).word.map(x => x)); found = [el.word, map.get(r.join(',')).word]; break; }
      }
      if (found) {
        const dec = (word) => word.map(gi => (gi % 2 === 0 ? 'g' + (gi / 2) : 'g' + ((gi - 1) / 2) + '^-1')).join(' * ');
        say('tau_{p0,' + c + '}: FOUND  left=[' + dec(found[0]) + '] right=[' + dec(found[1]) + '] total len=' + (found[0].length + found[1].length));
        // decode: what are the gens used? print reps and matrix-level word
        const gm = [];
        for (let gi = 0; gi < G.length; gi += 2) { const u = reps[genIdx(gi / 2)]; gm.push('g' + (gi / 2) + ' = canon ' + u.join(',')); }
        function genIdx(i) { let n = 0; for (let r = 0; r < NP; r++) if (Bfv(p0v, reps[r]) === 0) { if (n === i) return r; n++; } throw new Error('genIdx'); }
        for (const gline of gm) say('  ' + gline);
      } else {
        say('tau_{p0,' + c + '}: NOT FOUND at depth ' + 2 * k);
      }
    }
    fs.writeFileSync(path.join(OUT, 'w47_mitm_q'+q+'.txt'), out.join('\n')+'\n');
    return;
  }
  if (mode === 'c2scan') {
    // char 2: scan commutators / short products of canonical transvections for tau_{p0,c}
    const { reps, NP, canonIdx } = buildPoints();
    const Hreps = [];
    for (const r of reps) if (Bfv(p0v, r) === 0 && !(r[0] === 0 && r[1] === 0 && r[2] === 0 && r[3] === 1)) Hreps.push(r);
    say('H canonical dirs: ' + Hreps.length);
    const hits = new Map();
    const record = (desc, M) => {
      if (!isSymplectic(M)) { say('not symp: ' + desc); return; }
      if (!veq(mapply(M, p0v), p0v)) return;
      // check form: fixes e0,e2,p0 exactly? and e1 -> e1 + c p0
      const i0 = mapply(M, e0v), i2 = mapply(M, e2v), i1 = mapply(M, e1v);
      if (veq(i0, e0v) && veq(i2, e2v) && i1[0] === 0 && i1[2] === 0 && i1[1] === 1 && i1[3] !== 0) {
        const c = i1[3];
        if (!hits.has(c)) hits.set(c, []);
        if (hits.get(c).length < 3) hits.get(c).push(desc + ' c=' + c);
      }
    };
    const tM = (u) => tauM(u);
    for (let i = 0; i < Hreps.length; i++) for (let j = 0; j < Hreps.length; j++) {
      if (i === j) continue;
      const u = Hreps[i], v = Hreps[j];
      if (Bfv(u, v) === 0) continue;
      // [u,v] = u v u v (char 2)
      const M = mmul(mmul(mmul(tM(u), tM(v)), tM(u)), tM(v));
      record('[tau_' + u + ',tau_' + v + ']', M);
    }
    say('commutator hits: ' + [...hits.keys()].join(',') || 'none');
    for (const [c, ds] of hits) say('c=' + c + ': ' + ds.join(' | '));
    // also: products of the form tau_u tau_v tau_u (for B(u,v)!=0)
    const hits2 = new Map();
    for (let i = 0; i < Hreps.length; i++) for (let j = 0; j < Hreps.length; j++) {
      if (i === j) continue;
      const u = Hreps[i], v = Hreps[j];
      if (Bfv(u, v) === 0) continue;
      const M = mmul(mmul(tM(u), tM(v)), tM(u));
      if (isSymplectic(M) && veq(mapply(M, p0v), p0v)) {
        const i1 = mapply(M, e1v), i0 = mapply(M, e0v), i2 = mapply(M, e2v);
        if (veq(i0, e0v) && veq(i2, e2v) && i1[0] === 0 && i1[2] === 0 && i1[1] === 1 && i1[3] !== 0) {
          const c = i1[3];
          if (!hits2.has(c)) hits2.set(c, []);
          if (hits2.get(c).length < 3) hits2.get(c).push('tau_' + u + ' tau_' + v + ' tau_' + u + ' c=' + c);
        }
      }
    }
    say('uvu hits: ' + [...hits2.keys()].join(',') || 'none');
    for (const [c, ds] of hits2) say('c=' + c + ': ' + ds.join(' | '));
    fs.writeFileSync(path.join(OUT, 'w47_c2scan_q'+q+'.txt'), out.join('\n')+'\n');
    return;
  }
  if (mode === 'stab') {
    // G0 point-orbit sizes + |Stab_G0(point)| = |P0|/orbit  (G0 = P0 by Theorem D')
    const { reps, NP, canonIdx } = buildPoints();
    const gens = g0Gens(reps, NP, canonIdx);
    const orbitOf = (x) => { const seen = new Set([x]); const st = [x]; while (st.length) { const y = st.pop(); for (const g of gens) if (!seen.has(g[y])) { seen.add(g[y]); st.push(g[y]); } } return seen.size; };
    const order = BigInt(q) ** 4n * BigInt(q * q - 1);
    const pts = { 'p0=reps0': 0 };
    // find reps indices of e2=(0,0,1,0), e0=(1,0,0,0), e1=(0,1,0,0)
    const find = (v) => reps.findIndex(r => veq(r, v));
    pts['e2'] = find(e2v); pts['e0'] = find(e0v); pts['e1'] = find(e1v); pts['p0+e2'] = find([0, 0, 1, 1]); pts['e0+e2'] = find([1, 0, 1, 0]);
    for (const [nm, idx] of Object.entries(pts)) {
      const o = orbitOf(idx);
      say('q=' + q + ' point ' + nm + ' orbit=' + o + ' |Stab| = |P0|/orbit = ' + (order / BigInt(o)) + ' integer=' + (order % BigInt(o) === 0n));
    }
    fs.writeFileSync(path.join(OUT, 'w47_stab_q' + q + '.txt'), out.join('\n') + '\n');
    return;
  }
  if (mode === 'keycensus') {
    // K1507 key census (exact per-key counts vs closed forms) + per-key purity/single-orbit BFS (capped for huge keys)
    // key definition verbatim from K1507 w46 kit: (pattern; P6: tclass {t,-t}, t=gamma/(alpha*beta) via index-compare; collinear p0 in line(a,b))
    const t0 = Date.now();
    const { reps, NP, canonIdx } = buildPoints();
    const gens = g0Gens(reps, NP, canonIdx);
    const RA = new Int32Array(NP * 4);
    for (let i = 0; i < NP; i++) for (let k = 0; k < 4; k++) RA[i * 4 + k] = reps[i][k];
    const alphaArr = new Int32Array(NP);
    for (let i = 0; i < NP; i++) alphaArr[i] = Bfv(p0v, reps[i]); // = -x1
    // fast collinear: p0 in line(a,b)  <=> d01=d02=d12=0 on coords {0,1,2} and w = b_i*a3 - a_i*b3 != 0
    const collin = (a4, b4) => {
      const d01 = sub(mul(a4[0], b4[1]), mul(a4[1], b4[0]));
      if (d01 !== 0) return false;
      const d02 = sub(mul(a4[0], b4[2]), mul(a4[2], b4[0]));
      if (d02 !== 0) return false;
      const d12 = sub(mul(a4[1], b4[2]), mul(a4[2], b4[1]));
      if (d12 !== 0) return false;
      for (let i = 0; i < 3; i++) {
        if (a4[i] !== 0 || b4[i] !== 0) {
          const w = sub(mul(b4[i], a4[3]), mul(a4[i], b4[3]));
          return w !== 0;
        }
      }
      return false; // rows all zero cannot happen for P6 (alpha,beta != 0)
    };
    const keyOf = (a, b) => {
      const av = reps[a], bv = reps[b];
      const alpha = alphaArr[a], beta = alphaArr[b];
      const gamma = Bfv(av, bv);
      const k0 = (alpha === 0 ? 1 : 0) + (beta === 0 ? 1 : 0);
      let pat;
      if (k0 === 2) pat = gamma === 0 ? 'P3' : 'P2';
      else if (k0 === 1) pat = gamma === 0 ? 'P1' : 'P4';
      else pat = gamma === 0 ? 'P5' : 'P6';
      if (pat === 'P6') {
        const t = div(gamma, mul(alpha, beta)); const nt = neg(t);
        const tc = t <= nt ? t : nt;
        const coll = collin(av, bv) ? 'coll' : 'nc';
        return pat + '|' + tc + '|' + coll;
      }
      return pat + '|-|-';
    };
    const keyCount = new Map(), firstPair = new Map();
    let total = 0;
    for (let a = 1; a < NP; a++) {
      const a4 = [RA[a * 4], RA[a * 4 + 1], RA[a * 4 + 2], RA[a * 4 + 3]];
      const alpha = alphaArr[a];
      for (let b = a + 1; b < NP; b++) {
        total++;
        const beta = alphaArr[b];
        const b0 = RA[b * 4], b1 = RA[b * 4 + 1], b2 = RA[b * 4 + 2], b3 = RA[b * 4 + 3];
        const gamma = add(add(mul(a4[0], b2), mul(a4[1], b3)), neg(add(mul(a4[2], b0), mul(a4[3], b1))));
        const k0 = (alpha === 0 ? 1 : 0) + (beta === 0 ? 1 : 0);
        let key;
        if (k0 === 2) key = gamma === 0 ? 'P3|-|-' : 'P2|-|-';
        else if (k0 === 1) key = gamma === 0 ? 'P1|-|-' : 'P4|-|-';
        else key = gamma === 0 ? 'P5|-|-' : null;
        if (key === null) {
          const t = mulT[gamma][invT[mul(alpha, beta)]]; const nt = negT[t];
          const tc = t <= nt ? t : nt;
          const d01 = subT[mul(a4[0], b1)][mul(a4[1], b0)];
          let coll;
          if (d01 !== 0) coll = 'nc';
          else {
            const d02 = subT[mul(a4[0], b2)][mul(a4[2], b0)];
            if (d02 !== 0) coll = 'nc';
            else {
              const d12 = subT[mul(a4[1], b2)][mul(a4[2], b1)];
              if (d12 !== 0) coll = 'nc';
              else {
                let w = 0, found = false;
                for (let i = 0; i < 3; i++) {
                  const bi = i === 0 ? b0 : (i === 1 ? b1 : b2);
                  if (a4[i] !== 0 || bi !== 0) { w = subT[mul(bi, a4[3])][mul(a4[i], b3)]; found = true; break; }
                }
                coll = (found && w !== 0) ? 'coll' : 'nc';
              }
            }
          }
          key = 'P6|' + tc + '|' + coll;
        }
        const c = keyCount.get(key);
        if (c === undefined) { keyCount.set(key, 1); firstPair.set(key, [a, b]); } else keyCount.set(key, c + 1);
      }
      if (a % 2000 === 0) console.error('census a=' + a + '/' + NP + ' keys=' + keyCount.size + ' ms=' + (Date.now() - t0));
    }
    say('q=' + q + ' NP=' + NP + ' gens=' + gens.length + ' census-pairs=' + total + ' distinct-keys=' + keyCount.size + ' ms=' + (Date.now() - t0));
    // closed-form checks
    const expTotal = NP * (NP - 1) / 2 - (NP - 1);
    const patCount = (p) => { let s = 0; for (const [k, c] of keyCount) if (k.startsWith(p)) s += c; return s; };
    const exp = { P1: q * q * q * (q + 1), P2: q * q * q * (q + 1) / 2, P3: q * (q * q - 1) / 2, P4: q * q * q * (q * q - 1), P5: q * q * q * (q * q - 1) / 2, P6: Math.round(Math.pow(q, 5) * (q - 1) / 2) };
    for (const p of ['P1', 'P2', 'P3', 'P4', 'P5', 'P6']) {
      const got = patCount(p);
      say('  ' + p + ' count=' + got + ' closed-form=' + exp[p] + ' match=' + (got === exp[p]));
    }
    say('  total-pairs-check: ' + (total === expTotal));
    // P6 structure: t-class count, per t-class coll/nc sizes, collinear total
    const tcSet = new Set(); let collTotal = 0; let ncPerClassOK = true, collPerClassOK = true, classCountOK = true;
    const perClass = new Map();
    for (const [k, c] of keyCount) {
      const [pat, tc, fl] = k.split('|');
      if (pat !== 'P6') continue;
      tcSet.add(tc);
      if (fl === 'coll') collTotal += c;
      if (!perClass.has(tc)) perClass.set(tc, {});
      perClass.get(tc)[fl] = c;
    }
    const expTc = (q - 1) / 2;
    say('  P6 tclasses=' + tcSet.size + ' expected=' + expTc + ' match=' + (tcSet.size === expTc));
    say('  P6 collinear-total=' + collTotal + ' closed-form=' + ((q - 1) * q * q * q / 2) + ' match=' + (collTotal === (q - 1) * q * q * q / 2));
    for (const [tc, fls] of perClass) {
      if (fls.coll !== q * q * q) collPerClassOK = false;
      if (fls.nc !== q * q * q * (q * q - 1)) ncPerClassOK = false;
    }
    say('  per-tclass coll=q^3: ' + collPerClassOK + '  per-tclass nc=q^3(q^2-1): ' + ncPerClassOK);
    const expKeys = q + 4;
    say('  distinct-keys=' + keyCount.size + ' expected q+4=' + expKeys + ' match=' + (keyCount.size === expKeys));
    // per-key BFS verification
    const CAP = 400000, NCCAP = 30000;
    let fullOK = 0, capped = 0, impure = 0, sizeBad = 0;
    const keyLines = [];
    for (const [key, cnt] of [...keyCount.entries()].sort()) {
      const [a0, b0] = firstPair.get(key);
      const isNC = key.endsWith('nc') || key.startsWith('P4') || key.startsWith('P5');
      const cap = cnt <= CAP ? cnt : (isNC ? NCCAP : NCCAP);
      const seen = new Set([a0 * NP + b0]);
      const stack = [a0 * NP + b0];
      let imp = 0;
      while (stack.length && seen.size < cap) {
        const cur = stack.pop(); const A = (cur / NP) | 0, B = cur % NP;
        for (let gi = 0; gi < gens.length; gi++) {
          const g = gens[gi];
          const x = g[A], y = g[B];
          const id = x < y ? x * NP + y : y * NP + x;
          if (!seen.has(id)) {
            seen.add(id);
            if (keyOf(x, y) !== key) imp++;
            stack.push(id);
            if (seen.size >= cap) break;
          }
        }
      }
      const covered = seen.size;
      const single = covered === cnt;
      if (imp > 0) impure++;
      if (single) fullOK++; else { capped++; if (covered < Math.min(cap, cnt)) sizeBad++; }
      keyLines.push('  KEY ' + key + ' count=' + cnt + ' rep=' + a0 + ',' + b0 + ' bfs-covered=' + covered + (single ? ' FULL-SINGLE-ORBIT' : ' CAPPED(purity-sample)') + ' impure=' + imp);
    }
    say('per-key BFS: full-single-orbit=' + fullOK + ' capped-purity=' + capped + ' impure-keys=' + impure + ' bfs-shortkeys=' + sizeBad);
    for (const l of keyLines) say(l);
    say('RESULT q=' + q + ': keys=' + keyCount.size + '/' + expKeys + ' counts-closed-form-match=' + (patCount('P1') === exp.P1 && patCount('P2') === exp.P2 && patCount('P3') === exp.P3 && patCount('P4') === exp.P4 && patCount('P5') === exp.P5 && patCount('P6') === exp.P6) + ' impure=' + impure + ' full=' + fullOK + ' ms=' + (Date.now() - t0));
    fs.writeFileSync(path.join(OUT, 'w47_keycensus_q' + q + '.txt'), out.join('\n') + '\n');
    return;
  }
  if (mode === 'p0perm') {
    // enumerate perm(P0) via (A,psi,t) parametrization: |P0| = q^3 * |SL(2,q)|
    const { reps, NP, canonIdx } = buildPoints();
    const permOf = (M) => { const p = new Int32Array(NP); for (let i = 0; i < NP; i++) p[i] = canonIdx(mapply(M, reps[i])); return p; };
    const key = (p) => p.join(',');
    const seen = new Set();
    // enumerate SL(2,q) by closure from L(1), U(1)
    const L1 = [[1, 0], [1, 1]], U1 = [[1, 1], [0, 1]];
    const sl2 = new Set([key([[1,0],[0,1]])]);
    let fr = [[[1,0],[0,1]]];
    while (fr.length) { const nf = []; for (const A of fr) for (const G of [L1, U1]) { const B = m2mul(G, A); const k = key(B); if (!sl2.has(k)) { sl2.add(k); nf.push(B); } } fr = nf; }
    say('|SL(2,q)|=' + sl2.size + ' expected=' + (q * (q * q - 1)));
    const wvecs = [];
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) if (a || b) wvecs.push([a, b]);
    for (const Ak of sl2) {
      const A = Ak.split(',').map(Number);
      for (const w of wvecs) for (let t = 0; t < q; t++) {
        // M: acts as A on W, psi = B(.,w) on H, t on e1 — reuse randomP0-style construction
        const a0 = w[1], a2 = neg(w[0]); // psi(x0,x2)= x0*a0 + x2*a2 with B((x0,x2),(w0,w2)) = x0 w2 - x2 w0
        const A00 = A[0], A01 = A[1], A10 = A[2], A11 = A[3];
        const idet = invT[sub(mul(A10, neg(A01)), mul(neg(A00), A11))] || 1;
        const w0 = mul(sub(mul(neg(a0), neg(A01)), mul(neg(A00), neg(a2))), idet);
        const w2 = mul(sub(mul(A10, neg(a2)), mul(neg(a0), A11)), idet);
        const M = [[A00, w0, A01, 0], [0, 1, 0, 0], [A10, w2, A11, 0], [a0, t, a2, 1]];
        if (!veq(mapply(M, p0v), p0v)) continue;
        if (!isSymplectic(M)) { say('NOT SYMP ' + Ak); continue; }
        seen.add(key(permOf(M)));
      }
    }
    say('q=' + q + ' |perm(P0)|=' + seen.size + ' |P0|=q^4(q^2-1)=' + (BigInt(q) ** 4n * BigInt(q * q - 1)) + ' |perm(P0)| expected q^4(q^2-1)/2=' + expectedImageOrder);
    fs.writeFileSync(path.join(OUT, 'w47_p0perm_q'+q+'.txt'), out.join('\n')+'\n');
    return;
  }
  if (mode === 'enum') {
    // brute-force BFS over perm(G0) — ground truth for SS (small q only)
    const { reps, NP, canonIdx } = buildPoints();
    const gens = g0Gens(reps, NP, canonIdx);
    const key = (p) => p.join(',');
    const seen = new Set();
    let frontier = [];
    const idKey = (() => { const id = new Int32Array(NP); for (let x = 0; x < NP; x++) id[x] = x; return key(id); })();
    seen.add(idKey);
    frontier.push(new Int32Array(NP).map((_, x) => x));
    const cap = 2000000;
    while (frontier.length) {
      const nf = [];
      for (const el of frontier) {
        for (const g of gens) {
          const c = new Int32Array(NP);
          for (let x = 0; x < NP; x++) c[x] = g[el[x]];
          const k = key(c);
          if (!seen.has(k)) { seen.add(k); if (seen.size > cap) throw new Error('cap'); nf.push(c); }
        }
      }
      frontier = nf;
    }
    say('q=' + q + ' brute-force |perm(G0)| = ' + seen.size + ' expected=' + expectedImageOrder + ' |P0|=' + (BigInt(q) ** 4n * BigInt(q * q - 1)));
    fs.writeFileSync(path.join(OUT, 'w47_enum_q'+q+'.txt'), out.join('\n')+'\n');
    return;
  }
  if (mode === 'calib') {
    for (let lam = 0; lam < q; lam++) {
      const W = tauP0Word(lam);
      const gi = mapply(W, e1v);
      say('lambda_target=' + lam + ' word_c=' + gi[3]);
    }
    if (P === 2) {
      for (const a of [[1,0],[0,1],[1,1]]) for (const b of [[1,0],[0,1],[1,1]]) {
        if (a[0]===b[0]&&a[1]===b[1]) continue;
        const a4=[a[0],0,a[1],0], b4=[b[0],0,b[1],0];
        const c4=vadd(a4,b4);
        const M = mmul(mmul(Hgen(a), Hgen(b)), Hgen([c4[0],c4[2]]));
        const gi = mapply(M, e1v);
        const ps = psiOfHeis(M);
        say('triple a=[' + a + '] b=[' + b + '] psi=(' + ps + ') t=' + gi[3]);
      }
      // also quadruple-style: H(a)H(b)H(u)H(v) etc? first check double products with same w-dir
      for (const a of [[1,0],[0,1],[1,1]]) for (const b of [[1,0],[0,1],[1,1]]) {
        if (Bq(a,b) === 0) continue;
        const M = mmul(Hgen(a), minv(Hgen(b)));
        const gi = mapply(M, e1v);
        const ps = psiOfHeis(M);
        say('double a=[' + a + '] b=[' + b + '] psi=(' + ps + ') t=' + gi[3]);
      }
    }
    fs.writeFileSync(path.join(OUT, 'w47_calib_q'+q+'.txt'), out.join('\n')+'\n');
    return;
  }
  if (mode === 'fieldcheck') {
    say('q=' + q + ' field OK');
    return;
  }
  if (mode === 'ss') {
    const t0 = Date.now();
    const { reps, NP, canonIdx } = buildPoints();
    const gens = g0Gens(reps, NP, canonIdx);
    say('q=' + q + ' NP=' + NP + ' gens=' + gens.length);
    const { order, levels } = schreierSimsOrder(gens, NP);
    say('SS |perm(G0)| = ' + order + '  expected q^4(q^2-1)/z = ' + expectedImageOrder + '  match=' + (order === expectedImageOrder));
    say('levels: ' + JSON.stringify(levels));
    say('ms=' + (Date.now() - t0));
    fs.writeFileSync(path.join(OUT, 'w47_ss_q' + q + '.txt'), out.join('\n') + '\n');
    return;
  }
  if (mode === 'sl2gen') {
    // canonical W-direction transvections (as 2x2 induced actions) generate SL(2,q)
    const t0 = Date.now();
    const gens2 = [];
    for (let a = 0; a < q; a++) { const u = [1, a]; const M4 = tauM([1, 0, a, 0]); gens2.push(induced(M4)); }
    gens2.push(induced(tauM(e2v)));
    // BFS over SL(2,q)
    const key = (A) => A[0][0] + ',' + A[0][1] + ',' + A[1][0] + ',' + A[1][1];
    const seen = new Set([key(m2id())]);
    let frontier = [m2id()];
    while (frontier.length) {
      const nf = [];
      for (const A of frontier) for (const G of gens2) {
        const B = m2mul(G, A);
        const k = key(B);
        if (!seen.has(k)) { seen.add(k); nf.push(B); }
      }
      frontier = nf;
    }
    const expectedSL2 = BigInt(q) * BigInt(q * q - 1);
    say('q=' + q + ' canonical W-transvection closure in SL(2,q): |S|=' + seen.size + ' expected |SL(2,q)|=' + expectedSL2 + ' match=' + (BigInt(seen.size) === expectedSL2) + ' ms=' + (Date.now() - t0));
    fs.writeFileSync(path.join(OUT, 'w47_sl2gen_q' + q + '.txt'), out.join('\n') + '\n');
    return;
  }
  if (mode === 'comm') {
    let ok = 0, bad = 0;
    for (let lambda = 0; lambda < q; lambda++) {
      const T = tauC(p0v, lambda);
      const W = tauP0Word(lambda);
      if (meq(T, W)) ok++; else bad++;
    }
    say('q=' + q + ' commutator word [h_A H(e2) h_A^-1, H(e0)] = tau_{p0,lambda}: ok/bad=' + ok + '/' + bad);
    fs.writeFileSync(path.join(OUT, 'w47_comm_q' + q + '.txt'), out.join('\n') + '\n');
    return;
  }
  if (mode === 'decomp') {
    const t0 = Date.now();
    let ok = 0, bad = 0; const badMsg = [];
    for (let i = 0; i < N; i++) {
      rngState = 12345 + i * 7919 + q;
      const M = randomP0();
      const r = decomposeP0(M);
      if (r.ok) ok++; else { bad++; badMsg.push('rand' + i + ': ' + r.errs.join(';')); }
    }
    say('q=' + q + ' decomp random P0 (independent (A,psi,t) parametrization): ok/bad=' + ok + '/' + bad + ' ms=' + (Date.now() - t0));
    if (bad) say('BAD: ' + badMsg.slice(0, 5).join(' | '));
    fs.writeFileSync(path.join(OUT, 'w47_decomp_q' + q + '.txt'), out.join('\n') + '\n');
    return;
  }
  if (mode === 'buildg') {
    const { reps, NP, canonIdx } = buildPoints();
    const pattern = (a, b) => {
      const ka = Bfv(p0v, reps[a]) === 0, kb = Bfv(p0v, reps[b]) === 0, ab = Bfv(reps[a], reps[b]) === 0;
      const k0 = (ka ? 1 : 0) + (kb ? 1 : 0);
      if (k0 === 2) return ab ? 'P3' : 'P2';
      if (k0 === 1) return ab ? 'P1' : 'P4';
      return ab ? 'P5' : 'P6';
    };
    const buildG = (a, b, ap, bp) => {
      const pat = pattern(a, b);
      if (pat !== pattern(ap, bp)) throw new Error('pattern mismatch');
      let basis, images;
      if (pat === 'P1') {
        let A = a, B = b;
        if (Bfv(p0v, reps[a]) !== 0) { A = b; B = a; }
        let Ap = ap, Bp = bp;
        if (Bfv(p0v, reps[ap]) !== 0) { Ap = bp; Bp = ap; }
        const av = reps[A], bv = reps[B], av2 = reps[Ap], bv2 = reps[Bp];
        const Wperp = [], Wperp2 = [];
        for (let i = 0; i < NP; i++) {
          const v = reps[i];
          if (Bfv(p0v, v) === 0 && Bfv(bv, v) === 0 && Bfv(av, v) !== 0) Wperp.push(i);
          if (Bfv(p0v, v) === 0 && Bfv(bv2, v) === 0 && Bfv(av2, v) !== 0) Wperp2.push(i);
        }
        const d = reps[Wperp[0]], d2 = reps[Wperp2[0]];
        const c = div(Bfv(p0v, bv), Bfv(p0v, bv2));
        const dd2 = vscale(div(Bfv(av, d), Bfv(av2, d2)), d2);
        basis = [p0v, bv, av, d];
        images = [p0v, vscale(c, bv2), av2, dd2];
      } else if (pat === 'P2') {
        const av = reps[a], bv = reps[b], av2 = reps[ap], bv2 = reps[bp];
        const Wperp = [], Wperp2 = [];
        for (let i = 0; i < NP; i++) {
          const v = reps[i];
          if (Bfv(av, v) === 0 && Bfv(bv, v) === 0 && Bfv(p0v, v) !== 0) Wperp.push(i);
          if (Bfv(av2, v) === 0 && Bfv(bv2, v) === 0 && Bfv(p0v, v) !== 0) Wperp2.push(i);
        }
        const d = reps[Wperp[0]], d2 = reps[Wperp2[0]];
        const c = div(Bfv(av, bv), Bfv(av2, bv2));
        const dd2 = vscale(div(Bfv(p0v, d), Bfv(p0v, d2)), d2);
        basis = [av, bv, p0v, d];
        images = [vscale(c, av2), bv2, p0v, dd2];
      } else throw new Error('only P1/P2');
      const Bc = [[basis[0][0], basis[1][0], basis[2][0], basis[3][0]],
                  [basis[0][1], basis[1][1], basis[2][1], basis[3][1]],
                  [basis[0][2], basis[1][2], basis[2][2], basis[3][2]],
                  [basis[0][3], basis[1][3], basis[2][3], basis[3][3]]];
      const Ic = [[images[0][0], images[1][0], images[2][0], images[3][0]],
                  [images[0][1], images[1][1], images[2][1], images[3][1]],
                  [images[0][2], images[1][2], images[2][2], images[3][2]],
                  [images[0][3], images[1][3], images[2][3], images[3][3]]];
      const M = mmul(Ic, minv(Bc));
      const sym = isSymplectic(M);
      const fixes0exact = veq(mapply(M, p0v), p0v);
      const mapA = canonIdx(mapply(M, reps[a])), mapB = canonIdx(mapply(M, reps[b]));
      const mapsPair = (mapA === ap && mapB === bp) || (mapA === bp && mapB === ap);
      return { sym, fixes0exact, mapsPair, M };
    };
    const p1pairs = [], p2pairs = [];
    for (let a = 1; a < NP; a++) for (let b = a + 1; b < NP; b++) {
      const p = pattern(a, b);
      if (p === 'P1') p1pairs.push([a, b]); else if (p === 'P2') p2pairs.push([a, b]);
    }
    const expP1 = q * q * q * (q + 1), expP2 = q * q * q * (q + 1) / 2;
    say('q=' + q + ' NP=' + NP + ' P1=' + p1pairs.length + '/' + expP1 + ' P2=' + p2pairs.length + '/' + expP2);
    let ok1 = 0, bad1 = 0, ok2 = 0, bad2 = 0; const badmsg = [];
    const tryN = Math.min(N, p1pairs.length, p2pairs.length);
    for (let i = 0; i < tryN; i++) {
      const step1 = Math.max(1, Math.floor(p1pairs.length / tryN));
      const step2 = Math.max(1, Math.floor(p2pairs.length / tryN));
      const [a, b] = p1pairs[(i * step1) % p1pairs.length];
      const [ap, bp] = p1pairs[(i * step1 + 7) % p1pairs.length];
      if (!(a === ap && b === bp)) {
        const g = buildG(a, b, ap, bp);
        if (g.sym && g.fixes0exact && g.mapsPair) {
          const r = decomposeP0(g.M);
          if (r.ok) ok1++; else { bad1++; badmsg.push('P1: ' + r.errs.join(';')); }
        } else { bad1++; badmsg.push('P1 buildg fail sym=' + g.sym + ' ex0=' + g.fixes0exact + ' map=' + g.mapsPair); }
      }
      const [c1, c2] = p2pairs[(i * step2) % p2pairs.length];
      const [d1, d2] = p2pairs[(i * step2 + 7) % p2pairs.length];
      if (!(c1 === d1 && c2 === d2)) {
        const g = buildG(c1, c2, d1, d2);
        if (g.sym && g.fixes0exact && g.mapsPair) {
          const r = decomposeP0(g.M);
          if (r.ok) ok2++; else { bad2++; badmsg.push('P2: ' + r.errs.join(';')); }
        } else { bad2++; badmsg.push('P2 buildg fail sym=' + g.sym + ' ex0=' + g.fixes0exact + ' map=' + g.mapsPair); }
      }
    }
    say('buildG exact-p0 + G0 decomposition: P1 ok/bad=' + ok1 + '/' + bad1 + '  P2 ok/bad=' + ok2 + '/' + bad2);
    if (badmsg.length) say('BAD: ' + badmsg.slice(0, 5).join(' | '));
    fs.writeFileSync(path.join(OUT, 'w47_buildg_q' + q + '.txt'), out.join('\n') + '\n');
    return;
  }
  if (mode === 'p12') {
    const t0 = Date.now();
    const { reps, NP, canonIdx } = buildPoints();
    const gens = g0Gens(reps, NP, canonIdx);
    say('q=' + q + ' NP=' + NP + ' gens=' + gens.length);
    const pattern = (a, b) => {
      const ka = Bfv(p0v, reps[a]) === 0, kb = Bfv(p0v, reps[b]) === 0, ab = Bfv(reps[a], reps[b]) === 0;
      const k0 = (ka ? 1 : 0) + (kb ? 1 : 0);
      if (k0 === 2) return ab ? 'P3' : 'P2';
      if (k0 === 1) return ab ? 'P1' : 'P4';
      return ab ? 'P5' : 'P6';
    };
    const perpPlane = new Array(NP);
    for (let r = 0; r < NP; r++) {
      const l = [];
      for (let i = 0; i < NP; i++) if (Bfv(reps[r], reps[i]) === 0) l.push(i);
      perpPlane[r] = l;
    }
    const runBFS = (pairList, tag) => {
      const M = pairList.length;
      let cap = 1; while (cap < 2 * M) cap <<= 1;
      const mask = cap - 1;
      const table = new Int32Array(cap);
      const keys = new Float64Array(cap);
      const lookup = (a, b) => {
        const key = a * NP + b;
        let h = (key ^ (key >>> 13)) & mask;
        for (;;) {
          if (table[h] === 0) return h;
          if (keys[h] === key) return -h - 1;
          h = (h + 1) & mask;
        }
      };
      let visited = 0, orbits = 0;
      for (let idx = 0; idx < M; idx++) {
        const a = pairList[idx][0], b = pairList[idx][1];
        const h = lookup(a, b);
        if (h < 0) continue;
        orbits++;
        const stack = [a * NP + b];
        keys[h] = a * NP + b; table[h] = 1; visited++;
        while (stack.length) {
          const key = stack.pop();
          const A = (key / NP) | 0, B = key % NP;
          for (const g of gens) {
            const na = g[A], nb = g[B];
            const lo = na < nb ? na : nb, hi = na < nb ? nb : na;
            const nkey = lo * NP + hi;
            const hh = lookup(lo, hi);
            if (hh >= 0) { keys[hh] = nkey; table[hh] = 1; visited++; stack.push(nkey); }
          }
        }
      }
      say(tag + ': pairs=' + M + ' orbits=' + orbits + ' visited=' + visited);
      return { M, orbits, visited };
    };
    const p1 = [];
    for (const a of perpPlane[0]) {
      if (a === 0) continue;
      for (const b of perpPlane[a]) {
        if (b === 0 || b === a) continue;
        if (Bfv(p0v, reps[b]) === 0) continue;
        const lo = a < b ? a : b, hi = a < b ? b : a;
        p1.push([lo, hi]);
      }
    }
    const seen = new Set(); const p1u = [];
    for (const p of p1) { const k = p[0] * NP + p[1]; if (!seen.has(k)) { seen.add(k); p1u.push(p); } }
    const p2 = [];
    for (const a of perpPlane[0]) {
      if (a === 0) continue;
      for (const b of perpPlane[0]) {
        if (b === 0 || b <= a) continue;
        if (Bfv(reps[a], reps[b]) === 0) continue;
        p2.push([a, b]);
      }
    }
    const expP1 = q * q * q * (q + 1), expP2 = q * q * q * (q + 1) / 2;
    say('P1 enumerated=' + p1u.length + '/' + expP1 + '  P2 enumerated=' + p2.length + '/' + expP2);
    if (p1u.length !== expP1 || p2.length !== expP2) say('COUNT MISMATCH');
    const r1 = runBFS(p1u, 'P1');
    const r2 = runBFS(p2, 'P2');
    say('RESULT q=' + q + ': P1 orbits=' + r1.orbits + ' P2 orbits=' + r2.orbits + ' (claim: both 1)  ms=' + (Date.now() - t0));
    fs.writeFileSync(path.join(OUT, 'w47_p12_q' + q + '.txt'), out.join('\n') + '\n');
    return;
  }
  throw new Error('unknown mode ' + mode);
}
run();
// appended calibration mode (probe5)
