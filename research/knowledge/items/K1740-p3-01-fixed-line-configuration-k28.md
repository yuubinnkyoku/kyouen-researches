---
id: K1740
title: "位数 3 の (2,1,1) 型元の固定直線配置は完全二部 K_{2,8}（証明）: 固有値 1 の空間 E_1 は形式に関して非退化で E_1^perp = <q,q'> も非退化、B(q,q') != 0 なので固定点 10 個のうち l_1 = P(E_1) の 8 点は互いに非共線、q と q' も非共線。固定直線は各点を 2 個以上通るので、16 本はちょうど {<p,q>} u {<p,q'>}（p in l_1）になる。q と q' は自分の 8 本すべてを通り、l_1 の各点はちょうど 2 本を通る"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the fixed lines of the order-3 (2,1,1) element of Sp(4,7) form a complete bipartite K_{2,8}
- the ten fixed points of p3_01 split into two centres of degree eight and eight leaves of degree two
- no two fixed points of p3_01 are collinear except a centre and a leaf
- the eight leaves are the points of the eigenvalue-one line
relations:
- type: depends_on
  target: K1735
  note: "p3_01 が位数 3・固有空間次元 (2,1,1) の類であることを与える。本項はその類の固定点・固定直線の配置を、類の代表元に依らない線形代数として決める"
- type: related
  target: K1736
  note: "K1736 の補題は固定直線 L 上の f_S を合同式で縛るだけで、L がどの点を通るかは使わない。本項はその L の全体が K_{2,8} という剛構造であることを示す。16 本すべてが固定点 2 個なので補題は f_S = 0 を強制し、S は固定点を 1 個も含まない。その意味で本項は K1736 の forcing が空でない理由を与える"
- type: related
  target: K1734
  note: "16 本の固定直線が各 2 個の固定点を通るという有限計算は K1734 の fixed_shapes.py による。本項はその 1 つの数値（16, 10, 各 2 個）から配置の全体を決める。p3_00 は (0,2,2) 型で 16 固定点・10 固定直線・次数はすべて 2 で、K_{2,8} にはならない"
- type: related
  target: K1739
  note: "K1739 の軌道商では 16 本の固定直線がサイズ 2 の等式 x_a + x_b = 1 として現れる。本項はその 16 本が 8 枚の葉と 2 個の中心からなる完全二部グラフであることを示すので、16 個の二値選択がどの点に属するかが決まる"
artifacts:
- path: research/experiments/w37-quotient-exact-20261206/fixed_line_config.py
  role: proof
  note: "p3_01 と p3_00 の両方で次を検査する。(1) g^T B g = B（相似倍率 1、すなわち Sp の元であること）。(2) 固有空間 E_1, E_omega, E_{omega^2} の次元が (2,1,1) と (0,2,2)。(3) B|E_1 の Gram 行列の階数が 2 で E_1 が非退化。(4) B(E_1, E_omega + E_{omega^2}) = 0。(5) B(q,q') = 1 != 0。(6) 固定点の固定直線次数が {2: 8, 8: 2}、固定直線 16 本がすべて中心と葉を結び、中心どうしも葉どうしも非共線、葉の集合がちょうど P(E_1)、中心の集合がちょうど {q, q'}"
- path: research/experiments/w37-quotient-exact-20261206/output/fixed_line_config.json
  role: data
  note: "p3_01 の出力: form_preserved=true, signature=[2,1,1], E1_nondegenerate=true, E1_perp_Ew_Ew2=true, B_q_qprime=1, fixed_points=10, fixed_lines=16, degrees={2:8, 8:2}, K28=true, centres_noncollinear=true, leaves_pairwise_noncollinear=true, edges_are_centre_leaf=true, leaves_are_P_of_E1=true, centres_are_q_qprime=true。p3_00 は signature=[0,2,2], fixed_points=16, fixed_lines=10, degrees={2:16}"
---

## 設定

`g ∈ Sp(4,7)` を位数 3、固有空間次元 `(2,1,1)` の元とする（K1735 の類 2、代表元 `p3_01`）。`omega = 2` を 1 の原始 3 乗根とし

```
E_1  = ker(g - 1)        dim 2      l_1 = P(E_1)     8 点
E_w  = ker(g - omega)    dim 1      q   = P(E_w)
E_w2 = ker(g - omega^2)  dim 1      q'  = P(E_w2)
```

とおく。`g` の `PG(3,7)` 上の固定点はちょうど `l_1 u {q, q'}` の 10 個で、次元の和が `(7^2+7+7-3)/6 = 10` に一致する。

## 4 段の線形代数

**第 1 段（`B(E_1, E_w + E_w2) = 0`）** `u ∈ E_1`、`v ∈ E_w` に対し
```
B(u,v) = B(gu, gv) = B(u, omega v) = omega B(u,v)
```
なので `(1 - omega) B(u,v) = 0`。`F_7` で `1 != omega` だから `B(u,v) = 0`。`omega^2` についても同じ。よって `E_1 + E_w + E_w2` は直交直和で、`E_1^perp = E_w + E_w2 = <q, q'>`。

**第 2 段（`B|E_1` は非退化）** `0 != u ∈ E_1` が `E_1` 全体と直交すると、第 1 段から `E_w`, `E_w2` とも直交するので `V` 全体と直交し `u = 0`。よって `B|E_1` は非退化。第 1 段から `B` は `<q,q'> = E_1^perp` 上でも非退化で、とくに `B(q,q') != 0`。

**第 3 段（共線な固定点は中心と葉の間に限る）** `l_1` の 2 点は `E_1` を張るので、その射影直線は `P(E_1)`。これが等方になるのは `B|E_1 ≡ 0` のときだけで、第 2 段がそれを禁じる。よって `l_1` の 2 点は `W(3,7)` で共線でない。同様に `B(q,q') != 0` から `q` と `q'` も共線でない。

**第 4 段（配置は `K_{2,8}`）** 固定点 `p` を通る 8 本の直線は `g` で置換され、軌道サイズは 1 か 3 なので `8 = h_p + 3j`、とくに `h_p >= 2`。K1734 の有限計算により固定直線は 16 本で各 2 個の固定点を通るから、固定直線は 10 頂点・16 辺・最小次数 2 以上のグラフの辺である。第 3 段から `l_1` の内部に辺はないので、すべての辺は `q` または `q'` に接する。よって `d_q + d_q' = 16`、`l_1` 上の次数和は `32 - 16 = 16` で各点 2 以上だから `l_1` の 8 点はすべて次数ちょうど 2。すると `d_q + d_q' = 16`（各 `<= 8`）から `d_q = d_q' = 8`。`l_1` の各点は固定直線を 2 本もち、両方の相手が `{q, q'}` にあるので、`q` と `q'` の両方と結ばれる。

## 結論

```
固定直線 16 本 = { <p,q> : p in l_1 }  u  { <p,q'> : p in l_1 }
```

`q`, `q'` はそれぞれ自分の 8 本すべてを通り、非等方直線 `l_1 = P(E_1)` の各点はちょうど 2 本を通る。16 本すべてが固定点をちょうど 2 個もつので、K1736 の合同式（`m = 3`, `p = 3` で許される `f_S <= 2` は `f_S = 0` のみ）は「`S` は固定点を 1 個も含まない」を強制する。`fixed_line_forcing` が `p3_01` で 10 個すべてを 0 に固定するのはこのためである。

## `p3_00` との対比

類 1（`p3_00`）は `(0,2,2)` 型で `E_1` が 0 次元、固定点 16 個は `P(E_w)` と `P(E_w2)` の 2 本の 8 点直線に分かれる。固定直線は 10 本で、16 個の固定点はすべて次数 2。こちらは `K_{2,8}` にならない。2 類は固定点 10・固定直線 16 と固定点 16・固定直線 10 で個数が入れ替わっており、`K_{2,8}` は `p3_01` 側にだけ現れる。

## 限界

- 有限計算に依存するのは「固定直線が 16 本で各 2 個の固定点を通る」という 1 点だけ（K1734 の `fixed_shapes.py`）。第 1〜4 段と結論はその数値から先の手証明である。
- 3-ovoid の存在には何も依存しない。本項は配置の剛性だけを述べる。`p3_01` の排除は K1741 が全数探索で行う。
- 位数 7 の類では同じ形の議論は使えない。`(2,1,1)` 型では `ker(g-1)` が 3 次元で固定平面が 57 点になり、K1738 が扱う別の構造になる。
