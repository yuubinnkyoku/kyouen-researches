#!/usr/bin/env node
// cf_f11_verify.js — F11 族（第6シード (A,B,g)=(314417,71772,1), (L,M)=(3577,4779)）の
// Pell 単元の厳密検証。cf_f8_verify.js と同じ手順:
//  (0) シードの弦4つ組が census SOL と一致することを再確認
//  (1) CF 不変式 d | (D−m²) を全ステップで検査しつつ周期 T を再導出
//  (2) 状態 (m,d,a) の 2T での再現（周期確認）
//  (3) D ≡ 1 (mod 8) → 半整数単元なし → ε は最大秩序の基本単元
//  (4) プロダクトツリーで ε = U+V√D を厳密材料化（U = p_{T−1}, V = q_{T−1}）
//  (5) U²−D·V² = ±1 の厳密検査（BigInt）・norm+1 単元の決定
//  (6) 次世代 (L',M') = (U₊L+QV₊M, U₊M+PV₊L) と弦長4つ組の厳密検査（第2差分系）
//  (7) sha256・桁数・先頭/末尾桁のフィンガープリント出力
'use strict';
const crypto = require('crypto');
const B = BigInt;
const D = 4919334012093203736865n;
const A0v = 314417n, Bv = 71772n, G = 1n, L0 = 3577n, M0 = 4779n;
const SEED_SOL = [95674445n, 1245870399n, 1759327287n, 2153664773n]; // census SOL
const P = A0v * A0v - Bv * Bv;
const Q = (A0v * A0v - 9n * Bv * Bv) / (G * G);
const t0 = Date.now();

function isqrtBig(v) {
  if (v < 2n) return v;
  let x = 1n << BigInt(Math.ceil(v.toString(2).length / 2));
  while (true) { const y = (x + v / x) >> 1n; if (y >= x) break; x = y; }
  while (x * x > v) x -= 1n;
  while ((x + 1n) * (x + 1n) <= v) x += 1n;
  return x;
}
// ---- (0) シードの弦4つ組の再確認 ----
{
  const s0 = A0v * L0 - (3n * Bv / G) * M0;
  const s1 = (A0v / G) * M0 - Bv * L0;
  const s2 = (A0v / G) * M0 + Bv * L0;
  const s3 = A0v * L0 + (3n * Bv / G) * M0;
  const ok = s0 === SEED_SOL[0] && s1 === SEED_SOL[1] && s2 === SEED_SOL[2] && s3 === SEED_SOL[3];
  const e1 = s0 * s0 - 2n * s1 * s1 + s2 * s2;
  const e2 = s1 * s1 - 2n * s2 * s2 + s3 * s3;
  const resid = Q * M0 * M0 - P * L0 * L0;
  console.log('(0) seed chords = (' + [s0, s1, s2, s3].join(',') + ')  census-SOL match=' + ok +
    '  2ndDiff=(' + e1 + ',' + e2 + ')  QM²−PL²=' + resid);
  if (!ok || e1 !== -8n || e2 !== -8n || resid !== 8n) { console.log('FAIL: seed check'); process.exit(1); }
}
const a0 = isqrtBig(D);
console.log('D=' + D + '  a0=' + a0 + '  P=' + P + ' Q=' + Q);
console.log('(3) D mod 8 = ' + (D % 8n) + (D % 8n === 1n ? '  → 半整数単元なし → ε が場の基本単元' : '  WARNING: 半整数単元の可能性を検討せよ'));

// ---- (1) CF 再導出（不変式検査つき）+ a_j 列保存 ----
let m = a0, d = D - a0 * a0;
let a = (a0 + m) / d;
const aList = [];
let k = 0, T = -1, stateT = null;
while (true) {
  k++;
  aList.push(Number(a));
  if (a === 2n * a0) { T = k; stateT = [m, d]; break; }
  const m2 = d * a - m;
  const num = D - m2 * m2;
  if (num % d !== 0n) { console.log('FAIL: invariant broken at k=' + k); process.exit(1); }
  const d2 = num / d;
  a = (a0 + m2) / d2;
  m = m2; d = d2;
  if (k > 10000000) { console.log('period not found within 1e7'); process.exit(1); }
}
console.log('(1) T=' + T + ' (even=' + (T % 2 === 0) + ')  a_j saved: ' + aList.length + ' (' + ((Date.now() - t0) / 1000).toFixed(1) + 's)');

// ---- (2) 2T での状態再現 ----
{
  let mm = stateT[0], dd = stateT[1], aa = 2n * a0;
  let cnt = 0;
  while (cnt < T) {
    const m2 = dd * aa - mm;
    const num = D - m2 * m2;
    if (num % dd !== 0n) { console.log('FAIL2: invariant at 2T walk, step ' + cnt); process.exit(1); }
    const d2 = num / dd;
    aa = (a0 + m2) / d2;
    mm = m2; dd = d2;
    cnt++;
  }
  const ok = aa === 2n * a0 && mm === stateT[0] && dd === stateT[1];
  console.log('(2) state at 2T: a=' + aa + ' (m,d)=(' + mm + ',' + dd + ') expect (' + stateT[0] + ',' + stateT[1] + ') ' + (ok ? 'MATCH — 周期確認 OK' : 'MISMATCH!'));
  if (!ok) process.exit(1);
}

// ---- (4) プロダクトツリーで ε を材料化 ----
console.log('(4) materializing epsilon via product tree...');
const BLK = 4096;
function matMul(X, Y) {
  return [
    [X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
    [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]],
  ];
}
const t1 = Date.now();
let blocks = [];
let cur = null;
for (let idx = 0; idx < T; idx++) { // 因子 M_0..M_{T-1}
  const av = idx === 0 ? a0 : B(aList[idx - 1]);
  const M = [[av, 1n], [1n, 0n]];
  cur = cur === null ? M : matMul(cur, M);
  if ((idx + 1) % BLK === 0 || idx === T - 1) { blocks.push(cur); cur = null; }
}
while (blocks.length > 1) {
  const nxt = [];
  for (let i = 0; i + 1 < blocks.length; i += 2) nxt.push(matMul(blocks[i], blocks[i + 1]));
  if (blocks.length % 2) nxt.push(blocks[blocks.length - 1]);
  blocks = nxt;
}
const U = blocks[0][0][0], V = blocks[0][1][0];
console.log('  materialized in ' + ((Date.now() - t1) / 1000).toFixed(1) + 's');
// ---- (5) 厳密検査 + フィンガープリント ----
let Uplus = U, Vplus = V; // norm +1 の単元（次世代の生成に使う）
{
  const norm = U * U - D * V * V;
  console.log('(5) U²−D·V² = ' + norm);
  if (norm === 1n) {
    console.log('  == +1  EXACT OK（T 偶 → p_{T−1} が norm+1 基本単元・ε₊ = ε）');
  } else if (norm === -1n) {
    console.log('  == −1  EXACT OK（T 奇 → p_{T−1} は負 Pell の基本解・場の基本単元）');
    Uplus = U * U + D * V * V;
    Vplus = 2n * U * V;
    const chk = Uplus * Uplus - D * Vplus * Vplus;
    console.log('  ε₊ = ε₋²: U₊²−D·V₊² = ' + chk + (chk === 1n ? '  == +1  EXACT OK' : '  FAIL'));
  } else { console.log('  FAIL: norm is not ±1'); process.exit(1); }
  const t2 = Date.now();
  const sU = U.toString(), sV = V.toString();
  console.log('  toString ' + ((Date.now() - t2) / 1000).toFixed(1) + 's');
  console.log('  digits(U)=' + sU.length + '  digits(V)=' + sV.length);
  console.log('  sha256(U) = ' + crypto.createHash('sha256').update(sU).digest('hex'));
  console.log('  sha256(V) = ' + crypto.createHash('sha256').update(sV).digest('hex'));
  console.log('  U head=' + sU.slice(0, 40) + '...  tail=...' + sU.slice(-40));
  console.log('  V head=' + sV.slice(0, 40) + '...  tail=...' + sV.slice(-40));
  if (norm === -1n) {
    const sUp = Uplus.toString();
    console.log('  digits(U₊)=' + sUp.length + '  sha256(U₊)=' + crypto.createHash('sha256').update(sUp).digest('hex'));
    console.log('  U₊ head=' + sUp.slice(0, 40) + '...  tail=...' + sUp.slice(-40));
  }
}
// ---- (6) 次世代（norm +1 の単元で生成）----
{
  const L1 = Uplus * L0 + Q * Vplus * M0;
  const M1 = Uplus * M0 + P * Vplus * L0;
  const r = Q * M1 * M1 - P * L1 * L1;
  console.log('(6) next-gen (L\',M\'): QM\'²−PL\'² = ' + r + (r === 8n ? '  == 8  OK' : ' FAIL'));
  const s0 = A0v * L1 - (3n * Bv / G) * M1;
  const s1 = (A0v / G) * M1 - Bv * L1;
  const s2 = (A0v / G) * M1 + Bv * L1;
  const s3 = A0v * L1 + (3n * Bv / G) * M1;
  const e1 = s0 * s0 - 2n * s1 * s1 + s2 * s2;
  const e2 = s1 * s1 - 2n * s2 * s2 + s3 * s3;
  console.log('  chords 2ndDiff: e1=' + e1 + ' e2=' + e2 + (e1 === -8n && e2 === -8n ? '  OK' : ' FAIL'));
  console.log('  increasing=' + (s0 > 0n && s0 < s1 && s1 < s2 && s2 < s3) + ' allOdd=' + [s0, s1, s2, s3].every((x) => x % 2n === 1n));
  const d3s = s3.toString();
  console.log('  digits(d3_next)=' + d3s.length + '  sha256(d3_next)=' + crypto.createHash('sha256').update(d3s).digest('hex'));
  console.log('  d3_next head=' + d3s.slice(0, 40) + '...  tail=...' + d3s.slice(-40));
}
console.log('total ' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
