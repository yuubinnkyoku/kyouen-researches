'use strict';
const fs = require('fs');
const path = require('path');

const mode = "w58";
const q = parseInt(process.argv[2], 10);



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


// w58: complete classification of G0-orbits of unordered triples contained in H = p0^perp.
// Families (pairs within H are P2 (distinct directions) or P3 (same direction); p0-pairs are P3):
//   F1: 3 distinct directions, no p0  (NL|P2;P2;P2)  -> K1530 Theorem B, orbits <-> I in F_q*/{+-}
//   F2: exactly one repeated direction (2 pts on it) + 1 other direction, no p0 (NL|P2;P2;P3) -> single orbit
//   F3: {p0, x, y}, x,y distinct directions (NL|P2;P3;P3 p0m1) -> single orbit
//   F4: {p0, x, y}, x,y same direction (L|P3;P3;P3 p0m1) -> single orbit
//   F5: line through p0, 3 distinct heights, no p0 (L|P3;P3;P3 p0m0) -> orbits <-> anharmonic classes of F_q \ {0,1}
//   F6: line avoiding p0 (L|P2;P2;P2 r0) -> PSL(2,q) on 3-subsets of P^1: 2 orbits iff q odd and q = 1 mod 4, else 1.

// ================= w66: collinear p0-avoiding k-sets -> PSL(2,q) on k-subsets of P^1 =================
// Theorem R (reduction, all prime powers q, 2<=k<=q+1):
//   Gamma = G0|_H has the shape [[A,0],[a,1]] (A in SL(2,q), a in F_q^2) on projective coords [u:v:h] of
//   H = PG(2,q) (p0 = [0:0:1], directions = q+1 lines through p0 = P^1(F_q)).
//   A k-set of H points on a line avoiding p0 with k distinct directions ("Lambda_k")
//   <=> heights h_i = c1*u_i + c2*v_i (line h = c1 u + c2 v, (c1,c2) in F_q^2 free), so |Lambda_k| = q^2*C(q+1,k).
//   Direction map Psi: Lambda_k -> k-subsets of P^1. Then:
//   (i) Psi(gamma S) = bar(A) Psi(S) with bar(A) the PSL(2,q) image; direction image of Gamma = PSL(2,q) exactly
//       (kernel of the direction action: (A=+-I, a) with a free; order 2q^2 odd / q^2 even).
//   (ii) the height kernel (A=I, a) acts on the fiber over a fixed direction k-set by (c1,c2) -> (c1,c2)+a:
//        simply transitive, so Gamma-orbits on Lambda_k <-> PSL(2,q)-orbits on k-subsets of P^1.
//   (iii) |Gamma-orbit| = q^2 * |PSL-orbit|, stab_Gamma = 2*stab_PSL (odd q) or stab_PSL (even q).
// Theorem P4 (classification of PSL(2,q)-orbits on 4-subsets of P^1, all q):
//   PGL-orbits <-> anharmonic classes of cross-ratio lambda in F_q\{0,1}; a PGL orbit splits into two PSL orbits
//   iff Stab_PGL(S) subset PSL (PGL/PSL = F_q^x/(F_q^x)^2, det-square criterion; never for even q since PSL=PGL);
//   explicit chi criteria per class type:
//   (generic: chi(-lambda)=+1 and chi((1-lambda)/lambda)=+1; harmonic lambda=-1: chi(-1)=+1 and chi(2)=+1;
//    equianharmonic lambda^2-lambda+1=0 (odd) / lambda^2+lambda+1=0 (even): chi(-lambda)=+1).
// Usage:
//   node w66.js <q> <kmax> [outfile]   kmax>=2: full Gamma census for k=2..min(kmax,4-range); kmax=0: PSL-only.
const kmax = parseInt(process.argv[3], 10);
if (isNaN(kmax)) throw new Error('need kmax (>=2 full, 0 = PSL-only)');
const OUT = [];
const say = (s) => { OUT.push(s); console.log(s); };
const SQ = new Uint8Array(q);
for (let x = 1; x < q; x++) SQ[mul(x, x)] = 1;
const isQR = (x) => SQ[x] === 1;

function run(qq) {
  if (qq !== q) throw new Error('single q per process');
  const INF = q;
  const { reps, NP, canonIdx } = buildPoints();
  const p0i = (() => { for (let i = 0; i < NP; i++) if (veq(reps[i], p0v)) return i; throw new Error('p0'); })();
  const dirs = [];
  for (let s = 0; s < q; s++) dirs.push([1, s]);
  dirs.push([0, 1]);
  const ND = dirs.length;
  if (ND !== q + 1) throw new Error('ND');
  const hp = [];
  for (let d = 0; d < ND; d++) {
    hp.push(new Int32Array(q));
    for (let h = 0; h < q; h++) hp[d][h] = canonIdx([dirs[d][0], 0, dirs[d][1], h]);
  }
  const NH = ND * q + 1;
  const P0L = ND * q;
  const loc2g = new Int32Array(NH);
  for (let d = 0; d < ND; d++) for (let h = 0; h < q; h++) loc2g[d * q + h] = hp[d][h];
  loc2g[P0L] = p0i;
  const g2loc = new Int32Array(NP).fill(-1);
  for (let i = 0; i < NH; i++) g2loc[loc2g[i]] = i;
  const dirOf = (l) => (l === P0L ? -1 : (l / q) | 0);
  const hOf = (l) => (l === P0L ? 0 : l % q);
  const allGensNP = g0Gens(reps, NP, canonIdx);
  const allLoc = allGensNP.map((g) => { const r = new Int32Array(NH); for (let i = 0; i < NH; i++) r[i] = g2loc[g[loc2g[i]]]; return r; });
  const expGORD = BigInt(q) * BigInt(q) * BigInt(q) * (BigInt(q) * BigInt(q) - 1n);
  // in PSL-only mode (kmax=0) skip the SS on the full H-action (expensive for q>=23); |Gamma| is
  // proved universally (K1527 lemma Z / K1537 shape lemma) and machine-checked in Gamma-census mode.
  const GORD = kmax >= 2 ? schreierSimsOrder(allLoc, NH).order : expGORD;
  say('q=' + q + ' NH=' + NH + ' |Gamma|=' + GORD + ' expected=' + expGORD + ' OK=' + (GORD === expGORD) + (kmax === 0 ? ' (PSL-only mode: |Gamma| not re-verified by SS)' : ''));
  if (GORD !== expGORD) throw new Error('image order mismatch');
  for (const g of allLoc) if (g[P0L] !== P0L) throw new Error('gen moves p0');

  // direction projection of the generators (g acts on LOCAL H indices d*q+h); fibration check is a shape check
  const projDir = (g) => {
    const m = new Int32Array(ND);
    for (let d = 0; d < ND; d++) {
      const t = dirOf(g[d * q]);
      for (let h = 1; h < q; h++) if (dirOf(g[d * q + h]) !== t) throw new Error('gen does not preserve direction fibration');
      m[d] = t;
    }
    return m;
  };
  const seenD = new Set();
  const projGens = [];
  for (const g of allLoc) { const m = projDir(g); const key = m.join(','); if (!seenD.has(key)) { seenD.add(key); projGens.push(m); } }
  // independent matrix gens of SL(2,q) acting on P^1 (transvections over all of F_q^x)
  const asP1 = (d) => (d < q ? d : INF); // direction index -> affine value in F_q, INF=q for the last direction
  const mob = (M, x) => { // M=[a,b,c,d] = [[a,b],[c,d]]; x in F_q ∪ {INF}; returns F_q ∪ {INF}
    const [a, b, c, dd] = M;
    if (x === INF) { return c === 0 ? INF : div(a, c); }
    const den = add(mul(c, x), dd);
    if (den === 0) return INF;
    return div(add(mul(a, x), b), den);
  };
  const matRaw = [];
  for (let t = 1; t < q; t++) { matRaw.push([1, t, 0, 1]); matRaw.push([1, 0, t, 1]); }
  const matGens = matRaw.map(([a, b, c, d]) => {
    const m = new Int32Array(ND);
    for (let d2 = 0; d2 < ND; d2++) { const y = mob([a, b, c, d], asP1(d2)); m[d2] = (y === INF) ? ND - 1 : y; }
    return m;
  });
  const pslProj = schreierSimsOrder(projGens, ND).order;
  const pslMat = schreierSimsOrder(matGens, ND).order;
  const expPSL = (q % 2 === 1) ? BigInt(q) * (BigInt(q) * BigInt(q) - 1n) / 2n : BigInt(q) * (BigInt(q) * BigInt(q) - 1n);
  say('|dir image (proj gens)|=' + pslProj + ' |SL2 mat gens|=' + pslMat + ' expected |PSL|=' + expPSL + ' OK=' + (pslProj === expPSL && pslMat === expPSL));
  if (pslProj !== expPSL || pslMat !== expPSL) throw new Error('PSL order mismatch');

  function binoms(n, k) { const b = []; for (let i = 0; i <= n; i++) { b.push(new Float64Array(k + 1)); b[i][0] = 1; for (let j = 1; j <= Math.min(k, i); j++) b[i][j] = b[i - 1][j - 1] + b[i - 1][j]; } return b; }

  // PSL orbit BFS on k-subsets of P^1 (directions), colex rank
  function pslOrbitsOnSubsets(k) {
    const B = binoms(ND, k);
    const total = B[ND][k];
    const rank = (s) => { let r = 0; for (let j = 0; j < k; j++) r += B[s[j]][j + 1]; return r; };
    const visited = new Uint8Array(total);
    const orbid = new Int32Array(total).fill(-1);
    const reps = [];
    const stack = new Int32Array(total * k);
    let oid = 0;
    for (let s0 = 0; s0 < total; s0++) {
      if (visited[s0]) continue;
      let rem = s0; const s = new Int32Array(k);
      for (let j = k - 1; j >= 0; j--) { let x = ND; while (B[x][j + 1] > rem) x--; s[j] = x; rem -= B[x][j + 1]; }
      let sp = 0;
      visited[s0] = 1; orbid[s0] = oid; for (let j = 0; j < k; j++) stack[sp * k + j] = s[j]; sp++;
      let count = 0;
      while (sp) {
        sp--; count++;
        const cur = []; for (let j = 0; j < k; j++) cur.push(stack[sp * k + j]);
        for (const g of projGens) {
          const t = cur.map((d) => g[d]).sort((x, y) => x - y);
          const r = rank(t); if (!visited[r]) { visited[r] = 1; orbid[r] = oid; for (let j = 0; j < k; j++) stack[sp * k + j] = t[j]; sp++; }
        }
      }
      reps.push({ dirs: Array.from(s), size: count, id: oid });
      oid++;
    }
    return { reps, total, orbid, rankOf: rank };
  }

  // Gamma orbit BFS on Lambda_k
  function gammaOrbitsOnLambda(k) {
    const B = binoms(ND, k);
    const totalDir = B[ND][k];
    const rankD = (s) => { let r = 0; for (let j = 0; j < k; j++) r += B[s[j]][j + 1]; return r; };
    const total = totalDir * q * q;
    const keyOf = (ids) => ids.join(',');
    const visited = new Map();
    const reps = [];
    let oid = 0;
    const P1 = pslOrbitsOnSubsets(k);
    for (let dr = 0; dr < totalDir; dr++) {
      let rem = dr; const s = new Int32Array(k);
      for (let j = k - 1; j >= 0; j--) { let x = ND; while (B[x][j + 1] > rem) x--; s[j] = x; rem -= B[x][j + 1]; }
      for (let c1 = 0; c1 < q; c1++) for (let c2 = 0; c2 < q; c2++) {
        const ids = [];
        for (let j = 0; j < k; j++) { const [u, v] = dirs[s[j]]; const h = add(mul(c1, u), mul(c2, v)); ids.push(s[j] * q + h); }
        ids.sort((x, y) => x - y);
        const key = keyOf(ids);
        if (visited.has(key)) continue;
        const queue = [ids];
        visited.set(key, { oid, dirRank: dr });
        let count = 0;
        while (queue.length) {
          const cur = queue.pop(); count++;
          for (const g of allLoc) {
            const t = cur.map((x) => g[x]).sort((x, y) => x - y);
            const k2 = keyOf(t);
            if (!visited.has(k2)) {
              const dr2 = rankD(t.map((x) => dirOf(x)));
              visited.set(k2, { oid, dirRank: dr2 });
              queue.push(t);
            }
          }
        }
        reps.push({ ids, dirs: Array.from(s), c: [c1, c2], size: count, id: oid, dirRank: dr });
        oid++;
      }
    }
    // purity: per Gamma orbit, all direction sets lie in one PSL orbit
    const orbitLabel = new Map();
    let purityOK = true;
    for (const info of visited.values()) {
      const lbl = P1.orbid[info.dirRank];
      if (!orbitLabel.has(info.oid)) orbitLabel.set(info.oid, lbl);
      else if (orbitLabel.get(info.oid) !== lbl) purityOK = false;
    }
    return { reps, total, visited, P1, purityOK, rankD };
  }

  // ---- Mobius interpolation (sharp 3-transitivity) and stabilizer enumeration ----
  function interp3(xs, ys) {
    const rows = [];
    for (let i = 0; i < 3; i++) {
      const x = xs[i], y = ys[i];
      if (x !== INF && y !== INF) rows.push([x, 1, sub(0, mul(x, y)), sub(0, y)]);
      else if (x === INF && y !== INF) rows.push([1, 0, sub(0, y), 0]);
      else if (x !== INF && y === INF) rows.push([0, 0, x, 1]);
      else rows.push([0, 0, 1, 0]);
    }
    const M = rows.map((r) => r.slice());
    const piv = [];
    let r = 0;
    for (let c = 0; c < 4 && r < 3; c++) {
      let p = -1; for (let i = r; i < 3; i++) if (M[i][c] !== 0) { p = i; break; }
      if (p < 0) continue;
      [M[r], M[p]] = [M[p], M[r]];
      const iv = invT[M[r][c]]; M[r] = M[r].map((x) => mul(x, iv));
      for (let i = 0; i < 3; i++) if (i !== r && M[i][c] !== 0) { const f = M[i][c]; M[i] = M[i].map((x, j) => sub(x, mul(f, M[r][j]))); }
      piv.push(c); r++;
    }
    let free = -1;
    for (let c = 0; c < 4; c++) if (!piv.includes(c)) { free = c; break; }
    if (free < 0) throw new Error('interp: no free var');
    const v = new Array(4).fill(0);
    v[free] = 1;
    for (let i = piv.length - 1; i >= 0; i--) {
      let s = 0; for (let j = piv[i] + 1; j < 4; j++) s = add(s, mul(M[i][j], v[j]));
      v[piv[i]] = sub(0, s);
    }
    for (let i = 0; i < 3; i++) if (mob(v, xs[i]) !== ys[i]) throw new Error('interp verify fail');
    return v;
  }
  const detOf = (m) => sub(mul(m[0], m[3]), mul(m[1], m[2]));
  function stab4(S) {
    const out = [];
    const perms = [];
    const rec = (pre) => { if (pre.length === 4) { perms.push(pre.slice()); return; } for (let x = 0; x < 4; x++) if (!pre.includes(x)) { pre.push(x); rec(pre); pre.pop(); } };
    rec([]);
    for (const pi of perms) {
      const m = interp3([S[0], S[1], S[2]], [S[pi[0]], S[pi[1]], S[pi[2]]]);
      if (mob(m, S[3]) === S[pi[3]]) out.push({ pi, m, det: detOf(m) });
    }
    return out;
  }
  const anam = (r) => { const rr = [r]; const push = (v) => { if (v !== 0 && v !== 1 && v !== INF && !rr.includes(v)) rr.push(v); };
    if (r !== INF) { push(div(1, r)); push(sub(1, r)); push(div(r, sub(r, 1))); push(div(1, sub(1, r))); push(div(sub(r, 1), r)); }
    return rr; };
  function crossRatios(S) {
    const vals = [];
    for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) for (let c = 0; c < 4; c++) {
      if (a === b || b === c || a === c) continue;
      const w = 6 - a - b - c;
      const m = interp3([S[a], S[b], S[c]], [0, INF, 1]);
      vals.push(mob(m, S[w]));
    }
    return vals;
  }
  function classCanon(S) {
    const lams = crossRatios(S).filter((v) => v !== INF && v !== 0 && v !== 1);
    if (lams.length === 0) throw new Error('no lambda');
    let best = null;
    for (const lam of lams) { const cl = anam(lam); const mn = Math.min(...cl); if (best === null || mn < best) best = mn; }
    return best;
  }

  // ---- Theorem P4 classification check ----
  function classifyP4() {
    const P1o = pslOrbitsOnSubsets(4);
    const classOf = new Map();
    for (const R of P1o.reps) {
      const canon = classCanon(R.dirs.map(asP1));
      if (!classOf.has(canon)) classOf.set(canon, []);
      classOf.get(canon).push(R);
    }
    let nSplit = 0, nClasses = 0, allOK = true;
    const rows = [];
    for (const [canon, orrs] of classOf) {
      nClasses++;
      const S0 = [0, 1, INF, canon];
      const st = stab4(S0);
      const stabAllPSL = (q % 2 === 1) && st.every((e) => isQR(e.det)); // even q: PSL=PGL, never splits
      const stabInPSL = st.filter((e) => (q % 2 === 0) ? true : isQR(e.det));
      const predictN = stabAllPSL ? 2 : 1;
      if (stabAllPSL) nSplit++;
      const sizeEach = pslProj / BigInt(stabInPSL.length);
      const okN = orrs.length === predictN;
      const okSizes = orrs.every((R) => BigInt(R.size) === sizeEach);
      let crit = '';
      if (q % 2 === 1) {
        const isHarm = anam(canon).includes(sub(0, 1));
        const isEqh = anam(canon).some((v) => add(sub(mul(v, v), v), 1) === 0);
        crit = isHarm ? 'harmonic' : (isEqh ? 'equianharmonic' : 'generic');
      } else {
        const isEqh = anam(canon).some((v) => add(add(mul(v, v), v), 1) === 0);
        crit = isEqh ? 'equianharmonic(char2)' : 'generic(char2)';
      }
      let critSplit;
      if (q % 2 === 1) {
        if (crit === 'harmonic') critSplit = (isQR(sub(0, 1)) && isQR(2)) ? 2 : 1;
        else if (crit === 'equianharmonic') critSplit = isQR(sub(0, canon)) ? 2 : 1;
        else critSplit = (isQR(sub(0, canon)) && isQR(div(sub(1, canon), canon))) ? 2 : 1;
      } else critSplit = 1;
      const okCrit = critSplit === predictN;
      if (!okN || !okSizes || !okCrit) allOK = false;
      rows.push({ canon, crit, stab: st.length, stabIn: stabInPSL.length, predictN, censusN: orrs.length, sizeEach, critSplit, ok: okN && okSizes && okCrit });
    }
    let invarOK = true;
    if (q % 2 === 1) {
      for (let lam = 2; lam < q; lam++) {
        const an = anam(lam);
        if (an.includes(sub(0, 1)) || an.some((v) => add(sub(mul(v, v), v), 1) === 0)) continue;
        const vals = an.map((r) => (isQR(sub(0, r)) && isQR(div(sub(1, r), r))) ? 2 : 1);
        if (new Set(vals).size !== 1) invarOK = false;
      }
    }
    const predictedTotal = nClasses + nSplit;
    const okTotal = predictedTotal === P1o.reps.length;
    say('P4: q=' + q + ' PSL 4-set orbits=' + P1o.reps.length + ' classes=' + nClasses + ' splitClasses=' + nSplit + ' predicted=' + predictedTotal + ' OK=' + okTotal + ' perClassOK=' + allOK + ' criterionInvariant=' + invarOK);
    for (const r of rows) say('  class lambda=' + r.canon + ' type=' + r.crit + ' |stab|=' + r.stab + ' |stab∩PSL|=' + r.stabIn + ' predictN=' + r.predictN + ' censusN=' + r.censusN + ' size=' + r.sizeEach + ' critSplit=' + r.critSplit + ' OK=' + r.ok);
    return { allOK: allOK && okTotal && invarOK, P1o };
  }

  // ---- k=3 rule ----
  function checkK3() {
    const P1o = pslOrbitsOnSubsets(3);
    const expectSplit = (q % 2 === 1 && q % 4 === 1);
    const n = P1o.reps.length;
    const ok = n === (expectSplit ? 2 : 1);
    const S = [0, 1, INF];
    const perms3 = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]];
    let allIn = true; let nIn = 0; const dets = [];
    for (const pi of perms3) {
      const m = interp3([S[0], S[1], S[2]], [S[pi[0]], S[pi[1]], S[pi[2]]]);
      const d = detOf(m);
      dets.push(d);
      if (isQR(d)) nIn++; else allIn = false;
    }
    const critOK = ((q % 2 === 0 ? false : allIn) === expectSplit);
    say('K3: q=' + q + ' PSL 3-set orbits=' + n + ' expect=' + (expectSplit ? 2 : 1) + ' OK=' + ok + ' |stabS3|=' + perms3.length + ' stab∩PSL|=' + nIn + ' all-in-PSL=' + allIn + ' criterionOK=' + critOK + ' dets=' + dets.join(','));
    return ok && critOK;
  }

  // ---- per-k reduction checks (Gamma census; skipped when kmax=0) ----
  const results = { q };
  const k3ok = checkK3();
  const P4 = classifyP4();
  results.k3 = k3ok; results.P4 = P4.allOK;
  for (let k = 2; kmax >= 2 && k <= Math.min(kmax, ND); k++) {
    const G = gammaOrbitsOnLambda(k);
    const P1o = pslOrbitsOnSubsets(k);
    const totalExp = BigInt(q) * BigInt(q) * BigInt(Binom(ND, k));
    const sumOK = BigInt(G.reps.reduce((s, R) => s + R.size, 0)) === totalExp && G.visited.size === Number(totalExp);
    const nMatch = G.reps.length === P1o.reps.length;
    const ms = (arr) => arr.map((x) => BigInt(x)).sort((a, b) => (a < b ? -1 : a > b ? 1 : 0)).join(',');
    const sizeOK = ms(G.reps.map((R) => R.size / (q * q))) === ms(P1o.reps.map((R) => R.size)) && G.reps.every((R) => R.size % (q * q) === 0);
    const map = new Map();
    let biOK = true;
    for (const R of G.reps) {
      const dr = G.rankD(R.dirs.slice().sort((x, y) => x - y));
      const lbl = P1o.orbid[dr];
      if (map.has(lbl)) biOK = false; else map.set(lbl, R.id);
    }
    biOK = biOK && map.size === G.reps.length && new Set(map.values()).size === G.reps.length;
    let stabDivOK = true;
    for (const R of G.reps) if (GORD % BigInt(R.size) !== 0n) stabDivOK = false;
    say('k=' + k + ': Lambda=' + Number(totalExp) + ' GammaOrbits=' + G.reps.length + ' PSLorbits=' + P1o.reps.length + ' sumOK=' + sumOK + ' nMatch=' + nMatch + ' sizeOK=' + sizeOK + ' bijectionOK=' + biOK + ' dirPurity=' + G.purityOK + ' stabDivOK=' + stabDivOK);
    if (k === 4) {
      for (const R of G.reps) {
        const stab = GORD / BigInt(R.size);
        const dr = G.rankD(R.dirs.slice().sort((x, y) => x - y));
        say('  k4 orbit id=' + R.id + ' size=' + R.size + ' stab_Gamma=' + stab + ' pslSize=' + (R.size / (q * q)) + ' pslOrbit=' + P1o.orbid[dr] + ' dirs=' + R.dirs.join(','));
      }
      const stabRelationOK = G.reps.every((R) => {
        const stab = GORD / BigInt(R.size);
        const dr = G.rankD(R.dirs.slice().sort((x, y) => x - y));
        const lbl = P1o.orbid[dr];
        const pslOrb = P1o.reps.find((X) => X.id === lbl);
        const stabPSL = pslProj / BigInt(pslOrb.size);
        return stab === (q % 2 === 1 ? 2n * stabPSL : stabPSL);
      });
      say('  k4 stab relation stab_Gamma = ' + (q % 2 === 1 ? '2*stab_PSL' : 'stab_PSL') + ' OK=' + stabRelationOK);
      results.k4stab = stabRelationOK;
    }
    results['k' + k] = sumOK && nMatch && sizeOK && biOK && G.purityOK && stabDivOK;
  }
  // family equivalence full-scan for small q
  if (kmax >= 4 && q <= 5) {
    const det3h = (A, B, C) => {
      const a0 = dirs[dirOf(A)][0], a2 = dirs[dirOf(A)][1], a3 = hOf(A);
      const b0 = dirs[dirOf(B)][0], b2 = dirs[dirOf(B)][1], b3 = hOf(B);
      const c0 = dirs[dirOf(C)][0], c2 = dirs[dirOf(C)][1], c3 = hOf(C);
      return add(add(mul(a0, sub(mul(b2, c3), mul(b3, c2))), mul(a2, sub(mul(b3, c0), mul(b0, c3)))), mul(a3, sub(mul(b0, c2), mul(b2, c0))));
    };
    const famKeys = new Set();
    let cnt = 0;
    const pre = [];
    const rec = (start) => {
      if (pre.length === 4) {
        if (!pre.includes(P0L) && new Set(pre.map(dirOf)).size === 4 &&
            det3h(pre[0], pre[1], pre[2]) === 0 && det3h(pre[0], pre[1], pre[3]) === 0 &&
            det3h(pre[0], pre[2], pre[3]) === 0 && det3h(pre[1], pre[2], pre[3]) === 0) {
          famKeys.add(pre.slice().sort((x, y) => x - y).join(',')); cnt++;
        }
        return;
      }
      for (let x = start; x < NH; x++) { if (pre.length === 0 && x > NH - 4) break; pre.push(x); rec(x + 1); pre.pop(); }
    };
    rec(0);
    const G = gammaOrbitsOnLambda(4);
    let miss = 0, extra = 0;
    for (const key of G.visited.keys()) if (!famKeys.has(key)) extra++;
    for (const key of famKeys) if (!G.visited.has(key)) miss++;
    say('familyScan: full-scan all-F6 4-sets=' + cnt + ' Lambda_4=' + G.visited.size + ' miss=' + miss + ' extra=' + extra + ' OK=' + (miss === 0 && extra === 0 && cnt === G.visited.size));
    results.famScan = (miss === 0 && extra === 0 && cnt === G.visited.size);
  }
  return results;
}
function Binom(n, k) { if (k < 0 || k > n) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }
const res = run(q);
const allOK = Object.entries(res).filter(([kk, v]) => typeof v === 'boolean').every(([kk, v]) => v);
say('ALL OK=' + allOK);
if (process.argv[4]) { require('fs').writeFileSync(process.argv[4], OUT.join('\n') + '\n'); }
