---
id: K3772
title: "Row_4 (c=4) マスター分類センサスと k≤4 完全法則予想 (機械検証済み): 全組成 s≤20 (2,713 組成, y≤70) の形式分類で SPEC 形状は 9 種のみ (すべて k≤3)、k≤4 の閉形式法則を特定し全組成 s≤30 + ランダム s≤44 で 0 失敗。k≥5 では C クラス (t<0 ∧ τ₂<0) の全域 t∈[6−2k,−1] で all-σ (4,118 組成 s≤30, K3767 の t≤−3・s≤24 から両方向に拡張)、t≥0 でも all-σ (827 組成)。k≥5 の t<0・τ₂≥0 領域に SPEC なし。Row_4 の子座標 (U: t−1/τ₂+1, D: t+1/τ₂−1, R: t+2/τ₂・k−1) と AS 閉包機構 (σ=0: 子が 0 を回避, σ=1: 子が 1 を回避+各 y で 0 供給) を記録。全称証明は 1020z レーン (K3771 予定) に委ねる本キットは実験的基盤"
kind: proposition
status: computed
date: 2026-12-29
topics:
  - grundy
  - stabilization
  - diagonal-coordinates
  - all-compositions
  - census
  - closed-form
aliases:
  - Row_4 master census
  - fourth row law conjecture
  - Row_4 k<=4 classification
relations:
  - type: extends
    target: K3767
    note: C&t≤−3 all-σ (978 組成 s≤24) を C 全域 t∈[6−2k,−1] (浅部 t∈{−1,−2} を含む) かつ s≤30 (4,118 組成) に拡張。t≤−3 部分は 1030z レーンの K3769 CS 定理経由でも裏付けられる
  - type: related
    target: K3766
    note: Row_3 マスター分類定理の次行。k=4 の (b,c,1,1)→P(4−d) ファミリーと all-{1,2}→P(#2s−2) は Row_3 の P(t+2) 構造の Row_4 版の例外構造
  - type: related
    target: K3764
    note: U1 (d≢3 mod 4) の d=3 不可能性側に必要な「C ∧ t≤−3 ⟹ Row_4 all-σ」の有限証拠を s≤30 まで強化 (全称証明は未)
  - type: related
    target: K3771
    note: 1020z レーンが宣言した Row_4 マスター分類定理レーン (10:19:46Z 時点で成果未公表)。本項はその実験的基盤 (センサス・k≤4 法則予想・子座標・閉包機構)。番号は K3770 (H 値域 parity, 1030z) と K3771 (1020z 予定) を避け K3772
artifacts:
  - path: research/experiments/row4-census-0910z-20261229/NOTES.md
    role: notes
    note: 座標系・エンジン・法則・子座標事実・AS 閉包機構・provenance・1020z レーンとの調整
  - path: research/experiments/row4-census-0910z-20261229/law_row4.py
    role: law
    note: k≤4 完全法則 + k≥5 AS 領域の実装 (スコープ外は None)
  - path: research/experiments/row4-census-0910z-20261229/verify_law.py
    role: verifier
    note: 法則 vs エンジン: 全組成 s≤30 (k≤4) + s≤26 (k≥5 スコープ) + 4000 ランダム s∈[31,44]、ALL PASS
  - path: research/experiments/row4-census-0910z-20261229/verify_row4.py
    role: verifier
    note: 二重エンジン (行帰納 vs 生 H) 46,614 セル一致 + C1〜C8 主張検査
  - path: research/experiments/row4-census-0910z-20261229/census_big.py
    role: census
  - path: research/experiments/row4-census-0910z-20261229/headline.py
    role: verifier
    note: C&k≥5 (4,118 組成 s≤30 y≤90) と k≥5&t≥0 (827 組成) の all-σ 拡張検査
  - path: research/experiments/row4-census-0910z-20261229/output/census_big_s20_y70.txt
    role: output
    note: 全 2,713 組成の形式・τ・ウィンドウ先頭 16 セルの完全ダンプ (census_big.py で再生成可能)
  - path: research/experiments/row4-census-0910z-20261229/output/census_kt_s20.txt
    role: output
    note: (k,t) 形式地図
  - path: research/experiments/row4-census-0910z-20261229/output/verify_row4.txt
    role: output
  - path: research/experiments/row4-census-0910z-20261229/output/verify_law.txt
    role: output
  - path: research/experiments/row4-census-0910z-20261229/output/headline.txt
    role: output
  - path: research/experiments/row4-census-0910z-20261229/MANIFEST-sha256
    role: manifest
experiment: research/experiments/row4-census-0910z-20261229/
---

# K3772: Row_4 マスター分類センサスと k≤4 完全法則予想

**スコープ**: pinned engine model 447f639d セマンティクス内。
Row_4(X,y) = H(y+B(X)−4, X, y)、B = s+k−1、σ = s mod 2、
t = 2n−B、τ₂ = s−k−2n+4 (t+τ₂ = 5−2k)。11×11 空盤は管轄外。

## 主結果 (有限・厳密、全組成で標本なし)

1. **SPEC 形状は 9 種のみ** (s≤20, 2,713 組成、y≤70): すべて k≤3 に出現。
   k≥4 に SPEC なし。全ウィンドウが有限プレフィックス + 以降 σ。
2. **k≤4 完全法則** (law_row4.py、予想): 全組成 s≤30 (k≤4, 4,816 スコープ内)
   + 4,000 ランダム s∈[31,44] で 0 失敗。要点:
   - k=1: n≥5 → AS。(1,)(2,)(3,)(4,) 固定窓。
   - k=2: t≥4 AS、t∈{3,2} 固定窓、t=1 P(4)、t=0 P(5) ((2,1) 例外)、
     t=−1 は (1,1)/(2,2)/(a,a) に 3 分割。
   - k=3: t≥1 AS。t∈{0,−1} は (n,n−3,1)/(n,n−2,1) ファミリーが SPEC、
     残り AS。t=−2: (n,n−1,1)→P(3)、残り S3a。t=−3: (n,n,1)→P(4)、
     (2,2,1) S3b、(1,1,1) AS、残り S3b。t=−4: (2,2,2) S3a、残り P(3)。
     t≤−5: P(τ₂) 一様。
   - k=4: t≥0 AS。all-{1,2} → P(#2s−2)。(b,c,1,1) (c=1 は 3 つの 1 を含む)、
     b≥4、d=b−c≤4 → P(4−d)。t≤−3 残り → P(τ₂)。t∈{−2,−1} 残り → AS。
     **(b,c,1,1) ファミリーは b≥4 が必要**: (3,3,1,1)→P(2)、(3,2,1,1)→P(1)、
     (3,1,1,1)→P(0) はいずれも dominant 側 P(τ₂)。
3. **k≥5 AS 領域** (C クラス拡張): C & k≥5 → all-σ を 4,118 組成
   (s≤30, y≤90) で 0 失敗。K3767 (978 組成, s≤24, t≤−3) から
   (a) 浅部 t∈{−1,−2} へ、(b) s≤30 への拡張。
   k≥5 & t≥0 → all-σ も 827 組成 0 失敗。
4. **k≥5・t<0・τ₂≥0 (UB 領域) に SPEC なし**: 形式は AS または P(τ)、
   τ≤13 (s≤30)。k≥6 の P 帯は t の有界ウィンドウ (帯の下も AS)。

## 証明レーンへの引き継ぎ (NOTES §4)

- 子座標: U (t−1, τ₂+1, 同 y)、D (t+1, τ₂−1, 同 y)、R (t+2, τ₂, k−1, y+1)、
  トグル 1^Row_4(X, y−1)。
- AS 閉包機構: σ=0 は「子が使用位置で 0 を回避」、σ=1 は「子が 1 を回避
  + 各 y で 0 を供給 (D 子 or U 子、y≥1 はトグル)」だけで決まる。
- k=5 の C 内組成の R 子は常に k=4 の t_R≥−2 に到達 (τ₂ 不変・k=4 で
  τ₂=−3−t)。k=4 の深部 P(τ₂) 領域は k=5 の C からは到達不能。
- (n,1^(k−1)) ∈ C は k≤6 で不可能 (k+4≤n≤2k−3 を要す)。

## 限界

- 全称証明なし (1020z レーン K3771 が担当宣言済み)。k≥5 の P 帯の
  ファミリー規準 (τ₄ = τ₂−2(k−4) と τ₂−2(k−4)−2 の交錯、all-2s 例外) は
  センサスのまま。
- K3764 U1 の d=3 側は本項では強化された有限証拠のみ。

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS
判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可・scheduled task)。
