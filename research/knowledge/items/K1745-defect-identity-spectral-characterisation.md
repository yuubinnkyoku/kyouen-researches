---
id: K1745
title: "m-ovoid の defect は中心化指示ベクトルの第 2 固有空間への射影ノルムの定数倍に等しい: |S| = m(q^2+1) の任意の点集合で defect(S) = 2q ||Pi_{q-1} (1_S - (m/(q+1)) 1)||^2。したがって m-ovoid とは中心化指示ベクトルが最小固有値 -(q+1) の固有空間に厳密に入る集合であり、混合指数の等号ケースそのものである。q=7, m=3 では defect = 14 ||Pi_6 w||^2"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- defect of an m-ovoid equals 2q times the norm of the projection onto the second eigenspace
- an m-ovoid of W(3,q) is exactly an equality case of the expander mixing lemma
- defect(S) = 14 * ||Pi_6 w||^2 for 150-subsets of W(3,7)
relations:
- type: depends_on
  target: K1713
  note: "defect(S) = 2e(S) - m(m-1) * #lines という恒等式（|S| = m(q^2+1) のとき）を与える。本項はその右辺を固有値だけで書き直す"
- type: related
  target: K1704
  note: "入射行列の rank が 225、kernel が 175 次元という K1704 の計算は、A + 8I の kernel が -8 固有空間（175 次元）であることの別表現になっている。本項の等号条件 w in E_{-8} はその空間に入ることを言い換えたもの"
- type: related
  target: K1746
  note: "本項の恒等式は W(3,7) と Q(4,7) の点グラフが同スペクトルなので両方で同じ形に成り立つ。K1746 はその事実を使って、スペクトルだけでは Q9.1 が決まらないことを witness つきで示す"
- type: supports
  target: K1739
  note: "軌道商の 0/1 系で defect 0 を探すことは、Pi_{q-1} w = 0 という 1 本の線形条件を 0/1 制約のもとで解くことと同じ。LP 緩和が feasible になるのは、この線形条件自体は常に満たせるからで、障害は完全に整数性にある"
artifacts:
- path: research/experiments/w37-cospectral-dual-20261206/spectral.py
  role: verifier
  note: "W(3,7) と Q(4,7) の点グラフのスペクトルを数値的に求め（56^1, 6^224, (-8)^175 の一致を確認）、P8 = (A-56I)(A-6I)/896 を作り、ランダムな 150 部分集合 5 個ずつで defect = 14 ||w_6||^2 を両側で検算する。あわせて 8-clique を探索なしで列挙する"
- path: research/experiments/w37-cospectral-dual-20261206/output/spectral.json
  role: data
  note: "spectrum_W = spectrum_Q = {56:1, 6:224, -8:175}、identity_ok=true（10 個の乱択 150 集合すべてで |defect - 14||w_6||^2| < 1e-6）。8-clique は両側 400 個、disjoint 対は両側 68600"
- path: research/experiments/w37-cospectral-dual-20261206/geom.py
  role: source
  note: "W(3,7) の 400 点・400 等方直線と、Klein 双対 Q(4,7)（点 = W の直線、直線 = W の点の star）を 1 枚の入射表から構成する。点グラフが両側 SRG(400,56,6,8) であること、直線の極大等方性、x^perp が 57 点であることを assert する"
---

## 主張

`q` を奇素数冪、`W(3,q)` の点集合を `Ω`（`|Ω| = (q+1)(q^2+1)`）、等方直線の集合を `L` とする。点グラフ（共線グラフ）は強正則

```
SRG((q+1)(q^2+1), q(q+1), q-1, q+1),  固有値 q(q+1), q-1, -(q+1)
```

である。`m ∈ {0,1,...,q+1}`、`|S| = m(q^2+1)` の点集合 `S`、`u = 1_S`、`w = u - (m/(q+1))·1` とおく。`Pi_{q-1}` を固有値 `q-1` の固有空間への直交射影とすると

```
defect(S) := sum_{L in L} (|S cap L| - m)^2 = 2q · || Pi_{q-1} w ||^2 .
```

`2q = (q-1) - (-(q+1))` は 2 つの非自明固有値の差である。特に

```
S が m-ovoid  <=>  w in E_{-(q+1)}   （最小固有値の固有空間に厳密に入る）。
```

## 論法

`A` を点グラフの隣接行列、`v = |Ω|`、`V = |L| = v` とする。

1. `A 1 = q(q+1) 1`、`u = w + (m/(q+1))1`、`w ⟂ 1` だから

```
2 e(S) = <u, A u> = <w, A w> + (m/(q+1))^2 · q(q+1) · v .
```

2. `w` は `E_{q-1} ⊕ E_{-(q+1)}` に居るので `<w, A w> = (q-1)||w_r||^2 - (q+1)||w_s||^2`、`||w||^2 = |S|(1 - |S|/v)`。よって

```
<w, A w> = -(q+1)||w||^2 + 2q ||w_r||^2 .
```

3. `|S| = m(q^2+1) = m v/(q+1)` を代入すると

```
2 e(S) = -(q+1)|S| + (q+1)|S|^2/v + q(q+1)|S|^2/v + 2q||w_r||^2
       = -(q+1)|S| + (q+1)^2 |S|^2/v + 2q||w_r||^2
       = -m v + m^2 v + 2q||w_r||^2 = m(m-1)v + 2q||w_r||^2 .
```

4. K1713 の恒等式 `defect = 2e(S) - m(m-1)V` と `V = v` から `defect = 2q||w_r||^2`。

## 帰結

* `defect >= 0` は固有値の下限 `-(q+1)` そのもので、混合指数（expander mixing lemma）が与える `e(S) >= k|S|^2/v - (q+1)|S|(v-|S|)/v` の等号条件と一致する。**等号が 3-ovoid の定義と同値**なので、isoperimetric な下界をこれ以上改良する余地はない。非存在を示すには「等号ケースが 0/1 ベクトルで実現しない」ことを、スペクトルより強い情報で言うしかない。
* `q=7, m=3` では `defect(S) = 14 ||Pi_6 w||^2`。K1714 以降の探索が記録した「defect 14 の床」は、`min ||Pi_6 w||^2 = 1` という主張と同じである（値 14 自体は探索の観測で、床の証明ではない）。
* この恒等式は点グラフのスペクトルと直線の本数だけで出るので、**同スペクトルな Q(4,7) でもそのまま成り立つ**。K1746 はその事実を blindness の証明に使う。

## 検算

`spectral.py` が 2 つの独立な模型（`geom.py` の W(3,7) 点グラフ、および同じ入射表から作った Q(4,7) 直線グラフ）で、ランダムな 150 部分集合 5 個ずつについて

```
defect(S) と 14 ||Pi_6 w||^2 の差 < 1e-6
```

を確認する（`output/spectral.json` の `identity_ok = true`）。さらに `lineside_witness.py` は、実際の 3-ovoid（Q 側、150 直線）140 個すべてで `defect = 0` かつ `||w_6||^2 < 1.1e-28` を確認する。数値であることと証明であることを混同しないために、恒等式そのものは上の 4 段で証明し、検算は実装の誤りを捕まえるためだけに使う。

---
