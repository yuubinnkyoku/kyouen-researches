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
  note: "ビットマスク コチェイン・delta の列・核/像/剰余・類の座標・Alexander–Whitney 積・積写像の行列・重心細分"
- path: research/experiments/cap-complex-cup-products-20261210/test_cohomology.py
  role: verifier
  note: "36 テスト。転置行列の稠密消去による dim ker = f_p - rank、Leibniz 則のランダム検査、単体 1 個での公式手展開、重心細分不変性、既知環（T²・RP²・S²・S¹∨S²・T²∨S³）、2-torsion のある RP² と無い 5 複体での Bockstein、標的が 2 次元の T²⊔T²（写像 rank 2・パターン rank 4）"
- path: research/experiments/cap-complex-cup-products-20261210/bockstein.py
  role: solver
  note: "0 → Z/2 → Z/4 → Z/2 → 0 の Bockstein を (1/2)δ_Z(z~) mod 2 で全 8 複体に適用するドライバ"
- path: research/experiments/cap-complex-cup-products-20261210/output/bockstein.json
  role: data
  note: "8 複体・正次数 2,538 類の Bockstein。全類で 0（2-torsion 検出なし）。canonical JSON、sha256 464a855a154fa5d2c71b6b8f7cb5a62eb8b28a8cea8ef20066cb0215dccfba6e"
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
4. **積の rank は写像の rank である.** `H^p × H^q → H^{p+q}` の積は双線型写像なので、
   その rank は **対ごとに 1 行、`H^{p+q}` の類ごとに 1 列**の行列（成分は積の類の
   座標）の rank として定義する。「積が非零になるか」の 0/1 パターン
   （`H^p` の類ごとに 1 行、`H^q` の類ごとに 1 列）は線型写像の行列では**ない**ので、
   その rank は環の不変量ではない。両者は一致しない：`T²` の `H¹×H¹→H²` は
   1 次元への行列式対（写像の rank 1、非零の積は 2 対）だが、パターン行列の rank は 2。
   `H^{p+q}` が 1 次元の盤では両者が一致するため、本項の 8 複体の判定は影響を受けない。

## 証明

(1) `X = ∨_i S^{d_i}` の環は積環 `∏_i H^*(S^{d_i})` だから、`a, b` は成分ごとに
`a = Σ_i π_i^*(a_i)`、`b = Σ_i π_i^*(b_i)` と書ける（`π_i` は `i` 番目の summand への
崩壊写像）。すると `a ∪ b = Σ_i π_i^*(a_i ∪ b_i)` で、各 `a_i ∪ b_i` は
`H^{|a_i|+|b_i|}(S^{d_i})` に入る。`S^{d_i}` の正次数類は次数 `d_i` のみなので、
`a_i ≠ 0` なら `|a_i| = d_i`、同様に `b_i ≠ 0` なら `|b_i| = d_i`。よって非零に寄与する
成分では `|a_i| + |b_i| = 2d_i > d_i` で、その群は 0。以上より `a ∪ b = 0`。

（旧版は「台の 1 つの崩壊写像で `a = π_j^*(a_j)` と書ける」としていたが偽：
`S² ∨ S²` の `a = u + v` はどちらの summand からの引き戻しでもない。命題自体は正しく、
成分ごとの議論で示される。）

(2) 対偶。

(3) AW 積の Leibniz 則は単体複体の鎖複体（ordered vertices、normalized）で
標準的で、`test_cohomology.py` の `TestLeibniz` が 4 つの複体のランダムな
コチェインについて直接検査する。`δa = δb = 0` なら `δ(a∪b) = 0`、`a` を
`a + δx` に取り替えると `a∪b` は `δ(x∪b)` だけ変わるので類は well-defined。

## 較正（実装が正しいことの独立証拠）

| 複体 | `β` | 積 | 期待 | 実測 |
|---|---|---|---|---|
| `T²`（3×3 格子トーラス） | (1,2,1) | `H¹×H¹→H²` | 行列式対、写像の rank 1 | 1（非零の積 2 対） |
| `RP²`（6 頂点） | (1,1,1) | `H¹×H¹→H²` | `a²≠0`、rank 1 | 1 |
| `S¹∨S²` | (1,1,1) | `H¹×H¹→H²` | live だが 0 | 0 |
| `S²` | (1,0,1) | — | live な対なし | — |
| `T²∨S³` | (1,2,1,1) | `H¹×H²→H³` | 非対称、外積代数から 0 | 0 |

3 行目が要：**live な対で 0 を返せる**ことを示す対照で、非零だけを返す実装
（たとえば積を常に「非零」と報告する実装）を排除する。5 行目はこの大きさで作れる
唯一の非対称 live 対で、`u∪uv = 0`（トーラスの外積代数）から手で 0。ただし 0 なので、
非対称な**非零**の較正にはなっていない（限界の節）。

3 つの恒等式が実質的な検証を担う：

- `TestLeibniz` が 4 複体のランダムなコチェインで `δ(a∪b) = δa∪b + a∪δb` を検査する。
- `TestAlexanderWhitneyFormula` が 1 個の単体の上で公式を手展開する。分割が `p` 番目の
  頂点の後であること、`(a∪b)(012) = a(01)b(12)` で 2 引数が入れ替え可能でないことを固定する。
- **`TestSubdivision` が検査するのは配管（face lookup・添字・coface 機構）.** 重心細分は
  同相写像で環は homotopy 不変量だから積の rank はすべて不変でなければならない。細分の
  セルは面束の鎖なので、頂点数の構造はもとのセルと無関係で、貼り替えでは生き残る添字の
  誤りを捕まえる。**ただし分割規約の oracle ではない**：`n`-面の必要サイズの分割は
  `(p,q)` と `(q,p)` の 2 通りしかなく、これは 2 引数の入れ替えなので `F_2` 上では同じ積に
  なる。よって rank レベルの検査では両者を分離できない。実際、旧パターン行列を差し戻すと
  細分テストは緑のままで、落ちるのはトーラスの 3 fixture（`T²`・`T²∨S³`・`T²⊔T²`）
  だけ。分割を入れ替えると細分テストも Leibniz も緑のままで、落ちるのは単体 1 個の
  手展開テストだけである（監査の注入実験 2 件で確認）。
  分割規約を固定できるのはコチェインレベルの `TestAlexanderWhitneyFormula` だけ。

## 整係数の問い：2-torsion は検出されない

上の計算はすべて `F_2` 上なので、環の主張が 2-torsion に乗っているかが残る。
`0 → Z/2 → Z/4 → Z/2 → 0` の Bockstein が `Sq¹` の解像度でそれを決着させる。
計算は安い：mod 2 コサイクルの 0/1 リフト `z~` に対し `(1/2)δ_Z(z~) mod 2`。
類ごとに 1 回の整係数コバウンダリと 2 での割り算だけで、整係数線型代数も
Smith 標準形も要らない。

8 複体すべて、正次数の類 **2,538 個**すべてで Bockstein が消える。内訳は、
`Sq¹` が非零になり得る次数の 2,536 類を 1 個ずつ計算し、残る最次数の 2 類
（`W(3,3)/Δ` と `W(3,3)/M` の `H⁶`）は行き先が `H⁷ = 0` なので計算せずに 0 と数える。
`H⁰` は除く（単位類はリフトを持つので定義から 0）。したがって 2-torsion として
検出される類は無く、上の mod 2 の環は `Sq¹` が見る限り整係数類の reduction である。

較正は両方向に効く（これが無いと 0 という結果に意味が無い）：`RP²` は
`H¹(;Z) = Z/2` で Bockstein が非零、しかも `Sq¹a = a²` が**コチェインとして**
一致する（テストで固定）。一方トーラス・`S²`・`S¹∨S²`・`T²∨S³` は整係数
コホモロジーが torsion-free で Bockstein は恒等的に 0。

限界：これは 2-torsion のみ。奇数 torsion は `Sq¹` では見えない。消えることは
整係数コホモロジーが torsion-free であるための必要条件であって十分条件ではない。

## Massey 積では次に進めない

カップ積の次に来る標準的な不変量は Massey 積だが、この 8 複体では**証明の側から
空である**。次数 `p, q, r > 0` の類の triple Massey 積 `<x,y,z>` は `H^{p+q+r-1}` に
住む。artifact の Betti ベクトル上で、8 複体すべてについて、3 つすべてで `β > 0` と
なる**すべての**正次数 triple を調べると、`p+q+r-1` が次元を超えるか、その
コホモロジー群が消えるかのいずれかである（例外 0）。定義されるかどうかに関係なく、
定義されれば値は 0 群に入るので、非零の triple Massey 積は存在しない。

長さ `n ≥ 4` は `Σdeg − (n−2)` に住み、最小正次数 `d₀ ≥ 2` なら下限 `3d₀−1` 以上で `n` と
ともに増えるので、7 複体では同じ数え上げで全長が死ぬ。残る `W(3,3)/M` は別議論：
Massey 積が定義されるには隣接 2 項の積が消える必要があり、`M` で `(a^i, a^j)` の積が
消えるのは `i+j > 6`、すなわち `i+j ≥ 8` のとき（消える次数 8, 10, 12 が許される和）。
よって定義系では隣接 2 項の和がすべて 8 以上で、`n−1` 組について足すと
`2Σdeg − d_1 − d_n ≥ 8(n−1)`、各次数 ≥ 2 より `Σdeg ≥ 4n−2`、行き先は
`Σdeg − (n−2) ≥ 3n ≥ 9 > 6 = dim M`。注意：個々の次数は 2 でもよい（`2,6,2,6` は
許される）ので、議論は次数そのものではなく隣接和についてである。
これらの判定を精密化するには Steenrod 演算・整数係数・群作用のいずれかが必要で、
Massey 積の族ではない。

## 限界

- 判定は一方向。7 つの行が「consistent」でも、そのうち 6 つは次数だけで自明
  （`β_{p+q} = 0` または次数が範囲外）。wedge の証拠ではない。
- `F_2` のみ。判定定理は任意の係数環で成り立つが、奇数素数の構造や整 Steenrod
  演算は計算していない。
- 圧縮を使わない。カップ積は鎖レベルの比較（Morse–Thom 写像とその homotopy 逆）を
  運ばないと homotopy 不変にならないため、全単体複体の上で計算した。
