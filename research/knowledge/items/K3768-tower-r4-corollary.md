---
id: K3768
title: 参照行塔の R4 d-law (K3764) は K3757 統一構造の系: d_unified(n,j) == min(2(J−⌊n/2⌋)⁺, 4⌊n/4⌋+1) (J=j+1) が n≤60・j≤59 の 3,540 セルで不一致 0・未解決 0 (K3764 U3 の全称版は K3757 の全称予想に帰着)・engine 直接検証は出版 s≤26 センサスを超える s≤38・72 タワーで 72/72 成立
kind: proposition
status: computed
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - line-family-reference-rows
  - unified-generic-structure
  - stabilization
aliases:
  - tower r4 corollary
  - d-law tower slice
  - all-sigma depth
relations:
  - type: depends_on
    target: K3757
    note: d_unified は K3757 統一構造 (tower_pred) のパターン類型判定から厳密計算・全称版は K3757 の全称予想に帰着
  - type: extends
    target: K3764
    note: R4 の塔スライスを engine 直接検証で s≤38 に拡張し・統一構造からの系であることを確定 (U3 の帰着)
  - type: related
    target: K3759
    note: engine 直接検証の all-σ 判定に K3759 の証明済み窓 y≤2s+1 を使用
  - type: related
    target: K3754
    note: 条項別準多項式の独立再 fit が既存閉形式と完全一致 (Layer Q・新規性なしの独立確認)
artifacts:
  - research/experiments/tower-j2025-0930z-20261229/derive_r4.py
  - research/experiments/tower-j2025-0930z-20261229/verify_dr4_engine.py
  - research/experiments/tower-j2025-0930z-20261229/output/derive_r4.txt
  - research/experiments/tower-j2025-0930z-20261229/output/verify_dr4_engine.txt
experiment: research/experiments/tower-j2025-0930z-20261229/
---

# K3768: R4 の塔 d-law は統一構造の系

**スコープ**: pinned engine model 447f639d セマンティクス内。
対象は塔 X=(n,1^{j+1}) (s=n+j+1 石・k=j+2 パイル・B(X)=n+2j+2・
σ=s mod 2)。行 c を Row_c(X,y) = H(y+B(X)−c, X, y)
(塔座標 w=n+2j+2−c) と定義し、

  d(X) := #{c≥1: 行 c が all-σ (全 y≥0 で値=σ) かつ行 1..c が連続}

とおく (先頭 all-σ 行の長さ)。K3764 R4 は塔スライスで

  **d(n,1^J) = min( 2(J−⌊n/2⌋)⁺, 4⌊n/4⌋+1 )** (J=ones の個数=j+1)

と主張する。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 主張 1 (Layer G・統一構造からの系・engine-free)

K3757 の統一構造 (tower_pred・generic 4 条項 + K3749 例外族則) から
d_unified(n,j) を**パターン類型判定で厳密に**計算する:
各句の行パターンの y 方向の最終変化点は
- zrow/orow パターンでは y=k (≤n+j+1・全句で)、
- SAT 交互部では y=B(n)−w (=c+σ−j−1≤c)、
に限定されるため、有限 y サンプリングで all-σ 判定が厳密。
w<0 の行は SAT 交互部が空でない (B(n)≥3) ため決して all-σ でない。

**結果**: d_unified(n,j) == d_formula(n,J=j+1) がグリッド
n≤60・j≤59 (3,540 セル) で**不一致 0・未解決 0**
(全セルで formula cap ≥ 必要 cmax)。

**含意**: 「統一構造が (n,j) で成立するならば R4 が (n,J=j+1) で成立する」。
K3764 の U3 (全称 R4) は **K3757 の全称予想に帰着**する。
これは 2 つの閉形式に対する有限な機械検証であり、その限りで
無条件の計算結果 (全称命題は K3757 の予想のまま)。

## 主張 2 (engine 直接検証・s≤38 拡張)

出版済みセンサス (s≤26) を超える塔で d_engine を直接計算:
タワー (n,1^{j+1})・j=20..25 (n≤10)・j=20,21 (n≤16) の **72 個**
(s=n+j+1≤38)。all-σ 判定は K3759 の証明済み窓 y≤2s+1 で厳密
(非 all-σ 行は y≤2s+1 に非 σ 値を持つ)。cmax=d_formula+2 なので
全ジョブが解決 (cap は n=16 で d=17=4⌊16/4⌋+1)。

**結果**: **72/72 で d_engine == d_formula** (最初の非 all-σ 行は常に
c=d_formula+1)。例: n=16,j=21 (s=38) は cap d=17 を engine で直接確認。

## 主張 3 (Layer Q・条項別準多項式の独立再確認)

FAM/CROWvis/SATB/STEP0 の条項別 count を exc_count の値から独立に
準多項式 fit → **K3754 の既存閉形式と完全一致**
(j=1..200 で領域計算と EXACT・4 条項の和が count(j) と EXACT)。
新規性なし・K3754 閉形式の独立再導出による確認として記録。

## 意義

- R4 の塔スライスの証明戦略が「K3757 全称予想の証明」一点に圧縮される
  (U3 は独立の未解決問題でなくなる)。
- d の n 構造 (1,5,9,13,17,…=4⌊n/4⌋+1 の cap と 2(J−⌊n/2⌋) の線形部)
  が engine で s≤38 まで直接確認され、cap 側の値 (n=16→17) が
  初めて実測された。
- 統一構造のパターン類型判定が「行の all-σ 性」という別の量の
  厳密計算に使えることを実証 (構造の再利用性)。

## エピステミック定型

本項は pinned engine model 447f639d セマンティクス内の計算結果。
Layer G は 2 閉形式の有限グリッド比較 (n≤60・j≤59) であり、
「全 (n,j) で d_unified==d_formula」は K3757 の全称予想に条件付き。
engine 直接検証 (72 タワー・s≤38) は K3759 の証明済み窓に基づく
有限検証。全称定理として過大主張しない。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
(PC 到達不可・scheduled task)。
