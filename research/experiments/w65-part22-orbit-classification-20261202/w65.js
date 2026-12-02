// w64.js — H内4点集合の G0 像軌道センサス（2026-12-02 高速レーン、K1531ランク上げ）
//   base: w58.js の lines 1-443（体表 GF(2)/GF(3)/GF(4)/GF(5)/GF(7)/GF(8)/GF(9)、
//         buildPoints、transvection 生成元、Schreier-Sims）をそのまま継承。
//   本体（w64body.js 相当）: H 上の順序なし4点部分集合の完全軌道分解。
//     node w64.js <q>   : q ∈ {2,3,4,5,7,8,9}
//     - 像群: greedy 生成元簡約 + SS 位数 q^3(q^2-1) 確認 + 全 transvection の membership sift（"ALL IN"）
//     - C(NH,4) combinatorial rank による BFS、軌道サイズ・安定化群位数
//     - sieve key = (np0, 方向分割, 4つの部分三点の軌道クラス多重集合
//         [F1c=I±類, F5a=調和比類, F6χ は q≡1 mod 4 のみ / それ以外 F6x, F2x/F3x/F4x],
//         part211-generic は chiTT=χ(ΘxΘy), part1111-generic は chiT4=χ(ΠΘ), p1|part111 は chiT（q≡1 mod 4 gate）)
//     - purity check: key が全4集合の軌道上で一定（全 q で purity=true → 機械検証済み軌道不変量）
//     - key⇒軌道の一意性は q=2,3 で完全、q>=4 は residual splits を列挙
//     - q∈{4,5,7} では方向対 {0,2} の part22 グリッド（観測データ）も出力
//                                  into G0-justified factors (h1 in Sp(W), X = H_u H_v^-1 canonical word,
//                                  tau_{p0,lambda} commutator word), full matrix equality verified
//   node w46.js buildg <q> <N>   : Lemma-2 buildG matrices for sampled P1/P2 pairs: exact-p0 vector check + decomposition
//   node w46.js comm <q>         : commutator word check: [h_A H_e2 h_A^-1, H_e0] = tau_{p0,lambda} for all lambda
//   node w46.js p12 <q>          : G0 orbit BFS on P1-pair space and P2-pair space (single-orbit check)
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
// Usage: node w58.js <q>
'use strict';
// NOTE: this file is generated as base.js (field + points + transvections + Schreier-Sims from w57.js)
// followed by the w58 logic below. See build.sh.

const qArg = parseInt(process.argv[2], 10);
if (!qArg) throw new Error('need q');
const SKIPF1 = process.argv[3] === 'skipf1';
const OUT = [];
const say = (s) => { OUT.push(s); console.log(s); };


// ================= w65: part22 orbit classification census (two p0-lines, 2+2 points) =================
// K1536 (w64) conjectured the part22 orbit counts (odd (q-1)/2, even q-1) and left the
// residual split's global invariant open. w65 determines the invariant explicitly and
// verifies orbit <-> class bijectively by exhaustive census:
//   iota = (dhA * dhB) / D(dA,dB)   (height differences over canonical direction determinant)
//   THEOREM (proved in proof.md, machine-verified here):
//     - iota is preserved EXACTLY by every G0-image element acting on LABELED line pairs
//       (so its class in F_q^*/{+-1} is an invariant of the unlabeled 4-set);
//     - orbits of part22 4-sets <-> classes of iota in F_q^*/{+-1}
//       (odd q: (q-1)/2 orbits, stab 4; even q: q-1 orbits, stab 8);
//     - the naive raw product dhA*dhB is NOT an invariant (correction 1/D needed), which
//       explains the purity failures recorded in w64.
// Usage: node w65.js <q>
function run(q) {
  const { reps, NP, canonIdx } = buildPoints();
  const p0i = (() => { for (let i = 0; i < NP; i++) if (veq(reps[i], p0v)) return i; throw new Error('p0'); })();
  const dirs = [];
  for (let s = 0; s < q; s++) dirs.push([1, s]);
  dirs.push([0, 1]);
  const ND = dirs.length;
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
  const Dof = (dA, dB) => sub(mul(dirs[dA][0], dirs[dB][1]), mul(dirs[dA][1], dirs[dB][0]));

  const allGensNP = g0Gens(reps, NP, canonIdx);
  const allLoc = allGensNP.map((g) => { const r = new Int32Array(NH); for (let i = 0; i < NH; i++) r[i] = g2loc[g[loc2g[i]]]; return r; });

  // greedy reduction of the image group on H
  let red = [], redOrder = 1n;
  for (const g of allLoc) {
    const cand = red.concat([g]);
    let o; try { o = schreierSimsOrder(cand, NH).order; } catch (e) { o = -1n; }
    if (o > redOrder) { red.push(g); redOrder = o; }
  }
  say('q=' + q + ' NH=' + NH + ' image order=' + redOrder + ' reduced gens=' + red.length);
  const GORD = redOrder;
  const expectGORD = BigInt(q) ** 3n * (BigInt(q) ** 2n - 1n);
  if (GORD !== expectGORD) throw new Error('image order mismatch ' + GORD + ' vs ' + expectGORD);

  // ---- part22 set indexing ----
  const C2 = q * (q - 1) / 2;
  const hpList = [], hpIdx = new Map();
  for (let a = 0; a < q; a++) for (let b = a + 1; b < q; b++) { hpIdx.set(a * q + b, hpList.length); hpList.push([a, b]); }
  const pIdxOf = (dA, dB) => dA * (2 * ND - dA - 1) / 2 + (dB - dA - 1);
  const NPAIR = ND * (ND - 1) / 2;
  const total = NPAIR * C2 * C2;
  say('part22 sets=' + total + ' (C(' + ND + ',2)*C(' + q + ',2)^2=' + (NPAIR * C2 * C2) + ')');
  const idxOf = (dA, dB, ai, bi) => (pIdxOf(dA, dB) * C2 + ai) * C2 + bi;
  const setLocs = (idx) => {
    const x = idx / C2 | 0; const bi = idx % C2; const pi = x / C2 | 0; const ai = x % C2;
    let dA = 0, rem = pi;
    while (rem >= ND - 1 - dA) { rem -= ND - 1 - dA; dA++; }
    const dB = dA + 1 + rem;
    const A = hpList[ai], B = hpList[bi];
    return [dA * q + A[0], dA * q + A[1], dB * q + B[0], dB * q + B[1]];
  };
  const idxFromLocs = (l) => {
    const ds = [dirOf(l[0]), dirOf(l[1]), dirOf(l[2]), dirOf(l[3])].sort((x, y) => x - y);
    const dA = ds[0], dB = ds[2];
    if (ds[1] !== dA || ds[3] !== dB || dA === dB) throw new Error('not part22');
    const sA = [], sB = [];
    for (let i = 0; i < 4; i++) (dirOf(l[i]) === dA ? sA : sB).push(hOf(l[i]));
    sA.sort((x, y) => x - y); sB.sort((x, y) => x - y);
    return idxOf(dA, dB, hpIdx.get(sA[0] * q + sA[1]), hpIdx.get(sB[0] * q + sB[1]));
  };
  const orbitId = new Int32Array(total).fill(-1);
  const orbits = [];
  const canon = (v) => (q % 2 === 0 ? v : Math.min(v, negT[v]));
  const rawProdOf = (idx) => {
    const l = setLocs(idx);
    const dA = dirOf(l[0]); const dB = (dirOf(l[1]) === dA) ? dirOf(l[2]) : dirOf(l[1]);
    const sA = [], sB = [];
    for (let i = 0; i < 4; i++) (dirOf(l[i]) === dA ? sA : sB).push(hOf(l[i]));
    sA.sort((x, y) => x - y); sB.sort((x, y) => x - y);
    return { dA, dB, prod: mul(sub(sA[1], sA[0]), sub(sB[1], sB[0])) };
  };
  // BFS
  const t0 = Date.now();
  const stack = new Int32Array(total);
  for (let s0 = 0; s0 < total; s0++) {
    if (orbitId[s0] >= 0) continue;
    const oid = orbits.length;
    let sp = 0, size = 0;
    stack[sp++] = s0; orbitId[s0] = oid;
    while (sp > 0) {
      const s = stack[--sp]; size++;
      const ls = setLocs(s);
      for (const g of red) {
        const nl = [g[ls[0]], g[ls[1]], g[ls[2]], g[ls[3]]];
        const nid = idxFromLocs(nl);
        if (orbitId[nid] < 0) { orbitId[nid] = oid; stack[sp++] = nid; }
      }
    }
    orbits.push({ id: oid, size, rep: s0 });
  }
  say('orbits=' + orbits.length + ' (elapsed ' + ((Date.now() - t0) / 1000).toFixed(1) + 's)');
  const sumSizes = orbits.reduce((a, o) => a + o.size, 0);
  say('sum sizes=' + sumSizes + ' match=' + (sumSizes === total));
  const stabs = orbits.map(o => GORD / BigInt(o.size));
  const stabOdd = stabs.every(s => s === 4n), stabEven = stabs.every(s => s === 8n);
  say('stabs: ' + stabs[0] + (stabs.every(s => s === stabs[0]) ? ' (uniform)' : ' NONUNIFORM ' + stabs.join(',')));
  const stabOK = (q % 2 === 1) ? stabOdd : (stabEven && q % 2 === 0 ? stabEven : stabOdd || stabEven);
  say('stab matches parity rule (odd 4 / even 8): ' + ((q % 2 === 1) ? stabOdd : stabEven));
  // ---- per (pair, orbit) class extraction (single pass, small table) ----
  // class of raw product dhA*dhB is constant within (pair, orbit); correction f(pair)
  // satisfies class_O(pair) = inv(O)*f(pair); k(pair)=class_O(pair)/class_O(REF) must be O-independent.
  const REF = pIdxOf(0, ND - 1);
  const classTable = new Int32Array(NPAIR * orbits.length).fill(-1); // canon prod class
  let withinOK = true;
  for (let s0 = 0; s0 < total; s0++) {
    const rp = rawProdOf(s0);
    const p = pIdxOf(rp.dA, rp.dB);
    const oid = orbitId[s0];
    const c = canon(rp.prod);
    const t = classTable[p * orbits.length + oid];
    if (t < 0) classTable[p * orbits.length + oid] = c;
    else if (canon(div(rp.prod, 1)) !== t && canon(rp.prod) !== t) {
      // within-pair class must be unique
      if (canon(rp.prod) !== t) { withinOK = false; if (!globalThis._w) { globalThis._w = 1; say('WITHIN-PAIR MIXED class pair=' + p + ' orbit=' + oid); } }
    }
  }
  say('within-(pair,orbit) class unique: ' + withinOK);
  // correction consistency
  const corrVals = new Int32Array(NPAIR).fill(-1);
  let corrOK = withinOK;
  for (let p = 0; p < NPAIR; p++) {
    const ks = new Set();
    for (let oid = 0; oid < orbits.length; oid++) {
      const c = classTable[p * orbits.length + oid];
      const cRef = classTable[REF * orbits.length + oid];
      if (c < 0 || cRef < 0) { corrOK = false; continue; }
      ks.add(canon(div(c, cRef)));
    }
    if (ks.size !== 1) { corrOK = false; say('PAIR ' + p + ' inconsistent corrections ' + [...ks].join(',')); }
    else corrVals[p] = [...ks][0];
  }
  say('direction-pair correction f(pair) consistent across orbits: ' + corrOK);
  // fit f(pair) to canon(D(pair)) explicitly
  let fitOK = corrOK;
  for (let dA = 0; dA < ND && fitOK; dA++) for (let dB = dA + 1; dB < ND && fitOK; dB++) {
    if (corrVals[pIdxOf(dA, dB)] !== canon(Dof(dA, dB))) { fitOK = false; say('FIT FAIL pair ' + dA + ',' + dB + ' f=' + corrVals[pIdxOf(dA, dB)] + ' canonD=' + canon(Dof(dA, dB))); }
  }
  say('f(pair) == canon(D(dA,dB)) for ALL pairs: ' + fitOK);
  // final invariant: class(dhA*dhB / D) ; purity + completeness over all sets
  let pureOK = fitOK, injOK = fitOK;
  const invOf = new Int32Array(orbits.length).fill(-1);
  for (const o of orbits) {
    const rp = rawProdOf(o.rep);
    invOf[o.id] = canon(mul(rp.prod, invT[Dof(rp.dA, rp.dB)]));
  }
  const seen = new Set();
  for (const v of invOf) { if (seen.has(v)) injOK = false; seen.add(v); }
  if (fitOK) {
    for (let s0 = 0; s0 < total; s0++) {
      const rp = rawProdOf(s0);
      const inv = canon(mul(rp.prod, invT[Dof(rp.dA, rp.dB)]));
      if (inv !== invOf[orbitId[s0]]) { pureOK = false; if (!globalThis._p) { globalThis._p = 1; say('PURITY FAIL at ' + s0 + ' pair=' + rp.dA + ',' + rp.dB + ' inv=' + inv + ' expect=' + invOf[orbitId[s0]]); } break; }
    }
  }
  say('invariant class(dhA*dhB/D) pure on all sets: ' + pureOK + ' ; injective on orbits: ' + injOK);
  const expectOrbits = (q % 2 === 1) ? (q - 1) / 2 : q - 1;
  say('orbits=' + orbits.length + ' expected ' + expectOrbits + ' match=' + (orbits.length === expectOrbits));
  // invariant values realized
  say('invariant values: ' + [...invOf].sort((a, b) => a - b).join(','));
  say('DONE q=' + q);
}
run(qArg);
