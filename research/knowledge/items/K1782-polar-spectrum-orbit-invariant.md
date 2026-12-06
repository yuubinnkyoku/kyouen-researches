---
id: K1782
title: "極線スペクトル n_j（非等方直線との交点数分布）は群を使わない軌道不変量になる。異なるスペクトルは軌道が異なるので、明示的な m-ovoid のスペクトルから W(3,7) の 2-ovoid が少なくとも 6 軌道・4-ovoid が少なくとも 6 軌道、W(3,5) は m=2 が少なくとも 3 軌道・m=3 が少なくとも 2 軌道あることが従う（恒等式 |S∩L|+|S∩L^⊥|=2m と n_j=n_{2m−j} 自体は K1603 の定理 A と K1579 のもので、本項の増分は不変量としての使用と軌道下界だけ）"
kind: computation
status: computed
topics: [geometry, search-methods, verification]
aliases:
- "the polar-line spectrum of an m-ovoid is a group-free orbit invariant"
- "distinct polar-line spectra imply non-conjugate m-ovoids"
- "W(3,7) has at least 6 orbits of two-ovoids"
- "W(3,7) has at least 6 orbits of four-ovoids"
- "W(3,5) has at least 3 orbits of two-ovoids and at least 2 orbits of three-ovoids"
- "the six observed two-ovoid spectra of W(3,7) have n_0 = 386, 388, 390, 398, 420, 450"
relations:
- type: depends_on
  target: K1579
  note: "恒等式 |S∩L|+|S∩L^⊥|=2m とその系 n_j=n_{2m−j}・j≤2m は K1579（証明）と K1603 の定理 A（優先）のもの。本項はその系を不変量として使うだけで、恒等式の新規性は主張しない。K1579 が報告した q=7 m=2 の n_j=(388,548,578,548,388) は本項の独立模型でも同じ値として再現した。"
- type: related
  target: K1603
  note: "極性対の恒等式の最優先の出典（定理 A）と算術的盲目性の定理 B。本項は恒等式を算術ではなく軌道分離に使う点だけが違う。"
- type: related
  target: K1604
  note: "極線ヒストグラムの 3 次モーメントは 2 次に吸収されるという退化。本項のスペクトルはまさに 2 モーメントでは決まらない量なので、退化が「使える不変量」の余地を作っている。"
- type: related
  target: K1771
  note: "K1771 は 3 つの対合の固定群から q=7 の 2-ovoid が少なくとも 3 軌道あることを示した。本項は群を一切使わない不変量で同じ下界を 6 に強める。両者は独立で、K1771 の族（47040/13104/16464 個）が本項のスペクトル類のどれに入るかは未検査。"
- type: related
  target: K1716
  note: "q=2,3,5 の両側 census（存在のみ）。本項は q=5 で存在に加えて軌道下界（m=2 が 3、m=3 が 2）を与える。"
- type: related
  target: K1710
  note: "q=7 の台帳は「2-ovoid は 1 軌道で 69,148,800」という別 lane の記録を引用していた。K1771 がそれを棄却し、本項は独立に少なくとも 6 軌道あることを示す。"
artifacts:
- path: research/experiments/w3q-polar-pairing-20261207/output/q7_m2.json
  role: data
  note: "q=7 m=2 の 12 witness（2 つの非共役対合で不変）。全 2850 直線で |S∩L|+|S∩L^⊥|=4 の違反 0。スペクトルの n_0 は 386,388,390,398,420,450 の 6 値。"
- path: research/experiments/w3q-polar-pairing-20261207/output/q7_m4.json
  role: data
  note: "q=7 m=4 の 8 witness。違反 0。n_0 は 10,12,17,18,20,30 の 6 値（2m=8=q+1 なので恒等式は上界ではなく相補性 k+k∘ι=8）。"
- path: research/experiments/w3q-polar-pairing-20261207/output/q5.json
  role: data
  note: "q=5 の m=2,3 各 3 witness。806 本の全直線で違反 0。m=2 の n_0 は 88,94,96、m=3 は 16,19。"
- path: research/experiments/w3q-polar-pairing-20261207/invariant_witness.py
  role: solver
  note: "群不変 witness を軌道変数の 0/1 feasibility として HiGHS に解かせ、候補を整数で全直線に対して再検証する。浮動小数点は候補生成のみ。no-good cut で相異なる解を列挙。"
- path: research/experiments/w3q-polar-pairing-20261207/run.py
  role: solver
  note: "q=5 用の焼きなまし（defect=Σ_L(|S∩L|−m)^2、点の交換）。defect 0 のときだけ採用し全直線で検証する。"
- path: research/experiments/w3q-polar-pairing-20261207/pg.py
  role: source
  note: "PG(3,q) の全直線・等方直線・極性 L→L^⊥ の自己完結模型（対合性・等方直線の不動性・非交差を assert）。"
---

## 増分はどこか

**新しくない部分（先に明記する）。** 恒等式

```
|S ∩ L| + |S ∩ L^⊥| = 2m          （L は PG(3,q) の任意の直線）
```

とその系（$n_j = n_{2m-j}$、非等方直線は $2m$ 点を超えない、$m=1$ で ovoid が cap になる、
$m=3$ に残る 2 本のモーメント関係と 55,089 個の非負整数解）は **K1603 の定理 A**（優先）と
**K1579** が既に証明・記録している。本項はそれを再発見したものではなく、**不変量として使う**。

**新しい部分。** $n_j(S) := \#\{L \text{ 非等方} : |S\cap L| = j\}$ は $S$ の点集合だけから決まるので
$G$-不変量である。したがって

```
スペクトルが異なる  =>  軌道が異なる
```

が無条件に成り立つ（共役な集合は共役な直線集合を持つのでインシデンス数が一致する）。
これを明示的な $m$-ovoid に当てると、群の計算を一切せずに軌道下界が出る。

## 結果

| $q$ | $m$ | witness | 全直線での違反 | 観測した $n_0$ | 従う軌道下界 |
|---|---|---|---|---|---|
| 5 | 2 | 3 | 0 / 806 | 88, 94, 96 | 3 |
| 5 | 3 | 3 | 0 / 806 | 16, 19 | 2 |
| 7 | 2 | 12 | 0 / 2850 | 386, 388, 390, 398, 420, 450 | 6 |
| 7 | 4 | 8 | 0 / 2850 | 10, 12, 17, 18, 20, 30 | 6 |

* $q=7$, $m=2$ のスペクトルは 1 パラメータ族 $n_0=n_4=a$, $n_1=n_3=2100-4a$, $n_2=6a-1750$
  （$292\le a\le 525$）をなす。観測値はすべてこの族に入る（例 $a=390 \Rightarrow (390,540,590,540,390)$）。
* $q=7$, $m=4$ は $2m=q+1=8$ なので上界ではなく相補性 $k+k\circ\iota=8$。$n_0$ は 10 から 30 まで動く。
* K1579 が報告した $q=7,m=2$ の $n_j=(388,548,578,548,388)$ は本項の独立模型でも同じ値として
  再現した（同じセルでの独立 reproduction）。本項が上表で追加するのは他の 5 値である。

## 限界

* スペクトルは軌道を**分ける**が融合しない。$n_j$ が一致する 2 つの witness が同一軌道かは
  分からない。主張するのは下界だけ。
* 補集合 $S\leftrightarrow S^c$ は $j\mapsto 2m-j$ で、$n_j$ は対称なので**同じスペクトル**を与える。
  したがって上の軌道下界は補集合対を 1 つとして数えている。
* Q9.1 には触れない。$q=7,m=3$ のスペクトルは $9n_0+4n_1+n_2=2625$ と
  $2(n_0+n_1+n_2)+n_3=2450$ の 2 パラメータ族のままで（K1579 の 55,089 個）、矛盾は出ない。
* 焼きなましは $q=7$ では $m=2$ でも 12 回すべて失敗した（$q=7$ の 2-ovoid は 100 点部分集合全体の
  およそ $10^{-91}$）。$q=7$ の witness は群不変に落として得た。これは探索の失敗であって
  非存在の証拠ではない。
* HiGHS は候補生成にのみ使い、$m$-ovoid 性・恒等式・スペクトルはすべて整数演算で数え直した。
