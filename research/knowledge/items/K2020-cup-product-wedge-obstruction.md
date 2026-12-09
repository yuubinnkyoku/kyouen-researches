---
id: K2020
title: "キャップ複体の mod 2 コホモロジー環は Alexander–Whitney 積で厳密に計算できる — wedge of spheres では正次数類のカップ積がすべて消えるので、非零の積は wedge の反証になる（逆は成り立たない）"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the cup product is an obstruction to being a wedge of spheres
- computing the cohomology ring of the cap complex
- Alexander-Whitney product over F_2 on a simplicial complex
- カップ積による wedge 判定
- コホモロジー環の計算
relations:
- type: depends_on
  target: K2010
  note: "同じ複体（K1990/K1900 の Δ と M）を係数 F_2 のコチェイン複体として扱う。圧縮は使わない（カップ積は鎖レベルの比較を運ばないと homotopy 不変でない）"
- type: depends_on
  target: K1900
  note: "Betti 数を F_2 で独立に再計算し、K1900 の値と全 8 複体で一致することをゲートにしている"
- type: extends
  target: K1990
  note: "「critical 数 = Betti 数」では決まらない wedge 型の問いに、環構造という決定的な判定法を与える"
artifacts:
- path: research/experiments/cap-complex-cup-products-20261210/cohomology.py
  role: solver
  note: "ビットマスク コチェイン・delta の列・核/像/剰余・Alexander–Whitney 積・積行列"
- path: research/experiments/cap-complex-cup-products-20261210/test_cohomology.py
  role: verifier
  note: "20 テスト。稠密消去の自作実装、Leibniz 則のランダム検査、既知環（T²・RP²・S²・S¹∨S²）"
- path: research/experiments/cap-complex-cup-products-20261210/README.md
  role: proof
  note: "判定定理の証明・積の定義・較正表・結果表・限界"
---

## 命題

`X` を有限 CW 複体、`R` を可換環とする。

1. **判定（一方向）.** `X ≃ ∨_i S^{d_i}` なら、正次数の任意の `a, b ∈ H^*(X;R)` に対し
   `a ∪ b = 0`。
2. **従って** 正次数類の積が 1 つでも非零なら `X` は球面の wedge に homotopy 同値で
   ない。**逆は成り立たない**：積がすべて消えることは wedge と consistent なだけで
   何も証明しない。
3. **計算.** 単体複体の `F_2` コチェイン複体の上で、Alexander–Whitney 積
   `(a ∪ b)(v_0…v_n) = a(v_0…v_p)·b(v_p…v_n)`（`n = p+q`）は Leibniz 則
   `δ(a∪b) = δa∪b + a∪δb` を**厳密に**満たすので、コホモロジーに降りて代表元に
   よらない。`F_2` では符号が無いため、符号規約の誤りが入り込む余地がない。

## 証明

(1) `a` を正次数とする。`X = ∨_i S^{d_i}` に対し崩壊写像 `π_j : X → S^{d_j}` があり、
`a = π_j^*(a_j)` と書ける（`a` は有限個の summand に台を持つので、台の 1 つを選ぶ）。
すると `a ∪ b = π_j^*(a_j) ∪ b = π_j^*(a_j ∪ (π_j)_* b)`。ところが
`a_j ∪ (π_j)_* b ∈ H^{2d_j}(S^{d_j}) = 0`（`deg a_j = d_j > 0` なので `2d_j > d_j`）。
よって `a ∪ b = 0`。

(2) 対偶。

(3) AW 積の Leibniz 則は単体複体の鎖複体（ordered vertices、normalized）で
標準的で、`test_cohomology.py` の `TestLeibniz` が 4 つの複体のランダムな
コチェインについて直接検査する。`δa = δb = 0` なら `δ(a∪b) = 0`、`a` を
`a + δx` に取り替えると `a∪b` は `δ(x∪b)` だけ変わるので類は well-defined。

## 較正（実装が正しいことの独立証拠）

| 複体 | `β` | 積 | 期待 | 実測 |
|---|---|---|---|---|
| `T²`（3×3 格子トーラス） | (1,2,1) | `H¹×H¹→H²` | 行列式対、rank 2 | 2 |
| `RP²`（6 頂点） | (1,1,1) | `H¹×H¹→H²` | `a²≠0`、rank 1 | 1 |
| `S¹∨S²` | (1,1,1) | `H¹×H¹→H²` | live だが 0 | 0 |
| `S²` | (1,0,1) | — | live な対なし | — |

3 行目が要：**live な対で 0 を返せる**ことを示す唯一の対照で、非零だけを返す実装
（たとえば積を常に「非零」と報告する実装）を排除する。`T²` の rank 2 は
`[[0,1],[1,0]]`（`a²=b²=0`, `ab≠0`）に対応する。

## 限界

- 判定は一方向。7 つの行が「consistent」でも、そのうち 6 つは次数だけで自明
  （`β_{p+q} = 0` または次数が範囲外）。wedge の証拠ではない。
- `F_2` のみ。判定定理は任意の係数環で成り立つが、奇数素数の構造や整 Steenrod
  演算は計算していない。
- 圧縮を使わない。カップ積は鎖レベルの比較（Morse–Thom 写像とその homotopy 逆）を
  運ばないと homotopy 不変にならないため、全単体複体の上で計算した。
