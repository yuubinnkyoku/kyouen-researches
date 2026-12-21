---
id: K1751
title: "W(3,7) の全 m-ovoid は単一空間 E_{-8} 内の二値ベクトルであり、m は値対 (1-m/8, -m/8) に全単射に対応する: これは全 m を 1 つの代数的な問いにする。必要条件 Pi_6(y*y) = 0 はなお仕事をする — E_{-8} は Hadamard 平方で閉じておらず、明示的な反例は直線和 {32,64,96} と 2 直線の内積 64 で与えられる"
kind: proposition
status: computed
topics: [geometry, search-methods]
aliases:
- every m-ovoid of W(3,7) is a two-valued vector of the ghost space E_{-8}
- the m-census is the value-pair spectrum of one 175-dimensional space
- Pi_6 vanishes on the Hadamard square of any two-valued ghost vector
- the ghost space is not closed under Hadamard squares
- explicit witness that the two-valued condition is a genuine quadratic constraint
- realised value pairs at q=7 are -1/4,3/4 and -1/2,1/2 and -3/4,1/4
relations:
- type: depends_on
  target: K1746
  note: "A_W = N N^T - 8I と ker N^T = E_{-8}（175 次元）を与える。本項はその上で m-ovoid を二値ベクトル条件に書き換える"
- type: depends_on
  target: K1745
  note: "中心化指示ベクトル w = 1_S - (m/(q+1))1 が最小固有空間に入るという同値（defect 0）を与える。本項はその w が二値であることを積極的に使い、値対を m の関数として読む"
- type: depends_on
  target: K1704
  note: "入射行列の rank 225・kernel 175 を与える。本項は E_6 = span(lines) cap 1^perp（次元 224）という同値な表示をこの階数から使う"
- type: supports
  target: K1741
  note: "二値条件は 175 次元に 399 本の二次方程式を課す。m=3 が free regime にしか存在しえないという K1741 の結論と、代数的に過剰決定であるという本項の観察は同じ空白の別の表れである"
artifacts:
- path: research/experiments/w37-movoid-boolean-algebra-20261206/hadamard_square.py
  role: verifier
  note: "4 個の 2-ovoid から a_i = 4*1_{P_i} - 1 を作り、各 a_i in E_{-8} を直線和 0 と共線関係からの直接計算 A_W a_i = -8 a_i の両方で検査する。分割の span 内では Hadamard 平方の直線和が一定（32）であること、任意の transvection で移した a_0 + tau(a_1) では直線和が {32,64,96} に割れることを示し、その差を 1_{L} - 1_{L'} in E_6 と突き合わせて Pi_6 != 0 を強制する"
- path: research/experiments/w37-movoid-boolean-algebra-20261206/output/hadamard_square.json
  role: data
  note: "parts_are_2_ovoids = true、parts_are_disjoint_and_cover = true、a0_line_sums_zero = true、a0_A_W_equals_minus_8a0 = true、part_span_squares_have_constant_line_sums = true（レコード 01,02,03,12,13,23 すべて直線和 32）、translate_square_line_sums = {32,64,96} spread 64、E_minus8_closed_under_hadamard_square = false、witness_lines = {L_max 55, L_min 0, coordinate_sum_of_v 0, inner_product_with_square 64}、forced_Pi6_nonzero = true"
- path: research/experiments/w37-movoid-boolean-algebra-20261206/output/boolean_algebra.json
  role: data
  note: "two_valued の節が m=2,4,6,8 の実在物について line_sums_zero と A_W_y_equals_minus_8y を true、value_set をそれぞれ {-1/4,3/4}, {-1/2,1/2}, {-3/4,1/4}, {0} と記録する（点側の実解は K1750 の分割から取る）"
---

## 主張

`W(3,7)` の点集合を `Ω`（400 点）、等方直線の入射行列を `N`（400 × 400）、点グラフの隣接行列を `A_W` とする。K1746 の恒等式

```
A_W = N N^T - 8 I ,      ker N^T = E_{-8}   (175 次元)
```

を使う。`S ⊆ Ω`、`m ∈ {0,...,8}` に対し

```
y_S = 1_S - (m/8)·1
```

とおく。

**(1) 同値.** 次は同値である。

```
S は m-ovoid  <=>  すべての直線 L で sum_{P in L} y_S(P) = 0
              <=>  N^T y_S = 0
              <=>  A_W y_S = -8 y_S
              <=>  y_S ∈ E_{-8} .
```

さらに `y_S` はちょうど 2 値 `1 - m/8`（`S` 上）と `-m/8`（`S` の外）をとる。逆に、値対 `(1 - m/8, -m/8)` をもつ二値ベクトル `y ∈ E_{-8}` に対し `S = {P : y(P) = 1 - m/8}` は m-ovoid である。値対から `m` が、`m` から値対が復元されるので、**q=7 の全 m-国勢調査は 1 つの 175 次元空間の「実現される値対の集合」を求める問題である**。

**(2) q=7 で実現済みの値対.** `m=0,8` は退化（`y = 0`）。`m=2,4,6` は実現する（K1653 の 4 個の 2-ovoid と K1750 の分割から）。値対はそれぞれ

```
m=2: (-1/4, 3/4)     m=4: (-1/2, 1/2)     m=6: (-3/4, 1/4) .
```

`m=1` と `m=7` は ovoid とその補集合の対で、q=7 では決着済み（K1663 が m=1 を決着として記録する）。**未決着なのは中間の奇数対 `(5/8, -3/8)`（m=3）と `(3/8, -5/8)`（m=5）だけ**で、これは Q9.1 とその補集合双対にほかならない。

**(3) 必要条件.** `y` が値 `(a,b)` の二値なら、成分ごとに

```
y*y = (a+b) y - ab·1        (Hadamard 積、線形代数ではない)
```

が成り立つ。`1 ⟂ E_{-8}` かつ `E_6 ⟂ span(1, E_{-8})` なので

```
Pi_6(y*y) = 0 .
```

これは 175 次元に 224 本の二次条件を課す。

**(4) その条件は恒真ではない.** `E_{-8}` は Hadamard 平方で閉じていない。実際 `a_i = 4·1_{P_i} - 1 ∈ E_{-8}` を 4 個の 2-ovoid から作り、transvection `tau` を 1 つ取ると

```
y = a_0 + tau(a_1)  ∈ E_{-8},       y*y の直線和 = {32, 64, 96} .
```

直線和が一定でないので `Pi_6(y*y) != 0` である。理由も明示できる。任意の 2 直線 `L, L'` に対し `1_L - 1_{L'} ∈ E_6` である（直線の合併で座標和が `8 - 8 = 0`、K1704 の rank 225 から `dim E_6 = dim(span(lines) cap 1^perp) = 224`）。直線 55 と直線 0 の直線和は 96 と 32 なので

```
< 1_{L55} - 1_{L0} , y*y > = 96 - 32 = 64 != 0
```

となり `Pi_6(y*y) != 0` が強制される。したがって**二値条件は「`y ∈ E_{-8}`」より真に強い**。代数的定式化は同語反復ではない。

**(5) 分割 sector は閉じている.** 4 個の `a_i` の span 内では、`y = a_i + a_j`（値 `±2`）の平方の直線和はすべて 32 で一定である。二値ベクトルの平方が `span(1, y)` に入るという (3) の事実の具体化で、**分割から作れる物体が二次条件を自動的に満たす**理由になっている。

## 論法

1. (1) は K1746 の `A_W = N N^T - 8I` から直ちに出る。`N^T y = 0` なら `A_W y = -8y`、逆に `A_W y = -8y` なら `y^T N N^T y = 0` なので `||N^T y||^2 = 0`。
2. (2) の実在側は K1750 の解をそのまま使い、`line_sums_zero` と `A_W y = -8y`（共線関係から直接計算、`N` を経由しない）を全 400 点で検査する。
3. (3) は成分ごとの因数分解 `(y-a)(y-b) = 0` を展開しただけである。`Pi_6` を掛けると `Pi_6 1 = 0`、`Pi_6 y = 0` から結論が出る。
4. (4) は反例の構成がすべてである。`tau` は `e_1` に関する transvection で、`tau(P_1)` が 2-ovoid であること（400 直線すべてで 2 点）も検査する。`y ∈ E_{-8}` は直線和 0 で確認する。`E_6` の元 `1_{L55} - 1_{L0}` との内積を計算して非零を得る。
5. (5) は 6 個の対すべてで直線和が 32 であることの検査。

## 帰結

* q=7 の全 m が 1 本の式 `y*y = (1 - m/4) y + (m/8)(1 - m/8)·1` の族に入る。**m=3 は m=2 と m=4 の間に挟まれた同じ族の 1 点**であり、族の他の成員が実在するという事実が、m=3 の非存在を「族の特別な値」の問題にする。
* 二値条件は 399 本の二次方程式であって 175 次元に対して過剰決定である。それでも `m=2,4,6` の解が存在するのだから、この方程式系は「generic に空」ではなく、分割という 3 次元 sector に解の族をもつ。**探索すべきは sector の外側だけ**である。
* K1745 の defect 恒等式は「線形条件 1 本」を与えるが、それは LP 緩和が feasible になる理由でもある。本項の二次条件は線形緩和では見えない部分で、**線形手法が全滅した後に残る唯一の代数的な取っ手**である。
* 本項は Q9.1 を決めない。何を解けば Q9.1 が決まるかを、探索ではなく 1 つの代数系として特定する。

## 検算

`hadamard_square.py` が次を assert する。

```
parts_are_2_ovoids = true, parts_are_disjoint_and_cover = true
a0_line_sums_zero = true, a0_A_W_equals_minus_8a0 = true
part_span_squares_have_constant_line_sums = true  (01,02,03,12,13,23 すべて直線和 32)
translate_is_2_ovoid = true, translate_line_sums_zero = true
translate_square_line_sums = {32, 64, 96}, spread = 64
E_minus8_closed_under_hadamard_square = false
witness_lines = {L_max: 55, L_min: 0, coordinate_sum_of_v: 0,
                 inner_product_with_square: 64}
forced_Pi6_nonzero = true
```

`boolean_algebra.json` の `two_valued` 節が `m=2,4,6,8` の実在物で `line_sums_zero` と `A_W_y_equals_minus_8y` を true、`value_set` を `{-0.25,0.75}`、`{-0.5,0.5}`、`{-0.75,0.25}`、`{0.0}` と記録する。すべて整数演算で、浮動小数は固有ベクトル検査の丸めのみ。

---

