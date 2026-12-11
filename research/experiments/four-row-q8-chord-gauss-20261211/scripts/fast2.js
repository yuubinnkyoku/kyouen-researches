#!/usr/bin/env node
// fast2.js — 4行8点円の弦長型の完全分類（大規模版・BigInt）。
//
// 問題: 標準4行 y=0..3 を各2整数点ずつ通る円で整数弦長のものは
//   s_0² = 2s_1²−s_2²−8,  s_3² = 2s_2²−s_1²−8  (奇数・非零・第2差分 −8)
// の解 (s_0,s_1,s_2,s_3) と1:1（k 偶数は mod 8/16 で不可能——K2140 アメンド 4 (a)）。
// 各奇数 s_1 について N = 2(s_1−2)(s_1+2) の2平方和分割 (s_0,s_2) を
// ガウス整数の因数分解で全列挙 → s_2 ≥ s_1 を検査 → 第2式を BigInt で検査。
// 逆順対称性で s_1 ≤ s_2 に制限（各 |s| 型をちょうど1回）。
//
// 用法: node fast2.js L [s1Lo]   (s1 ∈ [s1Lo||3, L] の奇数を走査)
'use strict';
const L = Number(process.argv[2] || 10000000);
const S1LO = Number(process.argv[3] || 3);
const N = L + 2;
const t0 = Date.now();

// ---- SPF 篩 ----
const spf = new Int32Array(N + 1);
for (let i = 2; i <= N; i++) {
  if (spf[i] === 0) for (let j = i; j <= N; j += i) if (spf[j] === 0) spf[j] = i;
}
// ---- 2平方和表: 奇数 n = x²+y² (x ≥ y ≥ 0) の x ----
const piX = new Uint32Array((N >> 1) + 2);
for (let x = 1; x * x <= N; x++) {
  const x2 = x * x;
  for (let y = 0; y <= x; y++) {
    const n = x2 + y * y;
    if (n > N) break;
    if (n & 1) piX[(n - 1) >> 1] = x;
  }
}
console.error('sieve done ' + ((Date.now() - t0) / 1000).toFixed(1) + 's (N=' + N + ')');

function isqrtBig(v) {
  if (v < 9007199254740992n) {
    let r = Math.floor(Math.sqrt(Number(v)));
    while (BigInt(r) * BigInt(r) > v) r--;
    while (BigInt(r + 1) * BigInt(r + 1) <= v) r++;
    return BigInt(r);
  }
  let bl = v.toString(2).length;
  let x = 1n << BigInt(Math.ceil(bl / 2));
  while (true) {
    const y = (x + v / x) >> 1n;
    if (y >= x) break;
    x = y;
  }
  while (x * x > v) x -= 1n;
  while ((x + 1n) * (x + 1n) <= v) x += 1n;
  return x;
}

// A または B（奇数）を因数分解: {G, splits} or null
// G = ∏ q^{f/2} (q≡3 mod 4, 強制) / splits = [[p, e], ...] (p≡1 mod 4)
function factorAB(n) {
  let G = 1n;
  const splits = [];
  while (n > 1) {
    const p = spf[n];
    let e = 0;
    while (n % p === 0) { n /= p; e++; }
    if (p % 4 === 3) {
      if (e % 2) return null;
      G *= BigInt(p) ** BigInt(e / 2);
    } else if (p % 4 === 1) {
      splits.push([p, e]);
    }
  }
  return [G, splits];
}

const sols = [];
let s1Tried = 0, s1Surv = 0, leaves = 0, leafChecked = 0;
const t1 = Date.now();
for (let s1 = S1LO; s1 <= L; s1 += 2) {
  s1Tried++;
  const fA = factorAB(s1 - 2);
  if (!fA) continue;
  const fB = factorAB(s1 + 2);
  if (!fB) continue;
  s1Surv++;
  const G = fA[0] * fB[0];
  const splits = fA[1].concat(fB[1]);
  const s1sq = BigInt(s1) * BigInt(s1);
  const s1b = BigInt(s1);
  // DFS: 現在の積集合 prods に各 p の分割を掛ける
  let prods = [[1n, 0n]];
  for (const [p, e] of splits) {
    const x = piX[(p - 1) >> 1];
    const y = Math.floor(Math.sqrt(p - x * x));
    if (x * x + y * y !== p) { throw new Error('piX broken for p=' + p); }
    const px = BigInt(x), py = BigInt(y);
    // powPlus[j] = π^j, powMinus[j] = π̄^j
    const powPlus = [[1n, 0n]], powMinus = [[1n, 0n]];
    let pr = 1n, pi2 = 0n, qr = 1n, qi = 0n;
    for (let j = 1; j <= e; j++) {
      const nr = pr * px - pi2 * py, ni = pr * py + pi2 * px; pr = nr; pi2 = ni; powPlus.push([pr, pi2]);
      const mr = qr * px + qi * py, mi = -qr * py + qi * px; qr = mr; qi = mi; powMinus.push([qr, qi]);
    }
    const next = [];
    for (const [wr, wi] of prods) {
      for (let j = 0; j <= e; j++) {
        const [ar, ai] = powPlus[j];
        const [br, bi] = powMinus[e - j];
        // (wr+wi i)(ar+ai i)
        const cr = wr * ar - wi * ai, ci = wr * ai + wi * ar;
        // (cr+ci i)(br+bi i)
        next.push([cr * br - ci * bi, cr * bi + ci * br]);
      }
    }
    prods = next;
  }
  for (const [wr, wi] of prods) {
    leaves++;
    // z = (1+i)·G·(wr+wi·i) → (G(wr−wi), G(wr+wi))
    const a = G * (wr - wi), b = G * (wr + wi);
    const s0 = a < 0n ? -a : a, s2 = b < 0n ? -b : b;
    if (s2 < s1b) continue;
    if (s2 > BigInt(L) || s0 > BigInt(L) || s0 === 0n) continue;
    leafChecked++;
    // 第2式: s_3² = 2s_2²−s_1²−8
    const v3 = 2n * s2 * s2 - s1sq - 8n;
    if (v3 < 1n) continue;
    const r3 = isqrtBig(v3);
    if (r3 * r3 !== v3) continue;
    if (r3 > BigInt(L)) continue;
    sols.push([Number(s0), s1, Number(s2), Number(r3)]);
    console.error('SOL |s|=(' + Number(s0) + ',' + s1 + ',' + Number(s2) + ',' + Number(r3) + ')');
  }
}
const dt = (Date.now() - t1) / 1000;
console.log('fast2 L=' + L + ' s1Lo=' + S1LO + ' scan=' + dt.toFixed(1) + 's');
console.log('  s1 tried=' + s1Tried + ' survived=' + s1Surv + ' leaves=' + leaves + ' leafChecked=' + leafChecked);
console.log('  solutions=' + sols.length);
for (const s of sols) console.log('  SOL |s|=(' + s.join(',') + ')');
