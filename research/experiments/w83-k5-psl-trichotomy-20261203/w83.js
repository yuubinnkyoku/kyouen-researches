#!/usr/bin/env node
'use strict';
// w83: k=5 PSL split trichotomy (Theorem W) verifier.
//
// Theorem W (derived from K1545 type table + K1543/K1545 split rules):
//   q even: PSL=PGL, G_split=0.
//   q = 1 mod 8: G_split(5,q) = N5^PGL(q)          (every PGL orbit splits)
//   q = 5 mod 8: G_split(5,q) = N5^PGL(q) - 1      (exactly one non-splitting
//                orbit: the C4 pentad if char!=5, the F20 pentad if char 5)
//   q = 3 mod 4: G_split(5,q) = N5^PGL(q) - (q-3)/4
//                (non-splitting = all C2/S3/D5 orbits; T1 alone splits)
// Independent cross-check: K1541/K1542 Burnside closed forms give
// G_split = N^PSL - N^PGL; levelA asserts identity for all prime powers <= QMAX.
// census: full orbit census + direct PSL-orbit BFS split check (odd q <= 49).
// witness: constructed typed pentads, full stabilizer scan (53 <= odd q <= 128).
//
// Modes: node w83.js levelA [QMAX] | census | witness

const fs = require('fs');
const path = require('path');

// ---------------- number theory ----------------
function isPrime(n) {
  if (n < 2) return false;
  if (n % 2 === 0) return n === 2;
  for (let d = 3; d * d <= n; d += 2) if (n % d === 0) return false;
  return true;
}
function factorize(n) {
  const f = []; let m = n;
  for (let d = 2; d * d <= m; d++) while (m % d === 0) { f.push(d); m /= d; }
  if (m > 1) f.push(m);
  return f;
}
function eulerPhi(n) {
  let r = n;
  for (const p of new Set(factorize(n))) r = r / p * (p - 1);
  return r;
}
function divisorsOf(n) {
  const out = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { out.push(d); if (d * d !== n) out.push(n / d); }
  return out.sort((a, b) => a - b);
}
function primePowersUpTo(Q) {
  const out = [];
  for (let p = 2; p <= Q; p++) if (isPrime(p)) for (let v = p; v <= Q; v *= p) out.push(v);
  return out.sort((a, b) => a - b);
}
function binomBig(n, k) {
  if (k < 0 || n < 0 || k > n) return 0n;
  if (k > n - k) k = n - k;
  let r = 1n;
  for (let i = 0; i < k; i++) r = r * BigInt(n - i) / BigInt(i + 1);
  return r;
}

// ---------------- K1541/K1542 closed forms (faithful transcription) -----------
function fUnip(k, q, p) {
  let s = 0n;
  for (let i = 0; i <= 1; i++) { const m = k - i; if (m >= 0 && m % p === 0) s += binomBig(q / p, m / p); }
  return s;
}
function fSplitD(d, k, q) {
  let s = 0n;
  for (let i = 0; i <= 2; i++) { const m = k - i; if (m >= 0 && m % d === 0) s += BigInt([1, 2, 1][i]) * binomBig((q - 1) / d, m / d); }
  return s;
}
function fNonD(d, k, q) {
  if (k % d !== 0) return 0n;
  return binomBig((q + 1) / d, k / d);
}
function NPGLbig(q, k) {
  const p = factorize(q)[0];
  let num = binomBig(q + 1, k) + BigInt(q * q - 1) * fUnip(k, q, p);
  for (const d of divisorsOf(q - 1)) if (d >= 3)
    num += BigInt(q * (q + 1)) * BigInt(eulerPhi(d)) * fSplitD(d, k, q) / 2n;
  if (q % 2 === 1) num += BigInt(q * (q + 1) / 2) * fSplitD(2, k, q);
  for (const d of divisorsOf(q + 1)) if (d >= 3)
    num += BigInt(q * (q - 1)) * BigInt(eulerPhi(d)) * fNonD(d, k, q) / 2n;
  if (q % 2 === 1) num += BigInt(q * (q - 1) / 2) * fNonD(2, k, q);
  const den = BigInt(q * (q * q - 1));
  if (num % den !== 0n) throw new Error('NPGL non-integral q=' + q + ' k=' + k);
  return num / den;
}
function NPSLbig(q, k) {
  if (q % 2 === 0) return NPGLbig(q, k);
  const p = factorize(q)[0];
  let num = binomBig(q + 1, k) + BigInt(q * q - 1) * fUnip(k, q, p);
  for (const d of divisorsOf((q - 1) / 2)) if (d >= 3)
    num += BigInt(q * (q + 1)) * BigInt(eulerPhi(d)) * fSplitD(d, k, q) / 2n;
  if (q % 4 === 1) num += BigInt(q * (q + 1) / 2) * fSplitD(2, k, q);
  for (const d of divisorsOf((q + 1) / 2)) if (d >= 3)
    num += BigInt(q * (q - 1)) * BigInt(eulerPhi(d)) * fNonD(d, k, q) / 2n;
  if (q % 4 === 3) num += BigInt(q * (q - 1) / 2) * fNonD(2, k, q);
  const den = BigInt(q * (q * q - 1) / 2);
  if (num % den !== 0n) throw new Error('NPSL non-integral q=' + q + ' k=' + k);
  return num / den;
}

// ---------------- Theorem W + K1545 Theorem-E type counts ----------------
function gsplitTrichotomy(q, NPGL) {
  if (q % 2 === 0) return 0n;
  const m = q % 8;
  if (m === 1) return NPGL;
  if (m === 5) return NPGL - 1n;
  if (q % 4 === 3) {
    if ((q - 3) % 4 !== 0) throw new Error('bad branch q=' + q);
    return NPGL - BigInt((q - 3) / 4);
  }
  throw new Error('unreachable q=' + q);
}
function typeCounts(q, NPGL) {
  const char5 = q % 5 === 0 ? 1n : 0n;
  const S3 = (q - 1) % 3 === 0 ? 1n : 0n;
  const D5 = ((q - 1) % 5 === 0 ? 1n : 0n) + ((q + 1) % 5 === 0 ? 1n : 0n);
  const F20 = char5;
  const C4 = ((q - 1) % 4 === 0 && q % 5 !== 0) ? 1n : 0n;
  if ((q - 3) % 2 !== 0) throw new Error('half q=' + q);
  const C2x2 = BigInt((q - 3) / 2) - 2n * S3 - 2n * D5 - char5 - C4;
  if (C2x2 % 2n !== 0n) throw new Error('C2 non-integral q=' + q);
  const C2 = C2x2 / 2n;
  const T1x2 = 2n * NPGL - BigInt((q - 3) / 2) - char5 - C4;
  if (T1x2 % 2n !== 0n) throw new Error('T1 non-integral q=' + q);
  const T1 = T1x2 / 2n;
  for (const [nm, v] of [['T1', T1], ['C2', C2], ['C4', C4], ['S3', S3], ['D5', D5], ['F20', F20]])
    if (v < 0n) throw new Error('negative count ' + nm + ' q=' + q);
  if (T1 + C2 + C4 + S3 + D5 + F20 !== NPGL) throw new Error('type sum mismatch q=' + q);
  return { T1, C2, C4, S3, D5, F20 };
}
function gsplitTypeSum(q, NPGL) {
  const t = typeCounts(q, NPGL);
  const e4 = q % 4 === 1 ? 1n : 0n, e8 = q % 8 === 1 ? 1n : 0n;
  return t.T1 + e4 * (t.C2 + t.S3 + t.D5) + e8 * (t.C4 + t.F20);
}

// ---------------- GF(q) ----------------
function makeGF(q) {
  let p = q, n = 1;
  outer: for (let pp = 2; pp * pp <= q; pp++) {
    if (!isPrime(pp) || q % pp !== 0) continue;
    let t = q, e = 0;
    while (t % pp === 0) { t /= pp; e++; }
    if (t === 1) { p = pp; n = e; break outer; }
  }
  const INF = q;
  let add, mul, neg, ALOG, LOG, SQ;
  const modPowInt = (b, e, m) => { let r = 1; b %= m; while (e) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; };
  if (n === 1) {
    add = (a, b) => (a + b) % p;
    mul = (a, b) => (a * b) % p;
    neg = a => (p - a) % p;
    let g = 1;
    if (p > 2) {
      const fac = [...new Set(factorize(p - 1))];
      for (let c = 2; c < p; c++) if (fac.every(d => modPowInt(c, (p - 1) / d, p) !== 1)) { g = c; break; }
    }
    ALOG = new Int32Array(p - 1); ALOG[0] = 1;
    for (let i = 1; i < p - 1; i++) ALOG[i] = ALOG[i - 1] * g % p;
    LOG = new Int32Array(p).fill(-1);
    for (let i = 0; i < p - 1; i++) LOG[ALOG[i]] = i;
    SQ = new Uint8Array(p); SQ[0] = 1;
    for (let i = 0; i < p - 1; i += 2) SQ[ALOG[i]] = 1;
  } else {
    const toDigits = v => { const r = new Array(n).fill(0); let t = v; for (let i = 0; i < n; i++) { r[i] = t % p; t = Math.floor(t / p); } return r; };
    const toInt = d => { let v = 0; for (let i = n - 1; i >= 0; i--) v = v * p + d[i]; return v; };
    let irr = null;
    const evalPoly = (c, x) => {
      let v = 1;
      for (let i = 0; i < n; i++) v = v * x % p; // v = x^n
      let px = 1;
      for (let i = 0; i < n; i++) { v += c[i] * px % p; px = px * x % p; }
      return v % p;
    };
    const dividesQuad = (c, q2) => {
      let a0 = 1, a1 = 0; const seq = [[1, 0]];
      for (let k = 1; k <= n; k++) {
        const u = a0, v = a1;
        a0 = ((-v * q2[0]) % p + p) % p; a1 = ((u - v * q2[1]) % p + p) % p;
        seq.push([a0, a1]);
      }
      let r0 = seq[n][0] % p, r1 = seq[n][1] % p;
      for (let i = 0; i < n; i++) { r0 = (r0 + c[i] * seq[i][0]) % p; r1 = (r1 + c[i] * seq[i][1]) % p; }
      return r0 === 0 && r1 === 0;
    };
    search: for (let v = 0; v < Math.pow(p, n); v++) {
      const c = toDigits(v);
      let bad = false;
      for (let x = 0; x < p; x++) if (evalPoly(c, x) === 0) { bad = true; break; }
      if (bad) continue;
      if (n === 4) {
        for (let q0 = 0; q0 < p && !bad; q0++) for (let q1 = 0; q1 < p; q1++) {
          let red = false;
          for (let x = 0; x < p; x++) if ((x * x + q1 * x + q0) % p === 0) { red = true; break; }
          if (red) continue;
          if (dividesQuad(c, [q0, q1, 1])) { bad = true; break; }
        }
        if (bad) continue;
      }
      irr = c; break search;
    }
    if (!irr) throw new Error('no irreducible poly q=' + q);
    const pmulmod = (a, b) => {
      const r = new Array(2 * n - 1).fill(0);
      for (let i = 0; i < n; i++) { if (!a[i]) continue; for (let j = 0; j < n; j++) r[i + j] = (r[i + j] + a[i] * b[j]) % p; }
      for (let d = 2 * n - 2; d >= n; d--) {
        const cc = r[d]; if (!cc) continue; r[d] = 0;
        for (let i = 0; i < n; i++) r[d - n + i] = (r[d - n + i] - cc * irr[i] % p + p) % p;
      }
      return r;
    };
    add = (a, b) => { const A = toDigits(a), B = toDigits(b); const R = new Array(n); for (let i = 0; i < n; i++) R[i] = (A[i] + B[i]) % p; return toInt(R); };
    mul = (a, b) => toInt(pmulmod(toDigits(a), toDigits(b)));
    neg = a => { const A = toDigits(a); const R = new Array(n); for (let i = 0; i < n; i++) R[i] = (p - A[i]) % p; return toInt(R); };
    const order = q - 1, fac = [...new Set(factorize(order))];
    let g = -1;
    for (let c = 2; c < q; c++) {
      let ok = true;
      for (const d of fac) { let r = 1, b = c, e = order / d; while (e) { if (e & 1) r = mul(r, b); b = mul(b, b); e >>= 1; } if (r === 1) { ok = false; break; } }
      if (ok) { g = c; break; }
    }
    if (g < 0) throw new Error('no primitive q=' + q);
    ALOG = new Int32Array(order); ALOG[0] = 1;
    for (let i = 1; i < order; i++) ALOG[i] = mul(ALOG[i - 1], g);
    LOG = new Int32Array(q).fill(-1);
    for (let i = 0; i < order; i++) LOG[ALOG[i]] = i;
    SQ = new Uint8Array(q); SQ[0] = 1;
    for (let i = 0; i < order; i += 2) SQ[ALOG[i]] = 1;
  }
  const inv = v => { if (v === 0) throw new Error('inv0'); return ALOG[(q - 1 - LOG[v]) % (q - 1)]; };
  const div = (u, v) => u === 0 ? 0 : ALOG[(LOG[u] + q - 1 - LOG[v]) % (q - 1)];
  return { q, p, n, INF, add, mul, neg, inv, div, ALOG, LOG, SQ };
}

// ---------------- PGL(2,q) action ----------------
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function makeAction(GF) {
  const q = GF.q, N = q + 1, INF = GF.INF;
  const Gorder = q * (q * q - 1);
  function applyM(a, b, c, d, x) {
    if (x === INF) return c === 0 ? INF : GF.div(a, c);
    const den = GF.add(GF.mul(c, x), d);
    if (den === 0) return INF;
    return GF.div(GF.add(GF.mul(a, x), b), den);
  }
  function permOf(a, b, c, d) {
    const P = new Int32Array(N);
    for (let x = 0; x < N; x++) P[x] = applyM(a, b, c, d, x);
    return P;
  }
  function orderOfPerm(P) {
    const seen = new Uint8Array(N); let lcm = 1;
    for (let x = 0; x < N; x++) {
      if (seen[x]) continue;
      let len = 0, y = x;
      while (!seen[y]) { seen[y] = 1; y = P[y]; len++; }
      lcm = lcm * len / gcd(lcm, len);
    }
    return lcm;
  }
  function fpCount(P) { let f = 0; for (let x = 0; x < N; x++) if (P[x] === x) f++; return f; }
  const nm1 = GF.neg(1);
  const gprim = GF.ALOG.length > 1 ? GF.ALOG[1] : 1; // primitive element (q>2)
  const gsq = GF.mul(gprim, gprim);                  // generator of squares
  const gensPgl = [[1, 1, 0, 1], [0, 1, 1, 0], [gprim, 0, 0, 1]]; // x+1, 1/x, g x
  // PSL(2,q) = B' ⊔ B'SB' with B' = U ⋊ T_sq (Bruhat), so it is generated by
  // x+1 (with D(g^2)-conjugates spanning all translations additively),
  // D(g^2) (square-diagonal torus) and S = -1/x. det(x->g^2 x)=g^2 is a square.
  const gensPsl = [[1, 1, 0, 1], [gsq, 0, 0, 1], [0, nm1, 1, 0]];
  function* elements() {
    for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) yield [1, b, c, d];
    for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) yield [0, 1, c, d];
    for (let d = 0; d < q; d++) yield [0, 0, 1, d];
    yield [0, 0, 0, 1];
  }
  const det = (a, b, c, d) => GF.add(GF.mul(a, d), GF.neg(GF.mul(b, c)));
  return { q, N, INF, Gorder, applyM, permOf, orderOfPerm, fpCount, gensPgl, gensPsl, elements, det };
}

// ---------------- combinadic ranking for 5-subsets ----------------
function makeRank(N) {
  const K = 5, C = [];
  for (let i = 0; i <= N; i++) {
    C.push(new Array(K + 1).fill(0)); C[i][0] = 1;
    for (let j = 1; j <= Math.min(i, K); j++) C[i][j] = C[i - 1][j - 1] + C[i - 1][j];
  }
  const total = C[N][K];
  function rank(s) { let r = 0; for (let i = 0; i < K; i++) r += C[s[i]][i + 1]; return r; }
  function unrank(r) {
    const s = new Array(K);
    for (let i = K; i >= 1; i--) {
      let x = i - 1;
      while (C[x + 1][i] <= r) x++;
      s[i - 1] = x; r -= C[x][i];
    }
    return s;
  }
  return { rank, unrank, total };
}
function insSort5(a) {
  for (let i = 1; i < 5; i++) { const v = a[i]; let j = i - 1; while (j >= 0 && a[j] > v) { a[j + 1] = a[j]; j--; } a[j + 1] = v; }
}

// ---------------- Level A ----------------
function levelA(QMAX) {
  const bodies = primePowersUpTo(QMAX);
  let checked = 0, oddChecked = 0;
  const table = [];
  const t0 = Date.now();
  for (const q of bodies) {
    const NPGL = NPGLbig(q, 5);
    const NPSL = NPSLbig(q, 5);
    const G1 = NPSL - NPGL;
    const G2 = gsplitTrichotomy(q, NPGL);
    if (G1 !== G2) throw new Error('G1!=G2 q=' + q + ' ' + G1 + ' vs ' + G2);
    if (G1 < 0n) throw new Error('negative G q=' + q);
    if (q - 4 >= 0 && NPGLbig(q, q - 4) !== NPGL) throw new Error('complement PGL q=' + q);
    if (q % 2 === 1) {
      if (NPSLbig(q, q - 4) !== NPSL) throw new Error('complement PSL q=' + q);
      const G3 = gsplitTypeSum(q, NPGL);
      if (G3 !== G1) throw new Error('G3!=G1 q=' + q + ' ' + G3 + ' vs ' + G1);
      oddChecked++;
      if (q <= 300 || (q % 8 === 1 && q < 1000)) table.push([q, NPGL.toString(), NPSL.toString(), G1.toString(), q % 8]);
    }
    checked++;
  }
  return { checked, oddChecked, ms: Date.now() - t0, table };
}

// ---------------- Level B: census ----------------
function censusBody(q) {
  const GF = makeGF(q), AC = makeAction(GF);
  const N = AC.N, Gorder = AC.Gorder;
  const RK = makeRank(N);
  const total = RK.total;
  const gp = AC.gensPgl.map(m => AC.permOf(m[0], m[1], m[2], m[3]));
  const gs = AC.gensPsl.map(m => AC.permOf(m[0], m[1], m[2], m[3]));
  // generator sanity: <gensPsl> must be transitive on points and on ordered pairs
  {
    const seen = new Uint8Array(N); const qq = [0]; seen[0] = 1;
    for (let h = 0; h < qq.length; h++) for (const P of gs) { const y = P[qq[h]]; if (!seen[y]) { seen[y] = 1; qq.push(y); } }
    if (qq.length !== N) throw new Error('PSL gens not transitive q=' + q);
    const seenP = new Set(['0,1']); const qp = [[0, 1]];
    for (let h = 0; h < qp.length; h++) for (const P of gs) {
      const pr = P[qp[h][0]] + ',' + P[qp[h][1]];
      if (!seenP.has(pr)) { seenP.add(pr); qp.push([P[qp[h][0]], P[qp[h][1]]]); }
    }
    if (seenP.size !== N * (N - 1)) throw new Error('PSL gens not 2-transitive q=' + q + ' pairs=' + seenP.size);
    // PGL gens transitive
    const seenG = new Uint8Array(N); const qg = [0]; seenG[0] = 1;
    for (let h = 0; h < qg.length; h++) for (const P of gp) { const y = P[qg[h]]; if (!seenG[y]) { seenG[y] = 1; qg.push(y); } }
    if (qg.length !== N) throw new Error('PGL gens not transitive q=' + q);
  }
  const seen = new Uint8Array(total);
  const queue = new Int32Array(total);
  const orbits = [];
  const inS = new Uint8Array(N);
  const tmp = new Int32Array(5);
  for (let start = 0; start < total; start++) {
    if (seen[start]) continue;
    let head = 0, tail = 0;
    queue[tail++] = start; seen[start] = 1;
    let size = 1;
    while (head < tail) {
      const r = queue[head++];
      const s = RK.unrank(r);
      for (const P of gp) {
        for (let i = 0; i < 5; i++) tmp[i] = P[s[i]];
        insSort5(tmp);
        const r2 = RK.rank(tmp);
        if (!seen[r2]) { seen[r2] = 1; queue[tail++] = r2; size++; }
      }
    }
    if (Gorder % size !== 0) throw new Error('orbit size indivisible q=' + q + ' size=' + size);
    const rep = RK.unrank(start);
    for (const x of rep) inS[x] = 1;
    const stabEls = [];
    for (const el of AC.elements()) {
      const [a, b, c, d] = el;
      const det = AC.det(a, b, c, d);
      if (det === 0) continue;
      let ok = true;
      for (let i = 0; i < 5; i++) { const y = AC.applyM(a, b, c, d, rep[i]); if (!inS[y]) { ok = false; break; } }
      if (ok) stabEls.push([a, b, c, d, det]);
    }
    for (const x of rep) inS[x] = 0;
    const stabSize = stabEls.length;
    if (stabSize !== Gorder / size) throw new Error('stab size mismatch q=' + q + ' orbit ' + start + ' count=' + stabSize + ' expect=' + (Gorder / size));
    let stabPSL = 0;
    const orders = new Map();
    let fpBad = 0;
    for (const [a, b, c, d, det] of stabEls) {
      if (GF.SQ[det] === 1) stabPSL++;
      const P = AC.permOf(a, b, c, d);
      const ord = AC.orderOfPerm(P);
      orders.set(ord, (orders.get(ord) || 0) + 1);
      const fp = AC.fpCount(P);
      if (ord > 1 && ord % 2 === 0 && fp !== 2) fpBad++;
      if (ord === 4 && fp !== 2) fpBad++;
    }
    let type = null;
    const has = o => orders.has(o);
    if (stabSize === 1) type = 'T1';
    else if (stabSize === 2 && has(2)) type = 'C2';
    else if (stabSize === 4 && has(4)) type = 'C4';
    else if (stabSize === 6 && has(3) && has(2) && !has(6)) type = 'S3';
    else if (stabSize === 10 && has(5) && has(2) && !has(10)) type = 'D5';
    else if (stabSize === 20 && q % 5 === 0) type = 'F20';
    if (!type) throw new Error('unclassifiable stab q=' + q + ' orbit=' + start + ' size=' + stabSize + ' orders=' + JSON.stringify([...orders]));
    if (fpBad > 0) throw new Error('lemma2p violation q=' + q + ' orbit=' + start);
    const splitByStab = (stabPSL === stabSize);
    const seenP = new Set([start]);
    const q2 = new Int32Array(size); let h2 = 0, t2 = 0;
    q2[t2++] = start;
    while (h2 < t2) {
      const r = q2[h2++];
      const s = RK.unrank(r);
      for (const P of gs) {
        for (let i = 0; i < 5; i++) tmp[i] = P[s[i]];
        insSort5(tmp);
        const r2 = RK.rank(tmp);
        if (!seenP.has(r2)) { seenP.add(r2); q2[t2++] = r2; }
      }
    }
    const sizePSL = seenP.size;
    if (!(sizePSL === size || 2 * sizePSL === size)) throw new Error('PSL orbit anomalous q=' + q + ' orbit=' + start + ' psl=' + sizePSL + ' pgl=' + size);
    const splitByBFS = (2 * sizePSL === size);
    if (splitByBFS !== splitByStab) throw new Error('split disagreement q=' + q + ' orbit=' + start);
    if (sizePSL !== (Gorder / 2) / stabPSL) throw new Error('stabPSL identity q=' + q + ' orbit=' + start + ' psl=' + sizePSL + ' expect=' + ((Gorder / 2) / stabPSL));
    let rule;
    if (type === 'T1') rule = true;
    else if (type === 'C2' || type === 'S3' || type === 'D5') rule = (q % 4 === 1);
    else rule = (q % 8 === 1);
    if (splitByStab !== rule) throw new Error('Theorem-B rule violation q=' + q + ' orbit=' + start + ' type=' + type + ' split=' + splitByStab);
    orbits.push({ size, stabSize, stabPSL, type, split: splitByStab });
  }
  const NPGLc = orbits.length;
  const NPSLc = orbits.reduce((a, o) => a + (o.split ? 2 : 1), 0);
  const Gc = orbits.filter(o => o.split).length;
  const NPGL = NPGLbig(q, 5), NPSL = NPSLbig(q, 5);
  const Gt = gsplitTrichotomy(q, NPGL), Gty = gsplitTypeSum(q, NPGL);
  const tc = typeCounts(q, NPGL);
  const censusTypes = { T1: 0, C2: 0, C4: 0, S3: 0, D5: 0, F20: 0 };
  for (const o of orbits) censusTypes[o.type]++;
  for (const t of ['T1', 'C2', 'C4', 'S3', 'D5', 'F20'])
    if (BigInt(censusTypes[t]) !== tc[t]) throw new Error('type count mismatch q=' + q + ' type=' + t + ' census=' + censusTypes[t] + ' cf=' + tc[t]);
  if (BigInt(NPGLc) !== NPGL) throw new Error('NPGL census mismatch q=' + q + ' census=' + NPGLc + ' cf=' + NPGL);
  if (BigInt(NPSLc) !== NPSL) throw new Error('NPSL census mismatch q=' + q + ' census=' + NPSLc + ' cf=' + NPSL);
  if (BigInt(Gc) !== Gt || BigInt(Gc) !== Gty) throw new Error('Gsplit mismatch q=' + q + ' census=' + Gc + ' tri=' + Gt + ' typesum=' + Gty);
  const splitByType = {};
  for (const o of orbits) { splitByType[o.type] = splitByType[o.type] || [0, 0]; splitByType[o.type][o.split ? 1 : 0]++; }
  return {
    q, NPGL: NPGLc, NPSL: NPSLc, G: Gc,
    branch: q % 2 === 0 ? 'even' : (q % 8 === 1 ? '1mod8' : (q % 8 === 5 ? '5mod8' : '3mod4')),
    types: censusTypes, splitByType,
    orbits: orbits.map(o => ({ size: o.size, stab: o.stabSize, stabPSL: o.stabPSL, type: o.type, split: o.split }))
  };
}

// ---------------- Witness level ----------------
function witnessBody(q, log) {
  const GF = makeGF(q), AC = makeAction(GF);
  const N = AC.N;
  const inS = new Uint8Array(N);
  function stabScan(S) {
    for (const x of S) inS[x] = 1;
    const els = [];
    for (const el of AC.elements()) {
      const [a, b, c, d] = el;
      const det = AC.det(a, b, c, d);
      if (det === 0) continue;
      let ok = true;
      for (let i = 0; i < S.length; i++) { const y = AC.applyM(a, b, c, d, S[i]); if (!inS[y]) { ok = false; break; } }
      if (ok) els.push([a, b, c, d, det]);
    }
    for (const x of S) inS[x] = 0;
    return els;
  }
  function classify(els) {
    let stabPSL = 0; const orders = new Map(); let fpBad = 0;
    for (const [a, b, c, d, det] of els) {
      if (GF.SQ[det] === 1) stabPSL++;
      const P = AC.permOf(a, b, c, d);
      const ord = AC.orderOfPerm(P);
      orders.set(ord, (orders.get(ord) || 0) + 1);
      const fp = AC.fpCount(P);
      if (ord > 1 && ord % 2 === 0 && fp !== 2) fpBad++;
    }
    const size = els.length;
    const has = o => orders.has(o);
    let type = 'SZ' + size + '!';
    if (size === 1) type = 'T1';
    else if (size === 2 && has(2)) type = 'C2';
    else if (size === 4 && has(4)) type = 'C4';
    else if (size === 6 && has(3) && has(2) && !has(6)) type = 'S3';
    else if (size === 10 && has(5) && has(2) && !has(10)) type = 'D5';
    else if (size === 20 && q % 5 === 0) type = 'F20';
    return { size, type, stabPSL, fpBad, orders: [...orders.entries()].sort((x, y) => x[0] - y[0]).map(([o, c]) => o + 'x' + c).join(',') };
  }
  function check(name, S, expectType, expectSize) {
    const cl = classify(stabScan(S));
    const ok = cl.type === expectType && cl.size === expectSize && cl.fpBad === 0;
    let rule = null;
    if (expectType === 'T1') rule = true;
    else if (['C2', 'S3', 'D5'].includes(expectType)) rule = (q % 4 === 1);
    else if (['C4', 'F20'].includes(expectType)) rule = (q % 8 === 1);
    const split = cl.stabPSL === cl.size;
    const okRule = rule === null ? true : split === rule;
    log.push({ q, name, type: cl.type, size: cl.size, stabPSL: cl.stabPSL, split, rule, ok: ok && okRule, orders: cl.orders });
    if (!ok) throw new Error('witness fail q=' + q + ' ' + name + ' got ' + cl.type + '/' + cl.size + ' expect ' + expectType + '/' + expectSize);
    if (!okRule) throw new Error('witness rule fail q=' + q + ' ' + name + ' split=' + split + ' rule=' + rule);
  }
  // T1: generic pentad
  {
    let found = false;
    for (let t = 4; t < q && !found; t++) {
      const S = [0, 1, 2, 3, t];
      if (stabScan(S).length === 1) { check('T1', S, 'T1', 1); found = true; }
    }
    if (!found) throw new Error('no T1 witness q=' + q);
  }
  // C2: {0, 1, -1, t, -t}
  {
    const nm1 = GF.neg(1);
    let found = false;
    for (let t = 2; t < q && !found; t++) {
      const nt = GF.neg(t);
      if (nt === 1 || nt === nm1 || nt === t || nt === 0) continue;
      const S = [0, 1, nm1, t, nt];
      if (stabScan(S).length === 2) { check('C2', S, 'C2', 2); found = true; }
    }
    if (!found) throw new Error('no C2 witness q=' + q);
  }
  // C4 (4|q-1): {0} + x*mu4  (char 5: absorbed into F20)
  if ((q - 1) % 4 === 0) {
    const lam = GF.ALOG[(q - 1) / 4];
    const char5 = q % 5 === 0;
    const expect = char5 ? 'F20' : 'C4';
    const expectSize = char5 ? 20 : 4;
    let found = false;
    for (let x = 1; x < Math.min(q, 300) && !found; x++) {
      const S = [0, x, GF.mul(x, lam), GF.mul(GF.mul(x, lam), lam), GF.mul(GF.mul(GF.mul(x, lam), lam), lam)];
      if (stabScan(S).length === expectSize) { check('C4mu4' + (char5 ? '-F20abs' : ''), S, expect, expectSize); found = true; }
    }
    if (!found) throw new Error('no C4 witness q=' + q);
  }
  // S3 (3|q-1): {0, INF, x, x*lam, x*lam^2}
  if ((q - 1) % 3 === 0) {
    const lam = GF.ALOG[(q - 1) / 3];
    let found = false;
    for (let x = 1; x < Math.min(q, 300) && !found; x++) {
      const S = [0, GF.INF, x, GF.mul(x, lam), GF.mul(GF.mul(x, lam), lam)];
      if (stabScan(S).length === 6) { check('S3', S, 'S3', 6); found = true; }
    }
    if (!found) throw new Error('no S3 witness q=' + q);
  }
  // D5 split (5|q-1): x*mu5
  if ((q - 1) % 5 === 0) {
    const lam = GF.ALOG[(q - 1) / 5];
    let found = false;
    for (let x = 1; x < Math.min(q, 300) && !found; x++) {
      let a = x; const S = [x];
      for (let j = 1; j < 5; j++) { a = GF.mul(a, lam); S.push(a); }
      if (stabScan(S).length === 10) { check('D5split', S, 'D5', 10); found = true; }
    }
    if (!found) throw new Error('no D5split witness q=' + q);
  }
  // D5 nonsplit (5|q+1, char != 5): free orbit of an order-5 fp-0 element
  if ((q + 1) % 5 === 0 && q % 5 !== 0) {
    let M = null;
    const lim = Math.min(q, 400);
    for (let A = 1; A < lim && !M; A++) for (let t = 0; t < lim; t++) {
      const nA = GF.neg(A);
      if (AC.det(0, nA, 1, t) === 0) continue;
      const P = AC.permOf(0, nA, 1, t);
      if (AC.orderOfPerm(P) !== 5) continue;
      if (AC.fpCount(P) !== 0) continue;
      M = [0, nA, 1, t]; break;
    }
    if (!M) throw new Error('no nonsplit order-5 element q=' + q);
    const S = []; let x = 0;
    for (let i = 0; i < 5; i++) { S.push(x); x = AC.applyM(M[0], M[1], M[2], M[3], x); }
    if (new Set(S).size !== 5) throw new Error('not a free orbit q=' + q);
    check('D5nonsplit', S, 'D5', 10);
  }
  // F20 (char 5): prime-field additive pentad
  if (q % 5 === 0) check('F20', [0, 1, 2, 3, 4], 'F20', 20);
}

// ---------------- main ----------------
const mode = process.argv[2] || 'levelA';
if (mode === 'debug') {
  const q = parseInt(process.argv[3], 10);
  const GF = makeGF(q), AC = makeAction(GF);
  console.log('q=' + q + ' p=' + GF.p + ' n=' + GF.n + ' ALOG=' + Array.from(GF.ALOG) + ' SQ=' + Array.from(GF.SQ));
  console.log('gensPsl=' + JSON.stringify(AC.gensPsl) + ' gensPgl=' + JSON.stringify(AC.gensPgl));
  const gs = AC.gensPsl.map(m => AC.permOf(m[0], m[1], m[2], m[3]));
  for (const P of gs) console.log('pslperm ' + Array.from(P).join(' '));
  const seen = new Set([0]); const qq = [0];
  for (let h = 0; h < qq.length; h++) for (const P of gs) { const y = P[qq[h]]; if (!seen.has(y)) { seen.add(y); qq.push(y); } }
  console.log('orbit of 0 under <gensPsl>: ' + qq.join(' ') + ' (size ' + qq.length + ' of N=' + AC.N + ')');
} else if (mode === 'levelA') {
  const QMAX = parseInt(process.argv[3] || '100000', 10);
  const r = levelA(QMAX);
  const lines = [];
  lines.push('w83 levelA: Theorem W identity G_burnside == G_trichotomy == G_typesum, all prime powers q <= ' + QMAX);
  lines.push('bodies checked: ' + r.checked + ' (odd: ' + r.oddChecked + ')  ms=' + r.ms);
  lines.push('ALL PASS');
  lines.push('');
  lines.push('sample (q, N5^PGL, N5^PSL, G_split, q mod 8):');
  for (const [q, a, b, g, m] of r.table) lines.push('  q=' + q + ' NPGL=' + a + ' NPSL=' + b + ' G=' + g + ' q%8=' + m);
  fs.writeFileSync(path.join(__dirname, 'outputs', 'w83_levelA.txt'), lines.join('\n') + '\n');
  console.log(lines.join('\n'));
} else if (mode === 'census') {
  const bodies = primePowersUpTo(49).filter(q => q % 2 === 1 && q >= 5);
  const out = [];
  for (const q of bodies) {
    const t0 = Date.now();
    const r = censusBody(q);
    r.ms = Date.now() - t0;
    out.push(r);
    console.log('q=' + q + ' NPGL=' + r.NPGL + ' NPSL=' + r.NPSL + ' G=' + r.G + ' branch=' + r.branch + ' types=' + JSON.stringify(r.types) + ' splitByType=' + JSON.stringify(r.splitByType) + ' ms=' + r.ms);
  }
  fs.writeFileSync(path.join(__dirname, 'outputs', 'w83_census.json'), JSON.stringify(out, null, 1) + '\n');
  console.log('CENSUS ALL PASS: ' + bodies.length + ' bodies');
} else if (mode === 'witness') {
  const bodies = primePowersUpTo(128).filter(q => q % 2 === 1 && q >= 53);
  const log = [];
  for (const q of bodies) {
    witnessBody(q, log);
    console.log('q=' + q + ' witness OK');
  }
  const lines = ['w83 witness: constructed typed pentads, full stabilizer scan, type + Theorem-B split rule', 'bodies: ' + bodies.join(', '), ''];
  for (const e of log) lines.push('q=' + e.q + ' ' + e.name + ' type=' + e.type + ' |stab|=' + e.size + ' stabPSL=' + e.stabPSL + ' split=' + e.split + ' rule=' + e.rule + ' orders=' + e.orders + ' => ' + (e.ok ? 'OK' : 'FAIL'));
  lines.push('WITNESS ALL PASS');
  fs.writeFileSync(path.join(__dirname, 'outputs', 'w83_witness.log'), lines.join('\n') + '\n');
  console.log('WITNESS ALL PASS: ' + bodies.length + ' bodies');
} else {
  console.error('unknown mode');
  process.exit(1);
}
