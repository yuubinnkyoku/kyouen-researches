// verify_perU_structure.js — per-U 構造定理 (196,162,36,1) の独立機械検証
// 対象 (K2106 アメンド 8 のフラグ付き未解決依存・2026-12-11 に紙証明):
//
// 定理 PU: 3×m・q=4 行フルモデル（K1671 規約）で (2,2,2) union U（6 点・
// 各行 2 点・行高さ 0,1,2）が全等和（3 行の弦和がすべて等しい）のとき
//   (i)  U が 211 原子を 1 個でも含む ⟺ U の行（高さ反転を除く）が
//        {0,k}（高さ 0）・{a,k−a}（高さ 1）・{k−c,c}（高さ 2）で
//        c(k−c) = 2a(k−a)+2（テンプレート方程式 b²−kb+2a(k−a)+2=0 と同値）。
//        このとき 211 は 12 候補すべてが有効で、U の原子は 3 220 + 12 211
//        のちょうど 15 個、per-U comp = (196,162,36,1)。
//   (ii) 条件が崩れる U の 211 は 0 個で per-U comp = (0,0,0,1)（純三角形）。
//   (iii) 第 3 配置（{0,k}・{k−c,c}・{a,k−a} の順）は常に (ii) に落ちる。
//
// 検証パート:
//   A: テンプレート方程式の解を k ≤ KMAX で全列挙（判別式 k²−8a(k−a)−8 の
//      完全平方判定・a ≤ (k−1)/2）。各解で正準・鏡映（高さ反転）の per-U comp
//      = (196,162,36,1)、第 3 配置 = (0,0,0,1)・211 = 0 を確認。
//      さらに s(k)（k ごとの解類数）= 1 を確認（C(m) = 2Σ(m−k) の根拠）。
//   B: 全等和 union の完全列挙（正規化: ≥1 行が {0,k}・span ≤ SMAX）。
//      すべての順序付き行トリプルについて 211 有効数 ∈ {0,12}・
//      12 ⟺ テンプレート配置・comp = (196,162,36,1) / (0,0,0,1) を確認。
//      活性配置数 = 2·s(k) も確認。
//   C: span 2 特殊 2 クラス（"0,1|0,2|1,2" と高さ反転）の per-U comp
//      = (1,0,0,0)（211 = 3・220 = 0）を確認。
//   D: m=33 ダンプの 12 テンプレート類と構成類の文字列照合。
//   E: s(k) 表（k ≤ 100 掲載）と C(m) = 2·Σ_{k∈T,k<m}(m−k)·s(k) 閉形式を
//      出版構造カウンター実測（identities.C・m=32..54,56..76,94..100 の 51 点）と
//      全点照合し、comp0/comp1/comp2 3 法則も再照合する。
//      注意: s(k) ≡ 1 は m ≤ 48 でのみ真（k=63 は 2 解類・sMax = 8）。
//
// 独立性: 220/211 の分類は行分布（2+2 / 2+1+1）のみで行い、弦和等価規則を
// 使わない。共円性は 4×4 行列式 det4 = 0 の直接計算（profile_counter.js と
// 同一の det4zero 実装を再実装・数値オーバーフローなしの整数演算）。
//
// Usage: KMAX=20000 SMAX=40 node verify_perU_structure.js
'use strict';

const KMAX = parseInt(process.env.KMAX || '20000', 10);
const SMAX = parseInt(process.env.SMAX || '40', 10);

function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0;
}

function isqrt(n) {
  if (n < 0) return -1;
  let r = Math.floor(Math.sqrt(n));
  while (r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}

// U: rows = [[p,q] 高さ0, [p,q] 高さ1, [p,q] 高さ2]
// 返り値: { n220, n211, comp: [c0,c1,c2,c3] }
// 原子: C(6,4)=15 部分集合を det4zero で直接判定、行分布で 220/211 分類。
// トリプル: 有効原子の C(n,3) で union bitmask == 全 6 点を数え、#220 別に集計。
function analyzeU(rows) {
  const pts = [];
  const rowOf = [];
  rows.forEach((pr, r) => { pr.forEach(x => { pts.push([x, r]); rowOf.push(r); }); });
  const FULL = (1 << 6) - 1;
  const atoms = []; // {mask, is220}
  for (let s = 0; s < 64; s++) {
    let cnt = 0; for (let i = 0; i < 6; i++) if (s & (1 << i)) cnt++;
    if (cnt !== 4) continue;
    const sub = [];
    let mask = 0;
    for (let i = 0; i < 6; i++) if (s & (1 << i)) { sub.push(pts[i]); mask |= 1 << i; }
    if (!det4zero(sub)) continue;
    const rc = [0, 0, 0];
    for (let i = 0; i < 6; i++) if (s & (1 << i)) rc[rowOf[i]]++;
    const is220 = rc[0] + rc[1] + rc[2] === 4 && ((rc[0] === 2 && rc[1] === 2) || (rc[0] === 2 && rc[2] === 2) || (rc[1] === 2 && rc[2] === 2));
    atoms.push({ mask, is220 });
  }
  const comp = [0, 0, 0, 0];
  const n = atoms.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
    const u = atoms[i].mask | atoms[j].mask | atoms[k].mask;
    if (u !== FULL) continue;
    const t = (atoms[i].is220 ? 1 : 0) + (atoms[j].is220 ? 1 : 0) + (atoms[k].is220 ? 1 : 0);
    comp[t]++;
  }
  return {
    n220: atoms.filter(a => a.is220).length,
    n211: atoms.filter(a => !a.is220).length,
    comp
  };
}

const EXPECT_TPL = [196, 162, 36, 1];
const EXPECT_PURE = [0, 0, 0, 1];
const eq = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);

// ---- Part A: 解の全列挙と per-U 検証 ----
const t0 = Date.now();
const solutions = []; // {k, a, c}
let sMax = 0, sViol = 0;
const perK = new Map();
for (let k = 1; k <= KMAX; k++) {
  const sols = [];
  for (let a = 0; a <= (k - 1) >> 1; a++) {
    const disc = k * k - 8 * a * (k - a) - 8;
    if (disc < 0) break; // a 増で 8a(k−a) は単調増加（a ≤ k/2）
    const s = isqrt(disc);
    if (s < 0 || s * s !== disc) continue;
    if (((k + s) & 1) !== 0) continue;
    const c = (k + s) >> 1;
    if (c <= k / 2 || c > k) continue; // c > k/2（ペア正規化）・k−c ≥ 0
    sols.push({ k, a, c });
  }
  if (sols.length > 0) {
    perK.set(k, sols.length);
    if (sols.length > sMax) sMax = sols.length;
    if (sols.length > 1) sViol++;
    solutions.push(...sols);
  }
}
let aViol = 0, thirdViol = 0, aChecked = 0;
for (const { k, a, c } of solutions) {
  const R0 = [0, k], R1 = [a, k - a], R2 = [k - c, c];
  const canon = analyzeU([R0, R1, R2]);
  const twin = analyzeU([R2, R1, R0]);
  aChecked++;
  if (!(canon.n220 === 3 && canon.n211 === 12 && eq(canon.comp, EXPECT_TPL))) { aViol++; console.error('ACANON_VIOL', k, a, c, JSON.stringify(canon)); }
  if (!(twin.n220 === 3 && twin.n211 === 12 && eq(twin.comp, EXPECT_TPL))) { aViol++; console.error('ATWIN_VIOL', k, a, c, JSON.stringify(twin)); }
  const third = analyzeU([R0, R2, R1]);
  if (!(third.n211 === 0 && eq(third.comp, EXPECT_PURE))) { thirdViol++; console.error('THIRD_VIOL', k, a, c, JSON.stringify(third)); }
}
console.log(JSON.stringify({
  part: 'A_solutions', KMAX, nSolutions: solutions.length,
  Tlist: solutions.map(s => s.k).filter((v, i, arr) => arr.indexOf(v) === i),
  sMax, sViol, perUchecked: aChecked, perUViol: aViol, thirdViol,
  ms: Date.now() - t0
}));

// ---- Part B: 全等和 union の完全列挙（span ≤ SMAX・正規化 ≥1 行 {0,k}）----
const t1 = Date.now();
let bUnions = 0, bActive = 0, bViol = 0, b211Viol = 0, bCompViol = 0, bArrViol = 0;
const activePerK = new Map();
for (let k = 1; k <= SMAX; k++) {
  const pairs = [];
  for (let p = 0; p < (k + 1) / 2 && p <= k - 1 - p; p++) pairs.push([p, k - p]);
  if (pairs.length === 0) continue;
  const z = pairs[0]; // {0,k}
  let act = 0;
  for (const P0 of pairs) for (const P1 of pairs) for (const P2 of pairs) {
    // 正規化: ≥1 行が {0,k}
    if (!(P0 === z || P1 === z || P2 === z)) continue;
    bUnions++;
    const r = analyzeU([P0, P1, P2]);
    if (r.n211 === 0) {
      if (!(r.n220 === 3 && eq(r.comp, EXPECT_PURE))) { bCompViol++; console.error('BPURE_VIOL', k, JSON.stringify([P0, P1, P2]), JSON.stringify(r)); }
    } else {
      bActive++; act++;
      if (r.n211 !== 12) { b211Viol++; console.error('B211_VIOL', k, JSON.stringify([P0, P1, P2]), 'n211=' + r.n211); }
      else if (!eq(r.comp, EXPECT_TPL)) { bCompViol++; console.error('BCOMP_VIOL', k, JSON.stringify([P0, P1, P2]), JSON.stringify(r)); }
      else {
        // テンプレート配置判定: 外側 = {0,k} と {k−c,c}、中行 = {a,k−a}（解 (a,c)）
        const isTpl = solutions.some(({ k: kk, a, c }) =>
          kk === k &&
          ((eq2(P0, [0, k]) && eq2(P1, [a, k - a]) && eq2(P2, [k - c, c])) ||
           (eq2(P2, [0, k]) && eq2(P1, [a, k - a]) && eq2(P0, [k - c, c]))));
        if (!isTpl) { bArrViol++; console.error('BARR_VIOL', k, JSON.stringify([P0, P1, P2])); }
      }
    }
  }
  const s = perK.get(k) || 0;
  if (act !== 2 * s) { bViol++; console.error('BCOUNT_VIOL', k, 'active=' + act, 's(k)=' + s); }
  if (act > 0) activePerK.set(k, act);
}
function eq2(x, y) { return x[0] === y[0] && x[1] === y[1]; }
console.log(JSON.stringify({
  part: 'B_exhaustive_iso', SMAX, unions: bUnions, active: bActive,
  activePerK: [...activePerK.entries()], countViol: bViol,
  n211Viol: b211Viol, compViol: bCompViol, arrangementViol: bArrViol,
  ms: Date.now() - t1
}));

// ---- Part C: span 2 特殊 2 クラス ----
const c1 = analyzeU([[0, 1], [0, 2], [1, 2]]);
const c2 = analyzeU([[1, 2], [0, 2], [0, 1]]);
const cOk = c1.n220 === 0 && c1.n211 === 3 && eq(c1.comp, [1, 0, 0, 0]) &&
            c2.n220 === 0 && c2.n211 === 3 && eq(c2.comp, [1, 0, 0, 0]);
console.log(JSON.stringify({
  part: 'C_span2', cls1: JSON.stringify(c1), cls2: JSON.stringify(c2), ok: cOk
}));

// ---- Part D: m=33 ダンプの 12 テンプレート類との照合（k ≤ 24）----
const dumpTpl = ['0,3|0,3|1,2', '1,2|0,3|0,3', '0,9|1,8|3,6', '3,6|1,8|0,9',
  '0,15|2,13|6,9', '6,9|2,13|0,15', '0,19|2,17|5,14', '5,14|2,17|0,19',
  '0,21|3,18|10,11', '10,11|3,18|0,21', '0,24|3,21|8,16', '8,16|3,21|0,24'];
const constructed = [];
for (const { k, a, c } of solutions.filter(s => s.k <= 24)) {
  constructed.push(`0,${k}|${a},${k - a}|${k - c},${c}`);
  constructed.push(`${k - c},${c}|${a},${k - a}|0,${k}`);
}
const dOk = dumpTpl.length === constructed.length && dumpTpl.every(d => constructed.includes(d));
console.log(JSON.stringify({ part: 'D_dump33', constructed, dumpMatch: dOk }));

// ---- Part E: s(k) 表と C(m) 閉形式の出版実測照合 ----
// C(m) = 2·Σ_{k∈T,k<m}(m−k)·s(k)（s(k) = k の解類数・1 解類 = 正準+鏡映の
// 2 クラス）。出版構造カウンター実測（counter_31_60.log・counter_55_100.log の
// identities.C = (2,2,2) comp3 partial・m=32..54,56..76,94..100 の 51 点）と全点照合。
// あわせて comp0 = 196C+2(m−2)・comp1 = 162C+fp・comp2 = 36C を再照合。
const sTab = new Map();
for (const { k } of solutions) sTab.set(k, (sTab.get(k) || 0) + 1);
const Cform = m => { let t = 0; for (const [k, s] of sTab) if (k < m) t += s * (m - k); return 2 * t; };
const measured = [[32,202,1010,39652,33734,7272],[33,214,1084,42006,35752,7704],[34,228,1158,44752,38094,8208],[35,242,1236,47498,40440,8712],[36,258,1314,50636,43110,9288],[37,274,1396,53774,45784,9864],[38,292,1478,57304,48782,10512],[39,310,1560,60834,51780,11160],[40,328,1646,64364,54782,11808],[41,346,1732,67894,57784,12456],[42,364,1820,71424,60788,13104],[43,382,1916,74954,63800,13752],[44,400,2016,78484,66816,14400],[45,418,2116,82014,69832,15048],[46,436,2216,85544,72848,15696],[47,454,2320,89074,75868,16344],[48,472,2432,92604,78896,16992],[49,492,2544,96526,82248,17712],[50,512,2660,100448,85604,18432],[51,532,2780,104370,88964,19152],[52,554,2900,108684,92648,19944],[53,576,3024,112998,96336,20736],[54,600,3152,117704,100352,21600],[56,650,3412,127508,108712,23400],[57,676,3544,132606,113056,24336],[58,704,3680,138096,117728,25344],[59,732,3816,143586,122400,26352],[60,760,3956,149076,127076,27360],[61,788,4100,154566,131756,28368],[62,816,4244,160056,136436,29376],[63,844,4392,165546,141120,30384],[64,876,4540,171820,146452,31536],[65,908,4692,178094,151788,32688],[66,940,4844,184368,157124,33840],[67,972,4996,190642,162460,34992],[68,1004,5148,196916,167796,36144],[69,1036,5308,203190,173140,37296],[70,1068,5468,209464,178484,38448],[71,1100,5628,215738,183828,39600],[72,1132,5788,222012,189172,40752],[73,1164,5956,228286,194524,41904],[74,1198,6128,234952,200204,43128],[75,1232,6300,241618,205884,44352],[76,1266,6476,248284,211568,45576],[94,1956,10032,383560,326904,70416],[95,1998,10260,391794,333936,71928],[96,2040,10488,400028,340968,73440],[97,2084,10716,408654,348324,75024],[98,2128,10944,417280,355680,76608],[99,2172,11176,425906,363040,78192],[100,2220,11416,435316,371056,79920]];
let eC = 0, eL = [0, 0, 0];
for (const [m, C, fp, c0, c1, c2] of measured) {
  if (Cform(m) === C) eC++; else console.error('E_C_VIOL', m, Cform(m), C);
  if (c0 === 196 * C + 2 * (m - 2)) eL[0]++; else console.error('E_L0', m);
  if (c1 === 162 * C + fp) eL[1]++; else console.error('E_L1', m);
  if (c2 === 36 * C) eL[2]++; else console.error('E_L2', m);
}
const sLe100 = [...sTab.entries()].filter(e => e[0] <= 100);
console.log(JSON.stringify({
  part: 'E_Cform_crosscheck', points: measured.length, Cmatch: eC,
  comp0law: eL[0], comp1law: eL[1], comp2law: eL[2],
  sTable_le100: sLe100, C76: Cform(76), C100: Cform(100),
  density: solutions.length / KMAX
}));
console.log(JSON.stringify({ part: 'SUMMARY', allOk: aViol === 0 && thirdViol === 0 && bViol === 0 && b211Viol === 0 && bCompViol === 0 && bArrViol === 0 && cOk && dOk && eC === measured.length && eL[0] === measured.length && eL[1] === measured.length && eL[2] === measured.length }));
