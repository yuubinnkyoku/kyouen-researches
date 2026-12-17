#!/usr/bin/env node
// census_2p3.js — census of the (x+y)-parity split (2+3 claim of K2598) over
// primitive classes at denominators k ≡ 0 mod 4 with odd M.
//
// For each k ≡ 0 (mod 4), each odd M with reps, each primitive residue class:
//   n   = #reps of M in the class (point count of the class circle)
//   n00,n10,n01,n11 = lift counts (rep mod 2k relative to residue r mod k)
//   n0 = n00+n11, n1 = n10+n01   (the two (1+i)-image classes at 2k)
// K2598's observed mechanism: 5-point winner classes always split 2+3.
// We test: (a) all n=5 primitive classes: is split always 2+3?
//          (b) balanced-split hypothesis |n0-n1|<=1 for all n (expect FALSE,
//              hand example: k=4, M=65, class (1,0): reps (1,8),(1,-8), split 2+0).
//
// Usage: node census_2p3.js KMAX MMAX [OUTPREFIX] [KMIN]
'use strict';
const fs = require('fs');

const KMAX = parseInt(process.argv[2] || '128', 10);
const MMAX = parseInt(process.argv[3] || '2000000', 10);
const OUT = process.argv[4] || 'census';

// ---------- smallest prime factor sieve ----------
const SPF = new Int32Array(MMAX + 1);
for (let i = 2; i <= MMAX; i++) {
  if (SPF[i] === 0) {
    for (let j = i; j <= MMAX; j += i) if (SPF[j] === 0) SPF[j] = i;
  }
}

// ---------- cornacchia for p ≡ 1 mod 4 ----------
function sqrtModP(a, p) {
  a %= p; if (a < 0) a += p;
  if (a === 0) return 0;
  if (p % 4 === 3) return Number(BigInt(a) ** BigInt((p + 1) / 4) % BigInt(p));
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  const powm = (b, e) => { let r = 1; b %= p; while (e > 0) { if (e & 1) r = r * b % p; b = b * b % p; e >>= 1; } return r; };
  while (powm(z, (p - 1) / 2) !== p - 1) z++;
  let c = powm(z, q), x = powm(a, (q + 1) / 2), t = powm(a, q), m = s;
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = t2 * t2 % p; i++; }
    const b = powm(c, 1 << (m - i - 1));
    x = x * b % p; t = t * b % p * b % p; c = b * b % p; m = i;
  }
  return x;
}
function cornacchia(p) {
  const s = sqrtModP(p - 1, p);
  let r0 = p, r1 = s % p;
  const lim = Math.floor(Math.sqrt(p));
  while (r1 > lim) { const t = r0 % r1; r0 = r1; r1 = t; }
  const y2 = p - r1 * r1;
  const y = Math.round(Math.sqrt(y2));
  if (r1 * r1 + y * y !== p) throw new Error('cornacchia failed p=' + p);
  return [r1, y]; // r1 <= y
}
const cornCache = new Map();

// ---------- reps of M ----------
function repsOf(M) {
  // factorize
  let m = M; const fs_ = [];
  while (m > 1) { const p = SPF[m]; let e = 0; while (m % p === 0) { m /= p; e++; } fs_.push([p, e]); }
  let cur = [[1, 0]];
  for (const [p, e] of fs_) {
    if (p % 4 === 3) { if (e % 2 === 1) return []; const s = Math.round(Math.pow(p, e / 2)); for (const c of cur) { c[0] *= s; c[1] *= s; } continue; }
    // p === 2 impossible (M odd)
    let base = cornCache.get(p);
    if (base === undefined) { base = cornacchia(p); cornCache.set(p, base); }
    const [a, b] = base;
    // powers: pi^j * pibar^(e-j)
    const pw = [];
    for (let j = 0; j <= e; j++) {
      // pi^j
      let zx = 1, zy = 0;
      for (let t = 0; t < j; t++) { const nx = zx * a - zy * b, ny = zx * b + zy * a; zx = nx; zy = ny; }
      // pibar^(e-j)
      let wx = 1, wy = 0;
      for (let t = 0; t < e - j; t++) { const nx = wx * a + wy * b, ny = -wx * b + wy * a; wx = nx; wy = ny; }
      pw.push([zx * wx - zy * wy, zx * wy + zy * wx]);
    }
    const nxt = [];
    for (const [cx, cy] of cur) for (const [px, py] of pw) nxt.push([cx * px - cy * py, cx * py + cy * px]);
    cur = nxt;
  }
  // units + conjugation orbit, dedup
  const seen = new Set(); const out = [];
  for (const [x, y] of cur) {
    for (const [u, v] of [[x, y], [-y, x], [-x, -y], [y, -x], [x, -y], [y, x], [-x, y], [-y, -x]]) {
      const key = u + ',' + v;
      if (!seen.has(key)) { seen.add(key); out.push([u, v]); }
    }
  }
  for (const [x, y] of out) if (x * x + y * y !== M) throw new Error('rep check fail');
  return out;
}

// ---------- main census ----------
module.exports = { repsOf, cornacchia };
if (require.main !== module) return;
const KMIN = parseInt(process.argv[5] || '4', 10);
const ks = [];
for (let k = Math.max(4, KMIN); k <= KMAX; k += 4) ks.push(k);
const kmaxArr = ks[ks.length - 1];
const k2 = kmaxArr * kmaxArr;
const stampArr = new Int32Array(k2); let stamp = 0;
const cnt = new Int32Array(k2), c00 = new Int32Array(k2), c10 = new Int32Array(k2),
      c01 = new Int32Array(k2), c11 = new Int32Array(k2), rxs = new Int32Array(k2), rys = new Int32Array(k2);

const outN5 = fs.createWriteStream(OUT + '-n5.jsonl');
const outViol = fs.createWriteStream(OUT + '-viol.jsonl');
const outN4 = fs.createWriteStream(OUT + '-n4plus.jsonl');
let n5total = 0, n5split23 = 0, violN = 0, classN = 0, classN4 = 0;
const splitHist = new Map(); // "n:a-b" -> count (primitive classes)

for (let M = 5; M <= MMAX; M += 2) {
  const reps = repsOf(M);
  if (reps.length < 4) continue;
  for (const k of ks) {
    stamp++;
    const occ = [];
    for (const [x, y] of reps) {
      const rx = ((x % k) + k) % k, ry = ((y % k) + k) % k;
      const idx = rx * k + ry;
      if (stampArr[idx] !== stamp) {
        stampArr[idx] = stamp; cnt[idx] = 0; c00[idx] = 0; c10[idx] = 0; c01[idx] = 0; c11[idx] = 0;
        rxs[idx] = rx; rys[idx] = ry; occ.push(idx);
      }
      cnt[idx]++;
      const tx = ((((x - rx) / k) % 2) + 2) % 2, ty = ((((y - ry) / k) % 2) + 2) % 2;
      if (tx === 0 && ty === 0) c00[idx]++;
      else if (tx === 1 && ty === 0) c10[idx]++;
      else if (tx === 0 && ty === 1) c01[idx]++;
      else c11[idx]++;
    }
    for (const idx of occ) {
      const n = cnt[idx];
      const rx = rxs[idx], ry = rys[idx];
      // primitivity: gcd(gcd(rx,ry),k) === 1
      let g = k; let a = rx, b = ry;
      while (b) { const t = a % b; a = b; b = t; }
      g = a; a = ry; b = k; // gcd(gcd(rx,ry),k): compute gcd(g,k)
      let g2 = g; let bb = k;
      while (bb) { const t = g2 % bb; g2 = bb; bb = t; }
      if (g2 !== 1) continue; // non-primitive
      classN++;
      const n0 = c00[idx] + c11[idx], n1 = c10[idx] + c01[idx];
      const key = n + ':' + Math.min(n0, n1) + '-' + Math.max(n0, n1);
      splitHist.set(key, (splitHist.get(key) || 0) + 1);
      if (n >= 4) {
        classN4++;
        const rec = { k, M, r: [rx, ry], n, n0, n1, lifts: [c00[idx], c10[idx], c01[idx], c11[idx]] };
        outN4.write(JSON.stringify(rec) + '\n');
        if (n === 5) {
          n5total++;
          const sorted = [Math.min(n0, n1), Math.max(n0, n1)];
          if (sorted[0] === 2 && sorted[1] === 3) n5split23++;
          outN5.write(JSON.stringify(rec) + '\n');
        }
        if (Math.abs(n0 - n1) >= 2) { violN++; if (violN <= 200000) outViol.write(JSON.stringify(rec) + '\n'); }
      }
    }
  }
}
outN5.end(); outViol.end(); outN4.end();
const hist = [...splitHist.entries()].sort();
console.log(JSON.stringify({
  KMAX, MMAX, primitiveClasses: classN, classesN4plus: classN4,
  n5: n5total, n5split23, n5other: n5total - n5split23,
  violN4plus: violN,
  splitHist: hist
}, null, 1));
