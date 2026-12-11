---
id: K2137
title: "死軌道をもつ 16 行すべてで錐 0 -> D -> C_H -> L -> 0 が複体として分裂するかを F_2 の線形方程式系として判定：8 行が分裂し 6 行が分裂せず 2 行は予算外。分裂する 8 行では H_*(C_H) = H_*(L) + H_*(D) が Smith 標準形なしで従い、既知の 50 次数で 50/50 一致する"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "a chain section is a family tau_k: L_k -> D_k with s_k(x) = (x, tau_k x); the chain condition d s = s d_L becomes the two matrix equations C_k tau_k = 0 and B_k + E_k tau_k = tau_(k-1) A_k, both linear over F_2"
- "solvability is exactly the splitting of the short exact sequence as a sequence of complexes, which is strictly stronger than round 93's degree-wise splitting; when it holds H_*(C_H) = H_*(L) + H_*(D) with no extension class"
- "splits: doily x4, GQ(2,4)/G x2, H(3,4)/G x2. does not split: GQ(2,4)/Sylow2 x2, W(3,3) x4. not attempted: H(3,4)/Sylow2 x2 at 12,746 and 28,704 unknowns"
- "gate: on the 8 splitting rows the predicted direct sum matches round 89's independent exact computation on 50 of 50 degrees"
- "the two W(3,3) Sylow-2 rows cannot split, as K2136 predicts from the extension-created order 4; the prediction uses the snake sequence's ends and the verdict uses the chain maps, so the agreement checks both"
- "splitting as a complex is strictly stronger than splitting degree by degree: W(3,3)/M/G, W(3,3)/delta/G and the two GQ(2,4) Sylow-2 rows do not split while every one of their degrees has elementary homology"
- "the largest row decided had 2,197 unknowns; the elimination is dense in the bitset sense so cost grows quadratically. The verifier solves the same systems with the lowest free variable as pivot instead of the highest"
- 錐の複体としての分裂
- H(3,4)/G の積分ホモロジーの構造的証明
- 分裂判定の予算の境界
relations:
- type: depends_on
  target: K2136
  note: "分裂しないことの予測を 2 行で使い、独立な判定と一致した"
- type: supports
  target: K2134
  note: "W(3,3) の 2 行が分裂しないことを鎖の水準で確認し、census の 2 次数と整合する"
- type: supports
  target: K2135
  note: "係数では読めない型を、分裂する行については格子演算なしで与える。分裂しない行は依然として格子演算を要する"
- type: verifies
  target: K2131
  note: "round 91 の 16 行の鎖の模型を再構築し、dim H_*(D;F_2) を 108/108 で再現した"
artifacts:
- path: research/experiments/w3q-type-obstruction-20261211/obstruct.py
  role: solver
  note: "section_system が未知数を bitset の行に落とし、solve_f2 が F_2 で消去する。右辺は bit 0 に置く"
- path: research/experiments/w3q-type-obstruction-20261211/run.py
  role: solver
  note: "16 行を再構築してゲートを通し、分裂判定と直接和の照合を書く。121 秒"
- path: research/experiments/w3q-type-obstruction-20261211/verify.py
  role: verifier
  note: "盤から全数を再計算し、分裂判定は最小 pivot の別実装で解き直す。16/16 一致、破れ 0"
- path: research/experiments/w3q-type-obstruction-20261211/probe.py
  role: solver
  note: "round 89 の格子計算の費用測定。H(3,4)/delta/Sylow2 は次数 0,1,2 を再現した後 solve で 20 分以上停止する"
- path: research/experiments/w3q-type-obstruction-20261211/output/obstruction.json
  role: data
  note: "split の節と aggregate。digest fa104bb242c8d5917d0a8344044132c1c898c872c5b5b9000be53374225ddef9"
---

## 何を計算したか

round 93 は「錐が次数 `k` で分裂する」ことだけを扱った。より強い問い、すなわち
`0 -> D -> C_H -> L -> 0` が**複体の列として**分裂するかは、線形方程式系で判定できる。

切断は `tau_k: L_k -> D_k` の族で `s_k(x) = (x, tau_k x)` と書け、鎖条件 `d s = s d_L` は
各次数で 2 つの行列方程式になる。

    C_k tau_k = 0                          B_k + E_k tau_k = tau_(k-1) A_k

どちらも `tau` の成分について `F_2` 上線形である（`A` と `C` は未知数の右から掛かる）。
可解性は複体の列としての分裂と同値で、成り立てば

    H_*(C_H) = H_*(L) (+) H_*(D)

が拡大類なしで従う。Smith 標準形を 1 つも使わない積分の答えである。

## 結果

| 判定 | 行 |
| --- | --- |
| 分裂する | `doily` ×4、`GQ(2,4)/G` ×2、`H(3,4)/G` ×2 — 8 行 |
| 分裂しない | `GQ(2,4)/Sylow2` ×2、`W(3,3)` ×4 — 6 行 |
| 予算外 | `H(3,4)/Sylow2` ×2、未知数 12,746 と 28,704 |

ゲートは 3 つ。`dim H_*(C_H;F_2)` の再計算が 100/100、`dim H_*(D;F_2)` が 108/108、
そして分裂する 8 行で予測した直接和 `H_k(L) (+) (Z/2)^(dim H_k(D))` が round 89 の独立な
厳密計算と **50/50** で一致する。ただし 3 番目は必要条件であって十分条件ではない。50 次数の
うち `dim H_k(D) != 0` なのは 10 だけで、残り 40 は `H_k(L) = H_k(L)` に退化する。偽の
`not_split` は原理的に見えない。また 8 行のうち 4 行は未知数 0（`L` が次数 0 に集中し
橋が無い）なので自明で、実際に解いたのは 4 行である。

予算の境界は測ってある。判定できた最大の行は未知数 2,197（`W(3,3)/Sylow2`）で、消去は
bitset の意味で密なので費用は `行 × pivot × 未知数 / 64`、未知数について 3 乗で伸びる。

## 3 つの帰結

**1. `H(3,4)/G` の 2 行の積分ホモロジーは構造的に証明された。** round 89 は数値として
出したが、ここでは分裂から `H_*(L) (+) H_*(D)` として従う。

**2. `W(3,3)` の Sylow-2 の 2 行は分裂しえない。** `K2136` が拡大由来の位数 4 から予測し、
独立な線形計算が同意する。予測は蛇の列の両端から、判定は鎖写像から出ており、入力が違う。

**3. 複体としての分裂は次数ごとの分裂より真に強い。** `W(3,3)/M/G`、`W(3,3)/delta/G`、
`GQ(2,4)` の Sylow-2 の 2 行は、どの次数も homology が elementary であるのに分裂しない。
したがって次数ごとの言明は鎖水準の言明の代わりにならない。

## 限界

- `H(3,4)` の Sylow-2 の 2 行は未決である。未知数 12,746 と 28,704 はこの手法の予算外で、
  判定を「分裂しない」と推測してはならない。`K2134` の `2^17` も未支持のままである。
- 分裂しない行については何も与えない。`H_*(C_H)` の型は拡大類を要し、本計算はそれを
  計算していない。
- 消去は密な bitset 実装である。疎な係数行列に対する反復解法や、次数ごとの逐次消去は
  試していない。予算の境界は実装の性質であって、問題の性質ではない。
- 検証器は同じ `section_system` を共有し、消去順だけを変えている。方程式系の構成の誤りは
  直接和の 50/50 では捕まらない（round 94 の監査が実際に `A` ブロックの添字誤りを見つけ、
  判定が変わらないまま 8 行の方程式系が文書と違うものになっていた）。
