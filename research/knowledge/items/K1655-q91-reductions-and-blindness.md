---
id: K1655
title: "Q9.1（W(3,7) の 3-ovoid）は未決：m-ovoid ⟺ equitable 2-partition ⟺ 二重交差集合の還元を与え、二重量符号の LP と 2-ovoid 分割の数え上げがともに盲目であることを示す"
kind: proposition
status: open
topics: [geometry, maximum-safe, verification, search-methods]
aliases:
- Q9.1 remains open
- m-ovoid iff equitable 2-partition, quotient matrix, two-intersection set
- the two-weight code LP is blind for m-ovoids of W(3,q)
- the 2-ovoid partition count is blind for m = 3
- 3-ovoid of W(3,7)
relations:
- type: depends_on
  target: K1647
  note: "Δ = e(S) − L·C(m,2) と Δ = 0 ⟺ m-ovoid を前提にする"
- type: depends_on
  target: K1651
  note: "Δ ∈ {0} ∪ [q,∞) により Q9.1 は Δ = 0 の存在だけに縮んでいる。本項はその存在を扱う"
- type: related
  target: K1650
  note: "q=7, m=3, k=150 の Δ=7 極値と、Q9.1 が未決であることの記録。本項は Q9.1 に対して何が使えて何が使えないかを確定する"
- type: related
  target: K1642
  note: "m=1（ovoid）の非存在（Thas, q 奇）と同じ族。本項の還元は m=1..q のすべてに適用できる"
- type: related
  target: K1643
  note: "局所クリック定理／tighting。本項の Theorem A は『m-ovoid は 1-tight で、誘導部分グラフが (q+1)(m−1) 正則』という形で K1643 の局所形を大域化する"
- type: related
  target: K1652
  note: "同じ線形系の見方の独立な定式化。K1652 は 1 つの spread を固定した「各直線 8 点から m 点」選択として損失なく書けること、接続行列の rank 225・nullity 175、3-ovoid ⟺ ker(M) に座標が {−3,5} のベクトルが入ることを示す。本項の `x − (3/8)·1 ∈ V_s` がこれと同じ（8x − 3·1 ∈ {−3,5}）である。互いに代替できない経路（本項は符号・分割、K1652 は GAC/SAT）を潰している"
- type: extended_by
  target: K1660
  note: "本項の盲目性（スペクトル・二重量符号 LP・分割数え上げ）は K1660 で『任意の体・法 p・p 進』に閉じられる。接続行列の階数が標数に依らないため mod p は情報を追加せず、また p^⊥ が鉛筆そのものなので二重交差形は定義の言い換えになる"
artifacts:
- path: research/experiments/w37-3ovoid-exact-20261204/q91_structural.py
  role: verifier
  note: "Theorem A を保存済み 8 witness で検査（Bx = (q+1)(m1−x)、h_in/h_out、誘導次数 (q+1)(m−1)、辺あたりの三角形 m−2）。Theorem B を 28 個の (q,m) で検査（MacWilliams 双対の非負整数性）。Theorem C を q=5 の実在 3-ovoid で陽性対照として検査し、q=7 で同システムが解を持つことを確認。python q91_structural.py で exit 0（約 28 秒）"
- path: research/experiments/w37-3ovoid-exact-20261204/output/q91_structural.json
  role: data
  note: "8 witness の tight 構造、28 個の (q,m) の二重量符号パラメータと双対重み分布、分割数え上げの実測値"
- path: research/experiments/w37-3ovoid-exact-20261204/exact_cover_probe.py
  role: solver
  note: "A x = 3·1（400 変数・400 等式）の 0/1 実行可能性を HiGHS に投げる probe。300 秒で解なし。証明ではない"
scope: "Theorem A は W(3,q)（q 素数冪）の任意の m-ovoid。Theorem B は m-ovoid が存在した場合に得られる [m(q²+1),4] 二重量符号の LP（Delsarte/MacWilliams）で、(q,m) の格子で数値確認。Theorem C は q 奇、m = 3、2-ovoid 分割（k = (q+1)/2 クラス）。q=7, m=3 が Q9.1。"
evidence: |
  記号：Ω（v = (q+1)(q²+1) 点）、Λ（等方直線 L = v 本、各 q+1 点、各点 q+1 本）、
  A を直線–点接続行列、B を共線グラフの隣接行列、x を S の指示ベクトル、
  V_s を B の固有値 s = −(q+1) の固有空間（dim g = q(q²+1)/2）とする。
  (1) **Theorem A（証明・検証済み）**: m-ovoid S について次は同値：
      ```
        A x = m·1
        ⟺ B x = (q+1)(m·1 − x)                    （A^T A = (q+1)I + B から）
        ⟺ x − (m/(q+1))·1 ∈ V_s
        ⟺ (S, S^c) が equitable 2-partition で、商行列が
             [[(q+1)(m−1), (q+1)(q+1−m)], [(q+1)m, (q+1)(q−m)]]
        ⟺ 超平面（= p^⊥）との交点数が p ∈ S で h_in = 1+(q+1)(m−1)、p ∉ S で h_out = m(q+1)
      ```
      導出：A x = m1 なら A^T A x = m(q+1)1。A^T A = (q+1)I + B で x = α1 + u、α = m/(q+1) と
      置くと均一部分が消えて Bu = −(q+1)u。逆向きは A^T A の形から従う。
      系：任意の点 p で |N(p)∩S| = (q+1)(m−1)（p ∈ S）または (q+1)m（p ∉ S）で、
      W[S] は (q+1)(m−1) 正則、W[S] の各辺はちょうど m−2 個の三角形に含まれる
      （m = 3 では 16 正則・各辺 1 三角形・K4 なし = partial triple system）。
      8 witness（q=3 m=2、q=5 m=2,3、q=7 m=2 の 4 分割と m=4）ですべて確認した。
      この形（h_in, h_out）は BKL+ 2007 の m-ovoid の特徴付けと一致する。
  (2) **Theorem B（計算・盲目性）**: m-ovoid が存在すれば、評価符号
      C = {(⟨s,v⟩)_{s∈S} : v ∈ F_q^4} は射影的二重量 [m(q²+1), 4] 符号で、重みは
      w_out = m(q²+1) − m(q+1)、w_in = m(q²+1) − 1 − (q+1)(m−1)、重複度は
      それぞれ (q−1)(v−|S|)、(q−1)|S|。この重み分布の MacWilliams 変換（双対符号の重み分布）は
      q ≤ 9 の全 m と (q,m) = (11,3),(11,6),(13,3),(13,7) の 28 例で
      **非負整数**になる。存在しない (q,m) = (3,1),(3,3),(7,1) でも非負なので、
      この種の符号・LP・スペクトル上界は Q9.1 を判定できない（盲目）。
      構造的な理由は Theorem A：S は 1-tight で V_r 成分が 0、LP 上界がちょうど tight になる。
      K1516/K1520/K1604/K1644 の「線形・スペクトルは盲目」と同じ現象を符号の形で確認したもの。
  (3) **Theorem C（計算・盲目性、新）**: A_1..A_k（k = (q+1)/2）を 2-ovoid 分割（各直線が各 A_i に
      ちょうど 2 点）とする。m = 3 の m-ovoid S について f_i(L) = |S∩L∩A_i|、
      n_i = |S∩A_i|、a を「ある f_i = 2 となる直線」の本数、a_i をそのうち f_i = 2 のもの、
      a0_i をそのうち f_i = 0 のもの、b = L − a、b_i を「f_i = 2 が無く f_i = 0」の本数とすると
      ```
        (q+1)·n_i = a + a_i − a0_i + b − b_i .                              (*)
      ```
      検証：**実在する q=5 の 3-ovoid**（n_i = 28,20,30、a = 91、b = 65、a_i = 39,13,39、
      a0_i = 27,49,15）で (*) が成立し 6n_i = 168,120,180。陽性対照として機能する。
      q=7 では a = a_i = a0_i = 0、b_i = 400 − 8n_i（n_i ≥ 0、Σn_i = 150）が (*) を満たすので、
      4 クラス数え上げも Q9.1 を判定できない（盲目）。
      **注意（誤りの記録）**: 素朴な形 `8n_i = L + a_i − b_i` は偽である。(2,1,0,0) 型直線の
      零点クラス（2 個）を落としていた。この誤りは q=5 の陽性対照で露見した（log 参照）。
  (4) **条件付き補題（計算）**: q=7 の保存済み 2-ovoid 分割（4 クラス）で
      α(W[A_i]) = 29（HiGHS の厳密 MIS。サイズ 29 の独立集合は実在を確認）。
      もし a = 0（= どの直線もクラス内荷重 2 を持たない）なら S∩A_i は独立集合なので
      |S| ≤ 4·29 = 116 < 150 で矛盾する。しかし (*) は a = 0 を強制しないので、これは証明ではない。
  (5) **現状（正直な負）**: Q9.1 は**未決**。3-ovoid は見つかっておらず、非存在も証明できていない。
      - `exact_cover_probe.py`: A x = 3·1（400 変数・400 等式、全直線ちょうど 3 点）を
        HiGHS に投げ、300 秒で解なし（証明ではない）。
      - 文献：BKL+ の m の下界 (−3+√(9+4q^r))/(2(q−1)) は r = 2（W(3,q)）で 1 未満で自明。
        q 奇の W(3,q) で知られているのは偶数 m（2-ovoid 分割）と (q+1)/2（hemisystem）のみで、
        q=7 では m=3,5 がちょうど空白（arXiv:1909.07954 のまとめ、arXiv:2305.06285 は r>2 のみ）。
      - したがって Q9.1 を決めるには、A・B・C のどれでもない**整数性・構造的な**論法が必要。
        本項はその探索空間を「何が盲目か」で切り分けたところで止まる。
---

# Q9.1 の現状：3 つの還元と 2 つの盲目性

K1650 は q=7, m=3, k=150 の欠陥閾値が 7 であることを示し、K1651 はそれを任意の q に広げた。
残ったのは `Δ = 0`、すなわち **W(3,7) に 3-ovoid（150 点で全直線がちょうど 3 点）が存在するか**だけである。
本項はその存在問題に対して、何が使えて何が使えないかを確定する。結論は**未決**である。

## 1. Theorem A：m-ovoid の 4 つの同値な形

`A` を直線–点接続行列、`B` を共線グラフの隣接行列とすると `A^T A = (q+1)I + B`。`A x = m·1` から

```
  A x = m·1
  ⟺ B x = (q+1)(m·1 − x)
  ⟺ x − (m/(q+1))·1 ∈ V_s           （V_s = B の固有値 s = −(q+1) の固有空間）
  ⟺ (S, S^c) は equitable 2-partition で商行列が
       [[ (q+1)(m−1)   (q+1)(q+1−m) ]
        [ (q+1)m       (q+1)(q−m)   ]]
  ⟺ 超平面 p^⊥ との交点数が p ∈ S で h_in = 1+(q+1)(m−1)、p ∉ S で h_out = m(q+1)
```

系として、**任意の点 p で `|N(p)∩S|` は (q+1)(m−1)（p∈S）か (q+1)m（p∉S）**、
`W[S]` は `(q+1)(m−1)` 正則、`W[S]` の各辺はちょうど `m−2` 個の三角形に含まれる。
`m=3` では 16 正則・各辺 1 三角形・`K4` なし、つまり S は **partial triple system**
（150 点、400 直線＝400 三角形、各点 8 直線）である。8 個の witness すべてで確認した。

同じ線形系を K1652 は独立に（spread を固定した形で）定式化している：接続行列の rank 225・
nullity 175 で、3-ovoid は `ker(M)` に座標が `{−3,5}` のベクトルがあることと同値。
本項の `x − (3/8)·1 ∈ V_s` と同じ条件である（`8x − 3·1 ∈ {−3,5}`）。

## 2. Theorem B：二重量符号の LP は盲目

m-ovoid があれば `C = {(⟨s,v⟩)_{s∈S} : v ∈ F_q^4}` は射影的二重量 `[m(q²+1), 4]` 符号で、
重みは `m(q²+1) − m(q+1)` と `m(q²+1) − 1 − (q+1)(m−1)`。この重み分布の MacWilliams 変換は

```
  q ≤ 9 の全 m、および (11,3),(11,6),(13,3),(13,7) の 28 例で非負整数
```

になる。**存在しない (q,m) = (3,1), (3,3), (7,1) でも非負**なので、この種の符号・LP・
スペクトル上界は Q9.1 を判定できない。理由は Theorem A：S は 1-tight で `V_r` 成分が 0、
LP 上界がちょうど tight になる（K1516/K1520/K1604/K1644 の盲目性の符号版）。

## 3. Theorem C：2-ovoid 分割の数え上げも盲目

`A_1..A_k`（`k=(q+1)/2`）を 2-ovoid 分割とし、`f_i(L) = |S∩L∩A_i|`（`0 ≤ f_i ≤ 2`、`Σf_i = 3`）。
`a` を「ある `f_i = 2`」の直線数、`a_i` をそのうち `f_i = 2` のもの、`a0_i` をそのうち `f_i = 0` のもの、
`b = L − a`、`b_i` を「`f_i = 2` が無く `f_i = 0`」の本数とすると

```
  (q+1)·n_i = a + a_i − a0_i + b − b_i        （n_i = |S∩A_i|）
```

が恒等的に成り立つ。**実在する q=5 の 3-ovoid** で `n_i = 28,20,30`、`a = 91`、`b = 65`、
`a_i = 39,13,39`、`a0_i = 27,49,15`、`6n_i = 168,120,180` となり成立（陽性対照）。
q=7 では `a = a_i = a0_i = 0`、`b_i = 400 − 8n_i` がこの式を満たすので、これも盲目である。

> **誤りの記録**：素朴な `8n_i = L + a_i − b_i` は偽で、(2,1,0,0) 型直線の零点クラス 2 個を
> 落としていた。q=5 の陽性対照がこの誤りを露見させた（`research/log` の第 4 弾を参照）。

## 4. 条件付き補題と現状

q=7 の 4 クラス分割で `α(W[A_i]) = 29`（HiGHS の厳密 MIS、サイズ 29 の独立集合は実在確認）。
`a = 0` なら `S∩A_i` は独立集合なので `|S| ≤ 4·29 = 116 < 150` で矛盾する。しかし
Theorem C は `a = 0` を強制しないので、これは証明ではない。

**Q9.1 は未決。** 3-ovoid は見つかっておらず、非存在も証明できていない。

* `exact_cover_probe.py`：`A x = 3·1`（400 変数・400 等式）を HiGHS に投げて 300 秒で解なし（証明ではない）。
* 文献：BKL+ の下界は `r=2` で 1 未満で自明。q 奇の `W(3,q)` で知られるのは偶数 m と
  `(q+1)/2` のみで、q=7 では m=3,5 が空白（arXiv:1909.07954、arXiv:2305.06285 は r>2 のみ）。
* したがって Q9.1 には A・B・C のいずれでもない整数性・構造的論法が必要。本項はその
  「何が盲目か」を確定したところで止まる。
