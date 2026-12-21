---
id: K2701
title: "補題 GEN-K-ATOMID (一般 k 座標-原子同一性と有限形式宇宙) [PROVED]: 任意の k≥1 と整数 (A,B)≠(0,0) に対し、model_points(k,A,B) の 4k+2 点の u=x−y / v=x+y 座標 multiset は 2k+1 原子 {f_{2r} = N^{k−r}(Im−Re)((A+Bi)^{2r}), g_{2r} = N^{k−r}(Im+Re)((A+Bi)^{2r}) (r=1..k), 1 = N^k} の符号付き 2(2k+1) 個と厳密一致する (代数導出: rung r の複素座標 z̄^{k+r}z^{k−r} = N^{k−r}z̄^{2r}、共役性より x_r = −N^{k−r}Im(z^{2r}), H_r = N^{k−r}Re(z^{2r})、4 符号選択で u/v とも {±f_{2r}, ±g_{2r}}、rung 0 は ±N^k。機械検証: k=1..9 × 10 spot (縮退 B=0, A=B 含む) BigInt multiset 突合 allOK)。系: 任意の 5 点部分集合の box5 値 = max(us, vs) は常に 2 符号付き原子の差 σa_i − σ′a_j (有限形式宇宙 ≤ 4(2k+1)² 形式、support≤2・係数 {0,±1,±2}) に属する原子線形形式 ⟹ s = 2k−2 任意 (s=8, 12, …) の formscan/certify パイプラインの達成側前提が全称成立。K2700 第 (1) 段 (s=10/k=6 限定) の一般化"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- rational-spot
- certify-lane
- universal-scan
relations:
- type: generalizes
  target: K2700
  note: K2700 証明チェーン第 (1) 段 (s=10/k=6 限定の座標-原子同一性と support≤2 帰結) を任意 k に一般化。s≠10 の formscan/certify レーン (s=12 ⟸ k=7 等) はこの補題を達成側前提として使用できる
- type: related
  target: K2694
  note: s=8 (k=5) ep+ rank 12 の全称化 R12-UNIV の背後にも同一の座標-原子構造 (11 原子・22 符号付き座標) が働く
artifacts:
- path: research/experiments/general-k-atomid-0705z-20261220/atomid-general.js
  role: verification-script
  note: k=1..9 × 10 spot の BigInt multiset 突合 (u/v 座標 vs 符号付き原子、sort + 文字列比較)
- path: research/experiments/general-k-atomid-0705z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim)
- path: research/experiments/general-k-atomid-0705z-20261220/outputs/atomid-general.json
  role: verification-output
  note: allOK true・失敗 0 (90 突合)・決定性 2 回 byte 一致 (timestamp 除く)
- path: research/experiments/general-k-atomid-0705z-20261220/README.md
  role: experiment-readme
- path: research/experiments/general-k-atomid-0705z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-general-k-atomid-0705z.md
  role: session-log
---

# 補題 GEN-K-ATOMID (一般 k 座標-原子同一性と有限形式宇宙) [PROVED]

## 主張

A, B ∈ ℤ、(A,B) ≠ (0,0)、N = A²+B²、z = A+Bi、k ≥ 1。
model_points(k,A,B) の 4k+2 点に対し、**u = x−y 座標 multiset と
v = x+y 座標 multiset はともに、ゲームスケール N^k の 2k+1 原子

- f_{2r} = N^{k−r}·(Im−Re)(z^{2r})、g_{2r} = N^{k−r}·(Im+Re)(z^{2r})
  (r = 1..k)
- 1 = N^k

の符号付き 2(2k+1) 個 {±f_2, ±g_2, …, ±f_{2k}, ±g_{2k}, ±1} と
厳密一致する (各符号付き原子がちょうど 1 回)**。

**系 (有限形式宇宙)**: 任意の 5 点部分集合の box5 値 =
max(us, vs) は常に 2 つの符号付き原子の差 σa_i − σ′a_j
(σ, σ′ ∈ {±1})、すなわち support≤2・係数 {0, ±1, ±2} の
原子線形形式であり、候補形式は ≤ 4(2k+1)² 個の有限集合に属する。
s = 2k−2 の各ゲームで formscan (全形式 vs box_q0 の符号構造)・
certify (達成集合の順序/flip 解析) パイプラインの達成側前提
「達成値は有限形式宇宙の元」が**全称成立**する。

## 証明 (代数導出・全称)

1. rung r の点は (±x_r, ±H_r)、x_r + iH_r = z̄^{k+r} z^{k−r}。
   z̄z = N より z̄^{k+r} z^{k−r} = (z̄z)^{k−r}·z̄^{2r} = N^{k−r}·z̄^{2r}。
2. z^{2r} = P_r + iQ_r (P_r, Q_r ∈ ℤ) と書くと、複素共役は ℤ[i] の
   環自己同型なので z̄^{2r} = P_r − iQ_r、ゆえに
   H_r = N^{k−r} P_r、x_r = −N^{k−r} Q_r。
3. 点 (sx·x_r, sy·H_r) の u = sx·x_r − sy·H_r は 4 符号選択全体で
   {±(x_r−H_r), ±(x_r+H_r)} = {±N^{k−r}(P_r+Q_r), ±N^{k−r}(P_r−Q_r)}
   = {±g_{2r}, ±f_{2r}}。v = sx·x_r + sy·H_r も同一 multiset。
   rung 0 の (0, ±N^k) は u = ∓N^k、v = ±N^k。
4. rung r が符号付き 2 原子 (4 座標) を提供し r=1..k で 2k 原子、
   rung 0 の「1」を加えて 2k+1 原子・符号付き 2(2k+1) = 4k+2 個
   = 点数。∎

系は即座: us = max_u − min_u は 2 つの符号付き原子値の差 (全 u が
一致する縮退時 0)、vs も同様、box5 = max(us, vs) はいずれか一方の
値に等しい。

## 機械検証 (sanity check)

- atomid-general.js: k = 1..9 × 10 spot ((13,2), (19,3), (6,1),
  (25,4), (32,5), (7,3), (5,0) (B=0 縮退), (3,3) (A=B), (4,3),
  (1,1)) の 90 突合で u/v multiset と符号付き原子 multiset の
  BigInt 厳密一致 (sort + 文字列比較)。**allOK = true、失敗 0**。
- k=6 は K2700 の各窓 4 spot 検証と独立に再確認。
- 決定性: 2 回実行で byte 一致 (timestamp 除く)。

代数導出が全称証明であり、機械検証は実装確認。

## 意義

- K2700 の s=10 証明の第 (1) 段が任意 k で成立することが確定し、
  **s≠10 certify レーン (次候補: s=12 ⟸ k=7) の達成側前提が
  補題として利用可能**になった。
- s=8 (k=5) の R12-UNIV (K2694) にも同一構造が背後で働いている
  (11 原子・22 符号付き座標)。
- 原子の斉次性: f_{2r}, g_{2r}, 1 は (A,B) について次数 2k の
  同次式なので、spot を t = B/A (有理) でパラメータ化した
  形式値の比較 (formscan) は多項式恒等式の問題に帰着する。

## 限界

- 本補題は座標-原子同一性と support≤2 帰結のみ。窓ごとの
  順序不変性・flip 解析・below 分類 (rank 公式) は s ごとに
  別途実施が必要。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 根拠

- `research/experiments/general-k-atomid-0705z-20261220/`
  (atomid-general.js + model.js + outputs/atomid-general.json +
  README + MANIFEST)。
- 入力: K2700 kit の model.js (verbatim)。
