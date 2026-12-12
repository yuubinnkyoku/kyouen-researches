---
id: K2169
title: "2列制限容量の全称決定: cap2(2,b) = 4（∀b ≥ 3）・cap2(2,2) = 3（紙証明・全称定理・新規）"
kind: proposition
status: proved
topics: [circle-4, collinear-4, 2d-grid, restricted-capacity, two-column, pair-sum, paper-proof, universal-theorem]
aliases: [two-column cap2 theorem, cap2(2,b)=4]
relations:
- type: depends_on
  target: K2159
  note: "証明の核心は補題Sの 2+2 基準: 2つの列の内部ペア和 s₀, s₁ について 2+2 の 4 点共円 ⟺ s₀ = s₁。"
- type: related
  target: K2168
  note: "機械値との一致: cap2(2,2)=3・cap2(2,3)=4・cap2(2,4)=4（colprof4k2 完全列挙）。本定理はこれを全称化。"
- type: related
  target: K2153
  note: "無制限版との対比: cap(2,b)=6（∀b≥5・K2153 ストリップ定理）に対し k≤2 制限は全 b≥5 でちょうど 2 点のコスト（6−4）。制限が b によらず一定値を保つ数少ない行。"
artifacts:
- path: research/experiments/2d-cap2-diagonal-20261212/README.md
  role: proof
  note: 紙定理の本文（K2168 キット内）
scope: >-
  曲線4点ゲーム（q=4）2D格子 2×b 盤の制限付き容量 cap2(2,b)
  （各列高々2点）の全称決定。2列×2点の T=4 設定では禁止条件が
  4点共円のみに落ちることを使い、ペア和の値域議論で b≥3 での
  可実現性と b=2 での不可避衝突を示す。全称・紙証明。
---

## 定理

**cap2(2,b) = 4（∀b ≥ 3）・cap2(2,2) = 3。**

## 証明

2 列 × 2 点（各列ちょうど2点・T=4）の設定を考える。cap2(2,b) ≤ 4
は kmax・列数から自明（4 が上限）。

**禁止条件の整理**: 2+2 の 2 列構造では 4 点共線は成立しない。
非鉛直な直線は各列（鉛直線）と高々 1 点で交わり、鉛直共線は
1 列内の 4 点を要求するが各列は 2 点まで。よって T=4 設定で
残る禁止は 4 点共円のみ。

**ペア和判定**: 2 つの列の内部ペア和（K2159 の記法で各列の
2 点の y 座標和）を s₀, s₁ とすると、2+2 の 4 点共円 ⟺ s₀ = s₁
（補題Sの 2+2 基準・円の中心が x 軸方向に 2 列の中間に来る
対称性から行列式が (s₀−s₁) 因子を持つ）。

よって T=4 の valid 配置 ⟺ s₀ ≠ s₁。ペア和の値域は
[1, 2b−3]（y 座標 0..b−1 の 2 点和・最小 0+1=1・最大
(b−2)+(b−1)=2b−3）で、b ≥ 3 なら相異なる 2 値（例: {1, 3}）を
取れるので cap2(2,b) = 4。b = 2 では値域 {1}（=0+1）のみで
s₀ = s₁ が不可避、cap2(2,2) = 3。∎

## 機械との一致

colprof4k2 完全列挙: (2,2) cap2=3（UNSAT@4 nodes=1）・
(2,3) cap2=4（SAT@4 nodes=2）・(2,4) cap2=4（SAT@4 nodes=2）。

## エピステミック状態

- 本定理は全称・紙証明（有限列挙に依らない）。
- 無制限 cap(2,2)=3・cap(2,3)=4・cap(2,4)=4 も同値
  （k≤2 制限が 2×b では T=4 以下で束縛しない）。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補）

1. 3 列版: cap2(3,b) の全称決定（機械値 cap2(3,3)=5・cap2(3,4)=6
   （K2168）。3+3 の 4 点共円はペア和だけで決まらず紙証明は
   非自明）。
2. cap2(a,b)=2a（∀b≥a+1）予想（K2168）の b→∞ 極限での証明。
