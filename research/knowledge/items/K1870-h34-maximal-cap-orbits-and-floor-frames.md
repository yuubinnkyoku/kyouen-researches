---
id: K1870
title: "H(3,4) の極大 cap は PΓU(4,2) で 4 軌道 — 点側 5:216（|stab| 240）, 7:4320（12）, 9:40（1296）+ 9:160（324）、直線側 5:216（240）, 6:72（720）。床 class は frame で、10 本の secant の第 3 点が相補 3 点と共線になる全単射を与える"
kind: computation
status: computed
topics: [geometry, maximal-safe, search-methods]
aliases:
- orbit decomposition of the maximal caps of H(3,4)
- four orbits of maximal partial ovoids of H(3,4)
- the 216 and 4320 are single orbits with stabilisers 240 and 12
- floor class of H(3,4) consists of frames
- secant third points of a 5-cap meet the complementary three points
- the two 216 families are not conjugate
relations:
- type: extends
  target: K1867
  note: "K1867 は両側の完全なサイズ別 census（5:216, 7:4320, 9:200 / 5:216, 6:72）を出したが、軌道分解は未計算と明記した。本項がその分解を与える。さらに K1867 が「216 = 216 の理由は未解明」と記録した点を否定的に解決する：両側の stabilizer は PΓU で共役でないので、群同変な全単射は存在しない（下の『両側 216』）"
- type: related
  target: K1866
  note: "K1866（Theorem D）は床 k = s+1 で n_{t+1} = s(s+1)/t を強制する。q=2 では n_3 = qk = 10。本項はその 10 点の正体を与える：10 本の secant それぞれの第 3 の H 点であり、各点は cap のうち相補な 3 点と共線。したがって n_3 = C(5,2) には組み合わせ的な理由がある"
- type: related
  target: K1869
  note: "本項の軌道分解は K1869 の転送定理の入力になっている（点側 support {5,7,9} と直線側 {5,6} の不一致が H(3,4) の非自己双対性を導く）。また本項の位数 240 の非同値性は、K1869 が扱わない『群同変な全単射の存在』を否定する補足になっている"
- type: related
  target: K1827
  note: "K1827 の q=2『最大 cap 6 個』は doily の ovoid の個数で、本項の制御実験（両側 {3:20, 5:6}）と一致する。H(3,4) の 200 ovoid とは別の盤なので混同しないこと"
artifacts:
- path: research/experiments/h34-equality-class-20261208/run.py
  role: verifier
  note: "群を列挙し（|GU|=77760, |PU|=25920, |PΓU|=51840、すべて incidence を保つことを全数検査）、strata 節で orbit–stabiliser を計算し、two_216 節で両 stabilizer の点集合・直線集合への軌道多重集合を比較し、floor_class 節で frame 性と secant 第 3 点の全単射を全数検査する"
- path: research/experiments/h34-equality-class-20261208/test_equality_class.py
  role: verifier
  note: "15 tests。test_point_side_matches_round_56 / test_line_side_matches_round_56 が round 56 の output/h34.json と数を突き合わせる較正、test_group_orders_match_the_elementary_formula が列挙結果と公式 |GU(4,2)| = q^6(q+1)(q²−1)(q³+1)(q⁴−1) = 77760 の一致、test_two_240s_are_not_conjugate が [30,10,5] 対 [20,15,10] を確認"
- path: research/experiments/h34-equality-class-20261208/output/h34-orbit.json
  role: data
  note: "全結果。sha256 7ca5e9528098e832970ccaeda696409def8d50b32f64d487ac1ae69ff5983c54。2 回実行で同一"
scope: "q = 2 の H(3,4)（45 点 27 直線、GQ(4,2)）とその双対盤 GQ(2,4)（27 点）。群は PΓU(4,2) = PU(4,2) ⋊ Gal(GF(4)/GF(2))、位数 51840。Aut(H(3,4)) = PΓU(4,2) を仮定せず、census から出る結論だけを述べる。q ≥ 3 については何も言わない。"
evidence: "群の構成: h(x,y) = Σ x_i^q y_i に対し列が正規直交する 4×4 行列を列挙（77760 個）、射影類に落として 25920 個（PU）、Frobenius v ↦ v^q を加えて 51840 個（PΓU）。公式 q^6(q+1)(q²−1)(q³+1)(q⁴−1) = 77760 と一致し、51840 個すべてが point graph の incidence を保つことを全数検査した。軌道分解は orbit–stabiliser で行う：部分群閉包で得た block は軌道の和なので、block サイズが |G|/|stab| に等しいことを確認すれば block は 1 軌道。結果: 点側サイズ 5 = 216（|stab| 240、216 = 51840/240、1 軌道）、サイズ 7 = 4320（|stab| 12、1 軌道）、サイズ 9 = 40（|stab| 1296）と 160（|stab| 324）の 2 軌道。直線側サイズ 5 = 216（|stab| 240、1 軌道）、サイズ 6 = 72（|stab| 720、1 軌道）。サイズ 9 の 40 は span rank 3（平面内）で K1867 の平面 ovoid 40 と一致し、160 は rank 4 で Brouwer–Wilbrink の tripod に対応する。床 class の幾何: 216 個すべてについて span rank 4、同一平面に載る 4 点集合は 0 個（frame）、profile は (n_1,n_3) = (30,10) で K1866 の強制値と一致。各 secant（10 本）は H(1,q²) が q+1 = 3 点だから第 3 の H 点をちょうど 1 個もつ。この 10 点は 216 個すべてで相異なり、各点は cap のちょうど相補な 3 点と共線（216 × 10 = 2160 件、全数一致）。よってその 10 点は n_3 = 10 の点集合そのもので、10 pair と 10 個の相補 3 点の全単射が成り立つ。両側 216: 点側 5-cap の stabilizer（位数 240）の 45 点上の軌道は [30,10,5]、直線側 5-cap の stabilizer（同じく 240）は [20,15,10]。共役は軌道多重集合を保つので両者は PΓU で共役でない。したがって両 216 の間に群同変な全単射は存在せず、個数の一致は数値的偶然である（両方が位数 240 の単一軌道であることは 51840/240 = 216 から自動）。較正: 点側・直線側スペクトルが round 56 の output/h34.json と一致、|GU|/|PU| が公式と一致、40/160 が Brouwer–Wilbrink と一致、doily 両側 {3:20,5:6} が K1827 と一致、2 回実行で sha256 同一。文献: 床 q²+1 の極大 partial ovoid の存在は偶数 q で Cossidente–Korchmáros、下界は De Winter–Kleiss–Metsch–Storme Result 2.1（q 偶数で |C| ≥ q²+1）で既知。本項の 216 という個数と単一軌道性、4320 の単一軌道性、frame 性、secant 全単射、両 240 の非共役性は 2026-12-08 の検索では見つからなかった（[NF]）。"
---

## 盤と群

`H(3,4)` は `PG(3,4)` 内の Hermite 曲面で `GQ(4,2)`：45 点、27 直線。双対盤
`GQ(2,4)` は 27 点、45 直線。群は

```
|GU(4,2)|   = 77760   (列挙で確認、公式 q^6(q+1)(q²−1)(q³+1)(q⁴−1) と一致)
|PU(4,2)|   = 25920   (= |PSp(4,3)|)
|PΓU(4,2)|  = 51840   (Frobenius v ↦ v^q を加えたもの)
```

51840 個すべてが point graph の incidence を保つことを全数検査した。
Frobenius は `PU` に入らない（semilinear なので）が incidence は保つ。

## 軌道分解

orbit–stabiliser による。部分群閉包で得た block は軌道の和なので、
block サイズ = `|G|/|stab|` を確認すれば block はちょうど 1 軌道になる。

| 盤 | サイズ | 個数 | `\|stab\|` | 軌道数 | 幾何 |
|---|---:|---:|---:|---:|---|
| `H(3,4)` 点側 | 5 | 216 | 240 | 1 | span rank 4、frame |
| | 7 | 4320 | 12 | 1 | span rank 4、coplanar 4-subset がちょうど 3 |
| | 9 | 40 | 1296 | 1 | span rank 3 = 平面 ovoid（Brouwer–Wilbrink） |
| | 9 | 160 | 324 | 1 | span rank 4 = tripod |
| `GQ(2,4)` 点側 | 5 | 216 | 240 | 1 | |
| | 6 | 72 | 720 | 1 | |

点側 4 軌道、直線側 2 軌道。**サイズ 7 の 4320 が単一軌道**（stabilizer 位数 12）
であることが、`K1867` が「profile が一意」とだけ記録した事実の構造的な理由である。

## 床 `k = q²+1 = 5` の等号 class

216 個すべてについて成り立つ（全数）。

* `PG(3,4)` 全体に張る（span rank 4）。
* **frame**：どの 4 点も同一平面に載らない（coplanar 4-subset = 0）。
* profile は `(n_1, n_3) = (30, 10)`。`K1866` の強制値 `(qk(q²−1), qk)` と一致。
* 10 本の secant はそれぞれ第 3 の `H` 点を通る（直線上の `H` 点は `q+1 = 3`
  個だから、両端のほかにちょうど `q−1 = 1` 個）。この 10 点は**すべて相異なり**、
  各点は cap のうち**ちょうど相補な 3 点**と共線（216 × 10 = 2160 件、全数一致）。

最後の性質は `K1866` の `n_3 = 10` に組み合わせ的な理由を与える：
10 個の pair と 10 個の相補 3 点の間の全単射である。10 点はまさに `n_3 = 10`
の点集合になっている。

## 両側 216 は構造的な一致ではない

`K1867` が未解明と記録した点。もし一致が構造的なら群同変な全単射があり、
点 stabilizer は共役でなければならない。実際は

```
点側 5-cap の stabilizer の 45 点上の軌道 : [30, 10, 5]     （位数 240）
直線側 5-cap の stabilizer の 45 点上の軌道: [20, 15, 10]   （位数 240）
```

で不一致。共役写像は軌道の多重集合を保つので、**両 stabilizer は `PΓU` で
共役でない**。よって群同変な全単射は存在せず、`216 = 6³ = 216` は数値的な
偶然である。両方が位数 240 の単一軌道であること自体は `51840/240 = 216` から
自動で、説明にはならない。

## 検証

| 検査 | 結果 | 出所 |
|---|---|---|
| `\|GU\|`、`\|PU\|`、`\|PΓU\|` | 77760, 25920, 51840 | 列挙と公式の一致 |
| 全群要素が incidence を保つ | 51840 件すべて `True` | 本実験 |
| 点側・直線側スペクトル | `{5:216,7:4320,9:200}`、`{5:216,6:72}` | round 56 `output/h34.json` と一致 |
| 平面 ovoid 40 / 非平面 160 | 一致 | Brouwer–Wilbrink、`K1867` |
| doily 両側 | `{3:20, 5:6}` | `K1827`、`K1462` |
| 2 回実行 | `sha256` 同一 | `output/h34-orbit.json` |

## 限界

* `q = 2` のみ。`q = 3`（`H(3,9)`、280 点）は軌道分解も未計算で、そもそも
  床 `q²+1 = 10` が達成されるかが未決定（`K1866`、round 56）。
* frame 性と secant 全単射は `q = 2` の全数観察であって、一般 `q` の証明ではない。
* 位数 240 の部分群が `PΓU` 内で何個の共役類に分かれるかは未計算。
  本項が言うのは「この 2 つが共役でない」ことだけ。
* `Aut(H(3,4)) = PΓU(4,2)` を仮定していない。もし `Aut` が真に大きければ
  軌道はさらに合体しうる（本項の軌道数は `PΓU` に対する数）。
