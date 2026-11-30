---
id: K1472
title: "定値交差スペクトル（CIS）— 2-設計は天井に届かない：中間の天井達成は 2-設計でない盤に限る"
kind: proposition
status: computed
topics: [geometry, statistics, maximum-safe, certificates]
aliases:
- constant-intersection spectrum of a board
- 2-designs have trivial constant-intersection spectrum
- ceiling attainment requires leaving the 2-design class
relations:
- type: depends_on
  target: K1470
  note: GQ の天井補題（|S| <= s·b/r、等号は全ブロックがちょうど s 点）
- type: related
  target: K1471
  note: W(3,3) の t=2（432 個のヘミシステム）は CIS の非自明な要素
- type: related
  target: K1365
  note: t = k−1 の定値交差はブロッキング集合の言語でも書ける
- type: related
  target: K1466
  note: 一様盤のブロッキング数表と同じ「天井」の枠組み
artifacts:
- path: research/experiments/cis-constant-intersection-20261201/independent_lit/LIT.md
  role: source
  note: m-ovoid・hemisystem・spectral problem の文献整理（Bamberg–Law–Penttila 2009、CCE-M 2008）
- path: research/experiments/cis-constant-intersection-20261201/independent_gq/result.json
  role: certificate
  note: doily・W(3,3)・W(3,5) の rank と余階数（10/25/91、5/15/65）
- path: research/experiments/cis-constant-intersection-20261201/independent_misc/result.json
  role: certificate
  note: M(3)・M(5)・3x3 rook・2x2x2 cube・AG(3,2)・AG(4,2) の CIS と rank
- path: research/experiments/cis-constant-intersection-20261201/scripts/cis_small_boards.py
  role: solver
  note: 小盤 7 種の定値交差集合の完全列挙（単位伝播つき DFS）
- path: research/experiments/cis-constant-intersection-20261201/output/cis_small_boards.json
  role: data
  note: 各盤の t ごとの解数とスペクトル
- path: research/experiments/cis-constant-intersection-20261201/scripts/cis_ranks.py
  role: solver
  note: 接続行列の有理階数と doily・W(3,3)・rook 盤のスペクトル
- path: research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json
  role: data
  note: 階数・余階数・スペクトル・解数の表
- path: research/experiments/w35-2ovoid-20261201/independent_w34/result.json
  role: certificate
  note: W(3,4) の完全な CIS（1, 120, 28,800, 28,800, 120, 1）と rank 51・余階数 34
- path: research/experiments/w35-2ovoid-20261201/independent_w37/result.json
  role: certificate
  note: W(3,7) の 4-ovoid（200 点、全 400 直線ちょうど 4 点）の構成と検証、rank 225・余階数 175
- path: research/experiments/cis-constant-intersection-20261201/independent_theory/THEORY.md
  role: verifier
  note: 3 つの証明（判定条件・設計障害・GQ の余階数）と 7 盤の数値照合（不一致 0）
- path: research/experiments/cis-constant-intersection-20261201/independent_w24/result.json
  role: certificate
  note: W_24 の rank 24（フルランク）と、モーメントによる t=1..7 の排除
- path: research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json
  role: certificate
  note: W_22 と W_23 の自明スペクトル（A^T A の正定値性による）
- path: research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json
  role: certificate
  note: W_11（4-(11,5,1)）・W_12（S(5,6,12)）・AG(3,2)・AG(4,2) の自明スペクトル
scope: 一様な（全ブロックが同じサイズ k の）Kyouen 盤に対する定値交差スペクトル CIS = {t 存在する S が全ブロックとちょうど t 点で交わる} の定義、天井達成との同値、2-設計の障害定理、および 19 盤での計算。
evidence: 一様盤では t·b = Σ_B |S ∩ B| = r|S| なので定値交差集合は |S| = t·b/r を満たし、天井 s·b/r の達成は全ブロックがちょうど s 点を含むことを要求する。よって天井達成 ⟺ s ∈ CIS。接続行列 A について A·1 = k·1 なので x = (t/k)·1 は常に A x = t·1 の有理数解であり、rank(A) = v なら t = 0, k 以外に 0/1 解はない。2-設計では A^T A = (r−λ)I + λJ が λ < r のとき正定値なので rank(A) = v が従い、CIS = {0, k}。実際 PG(2,2)/(2,3)、AG(2,2)/(2,3)、AG(3,2)、AG(4,2)、W_11、W_12、W_22、W_23、W_24 の 11 盤と M(3)・M(5) が CIS = {0, k}（計 13 盤、すべて 2-設計）。2-設計でない doily（余階数 5）・W(3,3)（15）・3x3 rook（4）・2x2x2 cube（1）が非自明で、W(3,7) は rank 225・余階数 175 で m=4 を構成済み。W(3,3) の余階数 15 は共線グラフの固有値 −4 の重複度に一致する。
---

# 定値交差スペクトル（CIS）

## 定義

一様な盤（`v` 点、全ブロックが同じサイズ `k`、各点が `r` 本のブロック上）に対し

```
CIS(盤) = { t : 全ブロックとちょうど t 点で交わる点集合 S が存在する }
```

を**定値交差スペクトル**と呼ぶ。`t = 0` は空集合、`t = k` は全点集合が実現するので
常に `{0, k} ⊆ CIS`。問題は中間の `t` が入るかどうかである。

## 天井達成との同値

`S` が全ブロックとちょうど `t` 点で交わるとき `t·b = Σ_B |S ∩ B| = r·|S|` なので
`|S| = t·b/r`。一方 Kyouen の天井補題（K1470）は `|S| <= s·b/r` で、等号は
**全ブロックがちょうど `s` 点を含む**場合に限る。したがって

```
K(s) = s·b/r が達成される  ⟺  s ∈ CIS(盤)
```

CIS は「どの s でラダーが天井に届くか」を完全に支配する不変量である。

## 主定理（2-設計の障害）

盤が 2-設計 `2-(v, k, λ)`（各 2 点がちょうど `λ` 本のブロックに含まれる）で
`λ < r` なら、接続行列について

```
A^T A = (r − λ) I + λ J
```

が成り立つ（`J` は全 1 行列）。右辺は固有値 `r − λ > 0` と `r − λ + λv = rk > 0` を持つ
正定値行列なので `rank(A) = v`。すると `A x = t·1` の解は一意で `x = (t/k)·1`、
これは `t = 0, k` でしか 0/1 にならない。よって

**系: 2-設計（λ < r）の CIS は常に `{0, k}`。中間の天井は決して達成されない。**

とくに Steiner 系 `S(t,k,v)`（`t >= 2`）、射影平面、アフィン平面、Witt 設計、
反転平面、AG(3,2)/AG(4,2) の 4 点ブロック盤はすべてこの範疇に入る。

**したがって、中間の天井が達成されるのは 2-設計でない盤に限る。**
`λ` が一定でない構造（共線対だけが 1 本のブロックに含まれる一般四角形など）だけが
接続行列を特異にし、核の中に 0/1 ベクトルを持ちうる。

## モーメントによる別証明

2-設計では設計の強度 `j` まで

```
λ_j · C(|S|, j) = b · C(t, j)
```

が必要（`λ_j` は `j` 点集合を含むブロック数）。射影平面は `q+1 | t` から、
アフィン平面は 2 点モーメントから `t = q` が出る。W_24 では
`j=2` が `66t = 528`、`j=3` が `32t² − 285t + 232 = 0` を与え、解は `t = 0, 8` のみ。
W_22 では `j=1` が t=1,2,4,5 を落とし、`t=3` を落とすには `j=2` が要る
（`77·C(3,2) = 231 ≠ 5·C(11,2) = 275`）。

## 19 盤の実測

| 盤 | v | b | k | 2-設計 | rank A | 余階数 | CIS | 解数 |
|---|---:|---:|---:|---|---:|---:|---|---|
| PG(2,2) | 7 | 7 | 3 | yes | 7 | 0 | {0,3} | 1, 1 |
| PG(2,3) | 13 | 13 | 4 | yes | 13 | 0 | {0,4} | 1, 1 |
| AG(2,2) | 4 | 6 | 2 | yes | 4 | 0 | {0,2} | 1, 1 |
| AG(2,3) | 9 | 12 | 3 | yes | 9 | 0 | {0,3} | 1, 1 |
| AG(3,2) 4 点 | 8 | 14 | 4 | yes | 8 | 0 | {0,4} | 1, 1 |
| AG(4,2) 4 点 | 16 | 140 | 4 | yes | 16 | 0 | {0,4} | 1, 1 |
| W_11 = 4-(11,5,1) | 11 | 66 | 5 | yes | 11 | 0 | {0,5} | 1, 1 |
| W_12 = S(5,6,12) | 12 | 132 | 6 | yes | 12 | 0 | {0,6} | 1, 1 |
| W_22 = S(3,6,22) | 22 | 77 | 6 | yes | 22 | 0 | {0,6} | 1, 1 |
| W_23 = S(4,7,23) | 23 | 253 | 7 | yes | 23 | 0 | {0,7} | 1, 1 |
| W_24 = S(5,8,24) | 24 | 759 | 8 | yes | 24 | 0 | {0,8} | 1, 1 |
| M(3) 反転平面 | 10 | 30 | 4 | yes | 10 | 0 | {0,4} | 1, 1 |
| M(5) 反転平面 | 26 | 130 | 6 | yes | 26 | 0 | {0,6} | 1, 1 |
| doily GQ(2,2) | 15 | 15 | 3 | no | 10 | **5** | {0,1,2,3} | 1, 6, 6, 1 |
| W(3,3) | 40 | 40 | 4 | no | 25 | **15** | {0,2,4} | 1, 432, 1 |
| 3x3 rook | 9 | 6 | 3 | no | 5 | **4** | {0,1,2,3} | 1, 6, 6, 1 |
| 2x2x2 cube（12 面相平面） | 8 | 12 | 4 | no | 7 | **1** | {0,2,4} | 1, 2, 1 |
| W(3,4) | 85 | 85 | 5 | no | 51 | **34** | {0,1,2,3,4,5} | 1, 120, 28,800, 28,800, 120, 1 |
| W(3,7)（部分） | 400 | 400 | 8 | no | 225 | **175** | ⊇ {0,2,4,6,8} | m=2,4 を構成 |

- **CIS が自明な 13 盤はすべて 2-設計。非自明な 6 盤（doily・W(3,3)・W(3,4)・3x3 rook・cube・W(3,7)）はすべて 2-設計でない**（W(3,5) は CIS 既知だが rank/余階数の行を持たないため表には載せず本文で扱う）。
  定理の予言と完全に一致する。
- 立方体盤（面と対角面の 12 枚）の t=2 はちょうど 2 個で、**立方体に内接する 2 個の正四面体**である。
  AG(3,2) の 14 枚（アフィン平面）に増やすと rank が 7 から 8 に上がり、この 2 個が消えて CIS = {0,4} になる。
- 非自明側でも全 t が入るとは限らない（W(3,3) は t=1 と t=3 が落ちる）。
  核が大きいだけでは足りず、各コセット `(t/k)·1 + ker(A)` に 0/1 ベクトルが要る。

- **既知の範囲では `q` の偶奇が CIS の形を支配する**（`q=7` の `m=3,5` は未決なので一般則ではない）: `W(3,2)`（doily）では `{0,1,2,3}`、
  `W(3,4)` では `{0,1,2,3,4,5}` と**全区間を尽くし**（`q` 偶数）、
  `W(3,3)` は `{0,2,4}`、`W(3,5)` は `{0,2,3,4,6}` で **`m=1` と `m=q` を欠く**（`q` 奇数）。
  これは「奇 `q` に ovoid（`m=1`）が無い／偶数 `q` にはすべての `m` がある」という
  古典的事実の計算的確認で、`W(3,4)` では**個数まで完全**に決まった
  （`1, 120, 28,800, 28,800, 120, 1`、`m ↔ 5−m` 対称）。

## GQ の場合: 余階数 = 固有値の重複度

`GQ(q,q)` は 2-設計でない（共線対は 1 本、非共線対は 0 本）。さらに
`A^T A = A_coll + (q+1)I` なので

```
余階数(A) = 共線グラフの固有値 −(q+1) の重複度
```

が成り立ち、閉じた形は `rank(A) = 1 + q(q+1)²/2`、`余階数 = q(q²+1)/2`。
実測は doily（srg(15,6,1,3)、固有値 6, 1⁹, (−3)⁵）で 5、
W(3,3)（srg(40,12,2,4)、固有値 12, 2²⁴, (−4)¹⁵）で 15 となり、実測の余階数と一致。
**W(3,3) の 15 次元核が 432 個のヘミシステムを運んでいる。**

## 限界

- 非自明 CIS の判定は、核 `ker(A)` の各コセットに 0/1 ベクトルがあるかどうかで、
  一般的な判定法は与えていない（本項は 18 盤を確定させ、W(3,7) は部分的な値のみ与えた）。
- W(3,5) は CIS = {0,2,3,4,6}（t=1,5 が空）。偶数 m は Bamberg–Law–Penttila 2009 の定理 5.1（m=2）と系 5.2（すべての偶数 m）、m=3 は CCE-M 2008 の hemisystem による。K1473 に明示証明書。
- W(3,7) は m=4（200 点）と m=2（100 点）を構成済み。定理 5.1 と系 5.2 により偶数 m（2,4,6）は存在するので CIS ⊇ {0,2,4,6,8}、未決は m=3,5 のみ。
  構成法は `z = 2x−1` による ±1 化で、条件が「175 次元の (−8) 固有空間の ±1 ベクトル」になり、
  ペナルティ `Σ_L (Σ z_p + 8−2m)²` の最小化（m=4 では最大カット相当）として解ける。
  非自明側でも「核の各コセットに 0/1 ベクトルがあるか」の一般的判定法は未解決。
- 2-設計の障害定理は `λ < r` を仮定する（自明な設計では `λ = r` で CIS は `{0,k}` のまま）。
