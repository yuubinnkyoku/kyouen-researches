---
id: K2586
title: "W(E₆) の 25 類のうち sixer で実現できるのは 11 類ちょうど（= S₆ の類）で、残り 14 類は Galois 安定な sixer を持ちえない。明示的な曲面で類まで同定できたのは 4 類（単位元・(2^12,1^3) の t=1・(6,6,6,6,3) の t=1・(3^9) の t=−2）で、同じ点数 1+q²+q を与える 6 類のうち 4 類は有理 blow-down を持ち 2 類は持たない"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- eleven of the twenty-five classes of W(E6) are sixer-realizable, namely the classes of S6
- the same point count 1 + q^2 + q splits into six classes, four with and two without a rational blow-down
- realized Frobenius classes of smooth cubic surfaces over finite fields
relations:
- type: depends_on
  target: K2585
  note: "sixer の安定化群が S₆ であることと、t = #Fix + 1 の文字等式。本項はその実現性への帰結を数え上げる"
- type: depends_on
  target: K2582
  note: "25 類の表と t の曖昧さの表（t=1 に 6 類）を、sixer を持つかどうかで分割する"
- type: related
  target: K2584
  note: "K2584 の Y（F_5 の x³+y³+z³+w³+x²y）の類を (6,6,6,6,3) の t=1・サイズ 4320 と同定した。これは S₆ 側なので有理 blow-down を持つ"
- type: related
  target: K2583
  note: "F_5 の Fermat の対合を (2^12,1^3) の t=1・サイズ 540 と同定した。これも S₆ 側"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/model.json
  role: data
  note: "25 類の (位数, 周期型, 跡, サイズ, 固定する sixer 数, S₆ に入るか) と、明示的な 4 曲面の同定表"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CLASSES/* と WITNESS/* のゲート（11 類・4 証人・3 対 1 の内訳）"
---

## 数え上げ

`K2585` により、Galois 安定な sixer を持つ曲面の Frobenius は `S₆ = Stab(sixer) ⊂ W(E₆)` に入り、
逆に `S₆` の元は対応する点の軌道型を持つ 6 点配置の blow-up で実現する。したがって

- **sixer で実現できる類 = `S₆` に入る類 = 25 類のうち 11 類ちょうど。**
- **残り 14 類は Galois 安定な sixer を持ちえない**（`P²` への有理 blow-down を持たない）。

11 類の内訳（`t` は `tr(σ|NS)`）:

| 位数 | 周期型（27 直線上） | `t` | 類のサイズ | 固定する sixer 数 |
|---|---|---|---|---|
| 1 | `1^27` | 7 | 1 | 72 |
| 2 | `2^6 1^15` | 5 | 36 | 30 |
| 3 | `3^6 1^9` | 4 | 240 | 12 |
| 2 | `2^10 1^7` | 3 | 270 | 12 |
| 4 | `4^5 2 1^2` | 3 | 1620 | 4 |
| 5 | `5^5 1^2` | 2 | 5184 | 2 |
| 6 | `6 3^4 2^3 1^3` | 2 | 1440 | 6 |
| 2 | `2^12 1^3` | 1 | 540 | 2 |
| 3 | `3^9` | 1 | 480 | 6 |
| 4 | `4^5 2^2 1` | 1 | 3240 | 2 |
| 6 | `6^4 3` | 1 | 4320 | 2 |

（11 類のサイズの和は 17371 で、これは sixer を固定する元の総数。二重数え上げで `Σ サイズ × 固定 sixer 数 = 72 × 720 = 51840 = |G|` が成り立つ。表の最後の列はこの恒等式を満たす。）

## 明示的な曲面で類まで同定できたもの

| 曲面 | 体 | 類（位数, 周期型, `t`, サイズ） | `S₆` か | 出典 |
|---|---|---|---|---|
| Fermat `x³+y³+z³+w³` | `F_4`（27 直線有理） | 単位元 `1^27`, `t=7`, 1 | はい | `K2536`/`K2537` |
| Fermat（同上） | `F_5` | `(2^12,1^3)`, `t=1`, 540 | はい | `K2583` |
| `x³+y³+z³+w³+x²y` | `F_5` | `(6,6,6,6,3)`, `t=1`, 4320 | はい | `K2584` |
| 9 点曲面（`F_4`）/16 点曲面（`F_5`） | `F_4`/`F_5` | `(3^9)`, `t=−2`, 80 | **いいえ** | `K2536`/`K2537` |

4 類のうち 3 類が `S₆` 側、1 類が外側。最後の 1 類は「有理直線 0 本」だけでなく
「Galois 安定な sixer も無い」ことが確定する（`K2585` の系）。

## 同じ点数でも分かれる

`K2582` の曖昧さの表で `t = 1`（すなわち `#X(F_q) = 1+q²+q`）を与える類は 6 個ある。
本項の分割では

- `S₆` 側 4 類: `(2^12,1^3)`, `(3^9)`, `(4^5 2^2 1)`, `(6^4 3)`
- 外側 2 類: `(8^8 2 1)`, `(9^9)`

なので **`F_q` の点数が同じ 2 曲面でも、片方だけが有理 blow-down を持ちうる**。
点数は sixer の有無を決めない。同様に周期型も類を決めない（`(3^9)` は `t=1` と `t=−2`、
`(6,6,6,6,3)` は `t=2,1,−1` の 3 類を持つ）。

## 限界

- 11 類のうち明示的な曲面で同定できたのは 3 類だけ。残り 8 類は「軌道型を指定した 6 点配置の
  blow-up」という構成の存在でしか押さえていない（repo 内に 11 曲面はない）。
- 外側 14 類のうち実現が分かっているのは `(3^9)` の `t=−2` の 1 類だけ。残り 13 類が
  有限体上の滑らかな三次曲面の Frobenius として実現するかは未解決。
- 「実現」は「ある `F_q` 上の曲面が存在する」の意味で、与えられた `q` で実現するかは別問題。
- 標数 3 は除く。
