#!/usr/bin/env node
// fast.js — 第3族探索の高速実装（SPF 篩 + ガウス整数 rep 列挙）。
//
// 系（K2140 アメンド 4）: 整数全 8 点共円（等弦和族・k 奇数）⟺ 奇数 0 でない
// s_0..s_3 が s_0² = 2s_1²−s_2²−8 かつ s_3² = 2s_2²−s_1²−8（第 2 差分 −8）。
// 各 s_1（奇数）について N = 2(s_1−2)(s_1+2) の 2 平方和 rep (s_0, s_2) を
// ガウス整数の因数分解で全列挙し、s_2 ≥ s_1 を満たすものだけ第 2 式を検査。
// 逆順対称性で s_1 ≤ s_2 に制限（各 |s| 族をちょうど 1 回）。
//
// N = 2AB（A = s_1−2, B = s_1+2, gcd(A,B)=1, A,B 奇数）の rep:
//   A, B の ≡3 (mod 4) 素因数はすべて偶数回（なければ skip）。
//   G = ∏ q^{f_q/2}（強制部分）、p ≡ 1 (mod 4) は π^j·π̄^{e−j} の分割。
//   z = (1+i)·G·∏ π^{j}π̄^{e−j}、(s_0, s_2) = (|Re z|, |Im z|)。
//
// 用法: node fast.js L [sieveChunk]
'use strict';
const L = Number(process.argv[2] || 10001);

// ---- SPF 篩（L+2 まで）----
const t0 = Date.now();
const NMAX = L + 2;
const spf = new Int32Array(NMAX + 1);
for (let i = 2; i <= NMAX; i++) {
  if (spf[i] === 0) {
    for (let j = i; j <= NMAX; j += i) if (spf[j] === 0) spf[j] = i;
  }
}
const sieveTime = (Date.now() - t0) / 1000;

function factorize(n) {
  const f = [];
  while (n > 1) {
    const p = spf[n];
    let e = 0;
    while (n % p === 0) { n /= p; e++; }
    f.push([p, e]);
  }
  return f;
}

// p ≡ 1 (mod 4) のガウス素数 π = x + yi（x > 0, y > 0 に正規化しない raw）
const piCache = new Map();
function gaussPrime(p) {
  if (piCache.has(p)) return piCache.get(p);
  let x = Math.floor(Math.sqrt(p / 2));
  let y = -1;
  for (; x >= 1; x--) {
    const r = p - x * x;
    const yy = Math.floor(Math.sqrt(r));
    if (yy * yy === r) { y = yy; break; }
  }
  // x は大きい方（x ≥ y）、p = x²+y², x 奇 y 偶 or 任意
  const g = [x, y];
  piCache.set(p, g);
  return g;
}

function isqrt(v) {
  let r = Math.floor(Math.sqrt(v));
  while (r * r > v) r--;
  while ((r + 1) * (r + 1) <= v) r++;
  return r;
}

// rep 列挙: N = 2AB の (|a|, |b|) 全部（a,b > 0, a ≠ b 含む）を Set で返す
function repsOfN(A, B) {
  // A, B を因数分解
  const fA = factorize(A), fB = factorize(B);
  let G = 1;
  const splits = []; // [π, e]
  for (const [p, e] of fA) {
    if (p % 4 === 3) { if (e % 2) return null; G *= Math.pow(p, e / 2); }
    else if (p % 4 === 1) splits.push([p, e]);
  }
  for (const [p, e] of fB) {
    if (p % 4 === 3) { if (e % 2) return null; G *= Math.pow(p, e / 2); }
    else if (p % 4 === 1) splits.push([p, e]);
  }
  // ∏ π^{j}π̄^{e−j} を全列挙
  let prods = [[1, 0]];
  for (const [p, e] of splits) {
    const [x, y] = gaussPrime(p);
    // π = x+yi の冪: π^j·π̄^{e−j}
    const next = [];
    for (const [wr, wi] of prods) {
      // π^j と π̄^{e−j} を事前計算
      let pr = 1, pi2 = 0;
      const powPlus = [[1, 0]];
      for (let j = 1; j <= e; j++) { const nr = pr * x - pi2 * y, ni = pr * y + pi2 * x; pr = nr; pi2 = ni; powPlus.push([pr, pi2]); }
      let qr = 1, qi = 0;
      const powMinus = [[1, 0]];
      for (let j = 1; j <= e; j++) { const nr = qr * x + qi * y, ni = -qr * y + qi * x; qr = nr; qi = ni; powMinus.push([qr, qi]); }
      for (let j = 0; j <= e; j++) {
        const [ar, ai] = powPlus[j];
        const [br, bi] = powMinus[e - j];
        // (wr+wi·i)·(ar+ai·i)·(br+bi·i)
        const cr = wr * ar - wi * ai, ci = wr * ai + wi * ar;
        const dr = cr * br - ci * bi, di = cr * bi + ci * br;
        next.push([dr, di]);
      }
    }
    prods = next;
  }
  const out = new Set();
  for (const [wr, wi] of prods) {
    // z = (1+i)·G·(wr+wi·i) = G·(wr−wi) + G·(wr+wi)·i
    const a = Math.abs(G * (wr - wi)), b = Math.abs(G * (wr + wi));
    if (a === 0 || b === 0) continue; // N ≡ 2 (mod 4) では起きないはず（assert 相当）
    const lo = Math.min(a, b), hi2 = Math.max(a, b);
    out.add(lo + ',' + hi2);
  }
  return out;
}

const t1 = Date.now();
const sols = [];
let s1Tried = 0, s1Survived = 0, repChecked = 0;
for (let s1 = 3; s1 <= L; s1 += 2) {
  s1Tried++;
  const A = s1 - 2, B = s1 + 2;
  const reps = repsOfN(A, B);
  if (!reps) continue;
  s1Survived++;
  const s1sq = s1 * s1;
  for (const key of reps) {
    const [s0, s2] = key.split(',').map(Number);
    if (s2 < s1) continue;          // s_1 ≤ s_2（逆順対称性）
    if (s2 > L || s0 > L) continue; // max|s| ≤ L
    repChecked++;
    const v3 = 2 * s2 * s2 - s1sq - 8;
    if (v3 < 1) continue;
    const r3 = isqrt(v3);
    if (r3 * r3 !== v3 || r3 % 2 === 0 || r3 > L) continue;
    sols.push([s0, s1, s2, r3]);
  }
}
const dt = (Date.now() - t1) / 1000;
console.log('fast L=' + L + ' sieve=' + sieveTime.toFixed(1) + 's scan=' + dt.toFixed(1) + 's');
console.log('  s1 tried=' + s1Tried + ' survived(2-sq-representable A,B)=' + s1Survived + ' reps(>=s1)=' + repChecked);
console.log('  solutions=' + sols.length);
for (const s of sols) console.log('  SOL |s|=(' + s.join(',') + ')');
