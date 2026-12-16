---
id: K2516
title: "2 つの spread が 2 本以上共有するとき、共通線集合はちょうど Q⁺(3,q) の一組の rule になる — 通る二次形式は一意で零点数は (q+1)²。q=3 で 270/270、q=4 で 500/500、q=5 で 500/500。ただし「b から決まる基準の regulus」に一致するのは少数（114/270・61/500・54/500）で、交わらない 2 線を通る regulus は一意でない"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the common lines of two spreads of W(3,q) form a ruling of a hyperbolic quadric"
- "the quadratic form through the common lines is unique and has exactly (q+1)^2 zeros"
- "many reguli pass through a fixed skew pair, and the canonical one from the symplectic form matches only a minority of shared sets"
- "a first test that compared only with the canonical regulus produced a false refutation"
- 共通線は Q+(3,q) の rule
- regulus は一意でない
relations:
- type: extends
  target: K2511
  note: "K2511 は共通線数が {1, q+1} に収まることを示し、監査の「Q⁺(3,3) の一組の rule になる」という構造的説明を未採用のまま限界に記録した。本項はその説明を q=3,4,5 で検証し、採用する。K2511 の数値を書き換えない"
- type: related
  target: K2514
  note: "K2514 のモデルでは b から決まる特定の regulus（スカラー行列の線）が出る。本項はそれが共通線集合と一致するのは少数派だと示す。両者は矛盾せず、交わらない 2 線を通る regulus が複数あることの現れ"
- type: depends_on
  target: K2515
  note: "共通線数が 1 か q+1 であること（K2515 の分布）を前提に、q+1 本の側の構造を同定する。本項は分布の数値には触れない"
artifacts:
- path: research/experiments/w3q-spread-regulus-20261216/spreadmodel.py
  role: solver
  note: "共通線集合を通る二次形式の空間を 10 変数（4 変数の 2 次単項式）の線型方程式で解き、各形式の PG(3,q) 上の零点数を全点について数える。Q⁺(3,q) は (q+1)²、円錐は q²+q+1、楕円型は q²+1 なので零点数で型が分かる"
- path: research/experiments/w3q-spread-regulus-20261216/output/model.json
  role: data
  note: "各 q の (二次形式の次元, 零点数) の分布。q=3 で (1,16)×270、q=4 で (1,25)×500、q=5 で (1,36)×500。canonical JSON で 2 回 byte 一致（sha256 4f8b092a7090b00d00cd688767e5aa13b55467277b5811149555e260063d52ba）"
- path: research/experiments/w3q-spread-regulus-20261216/test_spreadmodel.py
  role: verifier
  note: "18 tests。零点数え上げの較正として x0x1 − x2x3 = 0 の零点数を全点について手で数え (q+1)² と比較する独立検査を含む"
- path: research/experiments/w3q-spread-regulus-20261216/README.md
  role: proof
  note: "判定の根拠（Q⁺ は (q+1)²、円錐は q²+q+1、楕円型は q²+1、degenerate な平面対は skew 対を含まない）、および最初の誤った反証の記録"
---

## 主張

`S, T` を `W(3,q)` の相異なる spread とし、`|S ∩ T| >= 2` とする。

1. `S ∩ T` を全て通る二次形式の空間は 1 次元で、その零点数は `(q+1)²`。よって唯一の
   二次曲面は `Q⁺(3,q)` で、`S ∩ T` はその一組の rule（regulus）。
2. したがって `|S ∩ T| = q+1`。これは K2515 が前提にした「1 か q+1」の `q+1` 側の構造。

## 根拠

- `PG(3,q)` の非退化二次曲面で線を含むのは `Q⁺(3,q)` だけで、その線は 2 つの rule の
  `2(q+1)` 本。同じ rule の 2 本は交わらず、違う rule の 2 本は 1 点で交わる。
  `S ∩ T` は spread の部分集合なので互いに交わらない。よって rule の一部。
- 円錐（階数 3）の線は頂点を通る `q+1` 本だけで skew 対を含まず、平面対（階数 2）も
  skew 対を含まない。ゆえに skew 対を含む二次曲面は `Q⁺` に限る。
- 零点数で型が分かる: `Q⁺` は `(q+1)²`、円錐は `q²+q+1`、楕円型は `q²+1`。

## 結果

| q | 共有 q+1 本の対のうち検査した数 | (二次形式の次元, 零点数) | 期待 |
|:--|:--|:--|:--|
| 3 | 270（全対） | (1, 16) × 270 | 16 = (q+1)² |
| 4 | 500（上限つき） | (1, 25) × 500 | 25 |
| 5 | 500（上限つき） | (1, 36) × 500 | 36 |

## 基準 regulus との一致（K2514 との関係）

K2514 の `{L, M} ∪ {N_{λI}}` は `b` から決まる特定の regulus だが、共通線集合がそれに
一致するのは q=3 で 114/270、q=4 で 61/500、q=5 で 54/500 だけ。残りは別の regulus。
つまり交わらない 2 線を通る regulus は一意でない。

## 担う二次曲面と、交わらない 2 線を通る regulus の個数（査読）

共通線集合を載せる `Q⁺` は一意に決まる（3 本の skew 線が二次曲面を決めるため）。一方
`L, M` だけを固定すると二次曲面は一意でない。査読による数え上げでは `L ∪ M` を通る二次曲面は
`PG(3,q)` の net をなし、`(q+1)²` 個が特異（平面対、skew 対を含まない）、`q(q²−1)` 個が
滑らかな双曲型。よって交わらない 2 線を通る regulus は `q(q²−1)` 個。本項の
「基準 regulus との一致が少数派」はこの個数で説明できる（`q=3` で 24 個中 1 個）。

`b` から決まる特定の regulus `{L, M, N_{λI}}` を載せる二次曲面は
`x₁y₂ − x₂y₁ = 0`（`(x_i)` は `L`、`(y_j)` は `M` の座標）で、これは `J = [[0,1],[1,0]]`
に対応する。

## 誤りの記録

最初の実装は共通線集合を K2514 の基準 regulus とだけ比較し、「114/270 しか一致しないので
監査の説明は偽」と判定した（査読も、基準 regulus を唯一と見る誤りを独立に指摘した）。これは基準 regulus が一意だと暗黙に仮定した誤りで、二次形式を
解いて零点数を数える検査に置き換えたところ 270/270 が `Q⁺` になった。反証は撤回する。
同じ理由で、`q=4` の 4080 対のうち基準 regulus に一致するのは 61/500 標本にとどまる。

## 限界

- 上限つきの標本（q=4, q=5 は 500 対）で、全対ではない。q=3 のみ全数。
- 「2 本以上共有すれば rule 全体を共有する」の一般 q の証明はしていない。本項は計算。
- 二次形式の空間が 1 次元であることは各対で確かめているが、`q` が大きい場合の一様な
  議論は書いていない。
