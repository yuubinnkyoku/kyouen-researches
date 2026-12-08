#!/usr/bin/env node
// thin_excl3_indep.js — 独立実装（仕様のみから再実装・Python主系とコード共有なし）。
//
// 仕様: 有限点集合 P ⊂ Z²、m = |P|。x類 = distinct x値の同値類、y類同様。
//   count k が実現可能 ⟺ 半開矩形 [a,b)×[c,d) がちょうど k 点含む
//   ⟺ 類グリッドの連続ブロックがちょうど k 個の1を含む（補題A）。
//   反例 ⟺ count m−1 実現 ∧ count m−3 非実現
//   ⟺ 単独極値あり（frame 1）∧ フレーム3なし。
//   薄類 ⟺ 全 x類・全 y類サイズ ≤ 3（空行/空列は常に許される）。
//   DC構造 ⟺ 4端類すべて単独（サイズ1）かつ対角隅配置（x_min側の点pのyが
//   y_minまたはy_maxで、x_max側の点vのyがその反対）かつ4つの第2類がすべて
//   サイズ3（対称性込みの定義と同値: 8対称は隅を隅に写す）。
//
// チェック:
//   WITNESS: witness 群のスペクトラム（2方法: 類ブロック累積和・整数窓直接
//   スキャン）・反例性・薄類・DC構造の完全一致。
//   EXH66: 6×6 完全列挙 m=10, m=11（行mask DFS・列カウント逐次枝刈りで薄類
//   全数）。葉パイプライン: 単独極値（必要）→ D2軸内対条件（必要）→
//   frame3探索（6×6位置グリッド2次元累積和・441ブロック）→ DC隅形判定。
//   薄類内で (反例 ⟺ DC構造) の同値性を検証。m=10 は補題
//   「薄類 m=10 反例は r,s ≤ 6」により全数網羅。
"use strict";

const POP = new Uint8Array(64);
for (let i = 0; i < 64; i++) { let c = 0, v = i; while (v) { c += v & 1; v >>= 1; } POP[i] = c; }
const MASKS = [];
for (let i = 0; i < 64; i++) if (POP[i] <= 3) MASKS.push(i);
const MASKPOP = MASKS.map(mk => POP[mk]);

// ---------- 汎用スペクトラム（witness 検証用） ----------
function spectrumA(P) {
  const xs = [...new Set(P.map(p => p[0]))].sort((a, b) => a - b);
  const ys = [...new Set(P.map(p => p[1]))].sort((a, b) => a - b);
  const xi = new Map(xs.map((v, i) => [v, i]));
  const yi = new Map(ys.map((v, i) => [v, i]));
  const r = xs.length, s = ys.length;
  const M = Array.from({ length: r }, () => new Array(s).fill(0));
  for (const [x, y] of P) M[xi.get(x)][yi.get(y)]++;
  const PR = Array.from({ length: r + 1 }, () => new Array(s + 1).fill(0));
  for (let i = 0; i < r; i++)
    for (let j = 0; j < s; j++)
      PR[i + 1][j + 1] = PR[i][j + 1] + PR[i + 1][j] - PR[i][j] + M[i][j];
  const counts = new Set();
  for (let i = 0; i <= r; i++)
    for (let j = i + 1; j <= r; j++)
      for (let k = 0; k <= s; k++)
        for (let h = k + 1; h <= s; h++)
          counts.add(PR[j][h] - PR[j][k] - PR[i][h] + PR[i][k]);
  return counts;
}
function spectrumB(P) {
  const xs = P.map(p => p[0]), ys = P.map(p => p[1]);
  const xlo = Math.min(...xs), xhi = Math.max(...xs);
  const ylo = Math.min(...ys), yhi = Math.max(...ys);
  const xb = []; for (let v = xlo - 1; v <= xhi + 1; v++) xb.push(v);
  const yb = []; for (let v = ylo - 1; v <= yhi + 1; v++) yb.push(v);
  const counts = new Set();
  for (const a of xb) for (const b of xb) { if (b <= a) continue;
    for (const c of yb) for (const d of yb) { if (d <= c) continue;
      let cnt = 0;
      for (const [x, y] of P) if (a <= x && x < b && c <= y && y < d) cnt++;
      counts.add(cnt);
    } }
  return counts;
}
function classCounts(P) {
  const cx = new Map(), cy = new Map();
  for (const [x, y] of P) { cx.set(x, (cx.get(x) || 0) + 1); cy.set(y, (cy.get(y) || 0) + 1); }
  return { cx, cy };
}
function isThin(P) {
  const { cx, cy } = classCounts(P);
  for (const v of cx.values()) if (v > 3) return false;
  for (const v of cy.values()) if (v > 3) return false;
  return true;
}
function isCE(P) {
  const m = P.length;
  const sp = spectrumA(P);
  return sp.has(m - 1) && !sp.has(m - 3);
}
function dcStructure(P) {
  for (const fx of [false, true]) for (const fy of [false, true]) for (const tr of [false, true]) {
    let Q = P.map(([x, y]) => tr ? [y, x] : [x, y]);
    if (fx) Q = Q.map(([x, y]) => [-x, y]);
    if (fy) Q = Q.map(([x, y]) => [x, -y]);
    const { cx, cy } = classCounts(Q);
    const xs = [...cx.keys()].sort((a, b) => a - b);
    const ys = [...cy.keys()].sort((a, b) => a - b);
    if (xs.length < 3 || ys.length < 3) continue;
    if (cx.get(xs[0]) !== 1 || cx.get(xs[xs.length - 1]) !== 1) continue;
    if (cy.get(ys[0]) !== 1 || cy.get(ys[ys.length - 1]) !== 1) continue;
    const pC = Q.filter(q => q[0] === xs[0]);
    const vC = Q.filter(q => q[0] === xs[xs.length - 1]);
    const ylo = ys[0], yhi = ys[ys.length - 1];
    const diag = pC.some(q => q[1] === ylo) && vC.some(q => q[1] === yhi);
    const anti = pC.some(q => q[1] === yhi) && vC.some(q => q[1] === ylo);
    if (!diag && !anti) continue;
    if (cx.get(xs[1]) !== 3 || cx.get(xs[xs.length - 2]) !== 3) continue;
    if (cy.get(ys[1]) !== 3 || cy.get(ys[ys.length - 2]) !== 3) continue;
    return true;
  }
  return false;
}

// ---------- witness 群 ----------
function P10() {
  const pts = [[0, 0]];
  for (const x of [1, 2, 3]) for (const y of [1, 2, 3]) if (!(x === 2 && y === 2)) pts.push([x, y]);
  pts.push([4, 4]);
  return pts;
}
function DC(a, b) {
  const pts = [[0, 0]];
  for (let x = 1; x <= a; x++) for (let y = 1; y <= b; y++) pts.push([x, y]);
  pts.push([a + 2, b + 2]);
  return pts;
}
function RING(n) {
  const pts = [[0, 0]];
  for (let i = 1; i <= n; i++) for (let j = 1; j <= n; j++)
    if (i === 1 || i === n || j === 1 || j === n) pts.push([i, j]);
  pts.push([n + 2, n + 2]);
  return pts;
}
function BLOCK(rows) {
  const pts = [[0, 0]];
  rows.forEach((row, i) => row.forEach((v, j) => { if (v) pts.push([i + 1, j + 1]); }));
  pts.push([rows.length + 2, rows[0].length + 2]);
  return pts;
}

// ---------- 6×6 完全列挙（行mask DFS・割り当てなし葉パイプライン） ----------
function exh66(m) {
  const rowMaskArr = new Array(6);
  const colCnt = new Int8Array(6);
  const rowsArr = new Int8Array(6);
  // 2次元累積和バッファ（7×7）
  const PR = new Int16Array(49);
  let ces = 0, clsFail = 0, pre = 0, leaves = 0, lonePass = 0, d2Pass = 0;
  const thinList = [];
  const matrixKeys = new Set();

  function leaf() {
    leaves++;
    // 端の非空行/列
    let yBot = -1, yTop = -1;
    for (let y = 0; y < 6; y++) if (rowsArr[y] > 0) { yBot = y; break; }
    for (let y = 5; y >= 0; y--) if (rowsArr[y] > 0) { yTop = y; break; }
    let xL = -1, xR = -1;
    for (let x = 0; x < 6; x++) if (colCnt[x] > 0) { xL = x; break; }
    for (let x = 5; x >= 0; x--) if (colCnt[x] > 0) { xR = x; break; }
    // 単独極値（必要条件）: 端類のいずれかにサイズ1
    const loneB = rowsArr[yBot] === 1, loneT = rowsArr[yTop] === 1;
    const loneL = colCnt[xL] === 1, loneR = colCnt[xR] === 1;
    if (!(loneB || loneT || loneL || loneR)) return;
    lonePass++;
    // D2 軸内対条件（必要条件）: 単独端のある軸では反対端 ∉ {2,3}
    const nz = v => v !== 2 && v !== 3;
    let ok =
      (loneB && nz(rowsArr[yTop])) || (loneT && nz(rowsArr[yBot])) ||
      (loneL && nz(colCnt[xR])) || (loneR && nz(colCnt[xL]));
    if (!ok) return;
    d2Pass++;
    // frame3 探索: 6×6位置グリッドの2次元累積和 → 全441ブロック
    // count m−3 実現 ⟺ ブロック和 m−3 ⟺ frame 3 存在
    for (let i = 0; i < 49; i++) PR[i] = 0;
    for (let y = 0; y < 6; y++) {
      const mk = rowMaskArr[y];
      const base = 7 * (y + 1);
      for (let x = 0; x < 6; x++) {
        const v = (mk >> x) & 1;
        PR[base + x + 1] = PR[base + x] + PR[base - 7 + x + 1] - PR[base - 7 + x] + v;
      }
    }
    let frame3 = false;
    const target = m - 3;
    outer:
    for (let i = 0; i <= 6; i++)
      for (let j = i + 1; j <= 6; j++)
        for (let k = 0; k <= 6; k++)
          for (let h = k + 1; h <= 6; h++)
            if (PR[7 * j + h] - PR[7 * j + k] - PR[7 * i + h] + PR[7 * i + k] === target) {
              frame3 = true; break outer;
            }
    const ce = !frame3; // lone は既に確認済み（frame 1 ⟺ 単独極値）
    // DC 隅形判定（割り当てなし）: 4端類単独 ∧ 対角隅 ∧ 4第2類 = 3
    let dc = false;
    if (loneB && loneT && loneL && loneR) {
      // p = xL 列の点、v = xR 列の点
      let pY = -1, vY = -1;
      for (let y = 0; y < 6; y++) {
        if ((rowMaskArr[y] >> xL) & 1) pY = y;
        if ((rowMaskArr[y] >> xR) & 1) vY = y;
      }
      const diag = (pY === yBot && vY === yTop) || (pY === yTop && vY === yBot);
      if (diag) {
        // 第2類: 端の内側の次の非空類
        let xL2 = -1, xR2 = -1, yB2 = -1, yT2 = -1;
        for (let x = xL + 1; x < 6; x++) if (colCnt[x] > 0) { xL2 = x; break; }
        for (let x = xR - 1; x >= 0; x--) if (colCnt[x] > 0) { xR2 = x; break; }
        for (let y = yBot + 1; y < 6; y++) if (rowsArr[y] > 0) { yB2 = y; break; }
        for (let y = yTop - 1; y >= 0; y--) if (rowsArr[y] > 0) { yT2 = y; break; }
        if (xL2 !== -1 && xR2 !== -1 && yB2 !== -1 && yT2 !== -1 &&
            colCnt[xL2] === 3 && colCnt[xR2] === 3 &&
            rowsArr[yB2] === 3 && rowsArr[yT2] === 3)
          dc = true;
      }
    }
    pre++;
    if (ce !== dc) clsFail++;
    if (ce) {
      ces++;
      // 圧縮類行列キー（空行・空列を除去）で別数計上（グリッド埋め込みの
      // 多重は C(6,r)·C(6,s) なので、グリッド集合数とは異なる）
      const nzc = []; for (let x = 0; x < 6; x++) if (colCnt[x] > 0) nzc.push(x);
      let key = "";
      for (let y = 0; y < 6; y++) {
        if (!rowsArr[y]) continue;
        const mk = rowMaskArr[y]; let row = "";
        for (let i = 0; i < nzc.length; i++) row += ((mk >> nzc[i]) & 1);
        key += row + "|";
      }
      matrixKeys.add(key);
      if (thinList.length < 4096) {
        const P = [];
        for (let y = 0; y < 6; y++) {
          const mk = rowMaskArr[y];
          if (!mk) continue;
          for (let x = 0; x < 6; x++) if (mk & (1 << x)) P.push([x, y]);
        }
        thinList.push(P);
      }
    }
  }

  function dfs(y, remaining) {
    if (y === 5) {
      for (let mi = 0; mi < MASKS.length; mi++) {
        if (MASKPOP[mi] !== remaining) continue;
        const mk = MASKS[mi];
        let bad = false;
        for (let x = 0; x < 6; x++) if (mk & (1 << x)) { if (colCnt[x] === 3) { bad = true; break; } }
        if (bad) continue;
        rowsArr[5] = remaining; rowMaskArr[5] = mk;
        for (let x = 0; x < 6; x++) if (mk & (1 << x)) colCnt[x]++;
        leaf();
        for (let x = 0; x < 6; x++) if (mk & (1 << x)) colCnt[x]--;
      }
      return;
    }
    for (let mi = 0; mi < MASKS.length; mi++) {
      const p = MASKPOP[mi];
      if (p > remaining) continue;
      const mk = MASKS[mi];
      let bad = false;
      for (let x = 0; x < 6; x++) if (mk & (1 << x)) { if (colCnt[x] === 3) { bad = true; break; } }
      if (bad) continue;
      rowsArr[y] = p; rowMaskArr[y] = mk;
      for (let x = 0; x < 6; x++) if (mk & (1 << x)) colCnt[x]++;
      dfs(y + 1, remaining - p);
      for (let x = 0; x < 6; x++) if (mk & (1 << x)) colCnt[x]--;
    }
  }
  dfs(0, m);
  return { leaves, lone_pass: lonePass, d2_pass: d2Pass, checked: pre,
           thin_counterexamples: ces, cls_failures: clsFail,
           thin_ce_list: thinList,
           distinct_matrices: matrixKeys.size };
}

// ---------- main ----------
function main() {
  const out = {};
  const fail = [];
  const witnesses = {
    P10: P10(),
    DC33: DC(3, 3),
    RING3: RING(3),
    BLOCK_EX: BLOCK([[1, 1, 0, 1], [1, 0, 0, 0], [0, 0, 0, 1], [1, 0, 1, 1]]),
    BLOCK_EX2: BLOCK([[1, 1, 0, 1], [0, 0, 1, 0], [1, 0, 0, 1], [1, 1, 0, 1]]),
    // r=7, s=5 の薄類 m=11 DC構造（6×6 列挙の外側）。
  };
  witnesses.LONE7 = [
    [0, 0], [1, 1], [1, 2], [1, 3], [2, 1], [3, 2], [4, 3],
    [5, 1], [5, 2], [5, 3], [6, 4],
  ];
  out.witnesses = {};
  for (const [name, P] of Object.entries(witnesses)) {
    const m = P.length;
    const a = [...spectrumA(P)].sort((x, y) => x - y);
    const b = [...spectrumB(P)].sort((x, y) => x - y);
    if (a.join(",") !== b.join(",")) fail.push(`${name}: spectrumA/B mismatch`);
    const missing = [];
    for (let k = 0; k <= m; k++) if (!a.includes(k)) missing.push(k);
    const { cx, cy } = classCounts(P);
    const w = {
      m, missing,
      m1: a.includes(m - 1), m3: a.includes(m - 3),
      xclasses: [...cx.values()].sort((x, y) => x - y),
      yclasses: [...cy.values()].sort((x, y) => x - y),
      thin: isThin(P), ce: isCE(P), dc: dcStructure(P),
    };
    out.witnesses[name] = w;
    if (!w.ce) fail.push(`${name}: not a counterexample`);
    if (!w.thin) fail.push(`${name}: not thin`);
    if (!w.dc) fail.push(`${name}: no DC structure`);
  }
  console.error("witnesses done, starting exh66 m=10 @ " + new Date().toISOString());
  out.exh66_m10 = exh66(10);
  console.error("exh66 m=10 done @ " + new Date().toISOString() + ": " +
    JSON.stringify({ ...out.exh66_m10, thin_ce_list: out.exh66_m10.thin_ce_list.length }));
  out.exh66_m11 = exh66(11);
  console.error("exh66 m=11 done @ " + new Date().toISOString());
  if (out.exh66_m10.cls_failures || out.exh66_m11.cls_failures)
    fail.push("6x6: thin CE ⟺ DC equivalence violated");
  out.failures = fail;
  out.all_pass = fail.length === 0;
  console.log(JSON.stringify(out, null, 1));
}
main();
