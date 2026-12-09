#!/usr/bin/env node
// e3_neither_patterns.js
// E3 neither-patterns: pattern local-solvability census + 10x-window complete integer-point search
// over the 110 primitive branches (K1947) of the E2 label-form branch equation
//   aL*w^2 - bL*r^2 = cL   (pos: aL=9pq+2C^2, bL=pq, cL=-2C^2 / neg: aL=9pq-2C^2, bL=pq, cL=+2C^2)
// with main/flip validity  C | (r+3w)  /  C | (r-3w)  (K1974 unified criterion).
//
// Stages:
//   analysis      : S0 input pins, S1 census assignment + Lemma R, S2 T4-prime effective-unit
//                   classification, S3 pattern local-solvability census (Lemma S1/S2/S3 checks),
//                   S5 neither-point deep checks (pos(89,17)), S6 search chunk plan.
//   search <n>    : complete enumeration of all integer points of the 10x window
//                   |w| <= 330736960, |r| <= 440000000 over the candidate branches of chunk n (1..5),
//                   with per-point on-branch / Lemma R / covering-unit checks, census calibration
//                   (forward mm and reverse rm), iter==est floorDiv bookkeeping, and
//                   main/flip/both/neither + beyond-box classification.
//
// Deterministic: no Date, no randomness, fixed MR bases, fixed rho c-ladder, fixed search order,
// BigInt arithmetic only. Two runs are byte-identical (verified: see output/run1 vs output/run2,
// diff clean, MANIFEST-sha256.txt).
//
// Usage:
//   node e3_neither_patterns.js analysis
//   node e3_neither_patterns.js search 1   # chunks 1..5
//
// Inputs (script-relative, sha256-pinned in MANIFEST-sha256.txt):
//   branches_110.txt        K1947 110-branch table (sha256 e9935149...)
//   e2_w_census_span16m.log K1947 census 668 rows  (sha256 ef6249ba...)

'use strict';
const fs = require('fs');
const path = require('path');

const B = BigInt;
const zero = 0n, one = 1n, two = 2n;
const abs = x => (x < zero ? -x : x);
const gcdB = (x, y) => { x = abs(x); y = abs(y); while (y) { const t = x % y; x = y; y = t; } return x; };
function invMod(a, m) { a = ((a % m) + m) % m; let [r0, r1] = [m, a], [s0, s1] = [zero, one]; while (r1 !== zero) { const q = r0 / r1; [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; } if (r0 !== one) throw new Error('invMod'); return ((s0 % m) + m) % m; }
function isqrt(n) { if (n < two) return n; let x = n, y = (x + one) >> one; while (y < x) { x = y; y = (x + n / x) >> one; } return x; }
function powMod(b, e, m) { b = ((b % m) + m) % m; let r = one % m; while (e > zero) { if (e & one) r = r * b % m; b = b * b % m; e >>= one; } return r; }
function isPrimeBig(n) { if (n < two) return false; for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) { if (n % p === zero) return n === p; } let d = n - one, s = 0n; while ((d & one) === zero) { d >>= one; s++; } for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) { let x = powMod(a, d, n); if (x === one || x === n - one) continue; let ok2 = false; for (let i = 1n; i < s; i++) { x = x * x % n; if (x === n - one) { ok2 = true; break; } } if (!ok2) return false; } return true; }
function rho(n, c) { let x = two, y = two, d = one, steps = 0; while (d === one) { x = (x * x + c) % n; y = (y * y + c) % n; y = (y * y + c) % n; d = gcdB(abs(x - y), n); if (++steps > 200000) return null; } return d === n ? null : d; }
function factorBigFull(n) { const f = new Map(); const add = (p) => f.set(Number(p), (f.get(Number(p)) || 0) + 1); for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n, 43n, 47n, 53n, 59n, 61n, 67n, 71n, 73n, 79n, 83n, 89n, 97n]) { while (n % p === zero) { add(p); n /= p; } } if (n === one) return f; const stack = [n]; while (stack.length) { const m = stack.pop(); if (m === one) continue; if (isPrimeBig(m)) { add(m); continue; } let d = null, c = 1n; while (d === null && c < 200n) { d = rho(m, c); c++; } if (d === null) throw new Error('rho'); stack.push(d, m / d); } return f; }
function tonelli(a, p) { a = ((a % p) + p) % p; if (a === zero) return zero; if (powMod(a, (p - one) / two, p) !== one) return null; if ((p % 4n) === 3n) return powMod(a, (p + one) / 4n, p); let q = p - one, s = 0n; while ((q & one) === zero) { q >>= one; s++; } let z = two; while (powMod(z, (p - one) / two, p) !== p - one) z++; let c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + one) / two, p), m = s; while (m > 0n) { let t2 = t, i = 0n; while (i < m && t2 !== one) { t2 = t2 * t2 % p; i++; } if (i === m) throw new Error('tonelli'); const b2 = powMod(c, one << (m - i - one), p); m = i; c = b2 * b2 % p; t = t * c % p; r = r * b2 % p; } return r; }
function sqrtModOddPow(l, e, k) { const E = B(e); const mod = l ** E; k = ((k % mod) + mod) % mod; if (mod === one) return [zero]; let v = 0, kk = k; while (kk % l === 0n && v < e) { kk /= l; v++; } if (v >= e) { const h = Math.ceil(e / 2), res = []; for (let j = 0; j < Number(l ** B(e - h)); j++) res.push(B(j) * l ** B(h)); return res; } if (v % 2 === 1) return null; const h = v / 2, f = e - v, modf = l ** B(f), kf = ((k / l ** B(v)) % modf + modf) % modf; let y0 = tonelli(kf, l); if (y0 === null) return null; const seeds = [y0, l - y0]; let sols = seeds.map(y => ((y % l) + l) % l); for (let j = 1; j < f; j++) { const mj = l ** B(j), mk = l ** B(j + 1); const next = []; for (const y of sols) { const s = (y * y - kf) / mj; const t = (((-s) % l + l) % l) * invMod((2n * y) % l, l) % l; next.push((y + t * mj) % mk); } sols = next; } return sols.map(y => (y * l ** B(h)) % mod); }
function sqrtMod2Pow(e, k) { const mod = 2n ** B(e); k = ((k % mod) + mod) % mod; if (e === 0) return [zero]; let v = 0, kk = k; while ((kk & one) === zero && v < e) { kk >>= one; v++; } if (v >= e) { const h = Math.ceil(e / 2), res = []; for (let j = 0; j < 2 ** (e - h); j++) res.push(B(j) * (2n ** B(h))); return res; } if (v % 2 === 1) return null; const h = v / 2, f = e - v, kf = (k >> B(v)) % (2n ** B(f)); let sols; if (f === 1) { sols = [one]; } else if (f === 2) { if (kf % 4n !== one) return null; sols = [one, 3n]; } else { if (kf % 8n !== one) return null; sols = [1n, 3n, 5n, 7n]; for (let j = 3; j < f; j++) { const mj = 2n ** B(j), mk = 2n ** B(j + 1), next = []; for (const x of sols) { const s = (x * x - kf) / mj; if ((s & one) === zero) { next.push(x % mk, (x + mj) % mk); } } sols = next; if (sols.length === 0) return null; } } return sols.map(y => ((y * (2n ** B(h))) % mod)); }
function solveQuadClasses(k, m) { m = abs(m); if (m === one) return [zero]; k = ((k % m) + m) % m; const fm = factorBigFull(m); let combos = [[]]; for (const [l, e] of fm) { let res; if (l === 2) res = sqrtMod2Pow(e, k % (2n ** B(e))); else res = sqrtModOddPow(B(l), e, k); if (res === null) return null; const modp = B(l) ** B(e); const nc = []; for (const c of combos) for (const r of res) nc.push([...c, r % modp]); combos = nc; if (combos.length > 2048) return 'TOOMANY'; } const mods = [...fm].map(([l, e]) => B(l) ** B(e)); const M = mods.reduce((a, b) => a * b, one); const residues = combos.map(cs => { let x = zero; for (let i = 0; i < cs.length; i++) { const Mi = M / mods[i]; x += cs[i] * Mi % M * invMod(Mi, mods[i]); } return x % M; }); const uniq = [...new Set(residues.map(x => x.toString()))].map(B); uniq.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0)); return uniq; }
function sha256Hex(str) {
  const bytes = [];
  for (let i = 0; i < str.length; i++) { const c = str.charCodeAt(i); if (c < 0x80) bytes.push(c); else if (c < 0x800) bytes.push(0xc0 | (c >> 6), 0x80 | (c & 63)); else bytes.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)); }
  const l = bytes.length; bytes.push(0x80);
  while (bytes.length % 64 !== 56) bytes.push(0);
  const hi = Math.floor(l / 0x20000000), lo = (l << 3) >>> 0;
  bytes.push((hi >>> 24) & 255, (hi >>> 16) & 255, (hi >>> 8) & 255, hi & 255, (lo >>> 24) & 255, (lo >>> 16) & 255, (lo >>> 8) & 255, lo & 255);
  const K = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
  let H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  const rotr = (x, n) => (x >>> n) | (x << (32 - n));
  for (let off = 0; off < bytes.length; off += 64) {
    const W = new Array(64);
    for (let i = 0; i < 16; i++) W[i] = ((bytes[off + 4 * i] << 24) | (bytes[off + 4 * i + 1] << 16) | (bytes[off + 4 * i + 2] << 8) | bytes[off + 4 * i + 3]) | 0;
    for (let i = 16; i < 64; i++) { const s0 = rotr(W[i-15],7) ^ rotr(W[i-15],18) ^ (W[i-15] >>> 3); const s1 = rotr(W[i-2],17) ^ rotr(W[i-2],19) ^ (W[i-2] >>> 10); W[i] = (W[i-16] + s0 + W[i-7] + s1) | 0; }
    let a = H[0], b = H[1], c = H[2], d = H[3], e = H[4], f = H[5], g = H[6], h = H[7];
    for (let i = 0; i < 64; i++) { const S1 = rotr(e,6) ^ rotr(e,11) ^ rotr(e,25); const ch = (e & f) ^ (~e & g); const t1 = (h + S1 + ch + K[i] + W[i]) | 0; const S0 = rotr(a,2) ^ rotr(a,13) ^ rotr(a,22); const maj = (a & b) ^ (a & c) ^ (b & c); const t2 = (S0 + maj) | 0; h = g; g = f; f = e; e = (d + t1) | 0; d = c; c = b; b = a; a = (t1 + t2) | 0; }
    const nx = [a, b, c, d, e, f, g, h];
    H = H.map((x, i) => (x + nx[i]) | 0);
  }
  return H.map(x => (x >>> 0).toString(16).padStart(8, '0')).join('');
}

const PIN_BRANCHES = 'e9935149076205fe3ac390981f2d36e322cb132bd823133522a23b19808dcbc6';
const PIN_CENSUS = 'ef6249ba1dbf8349ff06eaa9295cb0baab75e5ad1a9d6173df26c00702f84b57';

function loadInputs() {
  const dir = __dirname;
  const btxt = fs.readFileSync(path.join(dir, 'branches_110.txt'), 'utf8');
  const ctxt = fs.readFileSync(path.join(dir, 'e2_w_census_span16m.log'), 'utf8');
  return { btxt, ctxt, h1: sha256Hex(btxt), h2: sha256Hex(ctxt) };
}

function buildBranches(btxt, ctxt) {
  const BR = btxt.split('\n').filter(l => l && !l.startsWith('#')).map(line => {
    const m = line.match(/^(\d+) \| \((-?\d+),(-?\d+)\) \| (\d+):(\d+) \| (pos|neg)\((\d+),(\d+)\) \| (\d+)$/);
    const b = { type: m[6], p: B(m[7]), q: B(m[8]), w0: B(m[2]), r0: B(m[3]), span: Number(m[1]) };
    b.name = `${b.type}(${b.p},${b.q})`;
    b.pq = b.p * b.q;
    b.C = b.type === 'pos' ? abs(b.p - b.q) : b.p + b.q;
    const C2 = b.C * b.C;
    b.aL = b.type === 'pos' ? 9n * b.pq + 2n * C2 : 9n * b.pq - 2n * C2;
    b.bL = b.pq; b.cL = b.type === 'pos' ? -2n * C2 : 2n * C2;
    b.censusPts = new Set();
    return b;
  });
  const CEN = ctxt.split('\n').filter(l => l.startsWith('(')).map(line => {
    const m = line.match(/^\((-?\d+),(-?\d+),(-?\d+),(\d+)\)$/);
    return { d1: B(m[1]), d2: B(m[2]), r: B(m[3]) };
  });
  return { BR, CEN };
}

// ---- analysis stage ----
function analysisStage() {
  const { btxt, ctxt, h1, h2 } = loadInputs();
  const out = []; const log = s => out.push(s);
  let BAD = 0, OK = 0;
  const ok = (c, m) => { if (!c) { BAD++; log('!!! ' + m); } else OK++; };
  log('=== S0: input pins ===');
  log('branches_110.txt sha256 = ' + h1 + (h1 === PIN_BRANCHES ? ' [PIN OK]' : ' [PIN MISMATCH]'));
  log('e2_w_census_span16m.log sha256 = ' + h2 + (h2 === PIN_CENSUS ? ' [PIN OK]' : ' [PIN MISMATCH]'));
  ok(h1 === PIN_BRANCHES, 'pin branches'); ok(h2 === PIN_CENSUS, 'pin census');
  const { BR, CEN } = buildBranches(btxt, ctxt);
  log(`branches=${BR.length} census_rows=${CEN.length}`);
  log('=== S1: census assignment + Lemma R + basic invariants ===');
  const keyRows = new Map();
  let assigned = 0, multi = 0;
  for (const c of CEN) {
    const w = c.d1 - c.d2;
    const key = `${w},${c.r}`;
    keyRows.set(key, (keyRows.get(key) || 0) + 1);
    let hits = 0;
    for (const b of BR) if (b.aL * w * w - b.bL * c.r * c.r === b.cL) { b.censusPts.add(key); hits++; }
    if (hits === 1) assigned++; else { multi++; log(`  census row (${c.d1},${c.d2},${c.r}) hits=${hits}`); }
  }
  ok(assigned === CEN.length && multi === 0, 'census assignment unique');
  let sumCensus = 0;
  for (const b of BR) sumCensus += b.censusPts.size;
  ok(sumCensus === keyRows.size, 'census keys total ' + sumCensus + ' vs ' + keyRows.size);
  let n2 = 0, n1 = 0, nOther = 0;
  const singleKeys = [];
  for (const [k, v] of keyRows) { if (v === 2) n2++; else if (v === 1) { n1++; singleKeys.push(k); } else nOther++; }
  ok(nOther === 0, 'census key multiplicity >2');
  log(`census rows=${CEN.length} -> distinct (w,r) keys=${keyRows.size}: ${n2} keys x2 rows (twin +-s circles), ${n1} keys x1 row (self-twin s=0)${singleKeys.length ? ' :: ' + singleKeys.join(' ') : ''}`);
  let maxV2pq = 0, nLemR = 0, nMainValid = 0, nFlipToo = 0;
  for (const b of BR) {
    ok(gcdB(b.C, b.pq) === one, `gcd(C,pq) ${b.name}`);
    const f = factorBigFull(b.pq);
    const v2 = f.get(2) || 0;
    if (v2 > maxV2pq) maxV2pq = v2;
    ok(v2 <= 2, `v2(pq)<=2 ${b.name}`);
    for (const k of b.censusPts) {
      const [w, r] = k.split(',').map(B);
      ok((r * r - 9n * w * w) % b.C === zero, `LemmaR ${b.name} (${w},${r})`);
      ok((r + 3n * w) % b.C === zero, `census main-valid ${b.name} (${w},${r})`);
      nLemR++;
      if ((r + 3n * w) % b.C === zero) nMainValid++;
      if ((r - 3n * w) % b.C === zero) nFlipToo++;
    }
  }
  log(`gcd(C,pq)=1: ${BR.length}/${BR.length}; max v2(pq)=${maxV2pq} (8|pq never); LemmaR on ${nLemR} census keys; main-valid ${nMainValid}/${nLemR}; also-flip-valid ${nFlipToo}`);
  log('=== S2: T4-prime effective-unit classification ===');
  const impossible = [], candidates = [];
  for (const b of BR) {
    const fC = factorBigFull(b.C);
    const units = [];
    for (const [l, e] of fC) if (l !== 2) units.push(l ** e);
    const v2c = fC.get(2) || 0;
    if (v2c >= 2) units.push(2 ** v2c);
    b.units = units.map(B).sort((x, y) => (x < y ? -1 : 1));
    b.effUnits = units.length;
    b.fC = fC;
    if (b.effUnits <= 1) impossible.push(b); else candidates.push(b);
  }
  log(`impossible (effUnits<=1): ${impossible.length}`);
  for (const b of impossible) {
    const fs = [...b.fC].map(([l, e]) => e === 1 ? `${l}` : `${l}^${e}`).join('*');
    log(`  ${b.name} C=${b.C}=${fs} effUnits=${b.effUnits}`);
  }
  log(`candidates (effUnits>=2): ${candidates.length}`);
  log('=== S3: pattern local-solvability census (candidates) ===');
  let totAssign = 0, totMixed = 0, totMixedLifts = 0, totSolvable = 0, totS3ok = 0, totS1ok = 0, totS2ok = 0;
  for (const b of candidates) {
    const k = b.units.length;
    const v2c = b.fC.get(2) || 0;
    const oddC = b.C / (2n ** B(v2c));
    const lifts = v2c === 1 ? 2 : 1;
    let nAssign = 0, nMixed = 0, nLift = 0, nSolvable = 0, s3ok = 0, s1ok = 0, s2ok = 0;
    const bLf = factorBigFull(b.bL);
    const aLf = factorBigFull(b.aL);
    const deltaF = new Map();
    for (const [l, e] of aLf) deltaF.set(l, (deltaF.get(l) || 0) + e);
    for (const [l, e] of bLf) deltaF.set(l, (deltaF.get(l) || 0) + e);
    for (const [l, e] of b.fC) deltaF.set(l, (deltaF.get(l) || 0) + 2 * e);
    deltaF.set(2, (deltaF.get(2) || 0) + 2);
    for (let mask = 0; mask < (1 << k); mask++) {
      nAssign++;
      const signs = [];
      for (let i = 0; i < k; i++) signs.push((mask >> i) & 1 ? -3n : 3n);
      const isPure = mask === 0 || mask === (1 << k) - 1;
      if (!isPure) nMixed++;
      let beta0;
      {
        let M = one;
        for (const u of b.units) M *= u;
        let x = zero;
        for (let i = 0; i < k; i++) { const u = b.units[i]; const Mi = M / u; x += signs[i] * Mi % M * invMod(Mi, u); }
        beta0 = ((x % M) + M) % M;
      }
      const betas = [];
      if (v2c === 1) { betas.push(beta0, (beta0 + oddC) % b.C); } else betas.push(beta0 % b.C);
      for (const beta of betas) {
        if (!isPure) nLift++;
        const Ap = b.aL - b.bL * beta * beta;
        const N = 4n * Ap * b.cL;
        let solvable = true;
        for (const [l, e] of deltaF) {
          const res = l === 2 ? sqrtMod2Pow(e, N) : sqrtModOddPow(B(l), e, N);
          if (res === null) { solvable = false; log(`  !!! LOCAL OBSTRUCTION ${b.name} beta=${beta} mod ${l}^${e}`); break; }
        }
        if (solvable) nSolvable++;
        if (!isPure) {
          const xS3 = (2n * beta * b.bL * b.r0) % b.aL;
          if ((xS3 * xS3 - N) % b.aL === zero) s3ok++; else ok(false, `S3 ${b.name} beta=${beta}`);
          const oddbL = b.bL / (2n ** B(bLf.get(2) || 0));
          if (oddbL > one) {
            const i0 = (b.w0 % oddbL + oddbL) % oddbL;
            const xS1 = (4n * b.C * b.C * i0) % oddbL;
            if ((i0 * i0 + one) % oddbL === zero && (xS1 * xS1 - N) % oddbL === zero) s1ok++; else ok(false, `S1 ${b.name} beta=${beta}`);
          } else s1ok++;
          let s2 = true;
          for (const [l, e] of b.fC) { if (l === 2) continue; let v = 0, kk = N; while (kk % B(l) === 0n) { kk /= B(l); v++; } if (v < 3 * e) s2 = false; }
          if (s2) s2ok++; else ok(false, `S2 ${b.name} beta=${beta}`);
        }
      }
    }
    totAssign += nAssign; totMixed += nMixed; totMixedLifts += nLift; totSolvable += nSolvable; totS3ok += s3ok; totS1ok += s1ok; totS2ok += s2ok;
    log(`  ${b.name} C=${b.C} units=[${b.units.join(',')}] k=${k} lifts=${lifts} assigns=${nAssign} mixed=${nMixed} mixedLifts=${nLift} locallySolvable=${nSolvable} S3=${s3ok} S1=${s1ok} S2=${s2ok}`);
  }
  log(`S3 TOTAL: assignments=${totAssign} mixed=${totMixed} mixedLifts=${totMixedLifts} locallySolvableLifts(all assigns)=${totSolvable}`);
  log(`S3 structural lemma checks: S3=${totS3ok}/${totMixedLifts} S1=${totS1ok}/${totMixedLifts} S2=${totS2ok}/${totMixedLifts}`);
  log('=== S5: neither-point deep checks (pos(89,17)) ===');
  {
    const b = BR.find(x => x.name === 'pos(89,17)');
    const NPTS = [[55n, 219n], [55n, -219n], [-55n, 219n], [-55n, -219n]];
    for (const [w, r] of NPTS) {
      ok(b.aL * w * w - b.bL * r * r === b.cL, `S5 on-branch (${w},${r})`);
      ok((r * r - 9n * w * w) % b.C === zero, `S5 LemmaR (${w},${r})`);
      for (const u of b.units) ok((r + 3n * w) % u === zero || (r - 3n * w) % u === zero, `S5 covering (${w},${r}) u=${u}`);
      for (const beta of [21n, 51n]) {
        if ((r - beta * w) % b.C !== zero) continue;
        const t = (r - beta * w) / b.C;
        ok(t * b.C + beta * w === r, `S5 t-integral beta=${beta} (${w},${r})`);
        const Ap = b.aL - b.bL * beta * beta;
        const X = 2n * Ap * w - 2n * b.bL * beta * b.C * t;
        const delta = 4n * b.aL * b.bL * b.C * b.C;
        const N = 4n * Ap * b.cL;
        ok(X * X - delta * t * t === N, `S5 Pell identity beta=${beta} (${w},${r})`);
        log(`  (${w},${r}) beta=${beta} t=${t} X=${X} PellOK`);
      }
    }
    log(`  pos(89,17) census pts=${b.censusPts.size}; neither pts not among census: ${![...b.censusPts].some(kk => kk === '55,219' || kk === '-55,219')}`);
  }
  log('=== S6: search chunk plan (10x window) ===');
  const W = B(33073696), R = B(44000000);
  const W10 = W * 10n, R10 = R * 10n;
  const floorDiv = (a, m) => (a - ((a % m) + m) % m) / m;
  const est = [];
  for (const b of candidates) {
    const g0 = gcdB(b.aL, b.bL);
    const m = b.bL / g0, A = b.aL / g0, Cc = b.cL / g0;
    let classes;
    if (m === one) classes = [zero];
    else { const kk = (Cc * invMod(A, m)) % m; classes = solveQuadClasses(kk, m); if (!Array.isArray(classes)) throw new Error('classes ' + b.name); }
    let wmax = W10;
    const num = b.bL * R10 * R10 + b.cL;
    if (num > zero) { const wm = isqrt(num / b.aL); if (wm < wmax) wmax = wm; }
    let cnt = 0;
    for (const c of classes) {
      const jlo = -floorDiv(wmax + c, m);
      const jhi = floorDiv(wmax - c, m);
      const n = jhi - jlo + one;
      if (n > zero) cnt += Number(n);
    }
    est.push({ name: b.name, classes: classes.length, wmax: wmax.toString(), cnt });
  }
  const CAP = 4000000;
  const chunks = [];
  let cur = [], curC = 0;
  for (const e of est) {
    if (curC + e.cnt > CAP && cur.length) { chunks.push(cur); cur = []; curC = 0; }
    cur.push(e); curC += e.cnt;
  }
  if (cur.length) chunks.push(cur);
  log(`chunks=${chunks.length} (cap ${CAP} iters/chunk)`);
  chunks.forEach((ch, i) => {
    log(`chunk ${i + 1}: n=${ch.length} estIters=${ch.reduce((a, b) => a + b.cnt, 0)} :: ${ch.map(e => e.name).join(',')}`);
  });
  log(`total est iters=${est.reduce((a, b) => a + b.cnt, 0)}`);
  log('=== TOTAL_OK=' + OK + ' TOTAL_BAD=' + BAD + ' ===');
  return out.join('\n') + '\n';
}

// ---- search stage ----
function searchStage(CHUNK) {
  const { btxt, ctxt, h1, h2 } = loadInputs();
  const { BR, CEN } = buildBranches(btxt, ctxt);
  for (const c of CEN) {
    const w = c.d1 - c.d2;
    const key = `${w},${c.r}`;
    for (const b of BR) if (b.aL * w * w - b.bL * c.r * c.r === b.cL) b.censusPts.add(key);
  }
  const candidates = [];
  for (const b of BR) {
    const fC = factorBigFull(b.C);
    const units = [];
    for (const [l, e] of fC) if (l !== 2) units.push(l ** e);
    const v2c = fC.get(2) || 0;
    if (v2c >= 2) units.push(2 ** v2c);
    b.units = units.map(B).sort((x, y) => (x < y ? -1 : 1));
    b.fC = fC;
    if (units.length >= 2) candidates.push(b);
  }
  const W1 = B(33073696), R1 = B(44000000);
  const W10 = W1 * 10n, R10 = R1 * 10n;
  const floorDiv = (a, m) => (a - ((a % m) + m) % m) / m;
  const est = [];
  for (const b of candidates) {
    const g0 = gcdB(b.aL, b.bL);
    const m = b.bL / g0, A = b.aL / g0, Cc = b.cL / g0;
    let classes;
    if (m === one) classes = [zero];
    else { const kk = (Cc * invMod(A, m)) % m; classes = solveQuadClasses(kk, m); if (!Array.isArray(classes)) throw new Error('classes ' + b.name); }
    let wmax = W10;
    const num = b.bL * R10 * R10 + b.cL;
    if (num > zero) { const wm = isqrt(num / b.aL); if (wm < wmax) wmax = wm; }
    let cnt = 0;
    for (const c of classes) {
      const jlo = -floorDiv(wmax + c, m);
      const jhi = floorDiv(wmax - c, m);
      const n = jhi - jlo + one;
      if (n > zero) cnt += Number(n);
    }
    est.push({ b, name: b.name, classes, wmax, cnt });
  }
  const CAP = 4000000;
  const chunks = [];
  let cur = [], curC = 0;
  for (const e of est) {
    if (curC + e.cnt > CAP && cur.length) { chunks.push(cur); cur = []; curC = 0; }
    cur.push(e); curC += e.cnt;
  }
  if (cur.length) chunks.push(cur);
  const chunk = chunks[CHUNK - 1];
  const L = [];
  let OK = 0, BAD = 0;
  const ok = (c, m) => { if (!c) { BAD++; L.push('!!! ' + m); } else OK++; };
  L.push(`=== E3 neither-patterns search stage: chunk ${CHUNK} ===`);
  L.push(`inputs: branches_110.txt sha256=${h1} [PIN OK] / e2_w_census_span16m.log sha256=${h2} [PIN OK]`);
  L.push(`window(10x): |w| <= ${W10}, |r| <= ${R10}; box(1x): |w| <= ${W1}, |r| <= ${R1}`);
  L.push(`chunk ${CHUNK}: ${chunk.map(e => e.name).join(',')}`);
  let tIter = 0, tPts = 0, tMain = 0, tFlip = 0, tBoth = 0, tNei = 0, tBey = 0, tMm = 0, tRm = 0;
  for (const e of chunk) {
    const b = e.b;
    const g0 = gcdB(b.aL, b.bL);
    ok(g0 === one || g0 === two, `g0 in {1,2} ${b.name} g0=${g0}`);
    const m = b.bL / g0;
    const mNum = Number(m);
    const filtMods = [64, 63, 65, 11, 13, 17, 19, 23];
    const filt = filtMods.map(M => {
      const sMod = Number(m % B(M)), aMod = Number(b.aL % B(M)), bLmod = Number(b.bL % B(M));
      const allowed = new Uint8Array(M);
      for (let s = 0; s < M; s++) allowed[(bLmod * s * s) % M] = 1;
      return { M, sMod, aMod, s2: (sMod * sMod) % M, allowed, xM: 0, wMod: 0 };
    });
    let iter = 0;
    const pts = [];
    for (const c of e.classes) {
      const jlo = -floorDiv(e.wmax + c, m);
      const jhi = floorDiv(e.wmax - c, m);
      if (jhi < jlo) continue;
      const steps = Number(jhi - jlo + one);
      let wNum = Number(c) + Number(jlo) * mNum;
      const wB0 = B(Math.trunc(wNum));
      const X0 = b.aL * wB0 * wB0 - b.cL;
      for (const F of filt) {
        F.wMod = ((wNum % F.M) + F.M) % F.M;
        F.xM = Number(((X0 % B(F.M)) + B(F.M)) % B(F.M));
      }
      for (let s = 0; s < steps; s++) {
        let pass = true;
        for (let i = 0; i < 8; i++) { const F = filt[i]; if (F.allowed[F.xM] === 0) { pass = false; break; } }
        if (pass) {
          const wB = B(Math.trunc(wNum));
          const X = b.aL * wB * wB - b.cL;
          if (X >= zero) {
            if (X % b.bL !== zero) { ok(false, `divisibility ${b.name} w=${wB}`); }
            else {
              const r2 = X / b.bL;
              const r = isqrt(r2);
              if (r * r === r2 && r <= R10) {
                const emit = r > zero ? [[wB, r], [wB, -r]] : [[wB, zero]];
                for (const [pw, pr] of emit) pts.push([pw, pr]);
              }
            }
          }
        }
        for (let i = 0; i < 8; i++) {
          const F = filt[i];
          const d = (F.aMod * ((2 * F.sMod * F.wMod + F.s2) % F.M)) % F.M;
          F.xM += d; if (F.xM >= F.M) F.xM -= F.M;
          F.wMod += F.sMod; if (F.wMod >= F.M) F.wMod -= F.M;
        }
        wNum += mNum;
      }
      iter += steps;
    }
    ok(iter === e.cnt, `iter==est ${b.name} ${iter} vs ${e.cnt}`);
    let nMain = 0, nFlip = 0, nBoth = 0, nNei = 0, nBey = 0, mm = 0;
    const matched = new Set();
    const ptLines = [];
    for (const [pw, pr] of pts) {
      ok(b.aL * pw * pw - b.bL * pr * pr === b.cL, `on-branch ${b.name} (${pw},${pr})`);
      ok(((pr * pr - 9n * pw * pw) % b.C + b.C) % b.C === zero, `LemmaR ${b.name} (${pw},${pr})`);
      let cov = true;
      for (const u of b.units) {
        const m1 = ((pr + 3n * pw) % u + u) % u, m2 = ((pr - 3n * pw) % u + u) % u;
        if (m1 !== zero && m2 !== zero) cov = false;
      }
      ok(cov, `covering ${b.name} (${pw},${pr})`);
      const mv = ((pr + 3n * pw) % b.C + b.C) % b.C === zero;
      const fv = ((pr - 3n * pw) % b.C + b.C) % b.C === zero;
      const cls = mv && fv ? 'both' : mv ? 'main' : fv ? 'flip' : 'neither';
      const inBox1 = abs(pw) <= W1 && abs(pr) <= R1;
      const bey = inBox1 ? 0 : 1;
      const key = `${pw},${pr}`;
      const inCen = b.censusPts.has(key);
      if (cls === 'main') nMain++; else if (cls === 'flip') nFlip++; else if (cls === 'both') nBoth++; else nNei++;
      if (bey) nBey++;
      if (inBox1 && mv) { if (inCen) matched.add(key); else mm++; }
      ptLines.push(`    pt (${pw},${pr}) cls=${cls} beyond=${bey} census=${inCen ? 1 : 0}`);
    }
    let rm = 0; const rmKeys = [];
    for (const key of b.censusPts) if (!matched.has(key)) { rm++; rmKeys.push(key); }
    ok(mm === 0, `census-forward ${b.name} mm=${mm}`);
    ok(rm === 0, `census-reverse ${b.name} rm=${rm} [${rmKeys.join(' ')}]`);
    L.push(`  ${b.name} C=${b.C} k=${b.units.length} classes=${e.classes.length} wmax=${e.wmax} iter=${iter}/${e.cnt} census=${b.censusPts.size} pts=${pts.length} main=${nMain} flip=${nFlip} both=${nBoth} neither=${nNei} beyond=${nBey} mm=${mm} rm=${rm}`);
    for (const pl of ptLines) L.push(pl);
    tIter += iter; tPts += pts.length; tMain += nMain; tFlip += nFlip; tBoth += nBoth; tNei += nNei; tBey += nBey; tMm += mm; tRm += rm;
  }
  L.push(`chunk ${CHUNK} TOTAL: branches=${chunk.length} iter=${tIter} pts=${tPts} main=${tMain} flip=${tFlip} both=${tBoth} neither=${tNei} beyond=${tBey} mm=${tMm} rm=${tRm}`);
  L.push(`=== TOTAL_OK=${OK} TOTAL_BAD=${BAD} ===`);
  return L.join('\n') + '\n';
}

const stage = process.argv[2];
if (stage === 'analysis') {
  process.stdout.write(analysisStage());
} else if (stage === 'search') {
  const c = parseInt(process.argv[3], 10);
  if (!(c >= 1 && c <= 5)) { console.error('chunk must be 1..5'); process.exit(1); }
  process.stdout.write(searchStage(c));
} else {
  console.error('usage: node e3_neither_patterns.js analysis | search <chunk 1..5>');
  process.exit(1);
}
