#!/usr/bin/env node
// fast3.js — 4行8点円の弦長型 census（セグメント篩版・L=5.8e9 対応）
// 2026-12-11 第2ラウンド。環境リセットで失われた初版の再実装（設計同一+半列挙改良）。
//
// 用法: node fast3.js L [s1Lo] [s1Hi]
//   奇数 s_1 ∈ [s1Lo||3, s1Hi||L] を走査し、弦長型 (s0,s1,s2,s3) を全列挙。
//   第1式 s0²+s2² = 2(s1−2)(s1+2) をガウス整数 rep で全列挙（ℤ[i] UFD）。
//   正規化: s2 = max(|Re z|,|Im z|) ≥ s0、s2 ≥ s1（逆順対称性で重複排除）。
//   s0 ≤ L, s2 ≤ L。第2式 s3² = 2s2²−s1²−8 を float 前フィルタ→BigInt 厳密確認。
//
// rep の共役重複（j ↔ e−j の軌道）は「半列挙」で構造的に排除:
//   DFS の各レベルで half フラグが立っている間 j ∈ [0, floor(e/2)] に制限し、
//   j = e/2（e 偶数）のときのみ次レベルも half を維持する。
//   各共役軌道（固定点 j=e/2 を除きサイズ2）をちょうど1回列挙する。
//
// 数値安全性: 累積ガウス積の成分は常に |z| ≤ √N < 2^34（ノルムは乗法的で
//   各部分積のノルムは N の約数）→ 部分積項 < 2^34、差 < 2^35 < 2^51 ✓。
//   mulmod 2^16 分割は p < 2^33 で厳密。
'use strict';

const L = Number(process.argv[2] || 1000000);
const S1LO = Number(process.argv[3] || 3);
const S1HI = Number(process.argv[4] || (L % 2 === 1 ? L : L - 1));
if (S1LO % 2 === 0 || S1HI % 2 === 0 || S1LO < 3 || S1HI < S1LO) { console.error('bad args'); process.exit(1); }
const t1 = Date.now();

// ---------- base primes ≤ PMAX（PMAX² ≥ S1HI+2 → cofactor は素数と保証） ----------
const PMAX = Math.ceil(Math.sqrt(S1HI + 2));
if (PMAX * PMAX < S1HI + 2) { console.error('PMATH'); process.exit(1); }
const bs = new Uint8Array(PMAX + 1);
const basePrimes = [];
for (let p = 3; p <= PMAX; p += 2) {
  if (!bs[p]) { basePrimes.push(p); for (let m = p * p; m <= PMAX; m += 2 * p) bs[m] = 1; }
}

// ---------- mulmod / powmod（p < 2^33 厳密） ----------
function mulmod(a, b, p) {
  const a1 = Math.floor(a / 65536), a0 = a - a1 * 65536;
  return (((a1 * b) % p) * 65536 + (a0 * b) % p) % p;
}
function powmod(a, e, p) {
  let r = 1, x = a % p;
  while (e > 0) { if (e & 1) r = mulmod(r, x, p); x = mulmod(x, x, p); e = Math.floor(e / 2); }
  return r;
}
// sqrt(−1) mod p（p ≡ 1 mod 4）: 任意の QNR g について g^{(p−1)/4}
function sqrtm1(p) {
  if (p % 4 !== 1) return -1;
  const e = (p - 1) / 2;
  for (let g = 2; g < p; g++) {
    if (powmod(g, e, p) === p - 1) return powmod(g, e / 2, p);
  }
  return -1;
}
// Cornacchia: a²+b² = p（x² ≡ −1 mod p から Euclid、検査つき）
function cornacchia(p) {
  if (p === 2) return [1, 1];
  let x = sqrtm1(p);
  if (x < 0) return null;
  if (x > p - x) x = p - x;
  let a = p, b = x;
  while (b * b >= p) { const t = a % b; a = b; b = t; }
  const c = a % b;
  if (b * b + c * c === p) return [b, c];
  return null;
}

// π_p メモ（base prime 全件前計算 + cofactor 500K キャップ）
const piMemo = new Map();
for (const p of basePrimes) {
  if (p % 4 === 1) {
    const r = cornacchia(p);
    if (!r || r[0] * r[0] + r[1] * r[1] !== p) { console.error('CORN FAIL p=' + p); process.exit(1); }
    piMemo.set(p, r);
  }
}
const PI_CAP = piMemo.size + 500000;
function getPi(p) {
  let v = piMemo.get(p);
  if (v !== undefined) return v;
  v = cornacchia(p);
  if (!v || v[0] * v[0] + v[1] * v[1] !== p) { console.error('CORN FAIL p=' + p); process.exit(1); }
  if (piMemo.size < PI_CAP) piMemo.set(p, v);
  return v;
}

// ---------- セグメント篩バッファ ----------
const WN = 1 << 21;                       // 窓あたりの奇数 s1 数
const SLOTS = 10;                         // n ≤ 5.8e9 の素因数は高々 9 個
const cof = new Float64Array(WN + 2);
const slotP = new Float64Array((WN + 2) * SLOTS);
const slotE = new Uint8Array((WN + 2) * SLOTS);
const slotN = new Uint8Array(WN + 2);

// DFS 状態（モジュールレベル・アロケーション回避）
const plist = new Float64Array(32), elist = new Uint8Array(32);
let plen = 0, curS1 = 0, curS1b = 0n;
let leaves = 0;
const sols = [];

function dfs(k, zr0, zi0, half) {
  if (k === plen) {
    leaves++;
    const a = Math.abs(zr0), b = Math.abs(zi0);
    const s0 = a < b ? a : b, s2 = a < b ? b : a;  // s2 = max
    if (s2 < curS1) return;                         // 逆順対称性: s2 ≥ s1 のみ
    if (s2 > L || s0 > L || s0 === 0) return;
    const tHat = 2 * s2 * s2 - curS1 * curS1 - 8;   // float 前フィルタ（誤差 ≪ 10^6）
    if (tHat <= 0) return;
    const s3 = Math.round(Math.sqrt(tHat));
    if (Math.abs(tHat - s3 * s3) > 1000000) return;
    const s2b = BigInt(s2), s3b = BigInt(s3);
    const t = 2n * s2b * s2b - curS1b * curS1b - 8n;
    if (t !== s3b * s3b) return;
    sols.push([s0, curS1, s2, s3]);
    console.error('SOL |s|=(' + s0 + ',' + curS1 + ',' + s2 + ',' + s3 + ')');
    return;
  }
  const p = plist[k], e = elist[k];
  const pi = getPi(p), pa = pi[0], pb = pi[1];
  const jMax = half ? (e >> 1) : e;
  let pr = 1, pim = 0;                              // π^j
  for (let j = 0; j <= jMax; j++) {
    const zr1 = zr0 * pr - zi0 * pim;               // z0·π^j
    const zi1 = zr0 * pim + zi0 * pr;
    let qr = 1, qi = 0;                             // π̄^{e−j}
    for (let t2 = 0; t2 < e - j; t2++) {
      const nr = qr * pa + qi * pb, ni = qi * pa - qr * pb;
      qr = nr; qi = ni;
    }
    const nh = half && (e & 1) === 0 && j === (e >> 1);
    dfs(k + 1, zr1 * qr - zi1 * qi, zr1 * qi + zi1 * qr, nh);
    const npr = pr * pa - pim * pb, npi = pr * pb + pim * pa;
    pr = npr; pim = npi;
  }
}

function processWindow(wlo, whi) {
  const nlo = wlo - 2, nhi = whi + 2;
  const cnt = (nhi - nlo) / 2 + 1;
  if (cnt > WN + 2) { console.error('WIN SIZE'); process.exit(1); }
  for (let i = 0; i < cnt; i++) { cof[i] = nlo + 2 * i; slotN[i] = 0; }
  for (let bi = 0; bi < basePrimes.length; bi++) {
    const p = basePrimes[bi];
    let m = Math.ceil(nlo / p) * p;
    if (m % 2 === 0) m += p;
    for (; m <= nhi; m += 2 * p) {
      const i = (m - nlo) / 2;
      let c = cof[i], e = 0;
      while (c % p === 0) { c /= p; e++; }
      if (e > 0) {
        cof[i] = c;
        const s = i * SLOTS + slotN[i];
        slotP[s] = p; slotE[s] = e; slotN[i]++;
        if (slotN[i] >= SLOTS) { console.error('SLOT OVER n=' + m); process.exit(1); }
      }
    }
  }
  for (let i = 0; i < cnt; i++) {
    if (cof[i] > 1) {
      const s = i * SLOTS + slotN[i];
      slotP[s] = cof[i]; slotE[s] = 1; slotN[i]++;
    }
  }
  for (let s1 = wlo; s1 <= whi; s1 += 2) {
    const iA = (s1 - 2 - nlo) / 2;
    let G = 1, ok = true;
    plen = 0;
    for (const idx of [iA, iA + 2]) {
      const n = slotN[idx];
      for (let k = 0; k < n; k++) {
        const p = slotP[idx * SLOTS + k], e = slotE[idx * SLOTS + k];
        if (p % 4 === 3) {
          if (e & 1) { ok = false; break; }
          const h = e >> 1;
          for (let j = 0; j < h; j++) G *= p;
        } else {
          if (plen >= 32) { console.error('PLIST OVER s1=' + s1); process.exit(1); }
          plist[plen] = p; elist[plen] = e; plen++;
        }
      }
      if (!ok) break;
    }
    if (!ok || plen === 0) continue;
    // 注: plen===0（N=2G² 型）は G=√(s1²−4) < s1 なので解なし、skip で正しい
    curS1 = s1; curS1b = BigInt(s1);
    dfs(0, G, G, true);                              // z0 = (1+i)·G
  }
}

// ---------- メイン ----------
let s1Tried = 0, winCount = 0;
let wlo = S1LO;
while (wlo <= S1HI) {
  const whi = Math.min(wlo + 2 * (WN - 1), S1HI);
  processWindow(wlo, whi);
  s1Tried += (whi - wlo) / 2 + 1;
  winCount++;
  if (winCount % 8 === 0 || whi >= S1HI) {
    console.error('win ' + winCount + ' s1<=' + whi + ' tried=' + s1Tried +
      ' leaves=' + leaves + ' t=' + ((Date.now() - t1) / 1000).toFixed(0) + 's');
  }
  wlo = whi + 2;
}
console.log('fast3 L=' + L + ' s1=[' + S1LO + ',' + S1HI + '] scan=' + ((Date.now() - t1) / 1000).toFixed(1) +
  's wins=' + winCount + ' solutions=' + sols.length);
for (const s of sols) console.log('  SOL |s|=(' + s.join(',') + ')');
