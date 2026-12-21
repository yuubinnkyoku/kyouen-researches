---
id: K2463
title: "10群2435複体の census と公開64行の再検査: |H| 指数界の反例は0、norm 複体が10/10群で |H| を達成、仮定を外すと520因子が界を超える。round 102 の4328試行は d² 未検査で複体ではなかった"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "2435 complexes of free modules over 10 groups (C2, C3, C4, C5, V4, C6, S3, D4, Q8, C9), 565 draws rejected as not complexes, 0 violations of the |H| exponent bound on the 1011 rows with torsion-free homology"
- "the norm complex attains exponent exactly |H| on 10 of 10 groups, including Q8 (order 8, exponent 4), so the bound is not the group exponent and cannot be lowered"
- "520 invariant factors exceed the plain |H| bound once the torsion-free hypothesis is dropped, so gate A is not vacuous"
- "the 32 published invariant rows (K2115) and 32 published coinvariant rows (K2421) are rechecked: every factor divides its subgroup order, 0 violations; the 8 rows attaining |H| are all Sylow5 with |H| = 5"
- "round 102's exponent search never checked d^2 = 0, so most of its three-term draws were not complexes and its trial count overstates the evidence"
- 10群で |H| 指数界の反例0
- norm 複体が境界を達成
- 公開64行の再検査
- round 102 の census に d² 検査がなかった
relations:
- type: related
  target: K2462
  note: "本項は当初 K2462 の『複体→格子』還元の測定として計画したが、その還元は偽だった（置換格子は射影的でない）。数値は還元に依拠しないので残る。K2462 の定理 A（格子の指数は |H| を割る）は本項とは独立"

- type: related
  target: K2461
  note: "同項の指数予想の根拠だった 1770 件の torsion-free 例を差し替える。本項は予想を支持するが証明しない"
- type: related
  target: K2115
  note: "不変側 32 行の出所。本項は数値を書き換えず、|H| の整除だけを再検査する"
- type: related
  target: K2421
  note: "余不変側 32 行の出所。同じ再検査"
- type: related
  target: K2460
  note: "round 102 の撤回。本項の監査はその round の census が複体検査を欠いていたことを追加で記録する"
artifacts:
- role: data
  path: research/experiments/w3q-coinvariant-exponent-bound-20261216/output/bound.json
  note: "gates A-E、10 群の census 集計、sharpness 10 行、公開 64 行の再検査、control。digest 16b8b210"
- role: solver
  path: research/experiments/w3q-coinvariant-exponent-bound-20261216/bound.py
  note: "census・gate・retro_gate・control・digest"
- role: verifier
  path: research/experiments/w3q-coinvariant-exponent-bound-20261216/test_bound.py
  note: "17 テスト"
- role: data
  path: research/experiments/w3q-coinvariant-exponent-bound-20261216/run.log
  note: "driver 出力。failures=0、elapsed 4.47s"
---

# K2463 指数界の census と再検査

## 何を測ったか

`K2462` の定理 A は「格子の余不変 torsion の指数は `|H|` を割る」と言う（本項の測定の
動機だが、測定は定理に依拠しない）。複体側の指数界を測るため、
有限群 10 個（`C2, C3, C4, C5, V4, C6, S3, D4, Q8, C9`）× 鎖形状 5 種
（`[1,1], [2,1], [1,2], [1,1,1], [2,2]`）で自由加群の複体を作り、
`H_*(C)` と `H_*(C_H)` の型を Smith 標準形で exact に求めた。

- 試行 `2435` 行、`d² = 0` を満たさずに捨てた描画 `565`（3項形状では大半が複体でない）。
- `H_*(C)` が torsion-free な行は `1011`。その**すべて**で `H_*(C_H)` の全不変因子が `|H|` を割る（違反 0）。
- `H_*(C)` に torsion がある行では、`|H|` を超える因子が `520` 個出る。
  つまり「torsion-free」の仮定は飾りではなく、外すと界は実際に破れる（gate A は空ではない）。

## 鋭さ（10/10）

`N = Σ_g g` による norm 複体 `C = (ZH --N--> ZH)` は全 10 群で

- `H_*(C)` が自由（`H_0` は階数 `|H|−1`、`H_1 = ker N`）、
- `H_0(C_H) = Z/|H|`（指数がちょうど `|H|`）。

`Q8` は位数 8・指数 4 なので、`exp(H)` への置き換えは不可能だとこの 1 行で分かる。
環 `Z[Q8]` の分解を手で追う必要はない（`K2462` の「像が自由」の誤りはこの種の手計算で
入りやすく、実際に一度入った）。

## 公開 64 行の再検査

`K2115` の不変側 32 行（122 因子）と `K2421` の余不変側 32 行（197 因子）を読み、
各因子がその部分群の位数を割るかを検査した：**違反 0**。

- 不変側で `|H|` を達成する行は 6、余不変側で 2。すべて `Sylow5`（`|H| = 5`）で、
  `Z/5` がそのまま界に触れる。
- 公開されている `Z/9` は 3 行（`W(3,3)` の 2 面と `H(3,4)` の 2 面の `Sylow3`、位数 81）にあり、
  界の 9 倍内側。`Z/4`（`Sylow2`、位数 16/64/128）も内側。
- `Sylow3` の位数は 9 と 81 が混在する。位数 9 の行に `Z/9` は現れない（現れれば界に触れる）。

## round 102 の census の監査

`w3q-prime-order-coinvariants-20261216/exponent.py` は `d² = 0` を検査していない。
3項形状の描画はほとんどが複体ではなく、その「4328 試行・torsion-free 1770」は
複体の数ではない。虚無の結果（`p²` が 0 件）自体は壊れない——複体でないものまで含めた
上位集合で 0 件だったのだから——が、件数は根拠にならない。本項の census は捨てた数を
明示している（565/3000）。

## 限界

- これは**測定**であって証明ではない。`K2462` の格子補題（`exp(tor M_H) | |H|`）は未証明で、
  本項はそれを支持する例を増やしただけ。
- 自由加群（＝自由格子）だけを回している。一般の格子（有限指数の部分格子、イデアル、
  符号つき加群）は回していない。`K2462` の適用範囲の境界（符号つきは射影的でないことがある）
  により、そこは別の実験になる。
- 形状は最大 `[2,2]`（`Q8` で 16×16）まで。より長い複体・より大きいランクは未踏。
