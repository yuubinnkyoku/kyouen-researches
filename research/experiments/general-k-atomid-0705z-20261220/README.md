# General-k coordinate-atom identity, GEN-K-ATOMID (fast lane s11, 0705z, 2026-12-20)

K2700 (S10-CERTIFY) の証明チェーン第 (1) 段「座標-原子同一性」を s=10
(k=6) から**任意の k ≥ 1** に一般化する。s = 2k−2 の各ゲーム
(s=8 ⟸ k=5, s=10 ⟸ k=6, s=12 ⟸ k=7, …) で formscan/certify
パイプライン (K2697/K2698/K2700 型) の達成側前提
「box 値は常に support≤2 原子線形形式」がこの補題から即座に従う。

## 主張 (補題 GEN-K-ATOMID [PROVED])

A, B ∈ ℤ、(A,B) ≠ (0,0)、N = A²+B²、z = A+Bi、k ≥ 1。
model_points(k,A,B) は 4k+2 点: rung 0 の (0, ±N^k) と rung r
(r=1..k) の 4 符号変位 (±x_r, ±H_r)、ただし
x_r + iH_r = z̄^{k+r} z^{k−r} (z̄ = A−Bi)。

**ゲームスケール N^k の 2k+1 原子**を
- f_{2r} := N^{k−r}·(Im−Re)(z^{2r})、g_{2r} := N^{k−r}·(Im+Re)(z^{2r})
  (r = 1..k)
- 「1」 := N^k

と定義すると、**4k+2 点の u = x−y 座標 multiset と v = x+y 座標
multiset はともに符号付き原子 {±a : a ∈ {f_2, g_2, …, f_{2k}, g_{2k},
1}} の 2(2k+1) 個と厳密一致する** (各符号付き原子がちょうど 1 回)。

## 証明 (代数導出・全称)

1. **rung r の簡約**: z̄z = N より
   x_r + iH_r = z̄^{k+r} z^{k−r} = (z̄z)^{k−r}·z̄^{2r} = N^{k−r}·z̄^{2r}。
2. **共役性**: z^{2r} = P_r + iQ_r (P_r, Q_r ∈ ℤ) と書くと、
   複素共役は ℤ[i] の環自己同型なので z̄^{2r} = P_r − iQ_r。
   よって H_r = N^{k−r}·P_r、x_r = −N^{k−r}·Q_r。
3. **u/v 座標**: 点 (sx·x_r, sy·H_r) (sx, sy ∈ {±1}) の
   u = sx·x_r − sy·H_r は 4 符号選択全体で
   {±(x_r−H_r), ±(x_r+H_r)}
   = {±N^{k−r}(P_r+Q_r), ±N^{k−r}(P_r−Q_r)}
   = {±g_{2r}, ±f_{2r}} (符号付き集合として ±(P_r−Q_r) = ±(Q_r−P_r))。
   v = sx·x_r + sy·H_r も同じ multiset {±(x_r+H_r), ±(x_r−H_r)}。
   rung 0 の (0, ±N^k) は u = ∓N^k、v = ±N^k = ±「1」。
4. **計数**: rung r が符号付き 2 原子 {±f_{2r}, ±g_{2r}} (4 個) を
   提供し、r = 1..k で 2k 原子、rung 0 で「1」を加えて 2k+1 原子。
   符号付き総数 2(2k+1) = 4k+2 = 点数。∎

## 系 (有限形式宇宙)

任意の 5 点部分集合 S に対し box5(S) = max(us, vs)
(us = S 内 u 座標の範囲、vs = v 座標の範囲)。us・vs はそれぞれ
2 つの符号付き原子値の差 σa_i − σ′a_j (σ, σ′ ∈ {±1}、i=j のとき
0 または ±2a_i) なので、**box5 値は常に有限形式宇宙
{σa_i − σ′a_j} (≤ 4(2k+1)² 形式) に属する support≤2・係数
{0, ±1, ±2} の原子線形形式**。これが任意 s = 2k−2 の
formscan (全形式列挙 vs box_q0 符号構造)・certify (達成集合の
順序/flip 解析) パイプラインの候補空間の基礎である。

## 機械検証 (atomid-general.js)

- k = 1..9 × 10 spot: (13,2), (19,3), (6,1), (25,4), (32,5), (7,3),
  (5,0) (B=0 縮退), (3,3) (A=B), (4,3), (1,1)。
- 各 (k, spot) で model_points の 4k+2 点の u/v 座標 multiset を
  符号付き原子 multiset と BigInt 厳密突合 (sort + 文字列比較)。
- **allOK = true、失敗 0** (90 突合すべて成立)。
- 決定性: 2 回実行で byte 一致 (timestamp 除く)。
- 出力: outputs/atomid-general.json。

代数導出が全称証明であり、機械検証は実装の sanity check
(k=6 は K2700 の各窓 4 spot 検証と独立に再確認)。

## s 対応表 (参考)

| k | s = 2k−2 | 原子数 2k+1 | 符号付き座標 4k+2 | 既存の対応項 |
|---|----------|-------------|--------------------|--------------|
| 5 | 8        | 11          | 22                 | K2694 (s=8 ep+ rank 12) |
| 6 | 10       | 13          | 26                 | K2697/K2698/K2699/K2700 |
| 7 | 12       | 15          | 30                 | 未開拓 (次の certify レーン候補) |

## 限界

- 本補題は座標-原子同一性と support≤2 帰結のみを扱う。
  窓ごとの順序不変性・flip 解析・below 分類 (rank 公式) は
  s ごとに別途実施が必要 (K2700 の s=10 パイプライン参照)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## ファイル

- `atomid-general.js`: 検証スクリプト (BigInt multiset 突合)。
- `model.js`: model_points/box5/cipow (既存 kit と verbatim)。
- `outputs/atomid-general.json`: 検証出力 (allOK true)。
- `MANIFEST-sha256.txt`: sha256 累積。
