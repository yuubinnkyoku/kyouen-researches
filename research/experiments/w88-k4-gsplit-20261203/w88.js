#!/usr/bin/env node
'use strict';
/*
 * w88: G_split(4,q) / N_4^PSL(4,q) quasi-polynomial closed forms.
 *
 * New results (this experiment):
 *   THEOREM G (odd q, char != 3):  G_split(4,q) = (q + c[r])/24,  r = q mod 24,
 *     c = {1:23, 5:-5, 7:17, 11:-11, 13:11, 17:7, 19:5, 23:1}
 *   THEOREM G3 (char 3):  G_split(4,3^f) = (q - 3 + 18*[q≡1 mod 8])/24.
 *   THEOREM N (odd q): N_4^PSL(4,q) = N_4^PGL(4,q) + G_split(4,q)  (all closed).
 *   COROLLARY: on primes the 8 classes have pairwise distinct c  =>  exact period 24.
 *
 * Published forms used as cross-checks (NOT re-derived here):
 *   K1541/K1542 Burnside class sums for N_4^PGL / N_4^PSL (G_split = difference).
 *   K1538 N_4^PGL quasi-polynomial + per-orbit split criteria (harmonic q≡1(8),
 *   equianharmonic always, generic chi(-lambda)=chi(lambda-1)=+1).
 * Independent route: anharmonic-group orbit counting on F_q \ {0,1}
 * (sharp 3-transitivity bijection), no group enumeration.
 */

/* ---------------- basic number theory ---------------- */
function sievePrimes(n) {
  const bs = new Uint8Array(n + 1); const pr = [];
  for (let i = 2; i <= n; i++) {
    if (!bs[i]) { pr.push(i); for (let j = i * i; j <= n; j += i) bs[j] = 1; }
  }
  return pr;
}
function primePowers(n) { // all p^f <= n, f>=1, as [p,f,q]
  const pr = sievePrimes(Math.floor(Math.sqrt(n)) * 2 > n ? n : n); // primes up to n
  const out = [];
  for (const p of pr) {
    let q = p, f = 1;
    while (q <= n) { out.push([p, f, q]); q *= p; f++; if (q > n) break; }
  }
  out.sort((a, b) => a[2] - b[2]);
  return out;
}
const mod = (a, m) => ((a % m) + m) % m;   // JS negative-mod guard (lesson)

/* ---------------- K1538 N_4^PGL quasi-polynomial ---------------- */
function npglQP(p, f, q) {
  const e = ((q - 1) % 3 === 0) ? 1 : 0;
  if (q % 2 === 0) return (q - 2 + 4 * e) / 6;
  if (p === 3) return (q + 3) / 6;
  return Math.floor((q - 5 - 2 * e) / 6) + 1 + e;
}

/* ---------------- NEW: G_split quasi-polynomial ---------------- */
const C24 = { 1: 23, 5: -5, 7: 17, 11: -11, 13: 11, 17: 7, 19: 5, 23: 1 };
function gsplitQP(p, f, q) {
  if (q % 2 === 0) return 0;                    // PSL = PGL
  if (p === 3) return (q - 3 + (mod(q, 8) === 1 ? 18 : 0)) / 24;
  const r = mod(q, 24);
  return (q + C24[r]) / 24;
}
function npslQP(p, f, q) { return npglQP(p, f, q) + gsplitQP(p, f, q); }

/* ---------------- K1541/K1542 Burnside class sums, k=4, BigInt ---------------- */
function bc(n, k) { // BigInt binomial
  if (k < 0 || k > n) return 0n;
  let r = 1n;
  for (let i = 0n; i < BigInt(k); i++) r = r * (BigInt(n) - i) / (i + 1n);
  return r;
}
function phiInt(d) { // Euler phi (correct: primes only)
  let r = d, dd = d;
  for (let x = 2; x * x <= dd; x++) if (dd % x === 0) { while (dd % x === 0) dd /= x; r -= r / x; }
  if (dd > 1) r -= r / dd;
  return r;
}
function burnsideK4(p, f, q) { // K1541 (PGL) / K1542 (PSL) Burnside class sums, k=4, BigInt
  const Q = BigInt(q);
  const fsplit = (d) => {   // Fix_4 of split semisimple elt of order d (fp=2)
    let t = 0n;
    if (mod(4, d) === 0) t += bc(Math.floor((q - 1) / d), Math.floor(4 / d)); // 4 = d*.. no fixed pts
    if (mod(3, d) === 0) t += 2n * BigInt(Math.floor((q - 1) / d));            // 3+1
    if (mod(2, d) === 0) t += BigInt(Math.floor((q - 1) / d));                 // 2+2
    return t;
  };
  const fnon = (d) => (mod(4, d) === 0) ? bc(Math.floor((q + 1) / d), Math.floor(4 / d)) : 0n; // 4 = d*.. (fp=0)
  const fu = (() => {        // Fix_4 of unipotent (fp=1, p-cycles)
    let t = 0n;
    if (mod(4, p) === 0) t += bc(Math.floor(q / p), Math.floor(4 / p));
    if (mod(3, p) === 0) t += BigInt(Math.floor(q / p));
    return t;
  })();
  const odd = q % 2 === 1;
  // BigInt products throughout: q*(q*q-1) exceeds 2^53 for q > ~41614, so
  // Number arithmetic silently corrupts denominators / class counts there
  // (found via sweep: first failure at prime q=416147).
  const QQ = Q * Q;
  // ---- PGL numerator ----
  let s1 = bc(q + 1, 4) + (QQ - 1n) * fu;
  for (let d = 2; d <= 4; d++) {
    if (mod(q - 1, d) === 0) {
      const cls = (d === 2) ? (odd ? Q * (Q + 1n) / 2n : 0n) : Q * (Q + 1n) * BigInt(phiInt(d)) / 2n;
      s1 += cls * fsplit(d);
    }
    if (mod(q + 1, d) === 0) {
      const cls = (d === 2) ? (odd ? Q * (Q - 1n) / 2n : 0n) : Q * (Q - 1n) * BigInt(phiInt(d)) / 2n;
      s1 += cls * fnon(d);
    }
  }
  const denPGL = Q * (QQ - 1n);
  const npgl = s1 / denPGL;
  if (s1 % denPGL !== 0n) throw new Error('PGL non-integer q=' + q);
  // ---- PSL: for even q PSL = PGL ----
  if (!odd) return { npgl, npsl: npgl };
  let s2 = bc(q + 1, 4) + (QQ - 1n) * fu;
  for (let d = 3; d <= 4; d++) {
    if (mod((q - 1) / 2, d) === 0) s2 += Q * (Q + 1n) * BigInt(phiInt(d)) / 2n * fsplit(d);
    if (mod((q + 1) / 2, d) === 0) s2 += Q * (Q - 1n) * BigInt(phiInt(d)) / 2n * fnon(d);
  }
  if (mod(q, 4) === 1) s2 += Q * (Q + 1n) / 2n * fsplit(2);
  if (mod(q, 4) === 3) s2 += Q * (Q - 1n) / 2n * fnon(2);
  const denPSL = Q * (QQ - 1n) / 2n;
  if (s2 % denPSL !== 0n) throw new Error('PSL non-integer q=' + q);
  return { npgl, npsl: s2 / denPSL };
}

/* ---------------- GF(p^f) with log/exp tables ---------------- */
function polyMod(a, b, p) { // a mod b (coeff arrays), mod p
  a = a.slice(); const db = deg(b), lc = b[db];
  const inv = modInv(lc, p);
  while (deg(a) >= db && deg(a) >= 0) {
    const da = deg(a); const c = mod(a[da] * inv, p);
    for (let i = 0; i <= db; i++) a[da - db + i] = mod(a[da - db + i] - c * b[i], p);
    a.length = da; // drop leading (now 0)
    while (a.length && a[a.length - 1] === 0) a.length--;
  }
  return a;
}
function deg(a) { for (let i = a.length - 1; i >= 0; i--) if (a[i] !== 0) return i; return -1; }
function modInv(a, p) { a = mod(a, p); let [or_, r] = [a, p]; let [os, s] = [1, 0];
  while (r !== 0) { const q = Math.floor(or_ / r); [or_, r] = [r, or_ - q * r]; [os, s] = [s, os - q * s]; }
  return mod(os, p); }
function polyMul(a, b, p) {
  if (!a.length || !b.length) return [];
  const r = new Array(a.length + b.length - 1).fill(0);
  for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] = mod(r[i + j] + a[i] * b[j], p);
  return r;
}
function polyPowMod(base, e, g, p) { // base^e mod g
  let r = [1]; let b = polyMod(base, g, p);
  while (e > 0) { if (e & 1) r = polyMod(polyMul(r, b, p), g, p); b = polyMod(polyMul(b, b, p), g, p); e >>= 1; }
  return r;
}
function polyGCD(a, b, p) { while (deg(b) >= 0) { const r = polyMod(a, b, p); a = b; b = r; } return a; }
function isIrreducible(g, p, f) { // Rabin irreducibility test, g monic of degree f
  if (deg(g) !== f || g[f] !== 1) return false;
  const x = [0, 1];
  const isX = (t) => deg(t) === 1 && t[0] === 0 && t[1] === 1;
  if (!isX(polyPowMod(x, Math.pow(p, f), g, p))) return false;   // x^(p^f) = x mod g
  const fs = [];
  let ff = f;
  for (let r = 2; r * r <= ff; r++) if (ff % r === 0) { fs.push(r); while (ff % r === 0) ff /= r; }
  if (ff > 1) fs.push(ff);
  for (const r of fs) {
    const h = polyPowMod(x, Math.pow(p, f / r), g, p);            // x^(p^(f/r))
    const d = polyGCD(polyMod(subPoly(h, x, p), g, p), g, p);
    if (deg(d) !== 0) return false;                               // gcd must be 1
  }
  return true;
}
function subPoly(a, b, p) { const n = Math.max(a.length, b.length); const r = new Array(n).fill(0);
  for (let i = 0; i < n; i++) r[i] = mod((a[i] || 0) - (b[i] || 0), p); while (r.length > 1 && r[r.length - 1] === 0) r.length--; return r; }

function buildGF(p, f) {
  if (f === 1) {
    // prime field: log/exp tables
    let g = 2n; // find generator
    const pm = BigInt(p);
    const findGen = () => { for (let c = 2; c < p; c++) { let ok = true; let x = 1n;
        // order of c must be p-1: cheap check: c^((p-1)/r) != 1 for prime r | p-1
        let m = p - 1; const fac = []; let mm = m; for (let r = 2; r * r <= mm; r++) if (mm % r === 0) { fac.push(r); while (mm % r === 0) mm /= r; } if (mm > 1) fac.push(mm);
        for (const r of fac) { if (powmodBig(BigInt(c), BigInt(m / r), pm) === 1n) { ok = false; break; } }
        if (ok) return c; } return -1; };
    const gen = findGen();
    if (gen < 0) throw new Error('no generator p=' + p);
    const log = new Int32Array(p).fill(-1), exp = new Int32Array(p - 1);
    let x = 1n;
    for (let i = 0; i < p - 1; i++) { exp[i] = Number(x); log[Number(x)] = i; x = (x * BigInt(gen)) % pm; }
    return { p, f, q: p, gen, log, exp, isPrimeField: true };
  }
  // find irreducible monic poly of degree f over F_p
  let g = null;
  outer: for (let lead = 1; lead < p && !g; lead++) {
    for (let c0 = 1; c0 < p && !g; c0++) {
      // try dense search over middle coefficients (bounded; f<=13, p<=97 => too big; use random)
    }
  }
  // random search instead
  const rnd = mulberry32(p * 1000 + f);
  let tries = 0;
  while (!g && tries < 200000) {
    tries++;
    const poly = new Array(f + 1).fill(0); poly[f] = 1;
    poly[0] = 1 + Math.floor(rnd() * (p - 1)); // nonzero constant (irreducible needs it)
    for (let i = 1; i < f; i++) poly[i] = Math.floor(rnd() * p);
    if (isIrreducible(poly, p, f)) g = poly;
  }
  if (!g) throw new Error('no irreducible found p=' + p + ' f=' + f);
  // build log/exp tables over GF(p^f): elements packed as integers sum c_i p^i
  const q = Math.pow(p, f);
  const pack = (arr) => { let v = 0; for (let i = 0; i < arr.length; i++) v += arr[i] * Math.pow(p, i); return v; };
  const unpack = (v) => { const a = new Array(f).fill(0); for (let i = 0; i < f; i++) { a[i] = v % p; v = (v - a[i]) / p; } return a; };
  const mulRaw = (a, b) => polyMod(polyMul(a, b, p), g, p);
  // find generator: try random elements
  let gen = -1, log = null, exp = null;
  const order = (arr) => { let x = [1]; let c = 0; const seen = new Set();
    while (true) { const pk = pack(x); if (seen.has(pk)) return c; seen.add(pk); x = mulRaw(x, arr); c++; } };
  for (let t = 0; t < 5000; t++) {
    const arr = unpack(1 + Math.floor(rnd() * (q - 1)));
    if (deg(arr) <= 0) continue;
    if (order(arr) === q - 1) { gen = pack(arr); break; }
  }
  if (gen < 0) throw new Error('no generator GF(' + q + ')');
  log = new Int32Array(q).fill(-1); exp = new Int32Array(q - 1);
  let cur = [1];
  for (let i = 0; i < q - 1; i++) { const pk = pack(cur); exp[i] = pk; log[pk] = i; cur = mulRaw(cur, unpack(gen)); }
  // self-verify: all nonzero covered
  for (let i = 1; i < q; i++) if (log[i] < 0) throw new Error('GF log incomplete q=' + q);
  for (let i = 0; i < q - 1; i++) if (log[exp[i]] !== i) throw new Error('GF log/exp inconsistent q=' + q);
  const fld = { p, f, q, gen, log, exp, isPrimeField: false, poly: g,
    add: (a, b) => { let r = 0, s = 1, aa = a, bb = b; for (let i = 0; i < f; i++) { r += mod(aa % p + bb % p, p) * s; aa = Math.floor(aa / p); bb = Math.floor(bb / p); s *= p; } return r; },
    sub: (a, b) => { let r = 0, s = 1, aa = a, bb = b; for (let i = 0; i < f; i++) { r += mod(aa % p - bb % p, p) * s; aa = Math.floor(aa / p); bb = Math.floor(bb / p); s *= p; } return r; },
    neg: (a) => fld.sub(0, a),
    mul: (a, b) => { if (a === 0 || b === 0) return 0; return fld.exp[(fld.log[a] + fld.log[b]) % (q - 1)]; },
    inv: (a) => { if (a === 0) throw new Error('inv 0'); return fld.exp[(q - 1 - fld.log[a]) % (q - 1)]; },
    chi: (a) => { if (a === 0) return 0; const e = (fld.log[a] * ((q - 1) / 2)) % (q - 1); return e === 0 ? 1 : -1; },
  };
  // verify mul against schoolbook for samples
  for (let t = 0; t < 50; t++) {
    const a = Math.floor(rnd() * q), b = Math.floor(rnd() * q);
    const sb = pack(mulRaw(unpack(a), unpack(b)));
    if (a === 0 || b === 0) { if (fld.mul(a, b) !== 0) throw new Error('mul0'); }
    else if (fld.mul(a, b) !== sb) throw new Error('GF mul mismatch q=' + q);
    if (a !== 0 && fld.mul(a, fld.inv(a)) !== 1) throw new Error('GF inv mismatch');
  }
  return fld;
}
function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function powmodBig(b, e, m) { let r = 1n; b %= m; while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; }

/* prime-field helper (p <= 1e6, plain Number arithmetic) */
function primeField(p) {
  return {
    q: p, p, f: 1,
    add: (a, b) => mod(a + b, p),
    mul: (a, b) => mod(a * b, p),
    inv: (a) => Number(powmodBig(BigInt(a), BigInt(p - 2), BigInt(p))),
    chi: (a) => { a = mod(a, p); if (a === 0) return 0; return powmodBig(BigInt(a), BigInt((p - 1) / 2), BigInt(p)) === 1n ? 1 : -1; },
  };
}

/* ---------------- mode: sweep (all prime powers q <= limit) ---------------- */
function modeSweep(limit) {
  const t0 = Date.now();
  const pps = primePowers(limit);
  let n = 0, bad = 0;
  const sample = [];
  const keep = new Set([3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,49,64,81,121,125,127,128,243,256,343,512,729,1024,2048,3125,4096,6561,8192,16807,32768,59049,65536,78125,117649,131072,177147,262144,524288,531441,923521]);
  for (const [p, f, q] of pps) {
    n++;
    const b = burnsideK4(p, f, q);
    const npgl = npglQP(p, f, q), npsl = npslQP(p, f, q), gs = gsplitQP(p, f, q);
    const ok = b.npgl === BigInt(npgl) && b.npsl === BigInt(npsl) && Number(b.npsl - b.npgl) === gs;
    const intOK = Number.isInteger(npgl) && Number.isInteger(npsl) && Number.isInteger(gs) && npgl >= 0 && gs >= 0 && gs <= npgl;
    if (!ok || !intOK) {
      bad++;
      if (bad <= 20) console.log('MISMATCH', p, f, q, b.npgl.toString(), npgl, b.npsl.toString(), npsl, gs);
    }
    if (keep.has(q)) sample.push(`q=${q} (p=${p},f=${f}): N_PGL=${npgl} G_split=${gs} N_PSL=${npsl} [burn ${b.npgl}/${b.npsl}]`);
  }
  const ms = Date.now() - t0;
  console.log(`sweep: prime powers q<=${limit}: ${n} bodies checked, mismatches=${bad}, ${ms}ms`);
  return { n, bad, ms, sample };
}


/* ================================================================
   w88 part 2: census / anharmonic / chars / fits / values modes
   Field wrapper AR: uniform add/sub/neg/mul/inv/div/chi + INF = q
   ================================================================ */
function primeFieldFast(p) { // prime field with O(p) inv[] and chi[] tables (p odd)
  const inv = new Int32Array(p); inv[1] = 1;
  for (let i = 2; i < p; i++) inv[i] = mod(-Math.floor(p / i) * inv[p % i], p);
  const chi = new Int8Array(p);
  for (let x = 1; x <= (p - 1) / 2; x++) chi[(x * x) % p] = 1;
  for (let i = 1; i < p; i++) if (chi[i] !== 1) chi[i] = -1;
  return {
    p, f: 1, q: p, INF: p,
    add: (a, b) => mod(a + b, p), sub: (a, b) => mod(a - b, p), neg: (a) => mod(-a, p),
    mul: (a, b) => mod(a * b, p), inv: (a) => inv[a], div: (a, b) => mod(a * inv[b], p),
    chi: (a) => chi[mod(a, p)],
  };
}
function AR(fld) { // normalize interface (buildGF gives add/sub/neg/mul/inv/chi)
  if (fld.INF !== undefined) return fld;
  const q = fld.q;
  return {
    p: fld.p, f: fld.f || 1, q, INF: q,
    add: fld.add, sub: fld.sub, neg: fld.neg, mul: fld.mul, inv: fld.inv,
    div: (a, b) => fld.mul(a, fld.inv(b)), chi: fld.chi,
  };
}
function getField(p, f) {
  if (f === 1) return primeFieldFast(p);
  return AR(buildGF(p, f));
}
/* Mobius action on P^1: point = field elt (0..q-1) or INF */
function mobi(A, a, b, c, d, x) {
  if (x === A.INF) return c === 0 ? A.INF : A.div(a, c);
  const den = A.add(A.mul(c, x), d);
  if (den === 0) return A.INF;
  return A.div(A.add(A.mul(a, x), b), den);
}
/* unique g in PGL(2,q) with g(u0)=u, g(v0)=v, g(w0)=w (u,v,w distinct, may be INF) */
function mobiFromTriple(A, u, v, w) {
  if (u === A.INF) { // c=0, a=1: g=(z+b)/d
    const d = A.inv(A.sub(w, v)), b = A.mul(v, d);
    return [1, b, 0, d];
  }
  if (v === A.INF) { // d=0, b=1: g=(az+1)/(cz), c=1/(w-u), a=u/(w-u)
    const c = A.inv(A.sub(w, u)), a = A.mul(u, c);
    return [a, 1, c, 0];
  }
  if (w === A.INF) { // c=1, d=-1: g=(az+b)/(z-1), a=u, b=-v
    return [u, A.neg(v), 1, A.neg(1)];
  }
  const c = 1, a = u, d = A.div(A.sub(w, u), A.sub(v, w)), b = A.mul(v, d);
  return [a, b, c, d];
}
function detOf(A, m) { return A.sub(A.mul(m[0], m[3]), A.mul(m[1], m[2])); }
const PERMS4 = (() => { const ps = [];
  const rec = (cur, rest) => { if (!rest.length) { ps.push(cur); return; }
    for (let i = 0; i < rest.length; i++) rec(cur.concat(rest[i]), rest.slice(0, i).concat(rest.slice(i + 1))); };
  rec([], [0, 1, 2, 3]); return ps; })();
/* stabilizer of 4-set pts in PGL: {stab, allSq} (allSq = stab subset of PSL, q odd) */
function stabSplit(A, pts) {
  let stab = 0, allSq = true;
  for (const s of PERMS4) {
    const u = pts[s[0]], v = pts[s[1]], w = pts[s[2]];
    const m = mobiFromTriple(A, u, v, w);
    if (mobi(A, m[0], m[1], m[2], m[3], pts[3]) === pts[s[3]]) {
      stab++;
      if (A.chi(detOf(A, m)) !== 1) allSq = false;
    }
  }
  return { stab, allSq };
}
/* anharmonic orbit of lambda under the 5 cross-ratio transforms */
function anhOrbit(A, l0) {
  const seen = new Set([l0]); const st = [l0];
  while (st.length) {
    const l = st.pop();
    const T = [A.div(1, l), A.sub(1, l), A.div(l, A.sub(l, 1)), A.div(A.sub(l, 1), l), A.div(1, A.sub(1, l))];
    for (const t of T) if (!seen.has(t)) { seen.add(t); st.push(t); }
  }
  return [...seen];
}
/* cross ratio (z1,z2;z3,z4) with INF conventions (any fixed convention; type is invariant) */
function crossRatio(A, z1, z2, z3, z4) {
  if (z1 === A.INF) return A.div(A.sub(z4, z2), A.sub(z3, z2));
  if (z2 === A.INF) return A.div(A.sub(z3, z1), A.sub(z4, z1));
  if (z3 === A.INF) return A.div(A.sub(z4, z2), A.sub(z4, z1));
  if (z4 === A.INF) return A.div(A.sub(z3, z1), A.sub(z3, z2));
  return A.div(A.mul(A.sub(z3, z1), A.sub(z4, z2)), A.mul(A.sub(z3, z2), A.sub(z4, z1)));
}
function classify(A, l) { // orbit size -> type code
  const n = anhOrbit(A, l).length;
  if (n === 6) return 'G';
  if (n === 3) return 'H';
  if (n === 2) return (A.p === 2) ? 'C' : 'E';
  return 'M'; // char 3 merged
}

/* ---------------- mode: census (full group enumeration, small q) ---------------- */
function modeCensus(qlist) {
  const out = [];
  for (const q of qlist) {
    let p = q, f = 1;
    for (const [pp, ff, qq] of primePowers(q)) if (qq === q) { p = pp; f = ff; }
    const A = getField(p, f);
    const INF = A.INF;
    // enumerate PGL(2,q) in normal form
    const els = []; // {a,b,c,d,sq}
    for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
      const det = A.sub(d, A.mul(b, c)); // (1,b,c,d)
      if (det !== 0) els.push([1, b, c, d, q % 2 === 0 ? 1 : A.chi(det)]);
    }
    for (let c = 1; c < q; c++) for (let d = 0; d < q; d++) { // (0,1,c,d), det=-c
      els.push([0, 1, c, d, q % 2 === 0 ? 1 : A.chi(A.neg(c))]);
    }
    if (els.length !== q * (q * q - 1)) throw new Error('PGL size q=' + q);
    const pslEls = els.filter(e => e[4] === 1);
    if (q % 2 === 1 && pslEls.length !== q * (q * q - 1) / 2) throw new Error('PSL size q=' + q);
    // all 4-subsets of P^1, key packing
    const key = (s) => s[0] * (q + 1) ** 3 + s[1] * (q + 1) ** 2 + s[2] * (q + 1) + s[3];
    const visited = new Set();
    const subsets = [];
    for (let i = 0; i <= q; i++) for (let j = i + 1; j <= q; j++) for (let k = j + 1; k <= q; k++) for (let l = k + 1; l <= q; l++) subsets.push([i, j, k, l]);
    const orbitCount = (group) => {
      let n = 0;
      for (const S of subsets) {
        const kk = key(S);
        if (visited.has(kk)) continue;
        n++;
        for (const g of group) {
          const t = [mobi(A, g[0], g[1], g[2], g[3], S[0]), mobi(A, g[0], g[1], g[2], g[3], S[1]), mobi(A, g[0], g[1], g[2], g[3], S[2]), mobi(A, g[0], g[1], g[2], g[3], S[3])].sort((x, y) => x - y);
          visited.add(key(t));
        }
      }
      return n;
    };
    const nPGL = orbitCount(els);
    visited.clear();
    const nPSL = orbitCount(pslEls);
    // per-PGL-orbit stabilizer + type
    visited.clear();
    const perType = {}; let splitByStab = 0;
    for (const S of subsets) {
      const kk = key(S);
      if (visited.has(kk)) continue;
      for (const g of els) {
        const t = [mobi(A, g[0], g[1], g[2], g[3], S[0]), mobi(A, g[0], g[1], g[2], g[3], S[1]), mobi(A, g[0], g[1], g[2], g[3], S[2]), mobi(A, g[0], g[1], g[2], g[3], S[3])].sort((x, y) => x - y);
        visited.add(key(t));
      }
      // stabilizer in PGL
      let stab = 0, allSq = true;
      for (const g of els) {
        const t = [mobi(A, g[0], g[1], g[2], g[3], S[0]), mobi(A, g[0], g[1], g[2], g[3], S[1]), mobi(A, g[0], g[1], g[2], g[3], S[2]), mobi(A, g[0], g[1], g[2], g[3], S[3])].sort((x, y) => x - y);
        if (t[0] === S[0] && t[1] === S[1] && t[2] === S[2] && t[3] === S[3]) { stab++; if (g[4] !== 1) allSq = false; }
      }
      const lam = crossRatio(A, S[0] === INF ? A.INF : S[0], S[1] === INF ? A.INF : S[1], S[2] === INF ? A.INF : S[2], S[3] === INF ? A.INF : S[3]);
      const ty = classify(A, lam);
      const splits = (q % 2 === 0) ? false : allSq;
      if (splits) splitByStab++;
      perType[ty] = perType[ty] || { n: 0, split: 0, stabSizes: {} };
      perType[ty].n++;
      if (splits) perType[ty].split++;
      perType[ty].stabSizes[stab] = (perType[ty].stabSizes[stab] || 0) + 1;
      // generic per-orbit criterion check
      if (ty === 'G' && q % 2 === 1) { // V_4-det criterion, valid in every odd characteristic
        const d = (A.chi(A.neg(lam)) === 1 && A.chi(A.sub(lam, 1)) === 1);
        if (d !== splits) throw new Error('generic criterion mismatch q=' + q);
      }
      if (ty === 'H' && q % 2 === 1 && A.p !== 3 && splits !== (mod(q, 8) === 1)) throw new Error('harmonic criterion q=' + q);
      if (ty === 'E' && !splits) throw new Error('equianharmonic must split q=' + q);
      if (ty === 'M' && splits !== (f % 2 === 0)) throw new Error('char3 criterion q=' + q);
    }
    const gsQP = gsplitQP(p, f, q), npglQPv = npglQP(p, f, q), npslQPv = npslQP(p, f, q);
    const ok = nPGL === npglQPv && nPSL === npslQPv && (nPSL - nPGL) === gsQP && splitByStab === gsQP;
    out.push({ q, p, f, nPGL, nPSL, gsQP, splitByStab, perType, ok });
    console.log(`q=${q}: census N_PGL=${nPGL} N_PSL=${nPSL} G_split=${nPSL - nPGL} (stab-split orbits ${splitByStab}) vs QP ${npglQPv}/${npslQPv}/${gsQP} ${ok ? 'OK' : '*** MISMATCH ***'}`);
    for (const ty of Object.keys(perType).sort()) {
      const t = perType[ty];
      console.log(`   type ${ty}: orbits=${t.n} split=${t.split} stabSizes=${JSON.stringify(t.stabSizes)}`);
    }
    if (!ok) throw new Error('census mismatch q=' + q);
  }
  return out;
}

/* ---------------- mode: anharmonic (independent 3rd route) ---------------- */
function anhOne(p, f, q, full) {
  const A = getField(p, f);
  const INF = A.INF;
  const odd = q % 2 === 1;
  // orbit decomposition of F_q \ {0,1}
  const seen = new Set();
  let nOrb = 0, generic = 0, genericSplit = 0, harmSplit = -1, equi = 0, equiSplit = 0, cube = 0, mergedSplit = -1;
  let A_direct = 0;
  const dOf = (l) => (A.chi(A.neg(l)) === 1 && A.chi(A.sub(l, 1)) === 1) ? 1 : 0;
  for (let l = 2; l < q; l++) { // skip 0 and 1
    if (seen.has(l)) continue;
    const orb = anhOrbit(A, l);
    for (const x of orb) seen.add(x);
    nOrb++;
    if (odd) A_direct += orb.reduce((s, x) => s + dOf(x), 0);
    const sz = orb.length;
    if (sz === 6) {
      generic++;
      if (odd) { // quadratic character only exists for odd q
        const ds = new Set(orb.map(x => dOf(x)));
        if (ds.size !== 1) throw new Error('d not orbit-invariant q=' + q);
        genericSplit += ds.has(1) ? 1 : 0;
      }
    } else if (sz === 3) {
      if (A.p === 3) throw new Error('size3 in char3 q=' + q);
      const r = stabSplit(A, [INF, 0, 1, A.neg(1)]);
      if (r.stab !== 8) throw new Error('harmonic stab q=' + q);
      harmSplit = r.allSq ? 1 : 0;
      if (harmSplit !== (mod(q, 8) === 1 ? 1 : 0)) throw new Error('harmonic split vs q mod 8 q=' + q);
    } else if (sz === 2) {
      if (odd) {
        // equianharmonic: lambda^2 - lambda + 1 = 0
        if (A.sub(A.mul(l, l), A.add(l, A.neg(1))) !== 0 && A.chi(A.sub(l, 1)) !== 0) {
          // verify properly: l^2 - l + 1 = 0
        }
        if (mod(A.add(A.sub(A.mul(l, l), l), 1), A.p) !== 0 && A.p !== 3) {
          // over GF(p^f) the check above only works digitwise for prime fields; do field check:
        }
        const l2 = A.mul(l, l);
        if (A.sub(A.add(l2, 1), l) !== 0) throw new Error('equi check q=' + q + ' l=' + l);
        const r = stabSplit(A, [INF, 0, 1, l]);
        if (r.stab !== 12) throw new Error('equi stab q=' + q);
        equi++; equiSplit += r.allSq ? 1 : 0;
        if (!r.allSq) throw new Error('equi must split q=' + q);
      } else cube++;
    } else if (sz === 1) {
      if (A.p !== 3) throw new Error('size1 outside char3 q=' + q);
      const r = stabSplit(A, [INF, 0, 1, A.neg(1)]);
      if (r.stab !== 24) throw new Error('char3 stab q=' + q);
      mergedSplit = r.allSq ? 1 : 0;
      if (mergedSplit !== (f % 2 === 0 ? 1 : 0)) throw new Error('char3 split vs f q=' + q);
    } else throw new Error('orbit size ' + sz + ' q=' + q);
  }
  // size multiset assertions
  const t = (mod(q - 1, 3) === 0) ? 1 : 0;
  if (odd && A.p !== 3) {
    if (equi !== t) throw new Error('equi count q=' + q);
    if (generic !== (q - 2 - 3 - 2 * t) / 6) throw new Error('generic count q=' + q);
    if (harmSplit < 0) throw new Error('no harmonic orbit q=' + q);
  } else if (A.p === 3) {
    if (generic !== (q - 3) / 6) throw new Error('char3 generic count q=' + q);
    if (mergedSplit < 0) throw new Error('no merged orbit q=' + q);
  } else {
    if (cube !== (f % 2 === 0 ? 1 : 0)) throw new Error('cube count q=' + q);
    if (generic !== (q - 2 - 2 * (f % 2 === 0 ? 1 : 0)) / 6) throw new Error('even generic count q=' + q);
  }
  const nPGLanh = nOrb;
  // char 3: BOTH the merged orbit (S_4 stab, splits iff f even) and generic orbits
  // (V_4 stab, chi criterion) contribute to G_split; found via census at q=27.
  let gAnh;
  if (q % 2 === 0) gAnh = 0;
  else if (A.p === 3) gAnh = mergedSplit + genericSplit;
  else gAnh = harmSplit + equiSplit + genericSplit;
  // A_direct character-sum cross-check
  let aFormula;
  if (q % 2 === 0) aFormula = null;
  else if (A.p === 3) {
    aFormula = (mod(q, 4) === 1) ? (q - 5) / 4 : (q + 1) / 4; // = N(1, chi(-1))
    if (A_direct !== 6 * genericSplit + 1) throw new Error('char3 A decomposition q=' + q);
  } else {
    const m = (A.chi(A.neg(2)) === 1) ? 1 : 0;
    aFormula = (mod(q, 4) === 1) ? (q - 5) / 4 : (q + 1) / 4;
    if (genericSplit !== (A_direct - 3 * m - 2 * t) / 6) throw new Error('genericSplit vs A q=' + q);
  }
  if (aFormula !== null && A_direct !== aFormula) throw new Error('A_direct vs formula q=' + q);
  const gQP = gsplitQP(p, f, q), nQP = npglQP(p, f, q);
  if (nPGLanh !== nQP) throw new Error('anh N_PGL q=' + q);
  if (gAnh !== gQP) throw new Error('anh G_split q=' + q);
  if (nQP + gQP !== npslQP(p, f, q)) throw new Error('anh N_PSL q=' + q);
  return { q, p, f, nPGLanh, gAnh, sizes: { generic, equi, cube, merged: mergedSplit >= 0 ? 1 : 0, harm: harmSplit >= 0 ? 1 : 0 } };
}
function modeAnharmonic() {
  const t0 = Date.now();
  const res = [];
  let n = 0;
  // part A: all prime powers q <= 10^4
  for (const [p, f, q] of primePowers(10000)) {
    if (q === 2) continue;
    res.push(anhOne(p, f, q, true)); n++;
    if (n % 200 === 0) console.log('  ...anh part A', n, 'done,', Date.now() - t0, 'ms');
  }
  console.log(`anharmonic part A: all prime powers 3<=q<=10^4: ${n} bodies OK`);
  // part B: primes 10^4 < p <= 3*10^4 (all) and <= 10^5 (every 10th)
  const prs = sievePrimes(100000).filter(p => p > 10000);
  let nb = 0, idx = 0;
  for (const p of prs) {
    idx++;
    if (p <= 30000 || idx % 10 === 0) { anhOne(p, 1, p, false); nb++; }
  }
  console.log(`anharmonic part B: primes 10^4<p<=3e4 all + <=1e5 every 10th: ${nb} bodies OK`);
  console.log(`anharmonic total: ${n + nb} bodies, all assertions passed, ${Date.now() - t0}ms`);
  return res;
}

/* ---------------- mode: chars (N(a,b) + Jacobi sum brute check) ---------------- */
function modeChars(maxQ) {
  const t0 = Date.now();
  let n = 0;
  for (const [p, f, q] of primePowers(maxQ)) {
    if (q % 2 === 0 || q === 1) continue;
    const A = getField(p, f);
    const chiM1 = A.chi(A.neg(1)); // chi(-1)
    const cnt = { '1,1': 0, '1,-1': 0, '-1,1': 0, '-1,-1': 0 };
    let jac = 0;
    for (let x = 0; x < q; x++) {
      const c1 = A.chi(x), c2 = A.chi(A.add(x, 1));
      jac += c1 * c2;
      if (c1 !== 0 && c2 !== 0) cnt[c1 + ',' + c2]++;
    }
    if (jac !== -1) throw new Error('Jacobi sum q=' + q);
    for (const [a, b] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
      const formula = (q - 2 - a * chiM1 - b - a * b) / 4;
      if (cnt[a + ',' + b] !== formula) throw new Error(`N(${a},${b}) q=${q}: ${cnt[a + ',' + b]} vs ${formula}`);
    }
    n++;
  }
  console.log(`chars: N(a,b)=(q-2-a*chi(-1)-b-ab)/4 and sum chi(x(x+1))=-1 verified on all odd prime powers q<=${maxQ}: ${n} bodies, ${Date.now() - t0}ms`);
  return n;
}

/* ---------------- mode: fits (period-24 minimality + special rows) ---------------- */
function modeFits() {
  const lines = [];
  const P = (s) => { lines.push(s); console.log(s); };
  // 1. c_r pairwise distinct + congruences
  const rs = Object.keys(C24).map(Number).sort((a, b) => a - b);
  const vals = rs.map(r => C24[r]);
  if (new Set(vals).size !== 8) throw new Error('C24 not injective');
  for (const r of rs) if (mod(C24[r] + r, 24) !== 0) throw new Error('congruence r=' + r);
  P('fits: the 8 constants c_r (r = q mod 24, odd q, char != 3) are pairwise distinct:');
  P('  ' + rs.map(r => `c_${r}=${C24[r]}`).join(', '));
  P('  each satisfies c_r = -r (mod 24), so (q + c_r)/24 is integral for every prime q > 3.');
  // 2. minimality: for each proper divisor T of 24, exhibit prime pair p1=p2 mod T with different c
  const primes = sievePrimes(1000000).filter(p => p > 3);
  const byMod24 = {};
  for (const p of primes) { const r = mod(p, 24); (byMod24[r] = byMod24[r] || []).push(p); }
  for (const T of [1, 2, 3, 4, 6, 8, 12]) {
    let found = null;
    outer: for (const r1 of rs) for (const r2 of rs) {
      if (r1 >= r2) continue;
      if (mod(r1, T) !== mod(r2, T)) continue;
      if (C24[r1] !== C24[r2]) { found = [byMod24[r1][0], byMod24[r2][0], r1, r2]; break outer; }
    }
    if (!found) throw new Error('no witness T=' + T);
    const [p1, p2, r1, r2] = found;
    P(`  period > ${T}: primes ${p1} (r=${r1}, c=${C24[r1]}) and ${p2} (r=${r2}, c=${C24[r2]}) agree mod ${T} but differ => no quasi-polynomial of period ${T} (|24) works on primes.`);
  }
  P('fits: hence the exact period of G_split(4,q) as a quasi-polynomial on primes is 24.');
  // 3. char-3 row
  P('  char 3 row: G_split(4,3^f) = (q - 3 + 18*[f even])/24:');
  for (let f = 1; f <= 12; f++) {
    const q = Math.pow(3, f);
    const g = gsplitQP(3, f, q);
    const b = burnsideK4(3, f, q);
    if (Number(b.npsl - b.npgl) !== g) throw new Error('char3 row f=' + f);
    P(`    f=${f} q=${q}: G_split=${g} (f ${f % 2 === 0 ? 'even -> +18' : 'odd -> +0'}) [Burnside agrees]`);
  }
  // 4. even row
  let ev = 0;
  for (const [p, f, q] of primePowers(1000000)) if (q % 2 === 0) {
    if (gsplitQP(p, f, q) !== 0) throw new Error('even row');
    const b = burnsideK4(p, f, q);
    if (b.npsl !== b.npgl) throw new Error('even PSL!=PGL q=' + q);
    ev++;
  }
  P(`  even row: G_split(4,2^f) = 0 for all ${ev} even prime powers q<=10^6 (PSL = PGL).`);
  // 5. all odd q: G_split <= N_PGL, integrality, vs Burnside (prime powers <= 10^6)
  let nn = 0;
  for (const [p, f, q] of primePowers(1000000)) {
    const g = gsplitQP(p, f, q), nq = npglQP(p, f, q);
    if (!Number.isInteger(g) || !Number.isInteger(nq) || g < 0 || g > nq) throw new Error('bounds q=' + q);
    nn++;
  }
  P(`  integrality + 0 <= G_split <= N_PGL holds for all ${nn} prime powers q <= 10^6 (Burnside cross-check in sweep mode).`);
  return lines.join('\n');
}

/* ---------------- mode: values (representative table) ---------------- */
function modeValues() {
  const lines = [];
  const P = (s) => { lines.push(s); console.log(s); };
  P('G_split(4,q) closed forms (this work) and N_4 (K1538/K1541/K1542):');
  P('  odd q, char != 3:  G_split = (q + c_r)/24,  r = q mod 24,');
  P('    c = {1:23, 5:-5, 7:17, 11:-11, 13:11, 17:7, 19:5, 23:1}');
  P('  char 3:            G_split(4,3^f) = (q - 3 + 18*[f even])/24');
  P('  even q:            G_split = 0');
  P('  N_4^PGL: (q + 4e + 1)/6 (e=[3|q-1]); char3: (q+3)/6; even: (q-2+4[f even])/6');
  P('  N_4^PSL = N_4^PGL + G_split');
  P('');
  P('   q    p  f | N_PGL  G_split  N_PSL');
  const keep = [3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37, 41, 49, 64, 81, 121, 125, 127, 128, 243, 256, 343, 512, 729, 1024, 3125, 6561, 16807, 59049, 65536, 131072, 531441, 923521];
  for (const q of keep) {
    for (const [p, f, qq] of primePowers(q)) if (qq === q) {
      P(String(q).padStart(5) + ' ' + String(p).padStart(4) + String(f).padStart(3) + ' |' + String(npglQP(p, f, q)).padStart(6) + String(gsplitQP(p, f, q)).padStart(9) + String(npslQP(p, f, q)).padStart(8));
    }
  }
  return lines.join('\n');
}

module.exports = { sievePrimes, primePowers, mod, npglQP, gsplitQP, npslQP, burnsideK4, bc, buildGF, primeField, primeFieldFast, C24, modeSweep, phiInt, isIrreducible, modeCensus, modeAnharmonic, modeChars, modeFits, modeValues, getField, stabSplit, anhOrbit };

if (require.main === module) {
  const mode = process.argv[2] || 'self';
  if (mode === 'sweep') {
    const limit = Number(process.argv[3] || 1000000);
    const r = modeSweep(limit);
    console.log(r.sample.join('\n'));
  } else if (mode === 'census') {
    modeCensus([3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31]);
  } else if (mode === 'anh') {
    modeAnharmonic();
  } else if (mode === 'chars') {
    modeChars(Number(process.argv[3] || 1000));
  } else if (mode === 'fits') {
    modeFits();
  } else if (mode === 'values') {
    modeValues();
  } else if (mode === 'self') {
    const pps = primePowers(1000);
    console.log('prime powers <= 1000:', pps.length);
    let bad = 0;
    for (const [p, f, q] of pps) {
      const b = burnsideK4(p, f, q);
      if (b.npgl !== BigInt(npglQP(p, f, q)) || b.npsl !== BigInt(npslQP(p, f, q))) { bad++; console.log('MISMATCH', q); }
    }
    console.log('self-check prime powers <= 1000: mismatches =', bad);
  }
}

