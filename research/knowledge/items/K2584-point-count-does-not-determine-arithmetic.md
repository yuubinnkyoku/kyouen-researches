---
id: K2584
title: "F_q 上の点数は滑らかな三次曲面の算術を決めない。F_5 上の x³+y³+z³+w³ と x³+y³+z³+w³+x²y はどちらも滑らかで #X(F_5) = 31 だが、#X(F_25) は 801 と 651 で異なる（前者は位数 2 の対合、後者は位数 6・周期型 6 6 6 6 3 の類）。対角三次曲面では証人を作れない: F_5* の全元が F_25 で立方なので、F_5 係数の対角三次曲面 64 個はすべて (t_1,t_2) = (1,7) になる"
kind: proposition
status: computed
topics: [geometry, verification]
aliases:
- the number of points over F_q does not determine the number over F_q^2
- an explicit pair of smooth cubic surfaces over F_5 with equal point counts and different zeta functions
- no diagonal cubic over F_5 can witness the non-determination
- 点数が同じでも F_25 の点数は違う・対角三次曲面では証人が作れない
relations:
- type: depends_on
  target: K2587
  note: "ゼータ関数が類と全単射で、t だけでは潰れるという枠組み。本項はその潰れを幾何で実現する"
- type: depends_on
  target: K2583
  note: "X 側（Fermat）が対合類であることを使う。#X(F_25) = 801 は t_2 = 7 から出る"
- type: related
  target: K2531
  note: "K2531 は t = −2 の 16 点曲面など『同じ点数で違う曲面』を構成したが、拡大体の点数は比較していない。本項は (t_1, t_2) の対で分離を示す"
artifacts:
- path: research/experiments/w3q-cubic-zeta-classes-20261217/run.py
  role: verifier
  note: "GEOM/witness_equal_F5_different_F25 が 31/31 と 801/651 を、GEOM/witness_both_smooth_over_F5_and_F25 が両曲面の滑らかさを、GEOM/rational_lines_match_class_cycle_types が F_5 有理直線 3 本と 0 本を、GEOM/diagonal_cubics_over_F5_all_have_t2_7 と GEOM/F5_star_inside_cubes_of_F25 が対角族の死角を固定する"
- path: research/experiments/w3q-cubic-zeta-classes-20261217/lines25.py
  role: verifier
  note: "F_25 上で X が 27 本・Y が 0 本。U² の固定点数と一致する"
- path: research/experiments/w3q-cubic-zeta-classes-20261217/output/model.json
  role: data
  note: "witness と diagonal_family の節"
---

## 主張

`F_5` 上の 2 つの三次曲面

```
X: x³ + y³ + z³ + w³ = 0
Y: x³ + y³ + z³ + w³ + x²y = 0
```

はどちらも滑らかで、点の個数は

| 曲面 | `#X(F_5)` | `#X(F_25)` | `#X(F_125)` | `t_1` | `t_2` | `F_5` 有理直線 |
|---|---|---|---|---|---|---|
| `X` | 31 | 801 | 15751 | 1 | 7 | 3 |
| `Y` | 31 | 651 | 15751 | 1 | 1 | 0 |

`#X(F_5)` は一致するのに `#X(F_25)` は一致しない。`X` は位数 2 の対合（`K2583`）、
`Y` は位数 6・周期型 `6 6 6 6 3` の類で、点数列は `1,1,1,1,1,7,...`（周期 6）。
`t_1, t_2, t_3` は幾何で確認済み、`t_4..t_6` は群論からの予測。
`n = 3` で両者が再び一致する（どちらも `t_3 = 1`）のは偶然ではなく、
`X` の `t_3 = t_1` と `Y` の `t_3 = t_1` がたまたま揃うため。

## なぜ `F_5` で、なぜ対角ではだめか

`F_5` 上では `x ↦ x³` が全単射（`gcd(3, q−1) = gcd(3,4) = 1`）なので、
`F_5` 係数の対角三次曲面 `Σ a_i x_i³`（全 `a_i ≠ 0`）は `u_i = a_i x_i³` と置くと
`Σ u_i = 0`、すなわち平面 `PG(2,5)` の 31 点になる。よって **64 個すべてが
`#X(F_5) = 31`**。ところが `F_25` では `F_5*` の全元が立方になる
（`F_25*` は位数 24 の群で、その 3 乗部分群は位数 8、`F_5*` は位数 4 でその中に入る）ので、
どの対角曲面も `F_25` 上で Fermat と同型になり、**64 個すべて `(t_1,t_2) = (1,7)`**。
実測でもそうなる。**証人には交差項が必要**。

## 滑らかさ

三次曲面の特異点集合は線形空間で、Galois 安定な線形空間は基礎体上定義される。
したがって `F_5` 上の特異点走査で十分（孤立二重点は有理点、特異直線も有理）。
両曲面とも `F_5` と `F_25` で 4 偏微分の共通零点が存在しないことを確認した。
独立に、別プロセスが 4 つのアフィン座標系すべてで Gröbner 基底 `{1}` を計算し
（sympy と自前 Buchberger の 2 通り）、`F̄_5` 上特異点なしを確認した。
対照として `x³+y³+z³`（円錐）を特異と報告することも確かめてある。

## 検証

ゲート 31 個、失敗 0 個。とくに `GEOM/witness_equal_F5_different_F25`、
`GEOM/witness_both_smooth_over_F5_and_F25`、`GEOM/rational_lines_match_class_cycle_types`、
`GEOM/all_observed_t_in_the_nine_value_set`（`t` が 9 値の外に出たら発見ではなく
数え間違いなので、その歯止め）、`GEOM/diagonal_cubics_over_F5_all_have_t2_7`、
`GEOM/F5_star_inside_cubes_of_F25`。テストは `gf.GF(25)` の立方写像が全単射でないこと、
`Y` の 4 偏微分が共通零点を持たないことを含む。

## 限界

- `Y` の `t_4, t_5, t_6` は群論からの予測で、幾何では `t_3` まで確認した。
- 滑らかさの議論は「三次曲面の特異点集合は線形空間」という古典的事実に依拠する。
- `F_5` 以外の体で同じ形の証人が存在するかは一般には示していない。
