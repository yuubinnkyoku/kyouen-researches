#!/usr/bin/env node
// cand24.js - K3487 (2トークン残余ゲーム y=24族 パラメトリック閉形式fit) 検証コード
// 注意: 本ファイルは lightweight 環境 (TypeScriptサンドボックス) で実行した検証ロジックの
// node移植版であり、公開時点ではネイティブ環境では未実行。output/audit.json の数値は
// TSサンドボックスでの実測値。cand24 は偶数y系ボディ (published cand22 系統) の Y=24
// パラメトリック転写。published cand22.py からの機械翻訳・逆rename byte同一検証は未実施。
"use strict";
function qOdd(k) { return (k % 2 === 1) ? k : k - 1; }
function odd(n) { return n % 2 !== 0; }
function bk(off, k) { return 1 <= off && off <= 2 * k - 1 && odd(off); }
// ---- cand23 (奇数y系ボディ, Y=23, K1258 fit) ----
const Y23 = 23;
function inT23(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y23 - 1) { const S = x + Y23; return odd(R) && R <= qOdd(S); }
  const d = x - z, o = R - z;
  if (d === -Y23) {
    const cap = odd(z) ? z + Y23 - 1 : z + Y23;
    if (odd(R) && R <= (odd(z) ? z : z - 1)) return true;
    if (odd(z)) return o % 2 === 0 && 2 <= o && o <= cap - z;
    return odd(o) && 1 <= o && o <= cap - z;
  }
  if (odd(z)) {
    const ladder = odd(R) && R <= z;
    if ((d + 3 * Y23) % 4 === 0) { const op = (d + 3 * Y23) / 2; if (Y23 + 1 <= op && op <= 2 * Y23 && R === z + op) return true; }
    if (d === Y23 + 1) return ladder || (o % 2 === 0 && 2 * Y23 <= o && o <= x + Y23);
    if (d >= Y23 + 2) return ladder || R === z + 2 * Y23;
    return ladder;
  }
  const ladder = odd(R) && R <= z - 1;
  if ((d + 3 * Y23) % 4 === 2) { const op = (d + 3 * Y23) / 2; if (Y23 + 1 <= op && op <= 2 * Y23 && R === z + op) return true; }
  if (d === Y23 + 1) return ladder || (odd(o) && 2 * Y23 + 1 <= o && o <= x + Y23);
  if (d >= Y23 + 2) return ladder || R === z + 2 * Y23 + 1;
  return ladder;
}
function inP23(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y23 - 1) { const S = x + Y23; return odd(S) && R >= qOdd(S) + 1; }
  const d = x - z, off = R - z;
  const bY = bk(off, Y23);
  const bandBase = off % 2 === 0 && 2 * Y23 + 2 <= off && off <= x + Y23;
  const bandInt = off % 2 === 0 && 2 * Y23 + 2 <= off && off <= x + Y23 - 1;
  const tail = x % 2 === 0 && R >= x + z + Y23 + 1;
  if (odd(z)) {
    if (-Y23 <= d && d <= Y23 && odd(d)) { const k = Math.floor((d + 3 * Y23 + 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
    if (d === Y23 + 1) return bY;
    if (d >= Y23 + 2) { if (d % 2 === 0) return bY || bandBase; return bY || bandInt || tail; }
    return bk(off, Math.floor((d + 3 * Y23 + 1) / 4));
  }
  if (d === -Y23) return false;
  if (d === Y23 + 1) return bY || bandInt || tail;
  if (d >= Y23 + 2) { if (odd(d)) return bY || bandBase; return bY || bandInt || tail; }
  if (d % 2 === 0) { const k = Math.floor((d + 3 * Y23 - 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
  return bk(off, Math.floor((d + 3 * Y23 + 1) / 4));
}
function cand23(z, x, R) {
  if (R <= 0) return 0;
  if (inT23(z, x, R)) return 2;
  if (inP23(z, x, R)) return 1;
  return 0;
}
// ---- cand24 (偶数y系ボディ, Y=24, K3487 fit) ----
const Y = 24;
function inT24(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y - 1) { const S = x + Y; return odd(R) && R <= qOdd(S); }
  const d = x - z, o = R - z;
  if (d === -Y) {
    if (odd(R) && R <= (odd(z) ? z : z - 1)) return true;
    if (odd(z)) return o % 2 === 0 && 2 <= o && o <= Y;
    return odd(o) && 1 <= o && o <= Y - 1;
  }
  if (odd(z)) {
    const ladder = odd(R) && R <= z;
    if ((d + 3 * Y) % 4 === 0 && -Y + 4 <= d && d <= Y) { if (R === z + (d + 3 * Y) / 2) return true; }
    if (d === Y + 1) return ladder || (o % 2 === 0 && 2 * Y <= o && o <= x + Y);
    if (d >= Y + 2) return ladder || R === z + 2 * Y;
    return ladder;
  }
  const ladder = odd(R) && R <= z - 1;
  if ((d + 3 * Y) % 4 === 2 && -Y + 2 <= d && d <= Y - 2) { if (R === z + (d + 3 * Y) / 2) return true; }
  if (d === Y + 1) return ladder || (odd(o) && 2 * Y + 1 <= o && o <= x + Y);
  if (d >= Y + 2) return ladder || R === z + 2 * Y + 1;
  return ladder;
}
function inP24(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y - 1) { const S = x + Y; return odd(S) && R >= qOdd(S) + 1; }
  const d = x - z, off = R - z;
  const bY = bk(off, Y);
  const band = off % 2 === 0 && 2 * Y + 2 <= off && off <= x + Y;
  const tail = odd(x) && R >= x + z + Y + 1;
  if (odd(z)) {
    if (-Y <= d && d <= Y && d % 2 === 0) {
      const k = Math.floor((d + 3 * Y + 2) / 4);
      const th = 2 * k + (((d + 3 * Y) % 4 === 0) ? 1 : 0);
      return bk(off, k) || off >= th;
    }
    if (-Y + 1 <= d && d <= Y - 1 && odd(d)) return bk(off, Math.floor((d + 3 * Y + 1) / 4));
    if (d === Y + 1) return bY;
    return bY || band || tail;
  }
  if (d === -Y) return false;
  if (-Y + 1 <= d && d <= Y - 1 && odd(d)) { const k = Math.floor((d + 3 * Y - 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
  if (-Y + 2 <= d && d <= Y && d % 2 === 0) return bk(off, Math.floor((d + 3 * Y + 1) / 4));
  return bY || band || tail;
}
function cand24(z, x, R) {
  if (R <= 0) return 0;
  if (inT24(z, x, R)) return 2;
  if (inP24(z, x, R)) return 1;
  return 0;
}
function opts24(z, x, R) {
  const A = (x === 24) ? cand23(z, 24, R - 1) : cand24(z, x - 1, R - 1);
  const out = [A, cand23(z, x, R - 1)];
  if (z >= 1) out.push(1 ^ cand24(z - 1, x, R - 1));
  return out;
}
function mexOf(arr) {
  const s = [false, false, false, false, false];
  for (let i = 0; i < arr.length; i++) s[arr[i]] = true;
  let m = 0; while (s[m]) m++; return m;
}
function st(A, B, R) { // K0832 単一トークン全z閉形式
  if (B === 0) return Math.min(R, A) % 2;
  if (B === A) { if (odd(R) && R <= 2 * A - 1) return 2; if (R % 2 === 0 && R <= A - 1) return 0; return A % 2; }
  if (1 <= B && B <= A - 1) { const m = qOdd(B); if (R <= m) return odd(R) ? 2 : 0; if (R < A + B) return (R + B) % 2; return A % 2; }
  const m = qOdd(A); if (R <= m) return odd(R) ? 2 : 0; return A % 2;
}
// ---- 生エンジン (正準化, 状態 (a,b,z,R)=sort(下トークン高, 隙間y)) ----
function makeEngine(AS, BS, ZS, RS) {
  const memo = new Int8Array(AS * BS * ZS * RS).fill(-1);
  function H(A2, B2, z, R) {
    let a = A2, b = B2;
    if (a < b) { const t = a; a = b; b = t; }
    const k = ((a * BS + b) * ZS + z) * RS + R;
    const m = memo[k];
    if (m >= 0) return m;
    let v = 0;
    if (R >= 1) {
      const s0 = [false, false, false, false, false];
      if (b === 0) {
        if (a === 0) { if (z >= 1) s0[1 ^ H(0, 0, z - 1, R - 1)] = true; }
        else if (a > 1) { s0[H(a - 1, 0, z, R - 1)] = true; if (z >= 1) s0[1 ^ H(a, 0, z - 1, R - 1)] = true; }
        else { s0[H(0, 0, z + 1, R - 1)] = true; if (z >= 1) s0[1 ^ H(1, 0, z - 1, R - 1)] = true; }
      } else {
        if (a > 1) s0[H(a - 1, b, z, R - 1)] = true; else s0[H(b, 0, z + 1, R - 1)] = true;
        if (b > 1) s0[H(a, b - 1, z, R - 1)] = true; else s0[H(a, 0, z + 1, R - 1)] = true;
        if (z >= 1) s0[1 ^ H(a, b, z - 1, R - 1)] = true;
      }
      while (s0[v]) v++;
    }
    memo[k] = v;
    return v;
  }
  return H;
}
// ---- 電池 (TSサンドボックス実測の再現) ----
function main() {
  const out = { check: 'y=24 fit battery', boxes: [] };
  { // box1: engine + identity + tail
    const H = makeEngine(62, 30, 30, 120);
    let n = 0, eBad = 0, iBad = 0, tailN = 0, tailBad = 0;
    for (let z = 0; z <= 14; z++) for (let x = 24; x <= 40; x++) {
      const Rmax = x + z + 50;
      for (let R = 0; R <= Rmax; R++) {
        n++;
        const cv = cand24(z, x, R);
        if (H(x, 24, z, R) !== cv) eBad++;
        if (R >= 1 && mexOf(opts24(z, x, R)) !== cv) iBad++;
        if (R >= x + z + 25) { tailN++; if (cv !== (x + 24) % 2) tailBad++; }
      }
    }
    out.boxes.push({ name: 'box1', z: '0..14', x: '24..40', Rmax: 'x+z+50', points: n, engine_bad: eBad, identity_bad: iBad, tail_points: tailN, tail_bad: tailBad });
  }
  { // box2
    const H = makeEngine(47, 25, 64, 132);
    let n = 0, bad = 0;
    for (let z = 15; z <= 30; z++) for (let x = 24; x <= 46; x++) {
      const Rmax = x + z + 40;
      for (let R = 0; R <= Rmax; R++) { n++; if (H(x, 24, z, R) !== cand24(z, x, R)) bad++; }
    }
    out.boxes.push({ name: 'box2', z: '15..30', x: '24..46', Rmax: 'x+z+40', points: n, engine_bad: bad });
  }
  { // box3: merge region
    const H = makeEngine(47, 25, 64, 132);
    let n = 0, bad = 0, mN = 0, mBad = 0;
    for (let z = 49; z <= 60; z++) for (let x = 24; x <= 35; x++) {
      const Rmax = x + z + 30;
      for (let R = 0; R <= Rmax; R++) {
        n++;
        const cv = cand24(z, x, R);
        if (H(x, 24, z, R) !== cv) bad++;
        if (x <= z - 25) { mN++; if (cv !== st(x + 24, z, R)) mBad++; }
      }
    }
    out.boxes.push({ name: 'box3-merge', z: '49..60', x: '24..35', Rmax: 'x+z+30', points: n, engine_bad: bad, merge_points: mN, merge_bad: mBad });
  }
  { // far LCG seed 20261233
    const H = makeEngine(51, 25, 64, 152);
    let seed = 20261233;
    function nxt(mod) { seed = (seed * 1103515245 + 12345) % 2147483648; return seed % mod; }
    const cnt = [0, 0, 0, 0], bad = [0, 0, 0, 0];
    let skipped = 0, tailN = 0, tailBad = 0;
    for (let i = 0; i < 10000; i++) {
      const mode = i % 4;
      const z = nxt(61);
      const x = 24 + nxt(27);
      let R;
      if (mode === 0) R = 1 + nxt(x + z + 26);
      else if (mode === 1) R = x + z + 25 + (nxt(7) - 3);
      else if (mode === 2) R = 1 + nxt(150);
      else R = x + z + 25 + nxt(50);
      if (R > 150 || z > 60) { skipped++; continue; }
      cnt[mode]++;
      const cv = cand24(z, x, R);
      if (H(x, 24, z, R) !== cv) bad[mode]++;
      if (R >= x + z + 25) { tailN++; if (cv !== (x + 24) % 2) tailBad++; }
    }
    out.boxes.push({ name: 'far-lcg', seed: 20261233, modes_cnt: cnt, modes_bad: bad, skipped, tail_points: tailN, tail_bad: tailBad });
  }
  console.log(JSON.stringify(out, null, 2));
}
main();
