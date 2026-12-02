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


// ---------- w57: G0 triple census (unordered triples of distinct projective points) ----------
const OUT57 = path.join(__dirname, 'outputs57');
fs.mkdirSync(OUT57, { recursive: true });
const out57 = [];
const say57 = (s) => { out57.push(s); console.log(s); };

function tripleCensus() {
  const t0 = Date.now();
  const { reps, NP, canonIdx } = buildPoints();
  const gens = g0Gens(reps, NP, canonIdx);
  const g0order = schreierSimsOrder(gens, NP).order;
  const RA = new Int32Array(NP * 4);
  for (let i = 0; i < NP; i++) for (let k = 0; k < 4; k++) RA[i * 4 + k] = reps[i][k];
  const alphaArr = new Int32Array(NP);
  for (let i = 0; i < NP; i++) alphaArr[i] = Bfv(p0v, reps[i]);
  let P0IDX = -1;
  for (let i = 0; i < NP; i++) if (veq(reps[i], p0v)) P0IDX = i;
  if (P0IDX < 0) throw new Error('p0 not found');
  const gv = (x, y) => add(add(mul(RA[x * 4], RA[y * 4 + 2]), mul(RA[x * 4 + 1], RA[y * 4 + 3])), neg(add(mul(RA[x * 4 + 2], RA[y * 4]), mul(RA[x * 4 + 3], RA[y * 4 + 1]))));
  const Bpair = (x, y) => gv(x, y);

  const det3 = (r0, r1, r2, c0, c1, c2) => {
    const a0 = RA[r0 * 4 + c0], a1 = RA[r0 * 4 + c1], a2 = RA[r0 * 4 + c2];
    const b0 = RA[r1 * 4 + c0], b1 = RA[r1 * 4 + c1], b2 = RA[r1 * 4 + c2];
    const d0 = RA[r2 * 4 + c0], d1 = RA[r2 * 4 + c1], d2 = RA[r2 * 4 + c2];
    return add(add(mul(a0, sub(mul(b1, d2), mul(b2, d1))), mul(a1, sub(mul(b2, d0), mul(b0, d2)))), mul(a2, sub(mul(b0, d1), mul(b1, d0))));
  };
  const rank3 = (a, b, c) => {
    if (det3(a, b, c, 0, 1, 2) !== 0) return 3;
    if (det3(a, b, c, 0, 1, 3) !== 0) return 3;
    if (det3(a, b, c, 0, 2, 3) !== 0) return 3;
    if (det3(a, b, c, 1, 2, 3) !== 0) return 3;
    return 2;
  };
  const p0inSpan = (a, b, c) => det3(a, b, c, 0, 1, 2) === 0;

  const collinPair = (a, b) => {
    const d01 = subT[mul(RA[a * 4], RA[b * 4 + 1])][mul(RA[a * 4 + 1], RA[b * 4])];
    if (d01 !== 0) return false;
    const d02 = subT[mul(RA[a * 4], RA[b * 4 + 2])][mul(RA[a * 4 + 2], RA[b * 4])];
    if (d02 !== 0) return false;
    const d12 = subT[mul(RA[a * 4 + 1], RA[b * 4 + 2])][mul(RA[a * 4 + 2], RA[b * 4 + 1])];
    if (d12 !== 0) return false;
    for (let i = 0; i < 3; i++) {
      if (RA[a * 4 + i] !== 0 || RA[b * 4 + i] !== 0) {
        const w = subT[mul(RA[b * 4 + i], RA[a * 4 + 3])][mul(RA[a * 4 + i], RA[b * 4 + 3])];
        return w !== 0;
      }
    }
    return false;
  };
  const pairKey = (a, b) => {
    const alpha = alphaArr[a], beta = alphaArr[b];
    const gamma = gv(a, b);
    const k0 = (alpha === 0 ? 1 : 0) + (beta === 0 ? 1 : 0);
    if (k0 === 2) return gamma === 0 ? 'P3' : 'P2';
    if (k0 === 1) return gamma === 0 ? 'P1' : 'P4';
    if (gamma === 0) return 'P5';
    const t = mulT[gamma][invT[mul(alpha, beta)]]; const nt = negT[t];
    const tc = t <= nt ? t : nt;
    return 'P6|' + tc + '|' + (collinPair(a, b) ? 'coll' : 'nc');
  };

  // radical info for rank-3 span: 'r0' or 'r1:al<A>:p0?' (radical projective point)
  const radStr3 = (a, b, c) => {
    const e0 = gv(a, a), e1 = gv(a, b), e2 = gv(a, c), e3 = gv(b, b), e4 = gv(b, c), e5 = gv(c, c);
    let found = -1, cnt = 0;
    outer:
    for (let la = 0; la < q; la++) for (let lb = 0; lb < q; lb++) for (let lc = 0; lc < q; lc++) {
      if (la === 0 && lb === 0 && lc === 0) continue;
      // B(x,a) = la*e0 - lb*e1 - lc*e2 ; B(x,b) = la*e1 - lc*e4 ; B(x,c) = la*e2 + lb*e4  (antisymmetry!)
      const s0 = sub(sub(mul(la, e0), mul(lb, e1)), mul(lc, e2));
      if (s0 !== 0) continue;
      const s1 = sub(mul(la, e1), mul(lc, e4));
      if (s1 !== 0) continue;
      const s2 = add(mul(la, e2), mul(lb, e4));
      if (s2 !== 0) continue;
      cnt++;
      if (cnt > q - 1) { cnt = -1; break outer; }
      if (found < 0) found = la * q * q + lb * q + lc;
    }
    if (cnt === 0) return 'r0';
    if (cnt !== q - 1) throw new Error('rad cnt=' + cnt);
    const la = (found / (q * q)) | 0, lb = ((found / q) | 0) % q, lc = found % q;
    const vec = [add(add(mul(la, RA[a * 4]), mul(lb, RA[b * 4])), mul(lc, RA[c * 4])),
                 add(add(mul(la, RA[a * 4 + 1]), mul(lb, RA[b * 4 + 1])), mul(lc, RA[c * 4 + 1])),
                 add(add(mul(la, RA[a * 4 + 2]), mul(lb, RA[b * 4 + 2])), mul(lc, RA[c * 4 + 2])),
                 add(add(mul(la, RA[a * 4 + 3]), mul(lb, RA[b * 4 + 3])), mul(lc, RA[c * 4 + 3]))];
    const ri = canonIdx(vec);
    return 'r1:al' + (alphaArr[ri] === 0 ? 'z' : 'nz') + (veq(reps[ri], p0v) ? ':p0' : '');
  };

  const sort3 = (x, y, z) => {
    if (x <= y) { if (y <= z) return [x, y, z]; if (x <= z) return [x, z, y]; return [z, x, y]; }
    if (x <= z) return [y, x, z];
    if (y <= z) return [y, z, x];
    return [z, y, x];
  };
  const tripleKey = (a, b, c) => {
    const rk = rank3(a, b, c);
    const k1 = pairKey(a, b), k2 = pairKey(a, c), k3 = pairKey(b, c);
    const pks = sort3(k1, k2, k3);
    const p0s = p0inSpan(a, b, c) ? 1 : 0;
    let rs;
    if (rk === 2) rs = Bpair(a, b) === 0 ? 'rL' : 'r0';
    else rs = radStr3(a, b, c);
    return (rk === 2 ? 'L' : 'NL') + '|' + pks.join(';') + '|p0m' + ((a === P0IDX || b === P0IDX || c === P0IDX) ? 1 : 0) + 'p0s' + p0s + '|' + rs;
  };

  // census
  const keyCount = new Map(), firstTriple = new Map();
  let total = 0;
  for (let a = 0; a < NP; a++) {
    for (let b = a + 1; b < NP; b++) {
      const kab = pairKey(a, b);
      for (let c = b + 1; c < NP; c++) {
        total++;
        const k2 = pairKey(a, c), k3 = pairKey(b, c);
        const pks = sort3(kab, k2, k3);
        const rk = rank3(a, b, c);
        const p0s = p0inSpan(a, b, c) ? 1 : 0;
        let rs;
        if (rk === 2) rs = Bpair(a, b) === 0 ? 'rL' : 'r0';
        else rs = radStr3(a, b, c);
        const key = (rk === 2 ? 'L' : 'NL') + '|' + pks.join(';') + '|p0m' + ((a === P0IDX || b === P0IDX || c === P0IDX) ? 1 : 0) + 'p0s' + p0s + '|' + rs;
        const cc = keyCount.get(key);
        if (cc === undefined) { keyCount.set(key, 1); firstTriple.set(key, [a, b, c]); }
        else keyCount.set(key, cc + 1);
        if ((total & 1048575) === 0) console.error('census ' + total + ' ms=' + (Date.now() - t0));
      }
    }
  }
  const expTotal = NP * (NP - 1) * (NP - 2) / 6;
  say57('q=' + q + ' NP=' + NP + ' gens=' + gens.length + ' |G0|=' + g0order + ' triples=' + total + ' expected=' + expTotal + ' match=' + (total === expTotal) + ' classes=' + keyCount.size + ' census-ms=' + (Date.now() - t0));

  // per-class BFS orbit verification
  const CAP = 300000;
  let fullOK = 0, capped = 0, impure = 0, bfsShort = 0;
  const keyLines = [];
  for (const key of [...keyCount.keys()].sort()) {
    const cnt = keyCount.get(key);
    const [a0, b0, c0] = firstTriple.get(key);
    const cap = cnt <= CAP ? cnt : CAP;
    const seen = new Set([a0 * NP * NP + b0 * NP + c0]);
    const stack = [a0 * NP * NP + b0 * NP + c0];
    let imp = 0;
    while (stack.length && seen.size < cap) {
      const cur = stack.pop();
      const A = (cur / (NP * NP)) | 0, B = ((cur / NP) | 0) % NP, C = cur % NP;
      for (let gi = 0; gi < gens.length; gi++) {
        const g = gens[gi];
        const s = sort3(g[A], g[B], g[C]);
        const id = s[0] * NP * NP + s[1] * NP + s[2];
        if (!seen.has(id)) {
          seen.add(id);
          if (tripleKey(s[0], s[1], s[2]) !== key) imp++;
          stack.push(id);
          if (seen.size >= cap) break;
        }
      }
    }
    const covered = seen.size;
    const single = covered === cnt;
    if (imp > 0) impure++;
    if (single) fullOK++; else { capped++; if (covered < cap) bfsShort++; }
    keyLines.push('  KEY ' + key + ' count=' + cnt + ' rep=' + a0 + ',' + b0 + ',' + c0 + ' bfs=' + covered + (single ? ' FULL-SINGLE-ORBIT' : ' CAPPED(purity-sample)') + ' impure=' + imp + (single ? ' stab=' + (g0order / BigInt(cnt)) + ' int=' + (g0order % BigInt(cnt) === 0n) : ''));
  }
  say57('per-class BFS: full-single-orbit=' + fullOK + ' capped=' + capped + ' impure=' + impure + ' bfs-short=' + bfsShort);
  for (const l of keyLines) say57(l);
  say57('RESULT q=' + q + ': classes=' + keyCount.size + ' full=' + fullOK + ' impure=' + impure + ' ms=' + (Date.now() - t0));
  fs.writeFileSync(path.join(OUT57, 'w57_triplecensus_q' + q + '.txt'), out57.join('\n') + '\n');
}

if (mode === 'triplecensus') tripleCensus();

// ---------- w57 hfam: H-family (triples in H\{p0}, 3 distinct directions, Theta != 0) ----------
// Theorem (universal, proved in w57-PROOF.md): orbits of G0 on this family are classified by
//   I = Theta^2 / (D_ab * D_bc * D_ca)  modulo  I ~ -I,
// where on canonical reps: v(x)=(x0,x2), h(x)=x3, D_xy = x0*y2 - x2*y0 (all nonzero here),
// Theta = h_a*D_bc + h_b*D_ca + h_c*D_ab.
// Orbit count: (q-1)/2 for q odd, q-1 for q even. Orbit size: 2*C(q+1,3)*q^2 (odd), C(q+1,3)*q^2 (even).
function hfam() {
  const t0 = Date.now();
  const { reps, NP, canonIdx } = buildPoints();
  const gens = g0Gens(reps, NP, canonIdx);
  const g0order = schreierSimsOrder(gens, NP).order;
  let P0IDX = -1; for (let i = 0; i < NP; i++) if (veq(reps[i], p0v)) P0IDX = i;
  // points of H \ {p0}: x1 == 0, not p0
  const hpts = [];
  for (let i = 0; i < NP; i++) if (reps[i][1] === 0 && i !== P0IDX) hpts.push(i);
  if (hpts.length !== q * q + q) throw new Error('H pts mismatch');
  // direction (line through p0) of a H-point: canonical (x0:x2)
  const dirOf = new Map();
  for (const i of hpts) {
    const v = [reps[i][0], reps[i][2]];
    // canonical direction: first nonzero = 1
    let key;
    if (v[0] !== 0) key = '1,' + mulT[v[1]][invT[v[0]]]; else key = '0,1';
    if (!dirOf.has(key)) dirOf.set(key, []);
    dirOf.get(key).push(i);
  }
  const dirs = [...dirOf.keys()];
  if (dirs.length !== q + 1) throw new Error('dirs mismatch');
  const D = (i, j) => sub(mul(reps[i][0], reps[j][2]), mul(reps[i][2], reps[j][0]));
  const hOf = (i) => reps[i][3];
  // family enumeration + I computation
  const byI = new Map(); // I -> list of packed triples
  let famCount = 0, thetaZero = 0;
  for (let x = 0; x < dirs.length; x++) for (let y = x + 1; y < dirs.length; y++) for (let z = y + 1; z < dirs.length; z++) {
    const LA = dirOf.get(dirs[x]), LB = dirOf.get(dirs[y]), LC = dirOf.get(dirs[z]);
    for (const a of LA) for (const b of LB) for (const c of LC) {
      const dab = D(a, b), dbc = D(b, c), dca = D(c, a);
      const theta = add(add(mul(hOf(a), dbc), mul(hOf(b), dca)), mul(hOf(c), dab));
      if (theta === 0) { thetaZero++; continue; }
      famCount++;
      const I = mulT[mulT[theta][theta]][invT[mul(mul(dab, dbc), dca)]];
      const id = Math.min(a, b, c) * NP * NP + (a + b + c - Math.min(a,b,c) - Math.max(a,b,c)) * NP + Math.max(a, b, c);
      if (!byI.has(I)) byI.set(I, []);
      byI.get(I).push(id);
    }
  }
  const expFam = (q + 1) * q * (q - 1) / 6 * q * q * (q - 1);
  say57('q=' + q + ' H-family count=' + famCount + ' closed-form=' + expFam + ' match=' + (famCount === expFam) + ' theta0=' + thetaZero + ' I-values=' + byI.size + ' ms=' + (Date.now() - t0));
  // I ~ -I merging: orbits = pairs {I, -I}
  const neg = (v) => negT[v];
  const pairKey = (v) => { const nv = neg(v); return v <= nv ? v + '/' + nv : nv + '/' + v; };
  const byPair = new Map();
  for (const [Iv, lst] of byI) { const pk = pairKey(Iv); if (!byPair.has(pk)) byPair.set(pk, []); byPair.get(pk).push(...lst); }
  const expOrbits = (q % 2 === 1) ? (q - 1) / 2 : (q - 1);
  say57('I-pairs(=expected orbits)=' + byPair.size + ' expected=' + expOrbits + ' match=' + (byPair.size === expOrbits));
  // per-pair full BFS single orbit check
  const orbitSizeExp = (q % 2 === 1) ? 2 * ((q + 1) * q * (q - 1) / 6) * q * q : ((q + 1) * q * (q - 1) / 6) * q * q;
  let fullOK = 0, bad = 0;
  for (const [pk, lst] of byPair) {
    const set = new Set(lst);
    const start = lst[0];
    const A0 = (start / (NP * NP)) | 0, B0 = ((start / NP) | 0) % NP, C0 = start % NP;
    const seen = new Set([start]); const stack = [start];
    while (stack.length) {
      const cur = stack.pop(); const A = (cur / (NP * NP)) | 0, B = ((cur / NP) | 0) % NP, C = cur % NP;
      for (let gi = 0; gi < gens.length; gi++) {
        const g = gens[gi];
        const s = [g[A], g[B], g[C]].sort((u, w) => u - w);
        const id = s[0] * NP * NP + s[1] * NP + s[2];
        if (set.has(id) && !seen.has(id)) { seen.add(id); stack.push(id); }
      }
    }
    const ok = seen.size === set.size && set.size === lst.length;
    const stab = g0order / BigInt(seen.size);
    const sizeOK = seen.size === orbitSizeExp;
    say57('  I-pair ' + pk + ' size=' + lst.length + ' bfs-covered=' + seen.size + ' single-orbit=' + ok + ' size-match-formula=' + sizeOK + ' stab=' + stab + ' int=' + (g0order % BigInt(seen.size) === 0n));
    if (ok && sizeOK) fullOK++; else bad++;
  }
  // I ~ -I witness: explicit swap element l_{[[0,-1],[1,0]]} maps a triple's I to -I
  // build the permutation for M = [[0,q-1],[1,0]] (i.e. -1 in field), check: take a rep with I, apply, compute I
  const Mperm = new Int32Array(NP);
  {
    const M = [[0, negT[1]], [1, 0]]; // [[0,-1],[1,0]] with -1 = negT[1] (correct for extension fields too)
    for (let i = 0; i < NP; i++) {
      const p = reps[i];
      // l_M acts: e0 -> a e0 + c e2 ; e2 -> b e0 + d e2 ; columns of 4x4: e0->(a,0,c,0), e2->(b,0,d,0)
      const a = M[0][0], b = M[0][1], c = M[1][0], d = M[1][1];
      const e0img = [a, 0, c, 0], e2img = [b, 0, d, 0];
      const v = [add(add(mul(p[0], e0img[0]), mul(p[2], e2img[0])), mul(p[1], 0)),
                 p[1],
                 add(add(mul(p[0], e0img[2]), mul(p[2], e2img[2])), mul(p[1], 0)),
                 p[3]];
      Mperm[i] = canonIdx(v);
    }
  }
  let flipOK = 0, flipBad = 0;
  for (const [Iv, lst] of byI) {
    const t0i = lst[0];
    const A = (t0i / (NP * NP)) | 0, B = ((t0i / NP) | 0) % NP, C = t0i % NP;
    const s = [Mperm[A], Mperm[B], Mperm[C]].sort((u, w) => u - w);
    const dab = D(s[0], s[1]), dbc = D(s[1], s[2]), dca = D(s[2], s[0]);
    const theta = add(add(mul(hOf(s[0]), dbc), mul(hOf(s[1]), dca)), mul(hOf(s[2]), dab));
    if (theta === 0) { flipBad++; continue; }
    const I2 = mulT[mulT[theta][theta]][invT[mul(mul(dab, dbc), dca)]];
    if (I2 === neg(Iv)) flipOK++; else flipBad++;
  }
  say57('I->-I witness via l_[[0,-1],[1,0]]: ok=' + flipOK + ' bad=' + flipBad);
  // orbit-size divisibility summary
  say57('RESULT hfam q=' + q + ': orbits=' + byPair.size + '/' + expOrbits + ' full-single-orbit+size=' + fullOK + ' bad=' + bad + ' flip-witness=' + flipOK + '/' + (flipOK + flipBad) + ' ms=' + (Date.now() - t0));
  fs.writeFileSync(path.join(OUT57, 'w57_hfam_q' + q + '.txt'), out57.join('\n') + '\n');
  out57.length = 0;
}

if (mode === 'hfam') hfam();

// ---------- w57 p0m1: transfer theorem check ----------
// Theorem A (universal): {p0,x,y} |-> {x,y} is a G0-equivariant bijection from triples containing p0
// to pairs avoiding p0; orbits correspond bijectively and counts are the K1507/K1511 pair-census
// closed forms (char-2 note: t-class = single value, per-class count is halved).
function p0m1check() {
  const t0 = Date.now();
  const { reps, NP, canonIdx } = buildPoints();
  const gens = g0Gens(reps, NP, canonIdx);
  const g0order = schreierSimsOrder(gens, NP).order;
  let P0IDX = -1; for (let i = 0; i < NP; i++) if (veq(reps[i], p0v)) P0IDX = i;
  const alphaArr = new Int32Array(NP);
  for (let i = 0; i < NP; i++) alphaArr[i] = Bfv(p0v, reps[i]);
  const gv = (x, y) => add(add(mul(reps[x][0], reps[y][2]), mul(reps[x][1], reps[y][3])), neg(add(mul(reps[x][2], reps[y][0]), mul(reps[x][3], reps[y][1]))));
  const collinPair = (a, b) => {
    const d01 = subT[mul(reps[a][0], reps[b][1])][mul(reps[a][1], reps[b][0])];
    if (d01 !== 0) return false;
    const d02 = subT[mul(reps[a][0], reps[b][2])][mul(reps[a][2], reps[b][0])];
    if (d02 !== 0) return false;
    const d12 = subT[mul(reps[a][1], reps[b][2])][mul(reps[a][2], reps[b][1])];
    if (d12 !== 0) return false;
    for (let i = 0; i < 3; i++) {
      if (reps[a][i] !== 0 || reps[b][i] !== 0) {
        const w = subT[mul(reps[b][i], reps[a][3])][mul(reps[a][i], reps[b][3])];
        return w !== 0;
      }
    }
    return false;
  };
  const pairKey = (a, b) => {
    const alpha = alphaArr[a], beta = alphaArr[b];
    const gamma = gv(a, b);
    const k0 = (alpha === 0 ? 1 : 0) + (beta === 0 ? 1 : 0);
    if (k0 === 2) return gamma === 0 ? 'P3' : 'P2';
    if (k0 === 1) return gamma === 0 ? 'P1' : 'P4';
    if (gamma === 0) return 'P5';
    const t = mulT[gamma][invT[mul(alpha, beta)]]; const nt = negT[t];
    return 'P6|' + (t <= nt ? t : nt) + '|' + (collinPair(a, b) ? 'coll' : 'nc');
  };
  const cnt = new Map(), first = new Map();
  for (let a = 0; a < NP; a++) { if (a === P0IDX) continue;
    for (let b = a + 1; b < NP; b++) { if (b === P0IDX) continue;
      const k = pairKey(a, b);
      cnt.set(k, (cnt.get(k) || 0) + 1);
      if (!first.has(k)) first.set(k, [a, b]);
    } }
  const exp = { P1: q*q*q*(q+1), P2: q*q*q*(q+1)/2, P3: q*(q*q-1)/2, P4: q*q*q*(q*q-1), P5: q*q*q*(q*q-1)/2 };
  let allOK = true;
  const lines = [];
  for (const [k, c] of [...cnt.entries()].sort()) {
    let e = null;
    if (exp[k] !== undefined) e = exp[k];
    else if (k.startsWith('P6')) e = k.endsWith('coll') ? (q % 2 === 1 ? q*q*q : q*q*q/2) : (q % 2 === 1 ? q*q*q*(q*q-1) : q*q*q*(q*q-1)/2);
    const [a0, b0] = first.get(k);
    const set = new Set();
    for (let x = 0; x < NP; x++) for (let y = x+1; y < NP; y++) if (x !== P0IDX && y !== P0IDX && pairKey(x,y) === k) set.add(x*NP+y);
    const start = a0*NP+b0;
    const seen = new Set([start]); const stack = [start];
    while (stack.length) { const cur = stack.pop(); const A = (cur/NP)|0, B = cur%NP;
      for (const g of gens) { const s = [g[A], g[B]].sort((u,w)=>u-w); const id = s[0]*NP+s[1];
        if (set.has(id) && !seen.has(id)) { seen.add(id); stack.push(id); } } }
    const ok = (c === e) && seen.size === set.size;
    if (!ok) allOK = false;
    lines.push('  ' + k + ' count=' + c + ' closed=' + e + ' match=' + (c === e) + ' single-orbit=' + (seen.size === set.size) + ' stab=' + (g0order / BigInt(seen.size)));
  }
  say57('q=' + q + ' p0m1-transfer: keys=' + cnt.size + ' all-count+single-orbit=' + allOK + ' ms=' + (Date.now() - t0));
  for (const l of lines) say57(l);
  say57('RESULT p0m1 q=' + q + ': keys=' + cnt.size + ' allOK=' + allOK);
  fs.writeFileSync(path.join(OUT57, 'w57_p0m1_q' + q + '.txt'), out57.join('\n') + '\n');
  out57.length = 0;
}

if (mode === 'p0m1') p0m1check();
