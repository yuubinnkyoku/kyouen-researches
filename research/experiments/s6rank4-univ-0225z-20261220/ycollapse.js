// ycollapse.js — 補題 Y-COLLAPSE (s=6 ep>0): s≥8 で第四値を与える Y 族構成
// {a(k−3),a(k−2),b(k−2),a(k−1),b(k−1)} (k=4: {a1,a2,b2,a3,b3}) の box は
// s=6 ep>0 では box(Y) = M(g4−f2) ≥ box_q0 = M(f8+g8) (等号は退化端点 φ0=π/12 のみ)。
// これが rank = 4 exactly の構造的機構 (Y が box_q0 を飛び越える)。
//
// 証明の骨格 (すべて本スクリプトで数値確認、定数は有理数で認証):
//   (1) vspan − uspan = 2(sin4φ − sin2φ) > 0 (4φ, 2φ ∈ (0, π/2) で sin 増加)
//       ⟹ box(Y) = vspan = M(g4 − f2)
//   (2) h(φ) := g4 − f2 − (f8+g8) は h(φ0) = 0 (Q(√3) 正確)
//   (3) h'(φ) = −4f4 − 2g2 + 16|cos8φ| ≥ 8 − 4·(25/49) − 2·(10/7) = 8 − 240/49 > 0
//       (f4 = √2 sin(4φ−π/4) ≤ √2·sin(5π/44) < √2·(5/14) < (10/7)(5/14) = 25/49、
//        g2 ≤ √2 < 10/7、|cos8φ| ≥ |cos(2π/3)| = 1/2)
//   ⟹ h は窓内で厳密単調増加、h > 0 on (φ0, π/11]、box(Y) > box_q0 (端点を除く)。
//
// モード:
//   node ycollapse.js grid      — float grid 検証 (h, h', vspan−uspan, 等号位置)
//   node ycollapse.js qsqrt3     — h(φ0) = 0 の Q(√3) 正確検証 (BigInt)
//   node ycollapse.js constants  — 認証定数の有理数検証 (BigInt)
//   node ycollapse.js sweep      — 有理 spot で box5(Y) === 整数形 (BigInt) + box(Y) ≥ box_q0 (BigInt)
//   node ycollapse.js all

const fs = require('fs');
const { model_points, box5 } = require('./model.js');

const mode = process.argv[2] || 'all';

// ---------- 盤面インデックス (r4cert.js と同一規約) ----------
// model_points(k=4): apex+ = 0, apex− = 1, その後 r=1..k の a,b,c,d (x鏡像・y鏡像 4点ずつ)
// r4cert.js の点ラベル: index 2 + (r−1)*4 + {0:a, 1:b, 2:c, 3:d}
function idxA(r) { return 2 + (r - 1) * 4 + 0; }
function idxB(r) { return 2 + (r - 1) * 4 + 1; }
const YSET = [idxA(1), idxA(2), idxB(2), idxA(3), idxB(3)]; // {a1,a2,b2,a3,b3}

// ---------- spot 列挙 (s=6, ep>0) ----------
function sOf(A, B) { return Math.round(Math.PI / (2 * Math.atan(B / A))); }
function epPos(A, B) {
  // Re((A+Bi)^6) > 0?
  let x = 1n, y = 0n;
  const a = BigInt(A), b = BigInt(B);
  for (let i = 0; i < 6; i++) { const nx = x * a - y * b, ny = x * b + y * a; x = nx; y = ny; }
  return x < 0n; // ep>0 ⟺ Re(z⁶) < 0 ⟺ φ > π/12
}
function gcd(a, b) { return b === 0 ? a : gcd(b, a % b); }
function spots(Bmax, Amax) {
  const out = [];
  for (let B = 1; B <= Bmax; B++)
    for (let A = B + 1; A <= Amax; A++)
      if (gcd(A, B) === 1 && sOf(A, B) === 6 && epPos(A, B)) out.push([A, B]);
  return out;
}

// ---------- 整数形 ----------
function ci(z, n) { let x = 1n, y = 0n; for (let i = 0; i < n; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; } return [x, y]; }
// box(Y) 整数形: N²[Re+Im](z⁴) − N³[Im−Re](z²)   (= M(g4−f2))
// box_q0 整数形 (s=6 ep>0): 2·Im(z⁸)              (= M(f8+g8))

function emit(path, obj) { fs.writeFileSync(path, JSON.stringify(obj, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1) + '\n'); }

// ---------- grid モード ----------
function gridMode() {
  const PHI0 = Math.PI / 12, R = Math.PI / 11;
  const N = 20000;
  // 端点 φ0 では h = 0 (退化・期待値)。内点 (i≥1) では h > 0 を要求。
  let hMin = Infinity, hMinAt = 0, hprimeMin = Infinity, vumuMin = Infinity, eqCount = 0, bad = 0;
  let hAtPhi0 = null;
  for (let i = 0; i <= N; i++) {
    const phi = PHI0 + (R - PHI0) * (i / N);
    const f = a => Math.sin(a * phi) - Math.cos(a * phi);
    const g = a => Math.sin(a * phi) + Math.cos(a * phi);
    const uspan = g(2) - f(4);   // g2 − f4
    const vspan = g(4) - f(2);   // g4 − f2
    const boxY = Math.max(uspan, vspan);
    const boxq0 = f(8) + g(8);
    const h = boxY - boxq0;
    const hp = -4 * f(4) - 2 * g(2) - 16 * Math.cos(8 * phi); // h'(φ) = −4f4 − 2g2 + 16|cos8φ|
    const vumu = vspan - uspan; // = 2(sin4φ − sin2φ)
    if (i === 0) { hAtPhi0 = h; continue; } // 端点は h=0 が正しい挙動
    if (Math.abs(h) < 1e-12) eqCount++;
    if (h < hMin) { hMin = h; hMinAt = phi; }
    if (hp < hprimeMin) hprimeMin = hp;
    if (vumu < vumuMin) vumuMin = vumu;
    if (!(h > 0 && hp > 0 && vumu > 0 && boxY === vspan)) bad++;
  }
  return { mode: 'grid', N, hAtPhi0, hMinInterior: hMin, hMinAt, hprimeMin, vumuMin, interiorEqCount: eqCount, bad, allOK: bad === 0 && eqCount === 0 && Math.abs(hAtPhi0) < 1e-12 };
}

// ---------- qsqrt3 モード: h(φ0) = 0 の正確検証 ----------
// Q(√3) = {p + q√3 : p,q ∈ Q}。BigInt で分母付き。
function qsqrt3Mode() {
  // φ0 = π/12: 2φ0=π/6, 4φ0=π/3, 8φ0=2π/3
  // sin(π/6)=1/2, cos(π/6)=√3/2, sin(π/3)=√3/2, cos(π/3)=1/2, sin(2π/3)=√3/2, cos(2π/3)=−1/2
  // g4(φ0) = √3/2+1/2 = (1+√3)/2 → [p,q]=[1/2, 1/2]
  // f2(φ0) = 1/2−√3/2 = (1−√3)/2 → [p,q]=[1/2, −1/2]
  // f8(φ0) = √3/2−(−1/2) = (1+√3)/2 → [1/2, 1/2]
  // g8(φ0) = √3/2+(−1/2) = (−1+√3)/2 → [−1/2, 1/2]
  // h = g4 − f2 − f8 − g8 = [1/2−1/2−1/2+1/2, 1/2+1/2−1/2−1/2] = [0, 0]
  const num = (p, q) => ({ p: [p, 1n], q: [q, 1n] }); // p, q は BigInt 分数 [num, den]
  const g4 = { p: [1n, 2n], q: [1n, 2n] };
  const f2 = { p: [1n, 2n], q: [-1n, 2n] };
  const f8 = { p: [1n, 2n], q: [1n, 2n] };
  const g8 = { p: [-1n, 2n], q: [1n, 2n] };
  const sub = (x, y) => ({ p: [x.p[0] * y.p[1] - y.p[0] * x.p[1], x.p[1] * y.p[1]], q: [x.q[0] * y.q[1] - y.q[0] * x.q[1], x.q[1] * y.q[1]] });
  const add = (x, y) => ({ p: [x.p[0]*y.p[1] + y.p[0]*x.p[1], x.p[1]*y.p[1]], q: [x.q[0]*y.q[1] + y.q[0]*x.q[1], x.q[1]*y.q[1]] });
  const h = sub(sub(g4, f2), add(f8, g8));
  const zero = h.p[0] === 0n && h.q[0] === 0n;
  // 追加: h'(φ0) = −4f4 − 2g2 + 16|cos8φ0| の正確値
  // f4(φ0) = sin(π/3)−cos(π/3) = (√3−1)/2, g2(φ0) = (1+√3)/2, |cos(2π/3)| = 1/2
  // h'(φ0) = −4(√3−1)/2 − 2(1+√3)/2 + 8 = −2√3+2 −1−√3 +8 = 9 − 3√3 > 0 (√3 < 3)
  const hp0ok = 9n * 3n > 3n * 3n; // 27 > 9 (3√3 < 9 ⟺ √3 < 3 の BigInt 厳密比較: 9²=81 > 3·3²=27
  const hp0exact = { p: 9n, q: -3n, note: '9 − 3√3, positive since 81 > 27 i.e. √3 < 3' };
  return { mode: 'qsqrt3', hAtPhi0Zero: zero, hp0: hp0exact, hp0Positive: hp0ok, allOK: zero && hp0ok };
}

// ---------- constants モード ----------
function constantsMode() {
  // 必要な有理数認証:
  //  (a) √2 < 10/7: 200 < 100? no — 10²/7² = 100/49 > 2 ⟺ 100 > 98 ✓
  //  (b) π < 22/7 (5π/44 < 5/14 に使用): atan 交互級数
  //  (c) f4 ≤ √2 sin(5π/44) < √2 · (5π/44) < √2·(5·22/(44·7)) = √2·(5/14) < (10/7)(5/14) = 25/49
  //  (d) g2 ≤ √2 < 10/7
  //  (e) |cos8φ| ≥ 1/2 (8φ ∈ (2π/3, 8π/11] ⊂ [2π/3, π) で |cos| 単調... cos ≤ cos(2π/3) = −1/2)
  //  (f) h' ≥ 16·(1/2) − 4·(25/49) − 2·(10/7) = 8 − 100/49 − 20/7 = (392 − 100 − 140)/49 = 152/49 > 0
  const D = 49n;
  const lhs = 16n * D / 2n; // 16·(1/2)·49 = 392
  const c1 = 4n * 25n;      // 100
  const c2 = 2n * 10n * 7n; // 140
  const hprimeBound = { num: 392n - 100n - 140n, den: 49n }; // 152/49
  // π < 22/7: atan(1/2)+atan(1/3) 交互級数の剰余つき上界
  function atanUpper(xNum, xDen, terms) {
    // atan(x) = Σ (−1)^k x^{2k+1}/(2k+1) < 部分和 + 次項 (x∈(0,1), 交代・減少)
    let s = { n: 0n, d: 1n }, k = 0n, xn = xNum, xd = xDen;
    while (k < terms) {
      const term = { n: xn, d: xd * (2n * k + 1n) };
      const dd = s.d * term.d;
      if (k % 2n === 0n) s = { n: s.n * term.d + term.n * s.d, d: dd };
      else s = { n: s.n * term.d - term.n * s.d, d: dd };
      xn *= xNum * xNum; xd *= xDen * xDen; k++;
    }
    // 剰余上界 = 次項
    const rem = { n: xn, d: xd * (2n * terms + 1n) };
    const dd = s.d * rem.d;
    return { n: s.n * rem.d + rem.n * s.d, d: dd }; // 偶数項で終える (terms 偶数) → 上界
  }
  const pi = { n: 4n * (atanUpper(1n, 2n, 40n).n * atanUpper(1n, 3n, 40n).d + atanUpper(1n, 3n, 40n).n * atanUpper(1n, 2n, 40n).d), d: 4n * 0n + (atanUpper(1n, 2n, 40n).d * atanUpper(1n, 3n, 40n).d) };
  const piUpper = pi; // 4(atanUp(1/2)+atanUp(1/3)) — atanUpper は上界なのでこれも上界
  const piLess22_7 = piUpper.n * 7n < 22n * piUpper.d;
  const sqrt2Less10_7 = 100n > 98n;
  const hprimePositive = hprimeBound.num > 0n;
  return { mode: 'constants', piLess22_7, sqrt2Less10_7, hprimeBoundNum: hprimeBound.num, hprimeBoundDen: hprimeBound.den, hprimePositive, allOK: piLess22_7 && sqrt2Less10_7 && hprimePositive };
}

// ---------- sweep モード ----------
function sweepMode() {
  const sp = spots(60, 1200);
  let pin = 0, ineq = 0, minMargin = null, minAt = null, bad = 0;
  for (const [A, B] of sp) {
    const N = BigInt(A * A + B * B);
    const z = [BigInt(A), BigInt(B)];
    const z2 = ci(z, 2), z4 = ci(z, 4), z8 = ci(z, 8);
    // box(Y) 整数形: N²[Re+Im](z⁴) − N³[Im−Re](z²)
    const boxYcf = N * N * (z4[0] + z4[1]) - N * N * N * (z2[1] - z2[0]);
    const boxq0cf = 2n * z8[1];
    // model 盤面での box5
    const pts = model_points(4, A, B);
    const boxYmodel = box5(pts, YSET);
    if (boxYmodel !== boxYcf) bad++;
    else pin++;
    if (boxYmodel >= boxq0cf) ineq++;
    else bad++;
    // margin (相対)
    if (minMargin === null || boxYmodel - boxq0cf < minMargin) { minMargin = boxYmodel - boxq0cf; minAt = [A, B]; }
  }
  return { mode: 'sweep', spots: sp.length, pin, ineq, minMargin: minMargin === null ? null : minMargin.toString(), minAt, bad, allOK: bad === 0 };
}

let out = {};
if (mode === 'grid' || mode === 'all') { const r = gridMode(); emit('outputs/r4-ycollapse-grid.json', r); console.log('grid:', JSON.stringify(r, (k, v) => typeof v === 'bigint' ? v.toString() : v)); }
if (mode === 'qsqrt3' || mode === 'all') { const r = qsqrt3Mode(); emit('outputs/r4-ycollapse-qsqrt3.json', r); console.log('qsqrt3:', JSON.stringify(r, (k, v) => typeof v === 'bigint' ? v.toString() : v)); }
if (mode === 'constants' || mode === 'all') { const r = constantsMode(); emit('outputs/r4-ycollapse-constants.json', r); console.log('constants:', JSON.stringify(r, (k, v) => typeof v === 'bigint' ? v.toString() : v)); }
if (mode === 'sweep' || mode === 'all') { const r = sweepMode(); emit('outputs/r4-ycollapse-sweep.json', r); console.log('sweep:', JSON.stringify(r, (k, v) => typeof v === 'bigint' ? v.toString() : v)); }
