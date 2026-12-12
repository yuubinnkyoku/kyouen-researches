---
id: K2170
title: "2+1+1 ミラー積共線補題: 2点が同一列にある4点組 (c1,y),(c1,y'),(c2,za),(c3,zb)（c1,c2,c3 相異なる列・y≠y'）の共円性は、変換点 (c1, yy'−c1²), (c2, za(s−za)−c2²), (c3, zb(s−zb)−c3²)（s=y+y'）の (x,u) 平面での共線性と同値（紙証明・全称）+ 機械検査 300,923例 両ablib述語と0不一致"
kind: proposition
status: proved
topics: [circle-4, 2d-grid, concyclicity, algebra, lemma, column-full, pair-sum, engine]
aliases: [mirror product collinearity, 2+1+1 circle lemma, four-point circle one-line transform]
relations:
- type: related
  target: K2159
  note: 補題Sと同じ機構（円の縦線制限 z²+Ez+K は根の和 −E が列によらない）の 2+1+1 拡張。補題Sは 2+2 円（ペア和一致）を扱い、本補題は 2+1+1 円を扱う。
- type: related
  target: K2166
  note: K2166 が「パリティの必要条件を超える幾何障害」と呼んだ 2+1+1 円の判定が、列ごとの1変数変換値 + 3点共線検査に帰着する。列満杯境界盤の理論解析・枝刈りに直接使える。
- type: related
  target: K2171
  note: K2171 の (5,9)@15 全配置分類は、全 14,640 配置が 2+1+1 円を含むことを示した（本補題がその障害の正体を代数的に特徴付ける）。
artifacts:
- path: research/experiments/2d-pairsum-relaxation-20261212/README.md
  role: proof
  note: 補題のステートメント・紙証明・機械検証の一次記録
- path: research/experiments/2d-pairsum-relaxation-20261212/scripts/mirror_lemma.js
  role: code
  note: 機械検査スクリプト（5×7盤の全列挙 + 31×41盤の乱数200,000例・両述語照合）
- path: research/experiments/2d-pairsum-relaxation-20261212/output/mirror_verify_run1.txt
  role: data
  note: 検査記録 1 回目（run2 と byte-identical・300,923 検査 0 不一致）
- path: research/experiments/2d-colfull8-mirror-slope-1555z-20261212/README.md
  role: proof
  note: 本補題の列満杯エンジン実装（colfull8）の設計・健全性・検証バッテリー14/14の全体記録
- path: research/experiments/2d-colfull8-mirror-slope-1555z-20261212/scripts/colfull8.js
  role: code
  note: colfull8 エンジン（F-mask + slope collision・tree-preserving）
scope: >-
  曲線4点ゲーム（q=4）の2D格子（一般に格子点 (x,z) 平面）における
  4点の共円性の特徴付け。全称命題（すべての相異なる列座標と z 値に
  対して成立）。共線4点への拡張は含まない（2点が同列の4点組は共線に
  なり得ないため不要）。3次元 box 盤（z 軸が高さ m）への一般化は
  今後の課題。
---

## 補題（ミラー積共線）

c₁, c₂, c₃ を相異なる実数（列座標）、y ≠ y′ とする。
4点 (c₁,y), (c₁,y′), (c₂,z_a), (c₃,z_b) について:

**共円 ⟺ 3点 (c₁, yy′ − c₁²), (c₂, z_a(s−z_a) − c₂²), (c₃, z_b(s−z_b) − c³₂) が共線**
（s = y + y′、最後は (c₃, z_b(s−z_b) − c₃²) の意）。

## 証明（紙）

1. 2点 (c₁,y),(c₁,y′) を通る直線は縦線 x = c₁ で、c₂ ≠ c₁, c₃ ≠ c₁ の
   点を含まない。よって4点は共線になり得ず、「禁止4点組 ⟺ 共円」。
2. 円 x² + z² + Dx + Ez + F = 0 の縦線 x = c 上の制限は
   z² + Ez + (c² + Dc + F)。2根 y, y′ から y + y′ = −E、すなわち
   E = −s。K(x) := x² + Dx + F とおくと各点に対して
   K(c) = z(s − z)（z はその点の z 座標）。特に K(c₁) = yy′。
3. K(c_i) = k_i（k₁ = yy′, k₂ = z_a(s−z_a), k₃ = z_b(s−z_b)）は
   unit-leading-coefficient 放物線が3点 (c_i, k_i) を通る条件。
   k_i − c_i² = D c_i + F と変形すれば、3点 (c_i, k_i − c_i²) が
   一直線上にあることと同値。∎

## 機械検査（較正・証明の一部ではない）

- 5×7 盤（c ∈ 0..4・z ∈ 0..6）の完全列挙と 31×41 盤の乱数 200,000 例の
  合計 **300,923 検査**で、Ptolemy BigInt（forbidden4）と有理数外心
  （forbidden4_rat）の両述語と **0 不一致**（一致しない例なし）。
- 2回実行で byte-identical（`output/mirror_verify_run{1,2}.txt`）。

## 系・応用

- 列満杯探索（colfull系）で 2+1+1 円の判定が列ごとのスカラー値
  u(c, z; s) = z(s−z) − c² の3点共線検査になる: ペア和 s ごとに
  「ミラー値」を引くと O(a) per チェックの枝刈りに組み込める。
  **→ 2026-12-12 1555z に colfull8 として実装・検証済み（K2211・kit
  `2d-colfull8-mirror-slope-1555z-20261212`）**: F-mask（Case A）と
  slope collision（Case B）で [2,1,1] トリガーを完全置換、発火位置が
  colfull6 と同一のため tree-preserving（バッテリー14/14 全フィールド
  一致）、トリガー走査 3.72x 減・同一コンテナ速度 1.45〜2.39x。
- K2171 の全配置分類が示すように、(5,9)@15 のような境界盤では
  2+1+1 円が支配的な幾何障害であり、本補題はその構造解析の代数基盤。
