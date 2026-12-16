---
id: K2519
title: "cap 多項式 Z(x)=Σ N_k x^k は完全なスペクトルを持つ 5 盤すべてで係数列が狭義 log-concave（最小比 15/8・6125/3072・45/32・20/13・20/9 で 1 より大）だが real-rooted なのは GQ(2,4) だけ — 実根数は W(3,2) 3/5・W(3,3) 5/7・H(3,4) 5/9・Q(4,3) 6/10・GQ(2,4) 6/6。点グラフは claw-free でないので Chudnovsky–Seymour は使えず、双対対で実根数が違う（5 対 6）ので real-rooted は双対不変でもない。Z(−1) から公表 Euler 標数 11・−86・365・283・27 が出る"
kind: computation
status: computed
topics: [geometry, statistics]
aliases:
- the cap polynomial of a generalized quadrangle is log-concave but not real-rooted
- independence polynomial of the point graph of a GQ: log-concavity without real roots
- real root counts of the cap polynomials by exact Sturm chains
- the point graph of a GQ is not claw-free, so Chudnovsky-Seymour does not apply
- cap 多項式の log-concavity と実根
- 実根数は 3,5,5,6,6
- GQ(2,4) の cap 多項式は Q 上既約な 6 次で、根は 6 個すべて実かつ負
relations:
- type: depends_on
  target: K2517
  note: "多項式の係数は cap 数そのもの。K2517 が k ≤ 3 の係数を q の式で与えるので、q を上げれば係数の先頭 4 個は式から出る。本項は係数全体の性質（正値性）を問う"
- type: related
  target: K2111
  note: "χ(Δ) = 1 − Z(−1) なので、本項の Z は K2111 の整ホモロジーの次数別階数をまとめたもの。本項はその 5 盤での一致を確かめるだけで、ホモロジーについては何も主張しない"
- type: related
  target: K2513
  note: "K2513 の層別国勢は Z の係数を span で分解したもの。本項の係数はその和"
artifacts:
- path: research/experiments/w3q-cap-layers-20261216/layers.py
  role: solver
  note: "整数係数多項式の厳密除算、Sturm 列、符号変化数、log-concavity 比。Frac による厳密有理数で、浮動小数を使わない"
- path: research/experiments/w3q-cap-layers-20261216/run.py
  role: solver
  note: "完全なスペクトルを持つ 5 盤の Z を作り、log-concavity と実根数を記録し、χ = 1 − Z(−1) を公表値と突き合わせる。106 ゲート"
- path: research/experiments/w3q-cap-layers-20261216/output/layers.json
  role: data
  note: "positivity 節と euler 節。digest d7fe5e66baf184c61020489c754dbb9be9b0a4df4e499edcaa319a31be886acb"
- path: research/experiments/w3q-cap-layers-20261216/test_layers.py
  role: verifier
  note: "Sturm 列を根が手で分かる多項式（x²−2 で 2、x²+1 で 0、(x+1)(x+2)(x+3) で 3、x³ で 1）で較正し、doily の多項式が real-rooted でないことと log-concave であることを同時に検査する"
scope: "完全なスペクトルを持つ 5 盤の cap 多項式（W(3,2)・W(3,3)・H(3,4)・Q(4,3)・GQ(2,4)=H(3,4) の直線側）。W(3,4) は層が不完全（q=4 は偶数で ovoid があり Z の次数は 17）なので除外。実根数は相異なる実根の個数（Sturm の符号変化）。"
evidence: "係数はすべて形式から作った盤の全数え上げで、公表値との一致はゲートにしてある（Q(4,3) の 10 層、GQ(2,4) の 6 層、H(3,4) の 9 層、W(3,2)・W(3,3) の全層）。log-concavity: 最小比は W(3,2) 15/8、W(3,3) 6125/3072、H(3,4) 45/32、Q(4,3) 20/13、GQ(2,4) 20/9 でいずれも 1 より大きい。実根数（Sturm、厳密有理数）: W(3,2) 3/5、W(3,3) 5/7、H(3,4) 5/9、Q(4,3) 6/10、GQ(2,4) 6/6。よって real-rooted なのは GQ(2,4) だけ。χ の照合: 1 − Z(−1) が 11・−86・365・283・27 で公表 Euler 標数と一致（Z(−1) は −10・87・−364・−282・−26）。較正: Sturm 実装を根が既知の 4 多項式で検査、変異体 sturm-always-returns-degree を kill。点グラフが claw-free でないこと: 1 点を通る 3 本の直線から 1 点ずつ取ると、その 3 点は互いに非共線で claw になる。したがって Chudnovsky–Seymour の claw-free に対する log-concavity は適用できない。"
---

## 主張

`Z(x) = Σ_k N_k x^k`（`N_0 = 1`）を cap 多項式とする。完全なスペクトルを持つ 5 盤で

| 盤 | 次数 | log-concave | 最小比 | 実根数 | real-rooted |
|:--|--:|:--|--:|--:|:--|
| `W(3,2)`（doily） | 5 | はい | 15/8 | 3 | いいえ |
| `W(3,3)` | 7 | はい | 6125/3072 | 5 | いいえ |
| `H(3,4)` | 9 | はい | 45/32 | 5 | いいえ |
| `Q(4,3)` | 10 | はい | 20/13 | 6 | いいえ |
| `GQ(2,4)`（`H(3,4)` の直線側） | 6 | はい | 20/9 | 6 | **はい** |

比は `N_k² / (N_{k−1} N_{k+1})` の最小値、実根数は相異なる実根の個数（Sturm の符号変化
による厳密計算）。

## なぜ自明でないか

点グラフは claw-free でない。1 点 `p` を通る相異なる 3 本の直線から 1 点ずつ取ると、
その 3 点は互いに共線でなく、しかも 3 点とも `p` に隣接するので claw になる。したがって
claw-free グラフの独立多項式が log-concave だという Chudnovsky–Seymour の定理は
適用できない。log-concavity はここでは定理の帰結ではなく観測である。

一方 real-rooted は成り立たない。`W(3,2)` の多項式は 5 次で実根が 3 個しかない。
「4 盤とも real-rooted」という検討案はこの計算で否定された。

## 副産物: Euler 標数

`χ(Δ) = 1 − Z(−1)` なので、多項式は公表 Euler 標数を運んでいる。

| 盤 | `Z(−1)` | `χ` | 公表値 |
|:--|--:|--:|--:|
| `W(3,2)` | −10 | 11 | 11 |
| `W(3,3)` | 87 | −86 | −86 |
| `H(3,4)` | −364 | 365 | 365 |
| `Q(4,3)` | −282 | 283 | 283 |
| `GQ(2,4)` | −26 | 27 | 27 |

5 盤すべてで一致する。これは `Z` の係数が `K2111` の整ホモロジーの階数をまとめたもの
であることの確認で、ホモロジー自体の主張ではない。

## 双対対で違う

`W(3,3)` と `Q(4,3)`、`H(3,4)` と `GQ(2,4)` はそれぞれ双対な GQ である。実根数は前者で
5 対 6、後者で 5 対 6 で、しかも `GQ(2,4)` だけが real-rooted である。したがって
real-rooted は双対で保たれない。log-concavity は 4 盤とも成り立つので、こちらは双対を
跨いでいる。

## 増補（丸 124）: GQ(2,4) の多項式は Q 上既約

`Z(x) = 1 + 27x + 216x² + 720x³ + 1080x⁴ + 648x⁵ + 72x⁶` は **Q 上既約**である
（sympy の `factor_list` で因子 1 個、加えて mod 7・11・17・29・31・37 での既約性でも確認）。
real-rooted な唯一の盤の多項式が線形因子にも分解しないので、real-rooted を「有理根が
ある」ことで説明する道は無い。monic 形は `x⁶ + 9x⁵ + 15x⁴ + 10x³ + 3x² + (3/8)x + 1/72`。

根は 6 個すべて実で負:

| # | 根 |
| --- | --- |
| 1 | −7.07010605793 |
| 2 | −0.659700293884 |
| 3 | −0.617077595241 |
| 4 | −0.393181709258 |
| 5 | −0.197924163256 |
| 6 | −0.0620101804346 |

12 桁で、各根は厳密な有理分離区間つき。Vieta の検査は `Σroot = −9 = −c₅/c₆`、
`Πroot = 1/72 = c₀/c₆`、`Σ1/root = −27 = −c₁/c₀`。log-concave は狭義で、失敗する
index も tight な index も無い（比 `c_{k+1}/c_k = 27, 8, 10/3, 3/2, 3/5, 1/9` が単調減少）。

独立実装で再現した: グラフを 2 経路（`H(3,4)` の双対と `F_25` 上の Fermat 三次の直線）で
作り、各経路で 3 種類の数え上げ（bitset DFS・総当たり・延長恒等式
`k·c_k = Σ` 延長数）が同じ係数列を与えた。`c₂ = 216 = C(27,2) − 135` も一致。
丸 124 の 2 つ目の構成（`F_4` 上の Fermat 三次）は K2520 が持つ。

なお独立実装は `W(3,3)` の 8・9・10 層が 0（`α = 7`）であること、`Q(4,3)` の
36 個の 10-cap が ovoid であること（奇数 `q` の `W(3,q)` に ovoid が無いという Thas の定理と
整合）も確かめた。本項の 5 盤の実根数の表とは独立な確認である。

## 限界

- log-concavity も real-rooted も証明ではない。5 盤の厳密計算である。
- 次数が「公表リストの長さ」で決まらないことは `N_{deg+1} = 0` を数えて担保した
  （`W(3,3)` の 8・9・10 層、`GQ(2,4)` の 7..9 層がすべて 0）。
- `W(3,4)`（85 点）は除外した。`q = 4` は偶数なので ovoid が存在し、`Z` の次数は 17 に
  なるが、分かっている係数は 5 個だけである。5 項の prefix は log-concave（比 2.66・2.0・
  1.79・1.69）だが、それは切り詰めた多項式の性質で `Z` の性質ではない（査読の指摘で
  「6 盤」を「5 盤」に訂正した）。
- `W(3,5)`・`W(3,7)` は最大 cap がそれぞれ 18 とそれ以上で、全層の数え上げは現実的でない。
- 実根数は相異なる実根の個数で、重複度は見ていない。
- 「log-concavity が成り立つ理由」は未解明。claw-free 以外の一般定理があるかは
  本項では判定していない。
