// fastclass.js: classSize via sum-of-two-squares representation enumeration.
// Replaces the O(sqrt(M)/(2h)) y-scan of dmineq.js with factorization-based
// enumeration of all representations o^2 + b^2 = M (Gaussian integers),
// then counts those with b = 2hy (y >= 1), o >= 1, o = ±kx mod 2h.
// Semantics match dmineq.js classSize exactly (verified by regression).
//
// Modes:
//   node fastclass.js regress <hLo> <hHi>   compare vs dmineq classSize on all candidates
//   node fastclass.js bands <hLo> <hHi>     classify + fast classSize, report k3 witnesses
const { execFileSync } = require('child_process');
const DMI = '/home/user/work/k8k10/kit4/scripts/dmineq.js';

// ---- BigInt helpers
function isqrt(n) { if (n < 2n) return n; let x = BigInt(Math.floor(Math.sqrt(Number(n)))) + 1n; while (x * x > n) x = (x + n / x) / 2n; return x; }
function isSq(n) { if (n < 0n) return false; const r = isqrt(n); return r * r === n; }
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
function powmod(b, e, m) { let r = 1n; b %= m; while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; }

// ---- factorization (Pollard rho + Miller-Rabin), deterministic
function pollard(n) {
  if (n % 2n === 0n) return 2n;
  let c = 1n;
  while (true) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => (v * v + c) % n;
    while (d === 1n) { x = f(x); y = f(f(y)); if (x === y) { d = n; break; } d = gcd(x > y ? x - y : y - x, n); }
    if (d !== n && d > 1n) return d;
    c += 1n;
  }
}
function factorize(n) {
  const out = [], stack = [n];
  while (stack.length) {
    let v = stack.pop();
    if (v === 1n) continue;
    if (isSq(v)) { const r = isqrt(v); stack.push(r); stack.push(r); continue; }
    let handled = false;
    for (let p = 2n; p < 1000n; p++) { if (v % p === 0n) { if (v === p) out.push(v); else { stack.push(p); stack.push(v / p); } handled = true; break; } }
    if (handled) continue;
    let d2 = v - 1n, r = 0n;
    while (d2 % 2n === 0n) { d2 /= 2n; r++; }
    let prime = true;
    for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
      if (a % v === 0n) continue;
      let x = powmod(a, d2, v);
      if (x === 1n || x === v - 1n) continue;
      let ok = false;
      for (let i = 1n; i < r; i++) { x = x * x % v; if (x === v - 1n) { ok = true; break; } }
      if (!ok) { prime = false; break; }
    }
    if (prime) { out.push(v); continue; }
    const d = pollard(v); stack.push(d); stack.push(v / d);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}

// ---- sqrt(-1) mod p (p = 1 mod 4 prime), deterministic search
function sqrtMinus1(p) {
  const e = (p - 1n) / 4n;
  for (let a = 2n; ; a++) {
    const x = powmod(a, e, p);
    if ((x * x + 1n) % p === 0n) return x;
  }
}
// ---- Gaussian gcd: gcd(p, x+i) -> (a,b) with a^2+b^2 = p
function gaussRep(p) {
  if (p === 2n) return [1n, 1n];
  const x = sqrtMinus1(p);
  // Euclid in Z[i]: g = p + 0i, z = x + i
  let g0 = p, g1 = 0n, z0 = x, z1 = 1n;
  while (z1 !== 0n) {
    // divide g by z: q = round(g/z)
    const dn = z0 * z0 + z1 * z1;
    // g/z = (g0 z0 + g1 z1 + i(g1 z0 - g0 z1)) / dn
    let qr = g0 * z0 + g1 * z1, qi = g1 * z0 - g0 * z1;
    let m = qr / dn, n = qi / dn;
    // round to nearest
    const rm = qr - m * dn, rqi = qi - n * dn;
    if (2n * rm > dn) m += 1n; else if (-2n * rm > dn) m -= 1n;
    if (2n * rqi > dn) n += 1n; else if (-2n * rqi > dn) n -= 1n;
    const r0 = g0 - (m * z0 - n * z1), r1 = g1 - (m * z1 + n * z0);
    g0 = z0; g1 = z1; z0 = r0; z1 = r1;
  }
  // g is the gcd, norm p
  return [g0 < 0n ? -g0 : g0, g1 < 0n ? -g1 : g1];
}

// ---- Gaussian multiply
function gmul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }

// ---- fast classSize: count (o,y): o^2+(2hy)^2=M, o>=1, y>=1, o=±kx mod 2h
function classSizeFast(M, h, kx) {
  const q0 = 2 * h, twoH = BigInt(2 * h);
  const pf = factorize(M);
  const cnt = new Map();
  for (const p of pf) cnt.set(p, (cnt.get(p) || 0) + 1);
  // split primes
  const p14 = []; // 1 mod 4 primes with exponent
  let twoExp = 0, inertPart = 1n;
  for (const [p, e] of cnt) {
    if (p === 2n) { twoExp = e; continue; }
    if (p % 4n === 1n) { p14.push([p, e]); continue; }
    if (e % 2 !== 0) return 0; // no representations
    inertPart *= p ** BigInt(e / 2);
  }
  // base z: (1+i)^twoExp * inertPart
  let base = [inertPart, 0n];
  const onePlusI = [1n, 1n];
  for (let i = 0; i < twoExp; i++) base = gmul(base, onePlusI);
  // representations of each 1mod4 prime
  const reps = p14.map(([p, e]) => { const [a, b] = gaussRep(p); return { a, b, e }; });
  // enumerate c-vectors (choice of conjugate exponents)
  let k = 0;
  const seen = new Set();
  const c = reps.map(() => 0);
  while (true) {
    // compute z for this c-vector
    let z = base;
    for (let i = 0; i < reps.length; i++) {
      const { a, b, e } = reps[i];
      let f = [1n, 0n];
      for (let j = 0; j < c[i]; j++) f = gmul(f, [a, b]);
      for (let j = 0; j < e - c[i]; j++) f = gmul(f, [a, -b]);
      z = gmul(z, f);
    }
    let o = z[0] < 0n ? -z[0] : z[0], bb = z[1] < 0n ? -z[1] : z[1];
    const key = o <= bb ? o + ',' + bb : bb + ',' + o;
    if (!seen.has(key)) {
      seen.add(key);
      // two orientations (o,bb) and (bb,o); if equal, one
      const orients = o === bb ? [[o, bb]] : [[o, bb], [bb, o]];
      for (const [oo, b2] of orients) {
        if (oo < 1n) continue;
        if (b2 % twoH !== 0n) continue;
        const y = b2 / twoH;
        if (y < 1n) continue;
        const om = Number(oo % BigInt(q0));
        if (om === kx || om === (q0 - kx) % q0) k++;
      }
    }
    // next c-vector
    let i = reps.length - 1;
    while (i >= 0) { c[i]++; if (c[i] <= reps[i].e) break; c[i] = 0; i--; }
    if (i < 0) break;
  }
  return k;
}

function candidates(h) {
  const j = JSON.parse(execFileSync('node', [DMI, 'class', String(h)], { maxBuffer: 64 * 1024 * 1024 }).toString());
  return j.candidates.filter(c => !c.circleFail && !c.xintFail && c.M !== undefined);
}

// ---- certificate: full rep list for a witness (o^2+b^2=M, b=2hy)
function repsOfClass(M, h) {
  const twoH = BigInt(2 * h);
  const pf = factorize(M);
  const cnt = new Map();
  for (const p of pf) cnt.set(p, (cnt.get(p) || 0) + 1);
  const p14 = []; let twoExp = 0, inertPart = 1n;
  for (const [p, e] of cnt) {
    if (p === 2n) { twoExp = e; continue; }
    if (p % 4n === 1n) { p14.push([p, e]); continue; }
    if (e % 2 !== 0) return null;
    inertPart *= p ** BigInt(e / 2);
  }
  let base = [inertPart, 0n];
  for (let i = 0; i < twoExp; i++) base = gmul(base, [1n, 1n]);
  const reps = p14.map(([p, e]) => { const [a, b] = gaussRep(p); return { a, b, e }; });
  const seen = new Map(); // key -> {o,b}
  const c = reps.map(() => 0);
  while (true) {
    let z = base;
    for (let i = 0; i < reps.length; i++) {
      const { a, b, e } = reps[i];
      let f = [1n, 0n];
      for (let j = 0; j < c[i]; j++) f = gmul(f, [a, b]);
      for (let j = 0; j < e - c[i]; j++) f = gmul(f, [a, -b]);
      z = gmul(z, f);
    }
    let o = z[0] < 0n ? -z[0] : z[0], bb = z[1] < 0n ? -z[1] : z[1];
    const key = o <= bb ? o + ',' + bb : bb + ',' + o;
    if (!seen.has(key)) seen.set(key, { o, b: bb });
    let i = reps.length - 1;
    while (i >= 0) { c[i]++; if (c[i] <= reps[i].e) break; c[i] = 0; i--; }
    if (i < 0) break;
  }
  // all reps with b divisible by 2h (both orientations)
  const out = [];
  for (const { o, b } of seen.values()) {
    const orients = o === b ? [[o, b]] : [[o, b], [b, o]];
    for (const [oo, b2] of orients) {
      if (oo < 1n) continue;
      if (b2 % twoH !== 0n) continue;
      const y = b2 / twoH;
      if (y < 1n) continue;
      out.push({ o: oo.toString(), y: y.toString() });
    }
  }
  return { factorization: pf.map(String).join('*'), nEssentialReps: seen.size, classReps: out };
}

// ---- original y-scan classSize without cap (for independent verification)
function classSizeScan(M, h, kx, cap) {
  const q0 = 2 * h, twoH = BigInt(2 * h), fourH2 = BigInt(4 * h * h);
  const ymax = Number(isqrt(M) / twoH);
  if (ymax > cap) return null;
  let k = 0;
  for (let y = 1; y <= ymax; y++) {
    const r = M - fourH2 * BigInt(y * y);
    if (r <= 0n) break;
    const o = isqrt(r);
    if (o >= 1n && o * o === r) {
      const om = Number(o % BigInt(q0));
      if (om === kx || om === (q0 - kx) % q0) k++;
    }
  }
  return k;
}

function main() {
  const mode = process.argv[2];
  const hLo = parseInt(process.argv[3]), hHi = parseInt(process.argv[4]);
  if (mode === 'regress') {
    const rows = []; let allOK = true;
    for (let h = hLo; h <= hHi; h++) {
      let n = 0, ok = 0; const bad = [];
      for (const c of candidates(h)) {
        n++;
        const kFast = classSizeFast(BigInt(c.M), h, c.kx);
        if (kFast === c.classSize) ok++; else { bad.push({ M: c.M, kOrig: c.classSize, kFast }); }
      }
      if (ok !== n) allOK = false;
      rows.push({ h, n, ok, bad });
      console.error('h=' + h + ' n=' + n + ' ok=' + ok);
    }
    console.log(JSON.stringify({ mode: 'fastclass-regress', hRange: [hLo, hHi], allOK, rows }, null, 1));
  } else if (mode === 'bands') {
    const rows = [];
    for (let h = hLo; h <= hHi; h++) {
      let n = 0, nK3 = 0; const k3 = [], sizes = [];
      for (const c of candidates(h)) {
        n++;
        const kFast = classSizeFast(BigInt(c.M), h, c.kx);
        sizes.push(kFast);
        if (kFast === 3) { nK3++; k3.push({ M: c.M, kx: c.kx, m: c.m, g: c.g, u: c.u, v: c.v }); }
      }
      sizes.sort((a, b) => a - b);
      rows.push({ h, q0: 2 * h, nCand: n, nK3, minK: sizes[0], k3, kHist: sizes.reduce((m, x) => (m[x] = (m[x] || 0) + 1, m), {}) });
      console.error('h=' + h + ' n=' + n + ' k3=' + nK3 + ' minK=' + sizes[0]);
    }
    console.log(JSON.stringify({ mode: 'fastclass-bands', hRange: [hLo, hHi], rows }, null, 1));
  } else if (mode === 'cert') {
    // certificates for all k3 witnesses in range: full class rep list +
    // independent original-scan confirmation where feasible (cap 5e6)
    const rows = [];
    for (let h = hLo; h <= hHi; h++) {
      for (const c of candidates(h)) {
        const kFast = classSizeFast(BigInt(c.M), h, c.kx);
        if (kFast !== 3) continue;
        const M = BigInt(c.M);
        const cert = repsOfClass(M, h);
        const inClass = cert.classReps.filter(r => { const om = Number(BigInt(r.o) % BigInt(2 * h)); return om === c.kx || om === (2 * h - c.kx) % (2 * h); });
        const kScan = classSizeScan(M, h, c.kx, 5e6);
        rows.push({ h, M: c.M, kx: c.kx, u: c.u, v: c.v, factorization: cert.factorization, nEssentialReps: cert.nEssentialReps, nClassReps: cert.classReps.length, nInClass: inClass.length, classRepOMods: cert.classReps.map(r => { const om = Number(BigInt(r.o) % BigInt(2 * h)); return om; }), kScanConfirmed: kScan === null ? null : (kScan === 3), triple: { A: c.A, y: c.y } });
        console.error('h=' + h + ' M=' + c.M + ' nInClass=' + inClass.length + ' scan=' + (kScan === null ? 'skip' : kScan));
      }
    }
    console.log(JSON.stringify({ mode: 'fastclass-cert', hRange: [hLo, hHi], rows }, null, 1));
  }
}
main();
