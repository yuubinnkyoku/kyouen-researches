// w49: G0 = N = P0 = K semidirect L for ALL prime powers q (constructive, char-free),
//      and key-transitivity of G0 on every W(3,q) pencil-family pair key (P1..P6).
// Verifier kit for K1515. Setting follows K1505/K1507/K1511:
//   V = F_q^4, B(u,w) = u0*w2 + u1*w3 - u2*w0 - u3*w1, p0 = e3, H = p0^perp = {v1=0},
//   N = <tau_u : u in H>, G0 = N, P0 = {g in Sp(4,q) : g p0 = p0} (vector stabilizer).
//   X = <e0,e2> (coords a0,a2), Y = <e1,p0> (coords a1,a3).
//   K = {kappa(c0,c2,x3)}, |K| = q^3; L = {lift(M) : M in SL(2,q)} fixing e1,p0 pointwise, |L| = q(q^2-1).
// IMPORTANT refinement found this round: <tau_e0,tau_e2> = <E12(1),E21(1)> generates only the
//   prime-field part of SL(2,q) when q = p^k, k>=2 (all word entries stay in F_p). L is therefore
//   DEFINED as the full lift, and L <= N is proved by explicit tau-words for EVERY elementary
//   E12(a), E21(b) (sec 6b), plus the classical generation SL(2,q) = <E12(a),E21(b)>.
// All checks below are FINITE machine verifications; the universal claims are proved in
// w49-PROOF.md by the explicit formulas this file validates numerically.

'use strict';
const fs = require('fs');

// ---------- deterministic PRNG ----------
function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ---------- finite fields ----------
class GF {
  constructor(q) {
    this.q = q;
    if ([2,3,5,7,11,13,17,19].includes(q)) { this.p = q; this.k = 1; this.modPoly = null; }
    else if (q === 4)  { this.p = 2; this.k = 2; this.modPoly = [1,1,1]; }   // x^2+x+1
    else if (q === 8)  { this.p = 2; this.k = 3; this.modPoly = [1,0,1,1]; } // x^3+x+1
    else if (q === 9)  { this.p = 3; this.k = 2; this.modPoly = [1,0,1]; }   // x^2+1 (no root mod 3)
    else if (q === 16) { this.p = 2; this.k = 4; this.modPoly = [1,1,0,0,1]; } // x^4+x+1
    else throw new Error('unsupported q ' + q);
    // extension fields: element = sum c_i x^i packed as integer sum c_i * p^i
    const q_ = q;
    this.mul = new Int32Array(q_*q_);
    this.neg = new Int32Array(q_);
    this.inv = new Int32Array(q_);
    const digits = (e) => { const d = []; for (let i = 0; i < this.k; i++) d.push(Math.floor(e / Math.pow(this.p, i)) % this.p); return d; };
    const pack = (d) => d.reduce((s, c, i) => s + c * Math.pow(this.p, i), 0);
    const polyMulMod = (a, b) => { // digit arrays; a*b mod monic modPoly over F_p
      const c = new Array(2 * this.k).fill(0);
      for (let i = 0; i < this.k; i++) for (let j = 0; j < this.k; j++) c[i + j] = (c[i + j] + a[i] * b[j]) % this.p;
      // x^k = -sum_{i<k} modPoly[i] x^i  (modPoly stored low-to-high, degree k, leading coeff 1)
      for (let d = 2 * this.k - 1; d >= this.k; d--) {
        const t = c[d]; c[d] = 0;
        if (t !== 0) for (let i = 0; i < this.k; i++) c[d - this.k + i] = (c[d - this.k + i] + t * (this.p - this.modPoly[i])) % this.p;
      }
      c.length = this.k; return c;
    };
    if (this.k === 1) {
      for (let a = 0; a < q_; a++) for (let b = 0; b < q_; b++) this.mul[a * q_ + b] = (a * b) % q_;
    } else {
      for (let a = 0; a < q_; a++) for (let b = 0; b < q_; b++)
        this.mul[a * q_ + b] = pack(polyMulMod(digits(a), digits(b)));
    }
    for (let a = 0; a < q_; a++) {
      if (this.k === 1) this.neg[a] = (q_ - a) % q_;
      else { let s = 0, aa = a; for (let i = 0; i < this.k; i++) { s += ((this.p - (aa % this.p)) % this.p) * Math.pow(this.p, i); aa = Math.floor(aa / this.p); } this.neg[a] = s; }
    }
    this.inv[0] = 0;
    for (let a = 1; a < q_; a++) { for (let b = 1; b < q_; b++) if (this.mul[a * q_ + b] === 1) { this.inv[a] = b; break; } }
  }
  m(a, b) { return this.mul[a * this.q + b]; }
  add(a, b) { if (this.k === 1) return (a + b) % this.q; let s = 0, i = 0; while (a > 0 || b > 0) { s += ((a % this.p) + (b % this.p)) % this.p * Math.pow(this.p, i); a = Math.floor(a / this.p); b = Math.floor(b / this.p); i++; } return s; }
  sub(a, b) { return this.add(a, this.neg[b]); }
  div(a, b) { if (b === 0) throw new Error('div 0'); return this.m(a, this.i(b)); }
  i(a) { if (a === 0) throw new Error('inv 0'); return this.inv[a]; }
  // field self-test
  axioms() {
    let bad = 0;
    for (let a = 0; a < this.q; a++) for (let b = 0; b < this.q; b++) for (let c = 0; c < this.q; c++) {
      if (this.m(a, this.add(b, c)) !== this.add(this.m(a, b), this.m(a, c))) bad++;
      if (this.m(this.m(a, b), c) !== this.m(a, this.m(b, c))) bad++;
      if (this.add(this.add(a, b), c) !== this.add(a, this.add(b, c))) bad++;
      if (this.add(a, this.neg[a]) !== 0) bad++;
    }
    for (let a = 1; a < this.q; a++) if (this.m(a, this.inv[a]) !== 1) bad++;
    return bad;
  }
}

// ---------- 4x4 matrices over GF ----------
const E0 = [1,0,0,0], E1 = [0,1,0,0], E2 = [0,0,1,0], P0 = [0,0,0,1];
function matFromCols(F, cols) { // cols[i] = image of basis i
  const M = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]];
  for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) M[i][j] = cols[j][i];
  return M;
}
function mmul(F, A, B) {
  const C = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]];
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    let s = 0;
    for (let t = 0; t < 4; t++) s = F.add(s, F.m(A[i][t], B[t][j]));
    C[i][j] = s;
  }
  return C;
}
function mvec(F, M, v) {
  const r = [0,0,0,0];
  for (let i = 0; i < 4; i++) r[i] = F.add(F.add(F.m(M[i][0], v[0]), F.m(M[i][1], v[1])), F.add(F.m(M[i][2], v[2]), F.m(M[i][3], v[3])));
  return r;
}
function meq(A, B) { for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if (A[i][j] !== B[i][j]) return false; return true; }
function mkey(M) { return M.map(r => r.join(',')).join(';'); }
function minv(F, M) { // Gauss-Jordan
  const A = M.map(r => r.slice());
  const I = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]];
  for (let col = 0; col < 4; col++) {
    let piv = -1;
    for (let row = col; row < 4; row++) if (A[row][col] !== 0) { piv = row; break; }
    if (piv < 0) throw new Error('singular');
    [A[col], A[piv]] = [A[piv], A[col]]; [I[col], I[piv]] = [I[piv], I[col]];
    const ip = F.i(A[col][col]);
    for (let j = 0; j < 4; j++) { A[col][j] = F.m(A[col][j], ip); I[col][j] = F.m(I[col][j], ip); }
    for (let row = 0; row < 4; row++) if (row !== col && A[row][col] !== 0) {
      const f = A[row][col];
      for (let j = 0; j < 4; j++) { A[row][j] = F.sub(A[row][j], F.m(f, A[col][j])); I[row][j] = F.sub(I[row][j], F.m(f, I[col][j])); }
    }
  }
  return I;
}
// B(u,w) = u0w2+u1w3-u2w0-u3w1; J with B(u,w) = u^T J w
const J = [[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]]; // placeholder; fixed below for general char
function bForm(F, u, w) { return F.add(F.add(F.m(u[0], w[2]), F.m(u[1], w[3])), F.add(F.neg[F.m(u[2], w[0])], F.neg[F.m(u[3], w[1])])); }
function isSymplectic(F, M) {
  // check M^T J M = J entrywise with J = [[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]]
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    let s = 0;
    for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) {
      const Jab = (a === 0 && b === 2) || (a === 1 && b === 3) ? 1 : ((a === 2 && b === 0) || (a === 3 && b === 1) ? F.neg[1] : 0);
      if (Jab === 0) continue;
      s = F.add(s, F.m(F.m(M[a][i], Jab), M[b][j]));
    }
    const Jij = (i === 0 && j === 2) || (i === 1 && j === 3) ? 1 : ((i === 2 && j === 0) || (i === 3 && j === 1) ? F.neg[1] : 0);
    if (s !== Jij) return false;
  }
  return true;
}
function bfsGroup(F, gens) {
  const seen = new Map();
  seen.set(mkey([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]), [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]);
  const queue = [...seen.values()];
  while (queue.length) {
    const g = queue.shift();
    for (const h of gens) {
      const gh = mmul(F, g, h);
      const k = mkey(gh);
      if (!seen.has(k)) { seen.set(k, gh); queue.push(gh); }
    }
  }
  return seen;
}

// ---------- group elements ----------
// transvection tau_u(v) = v + B(v,u) u
function tau(F, u) {
  const cols = [E0, E1, E2, P0].map(v => {
    const c = bForm(F, v, u);
    return [F.add(v[0], F.m(c, u[0])), F.add(v[1], F.m(c, u[1])), F.add(v[2], F.m(c, u[2])), F.add(v[3], F.m(c, u[3]))];
  });
  return matFromCols(F, cols);
}
// kappa(c0,c2,x3): e0->e0+c0 p0, e2->e2+c2 p0, e1->e1-c2 e0+c0 e2+x3 p0, p0->p0
function kappa(F, c0, c2, x3) {
  return matFromCols(F, [
    [1, 0, 0, c0],
    [F.neg[c2], 1, c0, x3],
    [0, 0, 1, c2],
    [0, 0, 0, 1],
  ]);
}
function kappaParams(F, M) {
  const e0i = mvec(F, M, E0), e1i = mvec(F, M, E1), e2i = mvec(F, M, E2);
  return [e0i[3], e2i[3], e1i[3]];
}
function inKform(F, M) {
  const e0i = mvec(F, M, E0), e1i = mvec(F, M, E1), e2i = mvec(F, M, E2), p0i = mvec(F, M, P0);
  return e0i[0] === 1 && e0i[1] === 0 && e0i[2] === 0 && e2i[2] === 1 && e2i[1] === 0 && e2i[0] === 0 &&
    p0i[0] === 0 && p0i[1] === 0 && p0i[2] === 0 && p0i[3] === 1 && e1i[1] === 1;
}
// group law: kappa(p) kappa(p') = kappa(c0+c0', c2+c2', x3+x3' + c2*c0' - c0*c2')
function sigmaW(F, w0, w2) { // tau_{w+p0} tau_w^{-1} for w in X
  const u = tau(F, [w0, 0, w2, 0]);
  const up = tau(F, [w0, 0, w2, 1]);
  return mmul(F, up, minv(F, u));
}

// ---------- SL(2,q) helpers ----------
function det2(F, M) { return F.sub(F.m(M[0][0], M[1][1]), F.m(M[0][1], M[1][0])); }
function liftL(F, M) { // acts on (a0,a2) by M, fixes e1,p0 pointwise
  return matFromCols(F, [
    [M[0][0], 0, M[1][0], 0],
    [0, 1, 0, 0],
    [M[0][1], 0, M[1][1], 0],
    [0, 0, 0, 1],
  ]);
}
// O(1) construction of M in SL(2,q) with M x = y (x,y nonzero 2-vectors)
function sl2Send(F, x, y) {
  const [x0, x2] = x, [y0, y1] = y;
  let a, b, c, d;
  if (x0 !== 0) {
    if (y0 !== 0) { b = 0; a = F.div(y0, x0); d = F.div(x0, y0); c = F.div(F.sub(y1, F.m(d, x2)), x0); }
    else { // y0 = 0, y1 != 0
      const mu = F.div(1, y1); a = F.m(mu, x2); b = F.neg[F.m(mu, x0)];
      // det = mu*y1 = 1; need c x0 + d x2 = y1: choose (c,d) with x0 c + x2 d = y1
      if (x2 !== 0) { c = 0; d = F.div(y1, x2); } else { c = F.div(y1, x0); d = 0; }
    }
  } else { // x2 != 0
    b = F.div(y0, x2);
    d = F.div(y1, x2);
    // det: a d - b c = 1
    if (y1 !== 0) { c = 0; a = F.div(x2, y1); }
    else { // y1 = 0 -> d = 0; -b c = 1, y0 != 0
      a = 0; c = F.neg[F.div(x2, y0)];
    }
  }
  const M = [[a, b], [c, d]];
  if (det2(F, M) !== 1) throw new Error('sl2Send det ' + JSON.stringify([x, y]));
  if (F.add(F.m(a, x0), F.m(b, x2)) !== y0 || F.add(F.m(c, x0), F.m(d, x2)) !== y1) throw new Error('sl2Send send ' + JSON.stringify([x, y]));
  return M;
}
function lLamN(F, lam, n) { return liftL(F, [[F.i(lam), 0], [n, lam]]); } // [[l^-1,0],[n,l]]

// ---------- projective points ----------
function canonRep(F, v) {
  for (let i = 0; i < 4; i++) if (v[i] !== 0) {
    const iv = F.i(v[i]); return v.map(x => F.m(x, iv));
  }
  throw new Error('zero vector');
}
function canonKey(F, v) { return canonRep(F, v).join(','); }
function propEq(F, u, v) { return canonKey(F, u) === canonKey(F, v); }
function allPoints(F) {
  const pts = []; const seen = new Set();
  for (let a = 0; a < F.q; a++) for (let b = 0; b < F.q; b++) for (let c = 0; c < F.q; c++) for (let d = 0; d < F.q; d++) {
    if (a === 0 && b === 0 && c === 0 && d === 0) continue;
    const v = [a, b, c, d];
    const k = canonKey(F, v);
    if (!seen.has(k)) { seen.add(k); pts.push(canonRep(F, v)); }
  }
  return pts;
}
function randNonzero(F, r) { const v = Math.floor(r() * F.q); return v === 0 ? 1 % F.q || 1 : v; }

// ---------- pair classification (K1505/w44 conventions) ----------
// alpha = B(p0,a) = -a1, beta = B(p0,b) = -b1, gamma = B(a,b).
// A-type: a1 = 0 (point of H, != p0); B-type: a1 != 0.
function classifyPair(F, a, b) {
  const aInA = a[1] === 0, bInA = b[1] === 0;
  const ga = bForm(F, a, b);
  let pattern, coll = null, t = null;
  if (aInA !== bInA) pattern = ga === 0 ? 'P1' : 'P4';
  else if (aInA) pattern = ga === 0 ? 'P3' : 'P2';
  else {
    if (ga === 0) pattern = 'P5';
    else {
      pattern = 'P6';
      const mu = F.div(b[1], a[1]);
      coll = (b[0] === F.m(mu, a[0])) && (b[2] === F.m(mu, a[2])); // b in <a,p0>
      t = F.div(ga, F.m(a[1], b[1]));
    }
  }
  return { pattern, coll, t, gamma: ga };
}
function tclassKey(F, t) { const a = t, b = F.neg[t]; return Math.min(a, b) + ':' + Math.max(a, b); }

// ---------- constructions (explicit words in kappa, liftL) ----------
// P1 (a in A, b in B, gamma=0) -> {e2, e1}: kappa sends b to b1*e1, then l sends a's X-part to e2.
function constructP1(F, a, b) {
  if (a[1] !== 0) [a, b] = [b, a]; // a is the A-point
  const s = b[1];
  const c2 = F.div(b[0], s), c0 = F.div(F.neg[b[2]], s);
  const x3 = F.div(F.neg[F.add(b[3], F.add(F.m(c0, b[0]), F.m(c2, b[2])))], s);
  const kap = kappa(F, c0, c2, x3);
  const M = sl2Send(F, [a[0], a[2]], [0, 1]);
  return mmul(F, liftL(F, M), kap);
}
// P2 (a,b in A, gamma!=0) -> (a -> e2, b -> e0)
function constructP2(F, a, b) {
  const M = sl2Send(F, [a[0], a[2]], [0, 1]);
  const g1 = mmul(F, kappa(F, 0, F.neg[a[3]], 0), liftL(F, M)); // a -> e2 exact
  const x = mvec(F, g1, b); // (x0, 0, x2, t), x0 = -gamma != 0
  const lam = x[0], n = F.neg[x[2]];
  const g2 = mmul(F, lLamN(F, lam, n), g1); // x -> (1,0,0,t); e2 -> lam*e2
  return mmul(F, kappa(F, F.neg[x[3]], 0, 0), g2);
}
// P3 (a,b in A, gamma=0) -> (a -> e2, b -> e2+p0)
function constructP3(F, a, b) {
  const M = sl2Send(F, [a[0], a[2]], [0, 1]);
  const g1 = mmul(F, kappa(F, 0, F.neg[a[3]], 0), liftL(F, M)); // a -> e2, b -> (0,0,mu,nu)
  const x = mvec(F, g1, b);
  const lam = F.div(x[3], x[2]); // t/x2
  return mmul(F, lLamN(F, lam, 0), g1); // b -> (0,0,t,t) ~ e2+p0; a -> lam*e2
}
// P4 (a in A, b in B, gamma!=0) -> {e2, e1+e0}
function constructP4(F, a, b) {
  if (a[1] !== 0) [a, b] = [b, a];
  const M = sl2Send(F, [a[0], a[2]], [0, 1]);
  const g1 = mmul(F, kappa(F, 0, F.neg[a[3]], 0), liftL(F, M)); // a -> e2
  const x = mvec(F, g1, b); // (x0, s, x2, t), x0 = -gamma != 0, s != 0
  const lam = F.div(x[0], x[1]);
  const n = F.neg[F.div(F.m(lam, x[2]), x[0])];
  const x3 = F.div(F.neg[x[3]], x[1]);
  return mmul(F, kappa(F, 0, 0, x3), mmul(F, lLamN(F, lam, n), g1));
}
// common first step for P5/P6: kappa sending a (in B) to a1*e1
function kapSendAtoE1(F, a) {
  const s = a[1];
  const c2 = F.div(a[0], s), c0 = F.div(F.neg[a[2]], s), x3 = F.div(F.neg[a[3]], s);
  return kappa(F, c0, c2, x3);
}
// P5 (a,b in B, gamma=0) -> {e1, e1+e2}
function constructP5(F, a, b) {
  const kap = kapSendAtoE1(F, a);
  const bp = mvec(F, kap, b); // (x'0, s', x'2, 0), x' != 0
  const M = sl2Send(F, [bp[0], bp[2]], [0, bp[1]]);
  return mmul(F, liftL(F, M), kap);
}
// P6 (a,b in B, gamma!=0) -> coll: (a -> e1, b -> e1 + t p0); nc: (a -> e1, b -> e1+e2+t p0)
function constructP6(F, a, b, cls) {
  const kap = kapSendAtoE1(F, a);
  const bp = mvec(F, kap, b); // (x'0, s', x'2, gamma'), gamma' != 0
  if (cls.coll) return kap; // x' = 0
  const M = sl2Send(F, [bp[0], bp[2]], [0, bp[1]]);
  return mmul(F, liftL(F, M), kap);
}

// ---------- per-q check ----------
function checkQ(q, log) {
  const F = new GF(q);
  const r = mulberry32(0x4949 * q + q);
  let bad = 0;
  const fabad = F.axioms();
  log(`q=${q}${F.k > 1 ? ' (char ' + F.p + '^' + F.k + ')' : ' (char ' + q + ')'}`);
  if (fabad) { log(`  FIELD AXIOM FAILS ${fabad}`); return 1; }
  log('  field axioms (assoc/distrib/neg/inv, all triples): OK');

  // ---- 1. K ----
  const Kset = new Map();
  for (let c0 = 0; c0 < q; c0++) for (let c2 = 0; c2 < q; c2++) for (let x3 = 0; x3 < q; x3++) Kset.set(mkey(kappa(F, c0, c2, x3)), [c0, c2, x3]);
  log(`  |K| = ${Kset.size} (expect q^3=${q*q*q})`);
  if (Kset.size !== q*q*q) bad++;
  // closure via group law (all pairs for q<=5, else samples)
  let clbad = 0;
  const allP = [...Kset.keys()];
  const pairCheck = (p, pp) => {
    const lhs = mmul(F, kappa(F, ...p), kappa(F, ...pp));
    const x3 = F.add(F.add(p[2], pp[2]), F.sub(F.m(p[1], pp[0]), F.m(p[0], pp[1])));
    const rhs = kappa(F, F.add(p[0], pp[0]), F.add(p[1], pp[1]), x3);
    if (!meq(lhs, rhs)) clbad++;
  };
  if (q <= 5) { for (const p of Kset.values()) for (const pp of Kset.values()) pairCheck(p, pp); }
  else { for (let i = 0; i < 200; i++) pairCheck([Math.floor(r()*q), Math.floor(r()*q), Math.floor(r()*q)], [Math.floor(r()*q), Math.floor(r()*q), Math.floor(r()*q)]); }
  log(`  K group law kappa(p)kappa(p')=kappa(p+p'',x3+c2c0'-c0c2'): ${clbad === 0 ? 'OK' : clbad + ' FAILS'}`);
  bad += clbad;
  // symplectic + fixes p0 (all q^3)
  let sbad = 0;
  // (recompute matrices; Kset stores params)
  for (const p of Kset.values()) {
    const M = kappa(F, ...p);
    if (!isSymplectic(F, M)) sbad++;
    const pi = mvec(F, M, P0); if (!meq(pi, P0)) sbad++;
    // acts trivially on X-plane
    const e0i = mvec(F, M, E0), e2i = mvec(F, M, E2);
    if (e0i[0] !== 1 || e0i[2] !== 0 || e2i[0] !== 0 || e2i[2] !== 1) sbad++;
  }
  log(`  K symplectic, fixes p0, trivial on X: ${sbad === 0 ? 'OK' : sbad + ' FAILS'}`);
  bad += sbad;

  // ---- 2. sigma_w = kappa(w2,-w0,1) for all w in X ----
  sbad = 0;
  for (let w0 = 0; w0 < q; w0++) for (let w2 = 0; w2 < q; w2++) {
    const S = sigmaW(F, w0, w2);
    const Kexp = kappa(F, w2, F.neg[w0], 1);
    if (!meq(S, Kexp)) sbad++;
    if (!isSymplectic(F, S)) sbad++;
  }
  log(`  sigma_w = kappa(w2,-w0,1): ${sbad === 0 ? 'OK' : sbad + ' FAILS'}`);
  bad += sbad;

  // ---- 3. L: full lift of SL(2,q) ----
  const Lset = new Map();
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    if (det2(F, [[a, b], [c, d]]) !== 1) continue;
    const l = liftL(F, [[a, b], [c, d]]);
    Lset.set(mkey(l), l);
  }
  const expL = q * (q * q - 1);
  log(`  |L| = ${Lset.size} (expect q(q^2-1)=${expL})`);
  if (Lset.size !== expL) bad++;
  let lbad = 0;
  for (const M of Lset.values()) {
    const e1i = mvec(F, M, E1), p0i = mvec(F, M, P0);
    if (!meq(e1i, E1) || !meq(p0i, P0)) lbad++;
    if (!isSymplectic(F, M)) lbad++;
  }
  if (lbad) { bad++; log(`  L-FAIL ${lbad}`); }

  // ---- 4. conjugation formula l_M kappa l_M^{-1} = kappa(M^{-T}(c0,c2), x3) ----
  let cbad = 0;
  for (let i = 0; i < 100; i++) {
    const p = [Math.floor(r() * q), Math.floor(r() * q), Math.floor(r() * q)];
    const x = [randNonzero(F, r), randNonzero(F, r)], y = [randNonzero(F, r), randNonzero(F, r)];
    const M = sl2Send(F, x, y);
    const l = liftL(F, M);
    const lhs = mmul(F, mmul(F, l, kappa(F, ...p)), minv(F, l));
    if (!inKform(F, lhs)) { cbad++; continue; }
    const a = M[0][0], b = M[0][1], c = M[1][0], d = M[1][1];
    const Mt = [[d, F.neg[c]], [F.neg[b], a]]; // (M^{-1})^T for det=1
    const c0p = F.add(F.m(Mt[0][0], p[0]), F.m(Mt[0][1], p[1]));
    const c2p = F.add(F.m(Mt[1][0], p[0]), F.m(Mt[1][1], p[1]));
    const rhs = kappa(F, c0p, c2p, p[2]);
    if (!meq(lhs, rhs)) cbad++;
  }
  log(`  conj formula l kappa l^-1 = kappa(M^{-T}lin, x3): ${cbad === 0 ? 'OK' : cbad + ' FAILS'}`);
  bad += cbad;

  // ---- 5. K cap L = 1 ----
  let kl = 0;
  for (const Mk of Lset.keys()) { const M = Lset.get(Mk); if (inKform(F, M)) kl++; }
  log(`  |K cap L| = ${kl} (expect 1)`);
  if (kl !== 1) bad++;

  // ---- 6a. N BFS from ALL transvections tau_u, u in H, q<=5 ----
  if (q <= 5) {
    const gens = [];
    for (let a0 = 0; a0 < q; a0++) for (let a2 = 0; a2 < q; a2++) for (let a3 = 0; a3 < q; a3++)
      gens.push(tau(F, [a0, 0, a2, a3]));
    const Nset = bfsGroup(F, gens);
    const expN = Math.pow(q, 4) * (q * q - 1);
    log(`  |N| (BFS, all q^3 transvection gens) = ${Nset.size} (expect q^4(q^2-1)=${expN})`);
    if (Nset.size !== expN) bad++;
    let nbad = 0;
    for (const M of Nset.values()) { const pi = mvec(F, M, P0); if (!meq(pi, P0)) nbad++; }
    if (nbad) { bad++; log(`  N-FAIL p0 fix ${nbad}`); }
    let mbad = 0;
    for (let c0 = 0; c0 < q; c0++) for (let c2 = 0; c2 < q; c2++) for (let x3 = 0; x3 < q; x3++)
      if (!Nset.has(mkey(kappa(F, c0, c2, x3)))) mbad++;
    for (const Mk of Lset.keys()) { if (!Nset.has(Mk)) mbad++; }
    log(`  K and L subsets of N: ${mbad === 0 ? 'OK' : mbad + ' FAILS'}`);
    bad += mbad;
  }

  // ---- 6b. elementary lifts are tau-words (ALL a in F_q): proves L <= N for every q ----
  // tau_{(0,0,u,0)} = lift E21(u^2); tau_{(t,0,0,0)} = lift E12(-t^2).  [verified numerically]
  // E12(a): p odd, t1=(a-1)/2, t2=(a+1)/2: tau_{(t1,0,0,0)} tau_{(t2,0,0,0)}^-1 (x-y = t2^2-t1^2 = a);
  //          p = 2: tau_{(s,0,0,0)}, s^2 = a.
  // E21(a): p odd: tau_{(0,0,u,0)} tau_{(0,0,v,0)}^-1, u=(a+1)/2, v=(a-1)/2 (u^2-v^2=a);
  //          p = 2: tau_{(0,0,s,0)}, s^2 = a.
  {
    let ebad = 0, sq = new Map();
    if (F.p === 2) { for (let x = 0; x < q; x++) sq.set(F.m(x, x), x); }
    const half = F.p === 2 ? 0 : F.div(1, F.add(1, 1));
    for (let a = 0; a < q; a++) {
      let w, w2;
      if (F.p === 2) {
        const s = sq.get(a); if (s === undefined) { ebad++; continue; }
        w = tau(F, [s, 0, 0, 0]);
        w2 = tau(F, [0, 0, s, 0]);
      } else {
        const t1 = F.m(F.sub(a, 1), half), t2 = F.m(F.add(a, 1), half);
        w = mmul(F, tau(F, [t1, 0, 0, 0]), minv(F, tau(F, [t2, 0, 0, 0])));
        const u = F.m(F.add(a, 1), half), v = F.m(F.sub(a, 1), half);
        w2 = mmul(F, tau(F, [0, 0, u, 0]), minv(F, tau(F, [0, 0, v, 0])));
      }
      if (!meq(w, liftL(F, [[1, a], [0, 1]]))) ebad++;
      if (!meq(w2, liftL(F, [[1, 0], [a, 1]]))) ebad++;
    }
    log(`  elementary lift words E12(a),E21(b) as tau-words (all a,b): ${ebad === 0 ? 'OK' : ebad + ' FAILS'}`);
    bad += ebad;
  }

  // ---- 6c. semidirect closure KL (samples): (k1 l1)(k2 l2) = k' (l1 l2), k' in K ----
  {
    let sb2 = 0;
    const Larr = [...Lset.values()];
    for (let i = 0; i < 100; i++) {
      const k1 = kappa(F, Math.floor(r() * q), Math.floor(r() * q), Math.floor(r() * q));
      const k2 = kappa(F, Math.floor(r() * q), Math.floor(r() * q), Math.floor(r() * q));
      const l1 = Larr[Math.floor(r() * Larr.length)], l2 = Larr[Math.floor(r() * Larr.length)];
      const g = mmul(F, mmul(F, k1, l1), mmul(F, k2, l2));
      const l12 = mmul(F, l1, l2);
      const k = mmul(F, g, minv(F, l12));
      if (!inKform(F, k) || !meq(mmul(F, k, l12), g)) sb2++;
      if (!isSymplectic(F, g)) sb2++;
    }
    log(`  KL semidirect closure (samples): ${sb2 === 0 ? 'OK' : sb2 + ' FAILS'}`);
    bad += sb2;
  }

  // ---- 6d. every tau_u (u in H) is symplectic and fixes p0 (ALL u) ----
  {
    let tb = 0;
    for (let a0 = 0; a0 < q; a0++) for (let a2 = 0; a2 < q; a2++) for (let a3 = 0; a3 < q; a3++) {
      const T = tau(F, [a0, 0, a2, a3]);
      if (!isSymplectic(F, T)) tb++;
      const pi = mvec(F, T, P0); if (!meq(pi, P0)) tb++;
    }
    log(`  all tau_u (u in H) symplectic, fix p0: ${tb === 0 ? 'OK' : tb + ' FAILS'}`);
    bad += tb;
  }

  // ---- 7. explicit word recipes for kappa (K <= N words) ----
  // R1: kappa(c0,c2,0) = sigma_{(-c2,c0)} * tau_p0^{-1}
  // R2odd: kappa(0,0,x3) = [sigma_{(0,1)}, sigma_{(-t,0)}], t = x3/z1 (z1 calibrated numerically)
  // R2even: kappa(0,0,x3) = sigma_{(0,1)} sigma_{(t,0)} sigma_{(t,1)}, t = x3+1
  // R3: kappa(c0,c2,x3) = R1 * R2
  {
    let wbad = 0;
    const tauP0 = tau(F, P0);
    const z1of = () => {
      const A1 = sigmaW(F, 0, 1), B1m = sigmaW(F, F.neg[1], 0);
      const C1 = mmul(F, mmul(F, A1, B1m), mmul(F, minv(F, A1), minv(F, B1m)));
      return kappaParams(F, C1)[2];
    };
    let z1 = null;
    for (let i = 0; i < 100; i++) {
      const c0 = Math.floor(r() * q), c2 = Math.floor(r() * q), x3 = Math.floor(r() * q);
      const R1 = mmul(F, sigmaW(F, F.neg[c2], c0), minv(F, tauP0));
      if (!meq(R1, kappa(F, c0, c2, 0))) wbad++;
      let R2;
      if (F.p === 2) {
        const t = F.add(x3, 1);
        R2 = mmul(F, mmul(F, sigmaW(F, 0, 1), sigmaW(F, t, 0)), sigmaW(F, t, 1));
      } else {
        if (z1 === null) { z1 = z1of(); if (z1 === 0) { log('  R2 z1=0 ERROR'); wbad++; break; } }
        const t = x3 === 0 ? 0 : F.div(x3, z1);
        const A = sigmaW(F, 0, 1), Bm = sigmaW(F, F.neg[t], 0);
        R2 = mmul(F, mmul(F, A, Bm), mmul(F, minv(F, A), minv(F, Bm)));
      }
      if (!meq(R2, kappa(F, 0, 0, x3))) wbad++;
      const R3 = mmul(F, R1, R2);
      if (!meq(R3, kappa(F, c0, c2, x3))) wbad++;
    }
    log(`  kappa word recipes R1/R2/R3: ${wbad === 0 ? 'OK' : wbad + ' FAILS'}`);
    bad += wbad;
  }

  // ---- 8. key classification census ----
  const pts = allPoints(F);
  const p0k = canonKey(F, P0);
  const aff = pts.filter(v => canonKey(F, v) !== p0k);
  const keyCount = new Map();
  const nAff = aff.length;
  const expAff = q*q*q + q*q + q;
  const fullCensus = q <= 13;
  const nPairs = fullCensus ? nAff * (nAff - 1) / 2 : null;
  if (nAff !== expAff) bad++;
  const censusPair = (a, b) => {
    const cls = classifyPair(F, a, b);
    let key = cls.pattern;
    if (cls.pattern === 'P6') key += ':' + (cls.coll ? 'c' : 'n') + ':' + tclassKey(F, cls.t);
    return key;
  };
  if (fullCensus) {
    for (let i = 0; i < nAff; i++) for (let j = i + 1; j < nAff; j++)
      keyCount.set(censusPair(aff[i], aff[j]), (keyCount.get(censusPair(aff[i], aff[j])) || 0) + 1);
    const expPairs = expAff * (expAff - 1) / 2;
    const got = [...keyCount.values()].reduce((s, v) => s + v, 0);
    if (got !== expPairs) bad++;
    log(`  #keys = ${keyCount.size} (expect ${q % 2 === 1 ? q + 4 : 2*q + 3}), total pairs ${got} (expect C(q^3+q^2+q,2)=${expPairs})`);
    if (keyCount.size !== (q % 2 === 1 ? q + 4 : 2*q + 3)) bad++;
    // key sizes vs closed forms
    const cf = { P1: q*q*q*(q+1), P2: q*q*q*(q+1)/2, P3: q*(q*q-1)/2, P4: q*q*q*(q*q-1), P5: q*q*q*(q*q-1)/2 };
    let cfbad = 0;
    for (const [k, v] of keyCount) {
      const pat = k.split(':')[0];
      let exp;
      if (pat === 'P6') {
        const coll = k.split(':')[1] === 'c';
        exp = coll ? (q % 2 === 1 ? q*q*q : q*q*q/2) : (q % 2 === 1 ? q*q*q*(q*q-1) : q*q*q*(q*q-1)/2);
      } else exp = cf[pat];
      if (v !== exp) { cfbad++; log(`  key-size FAIL ${k}: ${v} != ${exp}`); }
    }
    log(`  key sizes vs closed forms: ${cfbad === 0 ? 'OK' : cfbad + ' FAILS'}`);
    bad += cfbad;
  } else {
    // sampled census: collect keys
    const seen = new Set();
    for (let it = 0; it < 400000 && seen.size < (q % 2 === 1 ? q + 4 : 2*q + 3); it++) {
      const i = Math.floor(r() * nAff), j = Math.floor(r() * nAff);
      if (i === j) continue;
      seen.add(censusPair(aff[i], aff[j]));
    }
    log(`  #keys found by sampling (full census skipped for q>=16): ${seen.size} (expect ${q % 2 === 1 ? q + 4 : 2*q + 3})`);
    if (seen.size !== (q % 2 === 1 ? q + 4 : 2*q + 3)) bad++;
  }

  // ---- 9. constructions ----
  const targetCheck = (F, g, a, b, cls) => {
    if (!isSymplectic(F, g)) return false;
    const gi = mvec(F, g, P0); if (!meq(gi, P0)) return false;
    const ai = mvec(F, g, a), bi = mvec(F, g, b);
    const e1pe0 = [1, 1, 0, 0], e1pe2 = [0, 1, 1, 0];
    switch (cls.pattern) {
      case 'P1': return (propEq(F, ai, E2) && propEq(F, bi, E1)) || (propEq(F, ai, E1) && propEq(F, bi, E2));
      case 'P2': return propEq(F, ai, E2) && propEq(F, bi, E0);
      case 'P3': return propEq(F, ai, E2) && propEq(F, bi, [0,0,1,1]);
      case 'P4': return (propEq(F, ai, E2) && propEq(F, bi, e1pe0)) || (propEq(F, ai, e1pe0) && propEq(F, bi, E2));
      case 'P5': return (propEq(F, ai, E1) && propEq(F, bi, e1pe2)) || (propEq(F, ai, e1pe2) && propEq(F, bi, E1));
      case 'P6': {
        if (cls.coll) return propEq(F, ai, E1) && propEq(F, bi, [0, 1, 0, cls.t]);
        return propEq(F, ai, E1) && propEq(F, bi, [0, 1, 1, cls.t]);
      }
    }
    return false;
  };
  const construct = (F, a, b, cls) => {
    switch (cls.pattern) {
      case 'P1': return constructP1(F, a, b);
      case 'P2': return constructP2(F, a, b);
      case 'P3': return constructP3(F, a, b);
      case 'P4': return constructP4(F, a, b);
      case 'P5': return constructP5(F, a, b);
      case 'P6': return constructP6(F, a, b, cls);
    }
  };
  let cok = 0, ctot = 0;
  const verifyPair = (a, b) => {
    const cls = classifyPair(F, a, b);
    ctot++;
    let g = construct(F, a, b, cls);
    if (!targetCheck(F, g, a, b, cls)) {
      // retry swapped (P1/P4 swap internally; others may benefit from explicit swap)
      const cls2 = classifyPair(F, b, a);
      g = construct(F, b, a, cls2);
      if (!targetCheck(F, g, b, a, cls2)) cok++;
    }
  };
  if (q <= 9) {
    for (let i = 0; i < nAff; i++) for (let j = i + 1; j < nAff; j++) verifyPair(aff[i], aff[j]);
    log(`  constructions (all unordered pairs, both orders on retry): ${ctot - cok}/${ctot} OK`);
  } else {
    // sample 300 pairs per key, both orders
    const per = new Map();
    const expKeys = q % 2 === 1 ? q + 4 : 2*q + 3;
    let tries = 0;
    while (tries < 6000000) {
      let done = true;
      for (const v of per.values()) if (v.length < 300) { done = false; break; }
      if (done && per.size >= expKeys) break;
      tries++;
      const i = Math.floor(r() * nAff), j = Math.floor(r() * nAff);
      if (i === j) continue;
      const key = censusPair(aff[i], aff[j]);
      if (!per.has(key)) per.set(key, []);
      const lst = per.get(key);
      if (lst.length < 300) { lst.push([aff[i], aff[j]]); verifyPair(aff[i], aff[j]); }
      else { per.get(key).push(null); per.get(key).pop(); } // no-op
    }
    log(`  constructions (300 sampled pairs/key, both orders): ${ctot - cok}/${ctot} OK over ${per.size} keys (${tries} tries)`);
    if (per.size !== expKeys) bad++;
  }
  bad += cok;

  return bad;
}

// ---------- main ----------
function main() {
  const args = process.argv.slice(2).map(Number);
  const qs = args.length ? args : [2, 3, 5, 7];
  const t0 = Date.now();
  let allbad = 0;
  const summaries = [];
  for (const q of qs) {
    const lines = [];
    const bad = checkQ(q, s => lines.push(s));
    const text = lines.join('\n') + `\n  => ${bad === 0 ? 'ALL OK' : bad + ' FAILURES'} (${((Date.now() - t0) / 1000).toFixed(1)}s)\n`;
    console.log(text);
    try { fs.mkdirSync('outputs', { recursive: true }); } catch (e) {}
    fs.writeFileSync(`outputs/w49_q${q}.txt`, text);
    summaries.push(`q=${q}: ${bad === 0 ? 'PASS' : 'FAIL(' + bad + ')'}`);
    allbad += bad;
  }
  console.log('SUMMARY\n' + summaries.join('\n'));
  process.exit(allbad === 0 ? 0 : 1);
}
main();
