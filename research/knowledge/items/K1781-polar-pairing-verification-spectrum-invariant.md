---
id: K1781
title: "極線ペア恒等式を明示的 m-ovoid で全数検証した（q=5 の m=2,3、q=7 の m=2,4、延べ 26 個の witness、違反 0）。副産物として非等方直線スペクトル n_k（k=|S∩M|）が群を使わない軌道不変量になる。強制されるのは 2 モーメントだけなので q=7 m=2 のスペクトルは 1 パラメータ族 n_0=n_4=a, n_1=n_3=2100−4a, n_2=6a−1750 (292≤a≤525) をなし、観測値 a=386,388,390,398,420,450 が異なるので 2-ovoid が少なくとも 6 軌道、q=7 m=4 も n_0∈{10,12,17,18,20,30} で少なくとも 6 軌道、q=5 では m=2 が 3 軌道・m=3 が 2 軌道あることが群の計算なしで従う"
kind: computation
status: computed
topics: [geometry, verification, search-methods, provenance]
aliases:
- "the polar-pairing identity was checked on every line of PG(3,q) for 26 explicit m-ovoids at q=5 and q=7 with zero violations"
- "the non-isotropic line spectrum of an m-ovoid is a group-free orbit invariant"
- "W(3,7) has at least 6 orbits of two-ovoids and at least 6 orbits of four-ovoids"
- "W(3,5) has at least 3 orbits of two-ovoids and at least 2 orbits of three-ovoids"
- "the spectrum of a two-ovoid of W(3,q) is a one-parameter family n_0=n_4=a, n_1=n_3=S2-N-4a, n_2=N-2a-2b"
- "plain simulated annealing cannot find two-ovoids of W(3,7): the solutions are ~10^-91 of all 100-subsets"
relations:
- type: depends_on
  target: K1780
  note: "本項が検証する恒等式 |S∩M|+|S∩M^⊥|=2m の正本。本項のスペクトルが k↔2m−k で対称なのは恒等式そのものの内容である（非等方直線上の極性が固定点のない対合だから）。"
- type: related
  target: K1771
  note: "K1771 は 3 つの対合で不変な 2-ovoid 族（47040/13104/16464）から 2-ovoid が少なくとも 3 軌道あることを示した。本項は群を使わない不変量で q=7 の 2-ovoid が少なくとも 6 軌道あることを示す。両者は独立で、本項の方が強い下界を与える。"
- type: related
  target: K1716
  note: "q=2,3,5 の両側 census。本項の q=5 の m=2,3 の witness はその存在と整合し、さらに軌道下界（m=2 が 3、m=3 が 2）を新たに与える。"
- type: related
  target: K1653
  note: "位数 25 の元で不変な 4 個の互いに素な 2-ovoid。本項の 2-ovoid のスペクトルはどれも a=n_0 が異なるので、K1653 の族が本項の witness と同じ軌道かは未検査である。"
- type: related
  target: K1692
  note: "q=7 の直線側 m=3,5 の明示構成（= Q(4,7) の 3-ovoid）。本項は点側の m=2,4 だけを扱う。直線側の 3-ovoid に対して極線ペア恒等式をそのまま使うことはできない（恒等式は点側の構造）。"
artifacts:
- path: research/experiments/w3q-polar-pairing-20261207/output/q5.json
  role: data
  note: "q=5 の m=2,3 各 3 witness。806 本の全直線で違反 0。m=2 のスペクトルは n_0=88,94,96、m=3 は n_0=16,19。"
- path: research/experiments/w3q-polar-pairing-20261207/output/q7_m2.json
  role: data
  note: "q=7 の m=2、2 つの非共役対合（pseudo と outer）で不変な 12 witness。2850 本の全直線で違反 0、非等方直線 2450 本で k≤4=2m が達成される。n_0 は 386,388,390,398,420,450 の 6 値。"
- path: research/experiments/w3q-polar-pairing-20261207/output/q7_m4.json
  role: data
  note: "q=7 の m=4（= (q+1)/2）。8 witness、違反 0。n_0 は 10,12,17,18,20,30 の 6 値。ここでは上界は自明（2m=8=q+1）で、恒等式は相補性 k+k∘ι=8 として現れる。"
- path: research/experiments/w3q-polar-pairing-20261207/invariant_witness.py
  role: solver
  note: "群不変な witness を軌道変数の 0/1  feasibility として HiGHS に解かせ、返った候補を整数で全直線に対して再検証する。浮動小数点は候補生成にのみ使い、証拠には使わない。no-good cut で相異なる解を列挙する。"
- path: research/experiments/w3q-polar-pairing-20261207/run.py
  role: solver
  note: "q=5 用。焼きなまし（点の交換、defect = Σ_L (|S∩L|−m)^2）で m-ovoid を作り、defect 0 のときだけ採用して全直線で検証する。q=7 では同じ焼きなましが 12 回とも失敗した（下の注意）。"
- path: research/experiments/w3q-polar-pairing-20261207/pg.py
  role: source
  note: "PG(3,q) の全直線・等方直線・極性の自己完結模型。"
---

## 何を確認したか

K1780 の恒等式 $|S\cap M| + |S\cap M^\perp| = 2m$ を、明示的に構成した $m$-ovoid について
$PG(3,q)$ の**全直線**で数えた。$m$-ovoid であること自体も全 $W$-直線で検証している。

| $q$ | $m$ | $2m$ | $q+1$ | 領域 | witness | 全直線 | 非等方直線 | 違反 | $n_0$ の観測値 |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 2 | 4 | 6 | 上界 $4<6$（非自明） | 3 | 806 | 650 | 0 | 88, 94, 96 |
| 5 | 3 | 6 | 6 | しきい値（自明） | 3 | 806 | 650 | 0 | 16, 19 |
| 7 | 2 | 4 | 8 | 上界 $4<8$（非自明） | 12 | 2850 | 2450 | 0 | 386, 388, 390, 398, 420, 450 |
| 7 | 4 | 8 | 8 | しきい値（自明） | 8 | 2850 | 2450 | 0 | 10, 12, 17, 18, 20, 30 |

$q=5$ の $m=2$ と $q=7$ の $m=2$ では $2m=4$ が実際に達成される（$|S\cap M|=4$ の非等方直線が
存在する）。したがって K1780 の上界 $|S\cap M|\le 2m$ は一様に改善できない。
$q=5$ の $m=3$ と $q=7$ の $m=4$ は $2m=q+1$ なので上界ではなく相補性 $k+k\circ\iota=q+1$ で、
観測された $k$ は $0$ から $q+1$ まで動く（$q=5,m=3$ で $k=6$、$q=7,m=4$ で $k=8$ が出る）。

## 強制されるモーメントは 2 つだけ

非等方直線の本数と、$n_k$ の最初の 2 モーメントは $m$-ovoid の定義から強制される:

$$N_{\text{noniso}} = q^2(q^2+1),\qquad
\sum_M |S\cap M| = m\,q^2(q^2+1),$$
$$\sum_M \binom{|S\cap M|}{2}
= \binom{m(q^2+1)}{2} - (q+1)(q^2+1)\binom{m}{2}.$$

（1 本目は全直線 $(q^2+1)(q^2+q+1)$ から等方直線 $(q+1)(q^2+1)$ を引く。2 本目は点あたりの
非等方直線が $q^2$ 本。3 本目は $S$ の非共線ペアの数で、共線ペアは等方直線が作る。）

$m=2$ では $n_0=n_4=a$, $n_1=n_3=b$, $n_2=c$ と置くと式が 2 本しかないので 1 パラメータ族になる:

$$b = S_2 - N - 4a,\qquad c = N - 2a - 2b,\qquad
N=q^2(q^2+1),\quad S_2=\binom{2(q^2+1)}{2}-(q+1)(q^2+1).$$

$q=7$ では $b=2100-4a$, $c=6a-1750$ で、$b,c\ge 0$ から $292\le a\le 525$。
観測値 $a=386,388,390,398,420,450$ はすべてこの範囲に入り、上の表の各スペクトルを再現する
（例: $a=390 \Rightarrow b=540, c=590$）。$m=4$（$q=7$）では対称性 $n_k=n_{8-k}$ の下で
自由度が 4 本になり、$n_0$ は 10 から 30 まで動く。

**つまりスペクトルは 2 モーメントでは決まらない。** それでも数値実験では毎回
$k\leftrightarrow 2m-k$ の対称性だけは保たれる。これは恒等式そのものである。

## 副産物: 群を使わない軌道不変量

$n_k$ は $S$ の点集合だけから決まるので、$G$-不変量である。したがって
**スペクトルが異なれば軌道も異なる**。上の表から

* $W(3,5)$: 2-ovoid が少なくとも 3 軌道、3-ovoid が少なくとも 2 軌道。
* $W(3,7)$: 2-ovoid が少なくとも 6 軌道、4-ovoid が少なくとも 6 軌道。

K1771 は 3 つの対合の固定群を使って 2-ovoid が少なくとも 3 軌道あることを示したが、
本項の 6 という下界は群を一切使わない。$W(3,7)$ の 4-ovoid の軌道数は、確認した範囲で
本 repo では初出である
（補集合 $S\leftrightarrow S^c$ は $k\mapsto 8-k$ で、スペクトルは対称なので同じスペクトルを
与える。軌道を分けるのはこの不変量では補集合と同値類までしか見えない）。

## 注意（記録）

* 焼きなまし（点の交換による defect 最小化）は $q=5$ では $m=2,3$ とも 1 秒以内に解を見つけるが、
  $q=7$ では $m=2$ でも 12 回すべて失敗した（各 12 万 step × 6 restart）。$q=7$ の 2-ovoid は
  100 点部分集合全体のおよそ $10^{-91}$ なので、これは探索の失敗であって非存在の証拠ではない。
  $q=7$ の witness は「群不変」に落として軌道変数の 0/1 問題を HiGHS で解き、
  返った候補を整数で再検証する方法で得た。
* HiGHS は浮動小数点なので候補生成にしか使っていない。$m$-ovoid であること、恒等式、スペクトルは
  すべて Python の整数演算（bitmask と `bin(...).count("1")`）で数え直している。
* スペクトルが**一致する** 2 つの witness が同一軌道かは分からない（不変量は軌道を分けるが
  融合はしない）。下界だけを主張する。
