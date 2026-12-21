#!/usr/bin/env node
// corn_build_seg.js — segmented builder for the scan4q.js corn cache format.
// 高速レーン s11 1945z. scan4q.js's inline cache builder allocates a b/2 sieve
// (1 GB at b=2e9) and OOMs under the 1.04 GB cgroup, so this script builds
// the same flat (p, x, y) uint32-LE cache in windows.
//
// Reproduces the scan4q.js cache byte-exactly (validated against the
// published corn-4e8.bin: sha256 match for [5, 4e8]).
// Modes:
//   build: node corn_build_seg.js --lo 5 --hi 400000000 --corn cache.bin [--win 33554432]
//     (fresh file; lo must be odd)
//   append: --append with --lo > last prime in the cache; appends [lo, hi].
'use strict';

function parseArgs() {
  const a = { lo: null, hi: null, corn: null, win: 33554432, append: false };
  const argv = process.argv.slice(2);
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--lo') a.lo = parseInt(argv[++i], 10);
    else if (argv[i] === '--hi') a.hi = parseInt(argv[++i], 10);
    else if (argv[i] === '--corn') a.corn = argv[++i];
    else if (argv[i] === '--win') a.win = parseInt(argv[++i], 10);
    else if (argv[i] === '--append') a.append = true;
    else throw new Error('unknown arg ' + argv[i]);
  }
  if (!(a.lo >= 3) || !(a.hi >= a.lo) || !a.corn) throw new Error('need --lo --hi --corn');
  if (a.lo % 2 === 0) throw new Error('lo must be odd');
  return a;
}

// ---------- exact mulmod (p < 2^31) — verbatim from scan4q.js ----------
function mulmod(a, b, p) {
  const b1 = Math.floor(b / 0x8000), b0 = b % 0x8000;
  return (((a * b1) % p) * 0x8000 + a * b0) % p;
}

function sqrtModP(a, p) {
  if (p === 2) return a % 2;
  a = ((a % p) + p) % p;
  if (a === 0) return 0;
  const pow = (x, e) => { let r = 1; x %= p; while (e) { if (e & 1) r = mulmod(r, x, p); x = mulmod(x, x, p); e >>= 1; } return r; };
  if (pow(a, (p - 1) / 2) !== 1) return null;
  if (p % 4 === 3) return pow(a, (p + 1) / 4);
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (pow(z, (p - 1) / 2) !== p - 1) z++;
  let c = pow(z, q), x = pow(a, (q + 1) / 2), t = pow(a, q), m = s;
  let guard = 0;
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = mulmod(t2, t2, p); i++; }
    let b = c;
    for (let j = 0; j < m - i - 1; j++) b = mulmod(b, b, p);
    x = mulmod(x, b, p);
    t = mulmod(t, mulmod(b, b, p), p);
    c = mulmod(b, b, p);
    m = i;
    if (++guard > 40) throw new Error('tonelli non-convergence p=' + p);
  }
  return x;
}

function isqrt(n) { let m = Math.round(Math.sqrt(n)); while (m * m > n) m--; while ((m + 1) * (m + 1) <= n) m++; return m; }

function cornacchia(p) {
  const s = sqrtModP(p - 1, p);
  if (s === null) throw new Error('cornacchia fail ' + p);
  let r0 = p, r1 = s % p;
  const lim = isqrt(p);
  let guard = 0;
  while (r1 > lim) { const t = r0 % r1; r0 = r1; r1 = t; if (++guard > 200 || r1 === 0) throw new Error('euclid ' + p); }
  const y2 = p - r1 * r1, y = isqrt(y2);
  if (r1 * r1 + y * y !== p) throw new Error('cornacchia bad ' + p);
  return [r1, y];
}

// ---------- segmented sieve over odd numbers ----------
function main() {
  const t0 = Date.now();
  const A = parseArgs();
  const fs = require('fs');

  // base primes up to sqrt(hi) (odd sieve)
  const lim = isqrt(A.hi);
  const halfB = (lim - 1) >> 1;
  const compB = new Uint8Array(halfB + 1);
  for (let i = 3; i * i <= lim; i += 2) {
    if (!compB[i >> 1]) for (let j = i * i; j <= lim; j += 2 * i) compB[j >> 1] = 1;
  }
  const basePrimes = [];
  for (let i = 3; i <= lim; i += 2) if (!compB[i >> 1]) basePrimes.push(i);

  // existing cache check (append mode)
  let lastP = 0, nExist = 0;
  if (A.append) {
    if (!fs.existsSync(A.corn)) throw new Error('append: cache missing');
    const st = fs.statSync(A.corn);
    if (st.size % 12 !== 0) throw new Error('append: cache size not multiple of 12');
    nExist = st.size / 12;
    if (nExist > 0) {
      const fd = fs.openSync(A.corn, 'r');
      const b12 = Buffer.alloc(12);
      fs.readSync(fd, b12, 0, 12, st.size - 12);
      fs.closeSync(fd);
      lastP = b12.readUInt32LE(0);
      if (lastP >= A.lo) throw new Error(`append: lo (${A.lo}) must exceed last cached prime (${lastP})`);
    }
  } else {
    if (fs.existsSync(A.corn)) throw new Error('cache exists; use --append or remove');
  }

  const fd = fs.openSync(A.corn, A.append ? 'a' : 'w');
  let nWritten = 0;
  let lo = A.lo;
  const buf = Buffer.alloc(1024 * 1024 * 12); // 1M-entry write buffer
  let bw = 0;
  const flush = () => { if (bw > 0) { fs.writeSync(fd, buf, 0, bw * 12); bw = 0; } };

  while (lo <= A.hi) {
    let hi = Math.min(lo + 2 * A.win - 1, A.hi); // hi odd-ish; clamp below
    if (hi % 2 === 0) hi--;
    const size = ((hi - lo) >> 1) + 1;
    const comp = new Uint8Array(size);
    for (const q of basePrimes) {
      // first odd multiple of q that is >= lo and > q
      let k = Math.ceil(lo / q);
      if (k % 2 === 0) k++;
      let m = q * k;
      if (m < q * q) { // ensure we don't mark q itself; jump to q*q (odd*odd=odd)
        m = q * q;
      }
      for (; m <= hi; m += 2 * q) comp[(m - lo) >> 1] = 1;
    }
    for (let n = lo; n <= hi; n += 2) {
      if (comp[(n - lo) >> 1]) continue;
      if (n % 4 !== 1) continue;
      const [x, y] = cornacchia(n);
      buf.writeUInt32LE(n, bw * 12);
      buf.writeUInt32LE(x, bw * 12 + 4);
      buf.writeUInt32LE(y, bw * 12 + 8);
      bw++;
      nWritten++;
      if (bw === 1024 * 1024) flush();
    }
    lo = hi + 2;
  }
  flush();
  fs.closeSync(fd);
  const st2 = fs.statSync(A.corn);
  process.stdout.write(JSON.stringify({
    mode: A.append ? 'append' : 'build', lo: A.lo, hi: A.hi,
    nWritten: nWritten, nExistBefore: nExist, lastPBefore: lastP,
    cacheBytes: st2.size, cacheEntries: st2.size / 12,
    secs: Math.round((Date.now() - t0) / 100) / 10,
  }) + '\n');
}
main();
