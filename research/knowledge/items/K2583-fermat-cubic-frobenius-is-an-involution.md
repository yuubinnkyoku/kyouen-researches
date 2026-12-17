---
id: K2583
title: "Fermat 三次曲面 x³+y³+z³+w³ = 0（標数 3 以外）の Frobenius が W(E₆) に誘導する類は q で決まる: 3 | q−1 なら単位元（27 直線が全て有理、Z = 1/((1−T)(1−q²T)(1−qT)⁷)）で、3 ∤ q−1 なら位数 2 の対合（周期型 2¹²1³、固定直線 3 本、Z = 1/((1−T)(1−q²T)(1−qT)⁴(1+qT)³)）。後者では点数列が (q−1)², (q²−1)², (q−1)², ... の周期 2 になり、F_5 上で有理直線がちょうど 3 本、F_25 上で 27 本という予測で幾何的に確認できる"
kind: proposition
status: computed
topics: [geometry, verification]
aliases:
- the Frobenius of the Fermat cubic surface is an involution when 3 does not divide q-1
- the Fermat cubic surface has exactly 3 rational lines over F_5 and 27 over F_25
- the point count sequence of the Fermat cubic surface has period 2
- Fermat 三次曲面の Frobenius は 3∤q−1 のとき対合で点数列の周期は 2
relations:
- type: depends_on
  target: K2582
  note: "点数列から類を復元する枠組み（t_1..t_7 で χ が決まり χ が類を決める）を使う。対合類は t_1=1・t_2=7 で他と分離する"
- type: depends_on
  target: K2537
  note: "跡公式と 9 値定理。本項はどの類かという 1 段細かい情報を与える"
- type: extends
  target: K2530
  note: "K2530 は Fermat 三次が 3|q−1 の 8 体で t=7（分割型）を与えると述べた。本項は 3∤q−1 側で t=1 であることに加え、類そのもの（位数 2 の対合）とゼータ関数の閉じた形、および点数列の周期 2 を与える"
- type: related
  target: K2584
  note: "F_5 上の Fermat は K2584 の証人対の X 側。対合であることが #X(F_25) = 801 を与える"
artifacts:
- path: research/experiments/w3q-cubic-zeta-classes-20261217/run.py
  role: verifier
  note: "GEOM/fermat_over_F2_gives_period_2 が F_2, F_4, F_8, F_16 で t = 1,7,1,7 を固定し、GEOM/fermat_law_t_is_7_iff_3_divides_q_to_n_minus_1 が 3 | q^n − 1 との同値を固定する。GEOM/rational_lines_match_class_cycle_types が F_5 で 3 本を固定する"
- path: research/experiments/w3q-cubic-zeta-classes-20261217/lines25.py
  role: verifier
  note: "F_25 上で 27 本（対照: F_4 上の Fermat が 27 本）を全 407526 直線の走査で固定する"
- path: research/experiments/w3q-cubic-zeta-classes-20261217/output/model.json
  role: data
  note: "fermat_sequence と fermat_law、および対合類の特性多項式 [1,−1,−3,3,3,−3,−1,1] と点数列"
---

## 主張

`F = x³+y³+z³+w³` とし、`p = char F_q ≠ 3`、`q = p^m` とする。Fermat 三次曲面
`X: F = 0` は滑らかで、`F_q` 上の点の個数は

```
#X(F_q) = q² + 7q + 1   (3 | q−1 のとき)
#X(F_q) = q² + q + 1    (3 ∤ q−1 のとき)
```

（前者は `K2530` の分割型 `m = 6`）。本項はその 1 段先を言う。`X` の Frobenius が
`W(E₆)` に誘導する類は

- `3 | q−1` のとき **単位元**。27 直線がすべて `F_q` 有理、`t_n = 7`（全ての `n`）、
  `χ_U(x) = (x−1)⁷`、`Z = 1/((1−T)(1−q²T)(1−qT)⁷)`。
- `3 ∤ q−1` のとき **位数 2 の対合**（類サイズ 540、27 直線上で周期型 `2¹² 1³`、
  固定直線 3 本）。`t_n = 4 + 3(−1)ⁿ` すなわち `t = 1, 7, 1, 7, ...`、
  `χ_U(x) = (x−1)⁴(x+1)³`、`Z = 1/((1−T)(1−q²T)(1−qT)⁴(1+qT)³)`。

いいかえると `t_n = 7` であることと `3 | qⁿ − 1` であることが同値で、`x ↦ x³` が
`F_{qⁿ}` 上で全単射かどうかで点数列が切り替わる。`q ≡ 2 (mod 3)` なら `qⁿ ≡ 2ⁿ` なので
`n` の偶奇で切り替わり、**点数列の周期はちょうど 2**。

## 幾何による確認

予測「`F_5` 上の Fermat は対合なので `F_5` 有理直線はちょうど 3 本、`F_25` では全 27 本」は
直線を直接数えて確かめられる。`PG(3,5)` の直線は 806 本、`PG(3,25)` は 407526 本。

| 体 | 有理直線 | 予測 |
|---|---|---|
| `F_4` | 27 | 27（単位元） |
| `F_5` | 3 | 3（対合の固定点） |
| `F_25` | 27 | 27（`U² = I`） |

`F_{5^n}` 有理直線の本数は `U^n` の 27 直線上の固定点数に等しいので、これは類の同定そのもの。

点数列の確認（同じ曲面を拡大体で数える）:

| 体 | `F_2` | `F_4` | `F_8` | `F_16` |
|---|---|---|---|---|
| 点数 | 7 | 45 | 73 | 369 |
| `t` | 1 | 7 | 1 | 7 |

`F_16` の 369 は `K2537` が独立に数えた値と一致する。

## 検証

ゲート 31 個（`run.py`）と 2 個（`lines25.py`）、失敗 0。とくに
`GEOM/fermat_over_F2_gives_period_2`、`GEOM/fermat_law_t_is_7_iff_3_divides_q_to_n_minus_1`
（`q = 2,4,5,7` と `n ≤ 4`）、`GEOM/rational_lines_match_class_cycle_types`、
`LINES25/F25_counts_match_class_predictions`、`LINES25/control_fermat_over_F4_is_27`。

## 限界

- 標数 3 は除く（`F_9`, `F_27` の Fermat は三重平面で曲面ではない）。
- `3 ∤ q−1` 側の点数列は `F_5` で `n ≤ 3` まで幾何で確認した。`n = 4, 5, 6` は
  群論からの予測で、幾何では確認していない。
