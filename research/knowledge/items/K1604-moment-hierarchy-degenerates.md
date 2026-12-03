---
id: K1604
title: "n_j のモーメント階層は 3 次で退化する — W(3,5) の 3-ovoid は 54 通りの n_j を持ち、剛性は 4 次で初めて現れる"
kind: proposition
status: computed
topics: [geometry, maximum-safe, statistics]
aliases:
- moment hierarchy of the non-isotropic line profile degenerates at order 3
- n_j is not a rigid invariant of m-ovoids
- 54 profiles among the 3-ovoids of W(3,5)
relations:
- type: extends
  target: K1520
  note: 極性対の恒等式（1 次）と算術的盲目性（定理 B）を 3 次まで拡張する
- type: related
  target: K1516
  note: ghost 定理。モーメントでは ghost を排除できない
- type: related
  target: K1476
  note: W(3,5) の 3-ovoid 605,800,000 個
artifacts:
- path: research/experiments/w37-k53-20261202/independent_polar2/PROOF6.md
  role: proof
  note: 定理 C（2 次盲目性）・D（3 次モーメントの閉じた形）・E（階層の退化）・F（4 次は集合依存）・G（局所平方和）
- path: research/experiments/w37-k53-20261202/independent_nj_q5/SUMMARY.md
  role: data
  note: 380 個の 3-ovoid で 54 通りの n_j、2 次元格子、Sp-不変性、補集合の盲目性
- path: research/experiments/w37-k53-20261202/independent_nj_q5/nj_q5_results.json
  role: certificate
  note: 590 サンプルの n_j プロファイルとモーメント検証
scope: W(3,q)（q 奇数）の m-ovoid S に対する非等方直線のプロファイル n_j = #{非等方 L : |S∩L| = j}（K1520）と、そのモーメント列 M_t = Σ_j C(j,t) n_j。および q=5 の 3-ovoid 全体での n_j の分布。
evidence: 定理 C（2 次盲目性、証明）：点+直線の旗和は p ∈ S で qm(q−1)+q²+q、p ∉ S で qm(q−1) で、直線対（交わる・skew・極性対）の和も (q,m) の多項式。|S∩L||S∩M| 型の重みは Σj n_j と Σj² n_j しか見ない。定理 D（3 次モーメントの閉じた形、証明）：Σ_{非等方 L} C(|S∩L|,3) = m q (m−1)(q²+1)(mq − 3m + q + 3)/6（平面ごとの数え上げから、3 点部分集合が共線か一般位置かで分ける）。12 個の明示 m-ovoid で厳密に検証。定理 E（階層の退化、証明）：n_j = n_{2m−j} を満たす任意の n_j について Σ_j C(j,3) n_j = (m−1)Σ_j C(j,2) n_j + (C(m,3) − (m−1)C(m,2))·q²(q²+1)。よって 3 次以下のモーメントは全て 2 個の独立不変量の関数で、ghost が定理 D を満たすのは偶然ではなく強制。定理 F（4 次が最初の自由モーメント、検証）：(7,3) の ghost 族は 2 パラメータで 1〜3 次モーメントが同一（Σn=2450, Σjn=7350, P₂=9975, T₃=7700）、K₄ = Σ C(j,4)n_j は 3092〜3097。一方 W(3,7) の 2 つの 2-ovoid は K₄ = 390 と 402、3 つの 4-ovoid は 12378/12464/12686 で 1〜3 次は同一。したがって K₄ を (q,m) の多項式で書く恒等式は存在しない。定理 G（局所平方和、集計は証明・各点一定性は検証）：p ∈ S に対し Σ_{非等方 L∋p} (|S∩L|−1)² = q(m²q − 3m² + mq + 5m − q − 2)（(7,3) で 441 = 21²）。W(3,5) の 3-ovoid 380 個で **54 通り**の n_j プロファイル（n_0 = n_6 ∈ [8,34]、n_1 = n_5 ∈ [36,96]、n_2 = n_4 ∈ [120,180]、n_3 ∈ [140,240]）。プロファイルは 2 次元格子 2n_0+2n_1+2n_2+n_3 = 650、15n_0+10n_1+7n_2+3n_3 = 2535 上にあり、3 次条件は従属。n_j は Sp(4,5)-不変なので 54 通りは ≥54 個の軌道を意味する（[94] は per-point signature で）。補集合 S^c も m-ovoid で n_j(S^c) = n_j(S)（380/380 検証）なので、n_j は軌道とその補集合の軌道を区別できない。
---

# n_j のモーメント階層は 3 次で退化する

## 定理 C（2 次盲目性、証明）

点+直線の旗和は `p ∈ S` で `qm(q−1) + q² + q`、`p ∉ S` で `qm(q−1)`。直線対（交わる・skew・
極性対）の和も `(q,m)` の多項式で、`|S∩L||S∩M|` 型の重みは `Σj n_j` と `Σj² n_j` しか見ない。

## 定理 D（3 次モーメントの閉じた形、証明）

```
Σ_{非等方 L} C(|S∩L|,3) = m q (m−1)(q²+1)(mq − 3m + q + 3) / 6 .
```

平面ごとの数え上げ（3 点部分集合が共線か一般位置かで分ける）から。12 個の明示 m-ovoid
（q=3,5,7）で厳密に検証。

## 定理 E（階層の退化、証明）— 今回の主結果

`n_j = n_{2m−j}` を満たす**任意の** `n_j` について

```
Σ_j C(j,3) n_j = (m−1)Σ_j C(j,2) n_j + (C(m,3) − (m−1)C(m,2))·q²(q²+1) .
```

よって **3 次以下のモーメントは 2 個の独立不変量の関数**。ghost が定理 D を満たすのは偶然ではなく
**強制**である（K1516 の ghost 定理が 3 次まで自動的に通る理由）。

## 定理 F（4 次が最初の自由モーメント、検証）

- `(7,3)` の ghost 族は 2 パラメータで 1〜3 次モーメントが同一（`Σn=2450, Σjn=7350, P₂=9975, T₃=7700`）、
  一方 `K₄ = Σ C(j,4) n_j` は `3092〜3097`。
- `W(3,7)` の 2 つの 2-ovoid は `K₄ = 390` と `402`、3 つの 4-ovoid は `12378/12464/12686` で
  1〜3 次は同一。

**したがって `K₄` を `(q,m)` の多項式で書く恒等式は存在しない。** モーメントによるレバーは
3 次で尽きる。

## 定理 G（局所平方和、集計は証明・各点一定性は検証）

`p ∈ S` に対し

```
Σ_{非等方 L ∋ p} (|S∩L|−1)² = q(m²q − 3m² + mq + 5m − q − 2)   （(7,3) で 441 = 21²）
```

集計は証明、各点で一定であることは 12 個の witness で検証（未証明）。非負整数値の多項式なので
何も排除しないが、`(7,3)` 探索の枝刈り・検証条件にはなる。

## `n_j` は剛ではない（W(3,5) の 3-ovoid、380 個）

| 量 | 値 |
|---|---|
| 3-ovoid の n_j プロファイル数 | **54**（94 は per-point signature） |
| n_0 = n_6 | 8〜34 |
| n_1 = n_5 | 36〜96 |
| n_2 = n_4 | 120〜180 |
| n_3 | 140〜240（狙って登ると 252 まで） |

プロファイルは 2 次元格子 `2n_0+2n_1+2n_2+n_3 = 650`、`15n_0+10n_1+7n_2+3n_3 = 2535` 上にあり、
3 次条件は従属。**設計モーメントを逃れる自由度はちょうど 2 次元。**

- `n_j` は `Sp(4,5)`-不変なので、54 通りは **≥54 個の軌道**を意味する（signature で ≥94）。
- **補集合の盲目性**: `S^c` も 3-ovoid で `n_j(S^c) = n_j(S)`（380/380 検証）。よって `n_j` は
  軌道とその補集合の軌道を区別できない。

## スコープの警告（2026-12-02 の文献調査で判明、重要）

**`Q(4,7)` には 3-ovoid が存在する**（BLP 2009, Example 5 の原文:
"For q = 7, let Q^- be a 3-dimensional elliptic quadric embedded in Q(4,7) ...
The union of a particular choice of orbits on points of this subgroup of lengths 6, 24, 24, 48, 48
is a 3-ovoid of Q(4,7)."）。BLP の Table 1 は q=7 で Known m = {1,3,4,5,7}, Unknown {2,6}。

`W(3,q)` の m-ovoid は `Q(4,q)` の m-cover と双対なので、
**`W(3,7)` には published な 3-cover（150 本の直線が各点とちょうど 3 回交わる）が存在する**。
したがって主張は必ず「`W(3,7)` の**点集合**としての 3-ovoid」に限定すること。
「order 7 の GQ に 3-object が無い」「GQ(7,7) に 3-ovoid が無い」という言い方は**偽**で、
双対を混同した誤りとして即座に指摘される。

- `W(3,5)` の 3-ovoid 8192 個（`2^13`、polarity-paired spreads から）は CCEM 2008 が既に報告している。
  我々の 605,800,000 は「その族を含む完全列挙」として提示する（初構成ではない）。
- BLP の Q9.1（"Is there a 3-ovoid of W(3,q) for q an odd prime power greater than 5?"）と
  「larger characteristic では存在しない」という予想を、我々が答えようとしている問題として引用する。
- 未読の重要文献: Bamberg–Kelly–Law–Penttila, JCTA 114 (2007) 1293–1314（tight sets と m-ovoids、
  field reduction 構成）。CCEM 2008 と Kelly DCC 43 (2007) は abstract までしか読めていない。

## 結論

`n_j` に基づく必要条件は**どの m-ovoid も排除できない**（3 次まで退化、4 次は集合依存で
`(q,m)` の関数でない）。剛性議論は「交点数え上げ」ではなく**配置依存のデータ**
（`M_4` 以上、`M M^T` のスペクトル）を使わねばならない。
