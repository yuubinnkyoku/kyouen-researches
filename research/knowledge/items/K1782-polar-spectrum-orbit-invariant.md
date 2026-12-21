---
id: K1782
title: "q=7 の 4-ovoid は 2 つの 2-ovoid の合併とは限らない: 明示的な 8 個はいずれも分割を持たず（厳密探索＋独立 MILP の一致、対照は合格）、既知の 6 個（K1518）は合併なので別の軌道である。スペクトル分離（方法の先行は K1604）と合わせて W(3,7) の 4-ovoid は少なくとも 9 軌道、2-ovoid は少なくとも 6 軌道ある。恒等式は K1603/K1579 のもので本項の増分は数値と分割不能性だけ"
kind: computation
status: computed
topics: [geometry, search-methods, verification]
aliases:
- "the n_j spectrum separates m-ovoid orbits (method from K1604)"
- "distinct polar-line spectra imply non-conjugate m-ovoids"
- "W(3,7) has at least 6 orbits of two-ovoids"
- "W(3,7) has at least 6 orbits of four-ovoids and at least 9 in total"
- "not every four-ovoid of W(3,7) is a union of two disjoint two-ovoids"
- "the eight explicit four-ovoids have no exact-2 splitting, verified exhaustively with a passing control"
- "W(3,5) has at least 3 orbits of two-ovoids and at least 2 orbits of three-ovoids"
- "the six observed two-ovoid spectra of W(3,7) have n_0 = 386, 388, 390, 398, 420, 450"
relations:
- type: depends_on
  target: K1579
  note: "恒等式 |S∩L|+|S∩L^⊥|=2m とその系 n_j=n_{2m−j}・j≤2m は K1579（証明）と K1603 の定理 A（優先）のもの。本項はその系を不変量として使うだけで、恒等式の新規性は主張しない。K1579 が報告した q=7 m=2 の n_j=(388,548,578,548,388) は本項の独立模型でも同じ値として再現した。"
- type: related
  target: K1603
  note: "極性対の恒等式の最優先の出典（定理 A）と算術的盲目性の定理 B。本項は恒等式を算術ではなく軌道分離に使う点だけが違う。"
- type: depends_on
  target: K1604
  note: "**方法の先行**。K1604 は n_j が Sp(4,q)-不変であることを使い、W(3,5) の 3-ovoid 380 個で 54 通りの n_j プロファイル（= ≥54 軌道）を報告し、W(3,7) の 2 つの 2-ovoid と 3 つの 4-ovoid を 4 次モーメント K₄ で分けている。本項はこの方法を q=7 のより多くの witness に適用して軌道下界を上げるだけで、方法の新規性は主張しない。K1604 の 4 次モーメントは本項の n_j から決まる量である。"
- type: related
  target: K1518
  note: "K1518 §5 は既知の 6 個の 4-ovoid がちょうど 3 個の Sp(4,7)-軌道を占めると記録している。本項は q=7 の 4-ovoid が少なくとも 6 軌道あることを示すので、この 3 という値を強める（既知の 6 個の外側に別の軌道がある）。"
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
- path: research/experiments/w3q-polar-pairing-20261207/splitting.py
  role: verifier
  note: "4-ovoid S が 2 つの 2-ovoid の合併か（= T⊆S で全 W 直線にちょうど 2 点）を厳密 DFS で決める。対照（互いに素な 2-ovoid 2 個の合併）では分割を見つけ、8 個の 4-ovoid では全数探索で分割なし。 propagation のバグ（点を in にしたとき現行直線だけ更新）を対照が検出して修正した。"
- path: research/experiments/w3q-polar-pairing-20261207/splitting_milp.py
  role: verifier
  note: "同じ決定問題を HiGHS で解く独立実装。対照は status 0（実行可能）、8 個はすべて status 2（実行不可能）。浮動小数点なので証拠扱い、判定は厳密 DFS 側。"
- path: research/experiments/w3q-polar-pairing-20261207/output/q7_m4_splitting.json
  role: data
  note: "厳密 DFS の結果: split=0, non_split=8。"
- path: research/experiments/w3q-polar-pairing-20261207/output/q7_m4_splitting_milp.json
  role: data
  note: "MILP の交差検査: control_status=0、8 個すべて status=2。"
- path: research/experiments/w3q-polar-pairing-20261207/pg.py
  role: source
  note: "PG(3,q) の全直線・等方直線・極性 L→L^⊥ の自己完結模型（対合性・等方直線の不動性・非交差を assert）。"
---


## 先行（新規性の所在）

本項の内容は 3 つの既存項目の上に乗っている。**どれも本項の発見ではない。**

| 事実 | 所有者 |
|---|---|
| 恒等式 `|S∩L| + |S∩L^⊥| = 2m`、系 `n_j = n_{2m-j}`、`j ≤ 2m`、`m=1` の cap 較正、`m=3` に残る 2 本のモーメント関係 | **K1603 の定理 A**（優先）と **K1579**（証明・系） |
| `n_j` が群不変量で、スペクトルが異なれば軌道が異なること（軌道分離への使用） | **K1604**（`W(3,5)` の 3-ovoid で 54 通り = ≥54 軌道、`W(3,7)` の 2-ovoid 2 個・4-ovoid 3 個を `K₄` で分離） |
| `W(3,7)` の 2-ovoid が 1 軌道でないこと（≥3） | **K1771** |
| `W(3,7)` の既知の 6 個の 4-ovoid がちょうど 3 軌道を占めること | **K1518 §5** |

**本項の増分は数値だけ**である。すなわち、より多くの明示的 witness について `n_j` を計算し、
`W(3,7)` の 2-ovoid と 4-ovoid の軌道下界をそれぞれ 3 から **6** に上げる。
$q=5$ の 3-ovoid については K1604 の ≥54 の方が強いので、本項は主張を足さない。

## なぜ「スペクトルが違えば軌道が違う」のか

$n_j(S) := \#\{L 	ext{ 非等方} : |S\cap L| = j\}$ は $S$ の点集合だけから決まる。共役 $S^g$ の
非等方直線とのインシデンス数は $S$ のそれと一致するので、$n_j$ は $G$-不変量である。したがって
$n_j(S) 
e n_j(S')$ なら $S$ と $S'$ は共役でない。K1604 が使ったのと同じ論法で、
本項はそれを数多くの witness に適用しただけである。

## 結果（本項が追加する数値）

| $q$ | $m$ | witness | 全直線での違反 | 観測した $n_0$ | 本項の下界 | 先行 |
|---|---|---|---|---|---|---|
| 7 | 2 | 12 | 0 / 2850 | 386, 388, 390, 398, 420, 450 | **6** | K1771 が 3、K1604 が 2 個を分離 |
| 7 | 4 | 8 | 0 / 2850 | 10, 12, 17, 18, 20, 30 | **6**（+既知 3 = 9） | K1518 が 3、K1604 が 3 個を分離。8 個とも分割不能 |
| 5 | 2 | 3 | 0 / 806 | 88, 94, 96 | 3 | 確認した範囲で先行なし |
| 5 | 3 | 3 | 0 / 806 | 16, 19 | （2） | K1604 が ≥54 で本項は足さない |

* $q=7$, $m=2$ のスペクトルは 1 パラメータ族 $n_0=n_4=a$, $n_1=n_3=2100-4a$, $n_2=6a-1750$
  （$292\le a\le 525$）をなす。観測値はすべてこの族に入る
  （例 $a=390 \Rightarrow (390,540,590,540,390)$）。
* $q=7$, $m=4$ は $2m=q+1=8$ なので上界ではなく相補性 $k+k\circ\iota=8$。$n_0$ は 10 から 30 まで動く。
* K1579 が報告した $q=7,m=2$ の $n_j=(388,548,578,548,388)$ は本項の独立模型でも同じ値として
  再現した（独立 reproduction）。本項が上の表で追加するのは他の 5 値である。

## 4-ovoid は 2 つの 2-ovoid の合併とは限らない（本項の主結果）

$S$ を 4-ovoid（$|S|=200$、全 $W$ 直線に 4 点）とする。$S$ が互いに素な 2-ovoid 2 個の合併であるとは、
$T\subset S$ で全 $W$ 直線にちょうど 2 点を持つものが存在することである（すると $S\setminus T$ も
2-ovoid になり、$|T|=100$ は自動）。これは exact-2 cover なので厳密 DFS で決まる。

* **対照**: 互いに素な 2-ovoid 2 個の合併（本項の witness から構成、4-ovoid であることも検証）は
  分割を持ち、DFS が実際に $T$ を見つけて $T$ と $S\setminus T$ の両方が 2-ovoid であることを確認した。
* **8 個の 4-ovoid witness はすべて分割を持たない**（各 0.5〜1.3 秒で全数探索が閉じる）。
  独立な MILP 実装も同じ判定（対照 status 0、8 個すべて status 2）を与えた。

K1518 §5 は「既知の 6 個の 4-ovoid は 4 個の 2-ovoid の合併で、ちょうど 3 軌道を占める」と
記録している。分割可能性は群不変量（$S=T\sqcup T'$ なら $gS=gT\sqcup gT'$）なので、
分割を持たない上の 8 個は**既知の 3 軌道の外側**にある。さらに 8 個のスペクトルは 6 通りに分かれる
ので、4-ovoid は少なくとも $3+6=9$ 軌道、しかも「合併型」と「非合併型」という 2 種類が存在する。


## 限界

* スペクトルは軌道を**分ける**が融合しない。$n_j$ が一致する 2 つの witness が同一軌道かは
  分からない。主張するのは下界だけ。
* 補集合 $S\leftrightarrow S^c$ は $j\mapsto 2m-j$ で、$n_j$ は対称なので**同じスペクトル**を与える
  （K1604 も 380/380 で検証している）。したがって上の軌道下界は補集合対を 1 つとして数えている。
* Q9.1 には触れない。$q=7,m=3$ のスペクトルは $9n_0+4n_1+n_2=2625$ と
  $2(n_0+n_1+n_2)+n_3=2450$ の 2 パラメータ族のままで（K1579 の 55,089 個）、矛盾は出ない。
* 焼きなましは $q=7$ では $m=2$ でも 12 回すべて失敗した（$q=7$ の 2-ovoid は 100 点部分集合全体の
  およそ $10^{-91}$）。$q=7$ の witness は群不変に落として得た。これは探索の失敗であって
  非存在の証拠ではない。
* HiGHS は候補生成にのみ使い、$m$-ovoid 性・恒等式・スペクトルはすべて整数演算で数え直した。
