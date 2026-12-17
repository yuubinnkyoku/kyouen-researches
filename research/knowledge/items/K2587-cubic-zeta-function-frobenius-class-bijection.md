---
id: K2587
title: "標数 3 以外の有限体上の滑らかな三次曲面 X のゼータ関数は Z(X,T) = 1/((1−T)(1−q²T)Q(qT))、Q(z) = det(I − zU) = Σc_k z^k（χ_U(x) = Σc_k x^{7−k}）で、U の W(E₆) 共役類と全単射。25 類は 25 個の相異なる特性多項式を持つので同スペクトルな 2 類は存在しない。点数 t = tr(U) が類を決めるのは t ∈ {−2,4,5,7} のみで、t = 1 では 6 類が同じ点数を与える。t_1..t_7 から Newton で χ_U が復元できるので F_q..F_{q^7} の点数で類が決まる"
kind: proposition
status: computed
topics: [geometry, verification]
aliases:
- the zeta function of a smooth cubic surface is a bijective function of the Frobenius class in W(E6)
- no two conjugacy classes of W(E6) are isospectral on the Neron-Severi lattice
- the number of points alone does not determine the arithmetic of a cubic surface
- seven extension degrees determine the Frobenius class
- 三次曲面のゼータ関数は Frobenius の共役類と全単射・同スペクトル対なし・点数だけでは 6 類が縮退する
relations:
- type: depends_on
  target: K2537
  note: "跡公式 #X(F_{q^n}) = 1 + q^{2n} + q^n tr(U^n|NS) を全 n に使う。本項はその n=1 だけを見るのをやめたもの"
- type: depends_on
  target: K2536
  note: "U が W(E₆)（位数 51840）に入ることと、類のサイズの表を K2536 の全列挙に依拠する。ただし K2536 の 25 群は (位数, 周期型, 跡) による分類だったので、本項は生成系による共役 BFS で真の共役類に分け直し、25 類・サイズ一致を確認した"
- type: related
  target: K2500
  note: "SRG の同スペクトル対（K2500）の三次曲面類似は存在しない、というのが本項の計算結果。特性多項式が 25 類を分離するので同スペクトル類はない"
- type: related
  target: K2525
  note: "K2525 の t=7（27 直線が全て有理）は単位元類で、Q(z) = (1−qz)^7、Z = 1/((1−T)(1−q²T)(1−qT)^7)"
artifacts:
- path: research/experiments/w3q-cubic-zeta-classes-20261217/run.py
  role: verifier
  note: "CLASS/* が真の共役類 25 個、CHARPOLY/* が 25 個の相異なる特性多項式と曖昧さの表、NEWTON/* が t_1..t_7 からの復元、SEQUENCE/* が最小周期 = 位数、ZETA/* が det(I−zU) の別アルゴリズムによる照合と相互律、CHECK/* が K2536 との一致"
- path: research/experiments/w3q-cubic-zeta-classes-20261217/output/model.json
  role: data
  note: "25 類の (位数, 周期型, 跡, 固定直線, 特性多項式, Q, 点数列, 最小周期) の表と曖昧さの表"
- path: research/experiments/w3q-cubic-zeta-classes-20261217/output/mutants.json
  role: data
  note: "変異テストの結果（無変異の対照を含む）"
---

## 主張

`X ⊂ PG(3,q)` を滑らかな三次曲面、`p = char F_q ≠ 3` とする。27 直線の置換が
Neron–Severi 格子 `NS = Z^7` に誘導する等長写像を `U` とすると、`U` は `W(E₆)`
（位数 51840）に入り（27 直線の配置の自己同型群の古典的同定）、ゼータ関数は

```
Z(X,T) = 1 / ((1−T)(1−q²T)·Q(qT)),      Q(z) = det(I − zU) = Σ_{k=0}^{7} c_k z^k
```

で与えられる。ここで `χ_U(x) = det(xI − U) = Σ c_k x^{7−k}`。`Q` は整数 7 次多項式で
`q` を含まないので、**ゼータ関数の `q` 依存性は `qT` の代入だけ**であり、`q` を固定すれば
ゼータ関数は `U` の特性多項式と一対一。

1. `W(E₆)` の**真の共役類**は 25 個（サイズの和 51840、生成系による共役 BFS で分解）。
2. 25 類の代表元の `χ_U` は **25 個すべて相異なる**。したがって
   `ゼータ関数 ↔ 共役類` は全単射で、**同スペクトルな 2 類は存在しない**。
3. 点数 `t = tr(U)` は 9 値しか取らない（`K2537`）ので、`t` から類への写像は
   25 → 9 に潰れる。曖昧さの表は

   | `t` | その `t` を持つ類の個数 |
   |---|---|
   | −2 | 1 |
   | −1 | 4 |
   | 0 | 3 |
   | 1 | 6 |
   | 2 | 5 |
   | 3 | 3 |
   | 4 | 1 |
   | 5 | 1 |
   | 7 | 1 |

   `t` が類を決めるのは `t ∈ {−2,4,5,7}` のときだけ。
4. `t_1, ..., t_7` から Newton の恒等式
   `k·c_k = −Σ_{j=1..k} t_j·c_{k−j}` で `χ_U` が復元でき、直接計算と全 25 類で一致する。
   よって `F_q, ..., F_{q^7}` の 7 個の点数で類が決まる。
5. 各元の位数は 12 以下（位数の分布は `1:1, 2:891, 3:800, 4:5940, 5:5184, 6:12960,
   8:6480, 9:5760, 10:5184, 12:8640`）。点数列の最小周期は位数に一致する。
   群の指数は 360 だが、それは点数列の周期の上界ではない。
6. `χ` は相互律 `x⁷χ(1/x) = −det(U)·χ(x)` を満たす（`H²` の Poincaré 双対性；
   固有値の多重集合が `λ ↦ 1/λ` で閉じることの係数形）。`Q(0) = 1`。

## なぜ効くか

`K2536` は「跡が 9 値しかない」ことと「周期型は跡を決めない」ことを示したが、
`t` から類を復元できるかは問うていなかった。本項の答えは **`t` だけでは 25 類のうち
最大 6 類が縮退する**が、**1 次元高い方向（`t_2` 以降）を見れば完全に分離する**、
しかも **7 個で足りる**、である。とくに `t = 1` の 6 類はすべて `#X(F_q) = 1+q²+q` を
与えるので、「点数が同じ 2 曲面」は珍しくない。

## 検証

- ゲート 31 個、失敗 0 個（`run.py`）。うち `CHARPOLY/distinct_25_no_isospectral_pair`、
  `NEWTON/power_sums_recover_char_poly`、`SEQUENCE/minimal_period_equals_order`、
  `ZETA/det_one_minus_xU_equals_q_poly`（Faddeev–LeVerrier とは別の余因子展開）、
  `ZETA/chi_is_reciprocal_for_det`、`CHECK/classes_match_round131`、
  `CHECK/trace_multiset_matches_round131`。
- テスト 26 個（`python -m unittest test_zeta`）。
- 変異テストは無変異の対照を通した上で実行（`output/mutants.json`）。
- 独立実装（別プロセス・別コード）が **全 51840 元について**特性多項式を計算し、
  25 個が相異なること、曖昧さの表、位数の分布、指数 360 を一致して報告した。
  本項の主計算は類の代表元 25 個だけなので、この全元計算は独立した強い確認。

## 限界

- 25 類のうちどれが実際に Frobenius として実現するかは、本項では対合類（`K2583`）と
  位数 6 類（`K2584`）くらいしか確定していない。ただし「全 25 類が未解決」ではない:
  `K2586` が sixer で実現できる 11 類を確定し、残り 14 類については文献（Banwait–Fité–Loughran、
  未検証の入力）が `q ≫ 1` ですべて実現すると報告している。repo 内で明示的な曲面まで同定できたのは
  4 類（`K2586`）。
- `U ∈ W(E₆)` は古典的な同定に依拠する（27 直線の配置の自己同型群）。本 repo では
  位数 51840 の群を反射で生成して確認したが、「27 直線を保つ等長写像が必ずその群に入る」
  ことの repo 内証明はない。
- 標数 3 は除く。
