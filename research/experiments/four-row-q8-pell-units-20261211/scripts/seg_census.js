#!/usr/bin/env node
// seg_census.js — 4行8点円の弦長型のセグメント化完全分類（ガウス整数法・L > 4×10^9 対応）。
//
// 問題定式義は four-row-q8-chord-gauss-20261211/fast2.js と同一:
//   第2差分系 s_0² = 2s_1²−s_2²−8,  s_3² = 2s_2²−s_1²−8（奇数・非零）
//   各奇数 s_1 について N = 2(s_1−2)(s_1+2) の2平方和分割 (s_0,s_2) を
//   ガウス整数因数分解で全列挙 → s_2 ≥ s_1 → 第2式を検査。
// fast2 との違い: SPF・piX 表の線形メモリ（O(L) バイト = L bytes 超）の代わりに
//   ・奇数セグメント篩（基数素数 ≤ √(L+2) だけ走査、残りは残余素数）
//   ・rep キャッシュは p ≤ REP_CACHE_LIMIT の 1mod4 素数のみ Uint16 直索引
//    （(p−1)/4 番地・大きい方の成分を格納・0=未計算）、p > 上限は出現時計算
//   ・Cornacchia（Tonelli-Shanks sqrt(−1)）は double 正確 mulmod で実装
// 再開: progressFile の最終 SEG 行から自動再開。
//
// 用法: node seg_census.js L progressFile [segS=8388608] [repCacheLimit=1000000000]
'use strict';
const L = Number(process.argv[2]);
const PROG_FILE = process.argv[3];
const SEG_S = Number(process.argv[4] || 8388608);       // セグメントあたり s1 個数
const REP_LIMIT = Number(process.argv[5] || 1000000000); // rep キャッシュ上限
const fs = require('fs');
const t0 = Date.now();

// ---- 基数素数（≤ √(L+2)）----
const RL = Math.ceil(Math.sqrt(L + 2)) + 1;
const sieve = new Uint8Array(RL + 1);
const basePrimes = [];
for (let i = 2; i <= RL; i++) {
  if (!sieve[i]) { basePrimes.push(i); for (let j = i * i; j <= RL; j += i) sieve[j] = 1; }
}
const oddPrimes = basePrimes.filter((p) => p > 2 && p % 2 === 1);
console.log('L=' + L + ' segS=' + SEG_S + ' repCacheLimit=' + REP_LIMIT +
  ' basePrimes<=' + RL + ' count=' + oddPrimes.length);

// ---- rep キャッシュ ----
const repCache = new Uint16Array((REP_LIMIT >> 2) + 4);
function mulmod(a, b, p) { // double 正確（a,b < p ≤ 2^31.5 程度を想定）
  const ah = Math.floor(a / 524288), al = a - ah * 524288;
  return ((ah * b % p) * 524288 + al * b) % p;
}
function powmod(a, e, p) { let r = 1, x = a % p; while (e > 0) { if (e & 1) r = mulmod(r, x, p); x = mulmod(x, x, p); e = Math.floor(e / 2); } return r; }
function isqrtNum(v) { let r = Math.floor(Math.sqrt(v)); while (r * r > v) r--; while ((r + 1) * (r + 1) <= v) r++; return r; }
// p ≡ 1 (mod 4) 素数の 2 平方和表現 [x, y]（x ≥ y）— Cornacchia
function cornacchia(p) {
  // sqrt(−1) mod p: 非剩余 a を探し a^((p−1)/4)
  let a = 2;
  while (powmod(a, (p - 1) / 2, p) !== p - 1) a++;
  let x = powmod(a, (p - 1) / 4, p);
  if (x > p - x) x = p - x; // x < p/2
  let r0 = p, r1 = x;
  while (r1 * r1 > p) { const t = r0 % r1; r0 = r1; r1 = t; }
  const b2 = p - r1 * r1;
  const b = isqrtNum(b2);
  if (b * b !== b2) throw new Error('cornacchia failed for p=' + p);
  return r1 >= b ? [r1, b] : [b, r1];
}
function getRep(p) { // → [x, y] x ≥ y
  if (p <= REP_LIMIT) {
    const idx = (p - 1) >> 2;
    let xv = repCache[idx];
    if (xv === 0) { const r = cornacchia(p); xv = r[0]; repCache[idx] = xv; return r; }
    return [xv, isqrtNum(p - xv * xv)];
  }
  return cornacchia(p);
}
// 検証用: 全 1mod4 素数 ≤ limit の rep を計算して整合確認（オプション）
// ---- セグメント配列 ----
const S = SEG_S;
const res = new Float64Array(S + 2);
const bad = new Uint8Array(S + 2);
const Gv = new Int32Array(S + 2);
const fC = new Uint8Array(S + 2);
const fP = new Uint32Array(8 * (S + 2));
const fE = new Uint8Array(8 * (S + 2));
const resP = new Float64Array(S + 2);

// ---- 進捗ファイル処理 ----
let s1Start = 3;
let cumTried = 0, cumSurv = 0, cumLeaves = 0, cumChecked = 0, cumSOL = 0;
if (fs.existsSync(PROG_FILE)) {
  const lines = fs.readFileSync(PROG_FILE, 'utf8').split('\n');
  for (let i = lines.length - 1; i >= 0; i--) {
    const mm = lines[i].match(/^SEG (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)/);
    if (mm) {
      s1Start = Math.max(s1Start, Number(mm[2]) + 2);
      cumTried = Number(mm[3]); cumSurv = Number(mm[4]);
      cumLeaves = Number(mm[5]); cumChecked = Number(mm[6]); cumSOL = Number(mm[7]);
      break;
    }
  }
  console.log('resume from s1=' + s1Start + ' cumSOL=' + cumSOL);
}
const progFd = fs.openSync(PROG_FILE, 'a');
const EMPTY = [];
function logLine(s) { fs.writeSync(progFd, s + '\n'); }

const Lbig = BigInt(L);
let segIdx = 0;

// ---- メインループ ----
for (let sLo = s1Start; sLo <= L; sLo += 2 * S) {
  const sHi = Math.min(sLo + 2 * (S - 1), L); // s1 ∈ {sLo, sLo+2, ..., sHi}
  const nCount = ((sHi - sLo) / 2 | 0) + 3;   // 奇数 n の個数: sLo−2 .. sHi+2
  const segBase = sLo - 2;
  const top = segBase + 2 * (nCount - 1);
  const tseg = Date.now();
  // 初期化
  for (let j = 0; j < nCount; j++) { res[j] = segBase + 2 * j; bad[j] = 0; Gv[j] = 1; fC[j] = 0; resP[j] = 0; }
  // 篩
  for (const p of oddPrimes) {
    if (p > RL) break;
    let m0 = Math.ceil(segBase / p) * p;
    if (m0 < segBase) m0 += p;
    if (m0 % 2 === 0) m0 += p;
    if (m0 > top) continue;
    const step = 2 * p;
    const p13 = (p & 3) === 1;
    for (let m = m0; m <= top; m += step) {
      const j = (m - segBase) >> 1;
      let v = res[j], e = 0;
      while (v % p === 0) { v /= p; e++; }
      res[j] = v;
      if (p13) {
        const base = j << 3;
        fP[base + fC[j]] = p; fE[base + fC[j]] = e; fC[j]++;
      } else {
        if (e & 1) bad[j] = 1;
        let g = Gv[j];
        for (let t = 0; t < (e >> 1); t++) g *= p; // g ≤ √n ≤ 76000 に収まる（G²|n）
        Gv[j] = g;
      }
    }
  }
  // 残余
  for (let j = 0; j < nCount; j++) {
    const r = res[j];
    if (r > 1.5) {
      if ((r % 4) === 1) resP[j] = r; else bad[j] = 1;
    }
  }
  // 処理
  let tried = 0, surv = 0, leaves = 0, checked = 0;
  for (let s1 = sLo; s1 <= sHi; s1 += 2) {
    tried++;
    const jA = (s1 - 2 - segBase) >> 1, jB = jA + 2;
    if (bad[jA] || bad[jB]) continue;
    surv++;
    // splits 収集
    const nSplit = fC[jA] + fC[jB] + (resP[jA] > 0 ? 1 : 0) + (resP[jB] > 0 ? 1 : 0);
    const spP = nSplit ? new Array(nSplit) : EMPTY, spE = nSplit ? new Array(nSplit) : EMPTY;
    let si = 0;
    for (let t = 0; t < fC[jA]; t++) { spP[si] = fP[(jA << 3) + t]; spE[si] = fE[(jA << 3) + t]; si++; }
    for (let t = 0; t < fC[jB]; t++) { spP[si] = fP[(jB << 3) + t]; spE[si] = fE[(jB << 3) + t]; si++; }
    if (resP[jA] > 0) { spP[si] = resP[jA]; spE[si] = 1; si++; }
    if (resP[jB] > 0) { spP[si] = resP[jB]; spE[si] = 1; si++; }
    const G = Gv[jA] * Gv[jB];
    // DFS（fast2 と同一構造）
    let prods = [[1n, 0n]];
    for (let t = 0; t < nSplit; t++) {
      const p = spP[t], e = spE[t];
      const rep = getRep(p);
      const px = BigInt(rep[0]), py = BigInt(rep[1]);
      const powPlus = [[1n, 0n]], powMinus = [[1n, 0n]];
      let pr = 1n, pi2 = 0n, qr = 1n, qi = 0n;
      for (let j = 1; j <= e; j++) {
        const nr = pr * px - pi2 * py, ni = pr * py + pi2 * px; pr = nr; pi2 = ni; powPlus.push([pr, pi2]);
        const mr = qr * px + qi * py, mi = -qr * py + qi * px; qr = mr; qi = mi; powMinus.push([qr, qi]);
      }
      const next = [];
      for (const pair of prods) {
        const wr = pair[0], wi = pair[1];
        for (let j = 0; j <= e; j++) {
          const A = powPlus[j], Bm = powMinus[e - j];
          const cr = wr * A[0] - wi * A[1], ci = wr * A[1] + wi * A[0];
          next.push([cr * Bm[0] - ci * Bm[1], cr * Bm[1] + ci * Bm[0]]);
        }
      }
      prods = next;
    }
    const Gb = BigInt(G), s1b = BigInt(s1), s1sq = s1b * s1b;
    for (const pair of prods) {
      leaves++;
      const a = Gb * (pair[0] - pair[1]), b = Gb * (pair[0] + pair[1]);
      const s0 = a < 0n ? -a : a, s2 = b < 0n ? -b : b;
      if (s2 < s1b) continue;
      if (s2 > Lbig || s0 > Lbig || s0 === 0n) continue;
      checked++;
      const v3 = 2n * s2 * s2 - s1sq - 8n;
      if (v3 < 1n) continue;
      // Number 估計 + BigInt 確認
      const r0 = Math.round(Math.sqrt(Number(v3)));
      let r3 = -1n;
      for (let c = r0 - 2; c <= r0 + 2; c++) {
        if (c < 1) continue;
        const cb = BigInt(c);
        if (cb * cb === v3) { r3 = cb; break; }
      }
      if (r3 < 0n) continue;
      if (r3 > Lbig) continue;
      cumSOL++;
      const sol = [Number(s0), s1, Number(s2), Number(r3)];
      logLine('SOL |s|=(' + sol.join(',') + ')');
      console.log('SOL |s|=(' + sol.join(',') + ')');
    }
  }
  cumTried += tried; cumSurv += surv; cumLeaves += leaves; cumChecked += checked;
  logLine('SEG ' + segIdx + ' ' + sHi + ' ' + cumTried + ' ' + cumSurv + ' ' + cumLeaves + ' ' + cumChecked + ' ' + cumSOL + ' ' + ((Date.now() - tseg) / 1000).toFixed(1));
  segIdx++;
  if (segIdx % 8 === 0) {
    console.log('seg ' + segIdx + ' sHi=' + sHi + ' (' + ((Date.now() - t0) / 1000).toFixed(0) + 's elapsed) cumSOL=' + cumSOL +
      ' surv=' + cumSurv + ' leaves=' + cumLeaves);
  }
}
logLine('DONE ' + L + ' tried=' + cumTried + ' survived=' + cumSurv + ' leaves=' + cumLeaves + ' checked=' + cumChecked + ' solutions=' + cumSOL);
console.log('DONE L=' + L + ' tried=' + cumTried + ' survived=' + cumSurv + ' leaves=' + cumLeaves + ' checked=' + cumChecked + ' solutions=' + cumSOL);
console.log('total ' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
