---
id: K2585
title: "27 直線の sixer の安定化群は S₆（位数 720）、double six の安定化群は位数 1440 で丸 131 の偶成群と集合として一致する。K2530 の sixer 則 t = m+1 は E₆⊗Q = (A₅⊕A₁)⊗Q（指数 2）と S₆ の A₁ への自明作用から出る文字等式 tr(σ|NS) = #Fix(σ) + 1 であり、系として t ∈ {−2,−1,0} の曲面は Galois 安定な sixer を持たない"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the sixer stabiliser in W(E6) is S6 and the double-six stabiliser has order 1440
- K2530's t = m + 1 is the character identity tr(sigma) = #Fix(sigma) + 1 on S6
- a smooth cubic surface with t in {-2,-1,0} has no Galois-stable sixer
- 6 点の置換がちょうど 5 点を固定できないことから m = 5 が出ない
relations:
- type: proves
  target: K2530
  note: "K2530 は Galois 安定な sixer を持つ曲面について t = m+1 を証明した。本項は (a) sixer の安定化群が S₆ であること、(b) E₆⊗Q が A₅⊕A₁ と指数 2 で一致し S₆ が A₁ に自明に作用すること、から同じ則を再導出する。m ≠ 5 は『6 点の置換がちょうど 5 点を固定できない』の一行になる"
- type: depends_on
  target: K2536
  note: "全 51840 元の列挙と厳密な跡 oracle（e6.py）をそのまま使う。25 類の分割も同じ"
- type: depends_on
  target: K2537
  note: "t の 9 値と 27 直線の置換の辞書。本項は t の値ではなく類の実現性を扱う"
- type: related
  target: K2587
  note: "25 類の表。本項は『どの類が sixer で実現できるか』を 11 類と確定する（残り 14 類は sixer では出ない）"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/sixer.py
  role: solver
  note: "27 直線の sixer（6 本ずつ交わらない）と double six の全列挙、安定化群、周期型による類分割"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "33 ゲート。SIXER/*、DOUBLE/*、CHARACTER/*、LATTICE/*、CLASSES/*、WITNESS/*"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/model.json
  role: data
  note: "sixer 72 本・double six 36 個、安定化群の位数、S₆ 上の跡の重複度、25 類の (位数, 周期型, 跡, サイズ, 固定する sixer 数, S₆ に入るか)、周期型の衝突表"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/mutants.json
  role: data
  note: "変異テスト（無変異の対照を含む）"
---

## 主張

`NS = Z^7`、形式 `diag(1,−1^6)`、`h = 3H − Σe_i`（`h·h = 3`）のモデルで 27 直線を扱う。
`W(E₆)` は位数 51840 で 27 直線に忠実に作用する（`K2536`）。

- **sixer** = 27 直線のうち 6 本で互いに交わらないもの。**全 72 個**。
- **double six** = 12 本の分割 `{A, B}` で、`A` も `B` も sixer で、`a_i` が `B` の 5 本と交わり
  ちょうど 1 本（`b_i`）と交わらない、が完全マッチングになるもの。**全 36 個**。
  72 個の sixer はどれも唯一の double six の半分になっている。
- 1 つの sixer の安定化群は位数 **720** で、6 本への作用が忠実（720 個の相異なる置換）なので
  `Stab(sixer) ≅ S₆`。double six の安定化群は位数 **1440** で、これは丸 131 に
  「`S₆` に `2l−Σe` の反射を 1 本足すと位数 1440 の部分群になる」として偶成した群と
  **集合として一致する**（あの近道は double six の安定化群だった）。

そのうえで、`σ ∈ S₆ = Stab(sixer)`、`m(σ) = σ` が sixer の 6 本のうち固定する本数、とすると

```
tr(σ | NS) = m(σ) + 1        （720 元すべてで、例外 0）
```

## なぜ `m+1` か

`NS ⊗ Q = Qh ⊕ (h^⊥ ⊗ Q)` で `h` は `σ` 不変だから `tr = 1 + tr(σ|E₆)`。あとは `tr(σ|E₆)` を
計算すればよい。`h^⊥` は `E₆` 格子（判別式 3）で、次の 2 つの部分格子が入る:

- `A₅ = {x_0 = 0, Σ_{i=1..6} x_i = 0}`（根は `e_i − e_j` の 30 本、判別式 6）
- `A₁ = Z·(2l − Σe_i)`（根は `±(2l−Σe_i)` の 2 本、判別式 2）

`A₅ ⊥ A₁` で、`A₅⊕A₁` は階数 6・判別式 12。`E₆` の判別式は 3 なので指数は
`√(12/3) = 2`。したがって `E₆ ⊗ Q = (A₅ ⊕ A₁) ⊗ Q` で、`σ` は両辺に保たれる。

`σ` は `e_1..e_6` の置換なので `A₅` には「6 点の置換表現から自明成分を引いたもの」として作用し
`tr(σ|A₅) = #Fix(σ) − 1`。`A₁` の生成元 `2l − Σe_i` は `e_i` について対称なので `σ` は `A₁` に
**自明に**作用し `tr(σ|A₁) = 1`。よって

```
tr(σ|E₆) = (#Fix(σ) − 1) + 1 = #Fix(σ),    tr(σ|NS) = 1 + #Fix(σ) = m(σ) + 1.
```

幾何的には `m` は「sixer のうち `F_q` 有理な直線の本数」であり、`P²` を 6 点で blow up すると
有理点 1 個あたり `q` 点増える（非有理な点は `F_q` 点を増やさない）ので
`#X(F_q) = q²+q+1+mq`、すなわち `t = m+1`。`K2530` の則と一致する。

## 系

1. `S₆` 上の `t` は `{1,2,3,4,5,7}`。重複度は `1:265, 2:264, 3:135, 4:40, 5:15, 7:1`（和 720）。
   とくに **`t = 6` は出ない**: `m = 5` は「6 点の置換がちょうど 5 点を固定する」ことを
   要求するが、残り 1 点も固定されてしまうので不可能。`K2530` で `m = 5` が出なかった理由は
   これで、`t ≠ 6` の `S₆` 側の説明にもなっている（`K2537` の 9 値のうち 6 が欠ける理由の一部）。
2. **`t ∈ {−2,−1,0}` の曲面は Galois 安定な sixer を持たない。** `t` がこの 3 値なら
   `Frobenius` は `S₆` に入らないので、安定な sixer が存在しない。したがって `P²` への
   有理 blow-down も存在しない。`K2536`/`K2537` の 9 点・16 点曲面（`t = −2`）がまさにそうで、
   「有理直線が 1 本も無い」だけでなく「6 本の交わらない有理直線の Galois 安定族も無い」。
3. 25 類のうち `S₆` に入る（= sixer を固定する）のは **11 類**ちょうど。これは `S₆` の類の数
   11 と一致し、その 11 類の `t` は `{1,2,3,4,5,7}`、残り 14 類の `t` は `{−2,−1,0,1,2,3}`
   （`1,2,3` は両側に出る）。**同じ `t` でも sixer を持つかどうかは決まらない。**
4. 周期型は類を決めない。実際 `(3,3,3,3,3,3,3,3,3)` は `t = 1`（`S₆` の 2 個の 3-サイクル）と
   `t = −2`（9 点曲面）の 2 類、`(6,6,6,6,3)` は `t = 2, 1, −1` の 3 類、
   `(2^12,1^3)` と `(4,4,4,4,4,2,2,2,1)` はそれぞれ `t = 1` と `t = −1` の 2 類を持つ。

## 検証

- ゲート 45 個、失敗 0 個（`run.py`。うち本項の主張は 34 個、残りは 6 点の一般位置の閾値）。とくに `SIXER/count_is_72`、`SIXER/double_six_count_is_36`、
  `SIXER/stabiliser_is_S6_faithful_on_the_sixer`、`DOUBLE/stabiliser_order_is_1440`、
  `DOUBLE/round131_accidental_group_is_the_double_six_stabiliser`（集合一致）、
  `CHARACTER/t_equals_fixed_plus_one_on_all_720`、`LATTICE/A5_plus_A1_has_index_2_in_E6`、
  `CLASSES/exactly_11_classes_meet_the_sixer_stabiliser`。
- テスト 20 個（`python -m unittest test_sixer`）。
- 変異テストは無変異の対照を通した上で実行（`output/mutants.json`）。とくに
  「double six の規則を『5 本と交わる』から『1 本と交わる』に変える」変異は、構築中に実際に
  踏んだ誤りで、double six が 0 個になって落ちる。
- `K2530` の `m ∈ {0,1,2,3,4,6}` と本項の `m` の値域は一致する（`m = 5` が不可能な点も含めて）。

## 限界

- `S₆` の 11 類のうち、明示的な曲面で類まで同定できているのは 3 類（単位元、`(2^12,1^3)` の
  `t = 1`、`(6,6,6,6,3)` の `t = 1`）だけ。残り 8 類は「対応する点の軌道型を持つ 6 点配置を
  blow up すれば実現する」という構成の存在でしか押さえていない（`K2586`）。
- 安定化群の型（`S₆`、位数 1440）は `e6.py` の群列挙に依拠する。丸 131 の 1440 群との一致は
  集合比較で確認したが、`S₆ ⊂ W(E₆)` の古典的同定そのものは前提。
- 標数 3 は除く。
- `t = 6` が出ないことは `S₆` 側では説明できたが、`S₆` の外の 14 類については別の議論が要る
  （`K2537` の全列挙が与える）。
