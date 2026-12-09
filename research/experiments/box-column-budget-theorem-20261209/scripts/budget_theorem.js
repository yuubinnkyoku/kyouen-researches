#!/usr/bin/env node
'use strict';
// budget_theorem.js — 汎用列予算定理（K1939）の機械検証一式
//
// 定理（紙証明・全称）: 曲線q=4ゲーム（q点共円または共線が禁止） on
//   B = A × {0..m−1}（A ⊆ ℤ^{d−1} 有限、縦列 C 本、各列 m 点）において
//   m ≥ m*(C,q) = (q−2)(1 + C(M,q−2)) + 2C(M,q−1) + 1,  M = (q−1)(C−1)
//   なら全極大安全集合は列満杯（各列 q−1 石）で s = 容量 = (q−1)C・極大⟺最大。
//
// 検証スタック:
//  [1] 幾何エンジン独立較正: 4点共円共線の全称判定（BigInt有理数）で
//      Q(3,3,3..7)・Q(2,2,11..13)・Q(2,3,7) を全列挙し出版値と照合
//  [2] 予算補題の有限検証: ランダム点集合 S（安全である必要なし）で
//      各列 i (k_i ≤ 2): |blocked_i| ≤ 2C(N−k_i,3) + k_i·C(N−k_i,2)
//  [3] 構成全列挙: (k_i) ∈ {0..q−1}^C 全列挙で m*(C,q) 閉形式と一致確認
//  [4] f表: s(C,m) ≥ f_C(m) の全称下界表（(3,3): C=9 など）
//  [5] 較正: f_C(m) ≤ 実測 s（(2,2,m) m=2..10・(2,3,m) m=3..7・(3,3,m) m=2..5）

const out = [];
const log = (s) => { out.push(s); console.log(s); };
let FAIL = 0;
const assert = (cond, msg) => { if (!cond) { FAIL++; log('  !! FAIL: ' + msg); } };

// ---------- BigInt 分数 ----------
function gcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { [a, b] = [b, a % b]; } return a; }
function fr(n, d) { d = d === undefined ? 1n : d; if (d < 0n) { n = -n; d = -d; } const g = gcd(n, d) || 1n; return [n / g, d / g]; }
const fAdd = (x, y) => fr(x[0]*y[1] + y[0]*x[1], x[1]*y[1]);
const fSub = (x, y) => fr(x[0]*y[1] - y[0]*x[1], x[1]*y[1]);
const fMul = (x, y) => fr(x[0]*y[0], x[1]*y[1]);
const fNeg = (x) => fr(-x[0], x[1]);
const fIsZero = (x) => x[0] === 0n;
const fEq = (x, y) => x[0] === y[0] && x[1] === y[1];
const fSign = (x) => (x[0] > 0n ? 1 : x[0] < 0n ? -1 : 0);
const fIsInt = (x) => x[1] === 1n;
function isqrt(n) { if (n < 0n) return -1n; if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
const isSquare = (n) => { if (n < 0n) return false; const r = isqrt(n); return r * r === n; };
// 有理数の平方根が有理数か: w = [a,b] (b>0, 既約) → a,b とも平方数
function fSqrtRational(w) { if (w[0] < 0n) return null; if (w[0] === 0n) return [0n, 1n]; if (isSquare(w[0]) && isSquare(w[1])) return fr(isqrt(w[0]), isqrt(w[1])); return null; }

// ---------- 幾何エンジン（3D・整数点・BigInt厳密） ----------
const cross3 = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const dot3 = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const sub3 = (a, b) => [a[0]-b[0], a[1]-b[1], a[2]-b[2]];
const norm2 = (p) => p[0]*p[0]+p[1]*p[1]+p[2]*p[2];

const collinear3 = (p1, p2, p3) => { const c = cross3(sub3(p2,p1), sub3(p3,p1)); return c[0]===0n && c[1]===0n && c[2]===0n; };

// 3点を通る円（非共線）: 中心 c（有理数）と r^2（有理数）
function circleThrough3(p1, p2, p3) {
  const u = sub3(p2, p1), v = sub3(p3, p1);
  const n = cross3(u, v);
  // 方程式: 2c·u = |p2|^2-|p1|^2, 2c·v = |p3|^2-|p1|^2, c·n = p1·n
  const r1 = [2n*u[0], 2n*u[1], 2n*u[2]], r2 = [2n*v[0], 2n*v[1], 2n*v[2]], r3 = n;
  const b1 = BigInt(norm2(p2) - norm2(p1)), b2 = BigInt(norm2(p3) - norm2(p1)), b3 = BigInt(dot3(n, p1));
  const det = (m) => m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
  const M = [r1, r2, r3];
  const D = det(M);
  if (D === 0n) return null; // 共線
  const solveCol = (j) => { const Mp = M.map((row, i) => row.map((x, k) => k === j ? [b1,b2,b3][i] : x)); return fr(det(Mp), D); };
  const c = [solveCol(0), solveCol(1), solveCol(2)];
  const dx = fSub(c[0], fr(BigInt(p1[0]))), dy = fSub(c[1], fr(BigInt(p1[1]))), dz = fSub(c[2], fr(BigInt(p1[2])));
  const rr2 = fAdd(fAdd(fMul(dx,dx), fMul(dy,dy)), fMul(dz,dz));
  return { c, r2: rr2, n };
}

// 4点が共円または共線（禁止組）か
function forbidden4(p1, p2, p3, p4) {
  if (collinear3(p1,p2,p3) && collinear3(p1,p2,p4)) return true; // 全共線
  // 最初の非共線3点組の円に第4点が乗るか（3点で円が定まるので他組は同値）
  let tri = null, fourth = null;
  if (!collinear3(p1,p2,p3)) { tri = [p1,p2,p3]; fourth = p4; }
  else if (!collinear3(p1,p2,p4)) { tri = [p1,p2,p4]; fourth = p3; }
  else if (!collinear3(p1,p3,p4)) { tri = [p1,p3,p4]; fourth = p2; }
  else if (!collinear3(p2,p3,p4)) { tri = [p2,p3,p4]; fourth = p1; }
  else return true; // 全ての3点組が共線 → 全共線
  const circ = circleThrough3(tri[0], tri[1], tri[2]);
  // 共面性: 第4点が3点の平面内にあるか（3Dでは等距離だけでは球面になる）
  const nn = circ.n;
  const dp = nn[0]*BigInt(fourth[0]-tri[0][0]) + nn[1]*BigInt(fourth[1]-tri[0][1]) + nn[2]*BigInt(fourth[2]-tri[0][2]);
  if (dp !== 0n) return false;
  const dx = fSub(circ.c[0], fr(BigInt(fourth[0])));
  const dy = fSub(circ.c[1], fr(BigInt(fourth[1])));
  const dz = fSub(circ.c[2], fr(BigInt(fourth[2])));
  return fEq(fAdd(fAdd(fMul(dx,dx), fMul(dy,dy)), fMul(dz,dz)), circ.r2);
}

// ---------- [1] Q 較正: 全4点組列挙 ----------
function boxPoints(a, b, m) { const pts = []; for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) for (let z = 0; z < m; z++) pts.push([BigInt(x), BigInt(y), BigInt(z)]); return pts; }
function countQuads(a, b, m) {
  const pts = boxPoints(a, b, m); const n = pts.length; let cnt = 0;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++) if (forbidden4(pts[i], pts[j], pts[k], pts[l])) cnt++;
  return cnt;
}

log('=== [1] 幾何エンジン独立較正: 全列挙 Q vs 出版値 ===');
const pubQ33 = {3:468, 4:1117, 5:1981, 6:3207, 7:4775};
for (const [m, expect] of Object.entries(pubQ33)) {
  const q = countQuads(3, 3, +m);
  const ok = q === expect;
  log(`Q(3,3,${m}) = ${q} (出版 ${expect}) ${ok ? '✓' : '✗ 不一致!'}`);
  assert(ok, `Q(3,3,${m})`);
}
const pubQ22 = {11:2721, 12:3792, 13:5153};
for (const [m, expect] of Object.entries(pubQ22)) {
  const q = countQuads(2, 2, +m);
  const ok = q === expect;
  log(`Q(2,2,${m}) = ${q} (出版 ${expect}) ${ok ? '✓' : '✗ 不一致!'}`);
  assert(ok, `Q(2,2,${m})`);
}
{ const q = countQuads(2, 3, 7); const ok = q === 1466; log(`Q(2,3,7) = ${q} (census 1466) ${ok ? '✓' : '✗'}`); assert(ok, 'Q(2,3,7)'); }

// ---------- [2] 予算補題の有限検証 ----------
// blocked_i = { t : (i,t) が空点で、S のある3点組と共円または共線 }
function blockedSet(S, colKey, colIdx, m) {
  // colKey: 列を特定する (x,y) [3D] または x [2D→(x,0)]
  const Sset = new Set(S.map(p => p.join(',')));
  const inCol = S.filter(p => p[0] === colKey[0] && p[1] === colKey[1]);
  const ScolSet = new Set(inCol.map(p => p[2].toString()));
  const blocked = new Set();
  const N = S.length, k = inCol.length;
  const onLineTriple = inCol.length >= 3; // 列内3点 → 列全体がブロック
  // 3点組全列挙（列内3点組は列全体ブロック）
  for (let a = 0; a < N; a++) for (let b = a+1; b < N; b++) for (let c = b+1; c < N; c++) {
    const T = [S[a], S[b], S[c]];
    const tOn = T.filter(p => p[0] === colKey[0] && p[1] === colKey[1]);
    if (tOn.length === 3) { for (let z = 0n; z < BigInt(m); z++) { const zs = z.toString(); if (!ScolSet.has(zs)) blocked.add(zs); } continue; }
    if (collinear3(T[0], T[1], T[2])) {
      // 直線 ∩ L_i ≤ 1 点
      const p1 = T[0], d = sub3(T[1], T[0]);
      let t = null;
      if (d[0] !== 0n) { t = fr(BigInt(colKey[0]) - p1[0], d[0]); if (d[1] !== 0n) { const t2 = fr(BigInt(colKey[1]) - p1[1], d[1]); if (!fEq(t, t2)) continue; } }
      else if (d[1] !== 0n) { t = fr(BigInt(colKey[1]) - p1[1], d[1]); if (p1[0] !== BigInt(colKey[0])) continue; }
      else continue; // 直線が縦（列に平行）かつ列内3点でない → 交差なし
      const z = fAdd(fr(p1[2]), fMul(t, fr(d[2])));
      if (fIsInt(z) && z[0] >= 0n && z[0] < BigInt(m) && !ScolSet.has(z[0].toString())) blocked.add(z[0].toString());
    } else {
      // 円（3点の平面内）∩ 縦線 L_i: 平面 ∩ L_i ≤ 1点（鉛直平面なら0または全列）
      const circ = circleThrough3(T[0], T[1], T[2]);
      const nn = circ.n;
      const d0 = nn[0]*T[0][0] + nn[1]*T[0][1] + nn[2]*T[0][2];
      const cand = []; // 候補 z（BigInt）
      if (nn[2] === 0n) {
        // 鉛直平面: L_i が平面内か
        if (nn[0]*BigInt(colKey[0]) + nn[1]*BigInt(colKey[1]) !== d0) continue;
        // 球面（中心は平面内）∩ L_i: (z-cz)^2 = w ≤ 2点
        const wx = fSub(fr(BigInt(colKey[0])), circ.c[0]), wy = fSub(fr(BigInt(colKey[1])), circ.c[1]);
        const w = fSub(circ.r2, fAdd(fMul(wx, wx), fMul(wy, wy)));
        if (fSign(w) < 0) continue;
        const sw = fSqrtRational(w);
        if (sw === null) continue;
        cand.push(fAdd(circ.c[2], sw), fAdd(circ.c[2], fNeg(sw)));
      } else {
        // 平面 ∩ L_i は z 一点
        const zp = fr(d0 - nn[0]*BigInt(colKey[0]) - nn[1]*BigInt(colKey[1]), nn[2]);
        cand.push(zp);
      }
      for (const z of cand) {
        if (!fIsInt(z) || z[0] < 0n || z[0] >= BigInt(m)) continue;
        // 球面チェック: |P - c|^2 = r^2
        const wx = fSub(fr(BigInt(colKey[0])), circ.c[0]), wy = fSub(fr(BigInt(colKey[1])), circ.c[1]), wz = fSub(z, circ.c[2]);
        if (!fEq(fAdd(fAdd(fMul(wx,wx), fMul(wy,wy)), fMul(wz,wz)), circ.r2)) continue;
        if (!ScolSet.has(z[0].toString())) blocked.add(z[0].toString());
      }
    }
  }
  return { blocked: blocked.size, N, k };
}

const comb = (n, k) => { if (k < 0 || n < 0 || n < k) return 0n; let r = 1n; for (let i = 0n; i < BigInt(k); i++) r = r * BigInt(n - Number(i)) / (i + 1n); return r; };

log('\n=== [2] 予算補題の有限検証（ランダム点集合・安全不問・厳密幾何） ===');
let rngState = 123456789n;
function rnd() { rngState = (rngState * 6364136223846793005n + 1442695040888963407n) & 0xFFFFFFFFFFFFFFFFn; return Number(rngState >> 33n); }
const trials = [];
for (const [a, b, m] of [[3,3,8], [2,3,10], [2,2,12]]) {
  for (const Nsz of [12, 16, 20]) trials.push({ a, b, m, Nsz, reps: 12 });
}
let lemBad = 0, lemChecked = 0, tightMax = 0;
for (const tr of trials) {
  const pts = boxPoints(tr.a, tr.b, tr.m);
  for (let rep = 0; rep < tr.reps; rep++) {
    const S = [];
    const used = new Set();
    while (S.length < tr.Nsz) { const p = pts[rnd() % pts.length]; const key = p.join(','); if (!used.has(key)) { used.add(key); S.push(p); } }
    const cols = new Map();
    for (const p of S) { const ck = p[0] + ',' + p[1]; if (!cols.has(ck)) cols.set(ck, []); cols.get(ck).push(p); }
    for (const [ck, stones] of cols) {
      const k = stones.length;
      if (k > 2) continue;
      const [cx, cy] = ck.split(',').map(Number);
      const r = blockedSet(S, [BigInt(cx), BigInt(cy)], 0, tr.m);
      const budget = 2n * comb(r.N - r.k, 3) + BigInt(r.k) * comb(r.N - r.k, 2);
      lemChecked++;
      if (BigInt(r.blocked) > budget) { lemBad++; log(`  !! 補題違反 box=(${tr.a},${tr.b},${tr.m}) N=${r.N} k=${r.k} blocked=${r.blocked} budget=${budget}`); }
      if (budget > 0n) { const ratio = Number(BigInt(r.blocked)) / Number(budget); if (ratio > tightMax) tightMax = ratio; }
    }
  }
}
log(`検証列数 ${lemChecked}・違反 ${lemBad} 件（blocked/budget 最大比 ${tightMax.toFixed(3)}）`);
assert(lemBad === 0, '予算補題違反');

// ---------- [3] 構成全列挙 → m*(C,q) 閉形式検証 ----------
log('\n=== [3] 構成全列挙 vs 閉形式 m*(C,q) ===');
function budgetOfConfig(ks, q) {
  const N = ks.reduce((s, x) => s + x, 0);
  let B = null;
  for (const k of ks) {
    if (k >= q - 1) continue; // 列満杯は自己完結
    const g = BigInt(k) + 2n * comb(N - k, q - 1) + BigInt(k) * comb(N - k, q - 2);
    if (B === null || g < B) B = g;
  }
  return { N, B: B === null ? Infinity : B };
}
function mStarEnum(C, q) {
  let best = -1n, bestCfg = null;
  const rec = (i, ks, sum) => {
    if (i === C) {
      const cap = (q - 1) * C;
      if (sum >= cap) return;
      const { B } = budgetOfConfig(ks, q);
      if (B !== Infinity && B > best) { best = B; bestCfg = ks.slice(); }
      return;
    }
    for (let k = 0; k <= q - 1; k++) { ks.push(k); rec(i + 1, ks, sum + k); ks.pop(); }
  };
  rec(0, [], 0);
  return { mstar: best + 1n, cfg: bestCfg };
}
function mStarClosed(C, q) {
  const M = BigInt((q - 1) * (C - 1));
  return BigInt(q - 2) * (1n + comb(Number(M), q - 2)) + 2n * comb(Number(M), q - 1) + 1n;
}
for (const q of [4, 5, 6, 7]) {
  const Cmax = q === 4 ? 9 : q === 5 ? 6 : q === 6 ? 5 : 4;
  for (let C = 1; C <= Cmax; C++) {
    const en = mStarEnum(C, q), cl = mStarClosed(C, q);
    const ok = en.mstar === cl;
    log(`q=${q} C=${C}: 列挙 m*=${en.mstar} 閉形式=${cl} 構成=[${en.cfg}] ${ok ? '✓' : '✗ 不一致!'}`);
    assert(ok, `m*(C=${C},q=${q})`);
  }
}

// ---------- [4] f表（s ≥ f の全称下界） ----------
log('\n=== [4] f表: s(C,m) ≥ f_C(m)（全称下界・q=4） ===');
function fTable(C, q, ms) {
  // 全構成の (N, B) を集め、各 m について f(m) = min{N: B ≥ m}
  const cfgs = [];
  const rec = (i, ks, sum) => { if (i === C) { const { B } = budgetOfConfig(ks, q); cfgs.push({ N: sum, B }); return; } for (let k = 0; k <= q - 1; k++) { ks.push(k); rec(i + 1, ks, sum + k); ks.pop(); } };
  rec(0, [], 0);
  const f = {};
  for (const m of ms) {
    let best = Infinity;
    for (const c of cfgs) if (c.B >= BigInt(m) && c.N < best) best = c.N;
    f[m] = best;
  }
  return f;
}
const f33 = fTable(9, 4, [2,3,4,5,6,7,8,9,10,15,20,30,50,100,200,500,1000,2000,4602,4603]);
log('f_(C=9)(m) [s(3,3,m) ≥ f(m) 全称]: ' + Object.entries(f33).map(([m,v]) => `${m}:${v}`).join(' '));
const f22 = fTable(4, 4, [2,3,4,5,6,7,8,9,10,27,100,242,243]);
log('f_(C=4)(m) [s(2,2,m) ≥ f(m)]: ' + Object.entries(f22).map(([m,v]) => `${m}:${v}`).join(' '));
const f23 = fTable(6, 4, [3,4,5,6,7,10,100,1122,1123]);
log('f_(C=6)(m) [s(2,3,m) ≥ f(m)]: ' + Object.entries(f23).map(([m,v]) => `${m}:${v}`).join(' '));

// ---------- [5] 較正: f ≤ 実測 s ----------
log('\n=== [5] 較正: f_C(m) ≤ 実測 s ===');
const meas = {
  4: {2:4,3:5,4:6,5:7,6:7,7:7,8:8,9:8,10:8},          // s(2,2,m)
  6: {3:6,4:7,5:8,6:8,7:9},                             // s(2,3,m)
  9: {2:6,3:7,4:8,5:9},                                 // s(3,3,m)
};
for (const [Cs, tab] of Object.entries(meas)) {
  const f = fTable(+Cs, 4, Object.keys(tab).map(Number));
  for (const [m, s] of Object.entries(tab)) {
    const ok = f[+m] <= s;
    log(`C=${Cs} m=${m}: f=${f[+m]} ≤ s=${s} ${ok ? '✓' : '✗ 違反!'}`);
    assert(ok, `f≤s C=${Cs} m=${m}`);
  }
}

// ---------- [6] ヘッドライン ----------
log('\n=== [6] ヘッドライン（q=4・閉形式 m* = 2 + 2C(3(C−1),3) + 2C(3(C−1),2) + 1） ===');
for (const [C, box] of [[4,'(2,2,m)'],[6,'(2,3,m)・6×m'],[8,'(2,4,m)・8×m'],[9,'(3,3,m)・9×m'],[12,'(3,4,m)・12×m'],[16,'(4,4,m)'],[36,'6×6×m']]) {
  log(`${box}: s = 容量 = ${3*C} ∀m ≥ ${mStarClosed(C,4)}（極大⟺最大・全列満杯）`);
}

log(FAIL === 0 ? '\nALL_CHECKS_PASS' : `\nFAILURES: ${FAIL}`);
if (FAIL !== 0) process.exitCode = 1;
require('fs').writeFileSync(__dirname + '/../output/budget_theorem.log', out.join('\n') + '\n');
