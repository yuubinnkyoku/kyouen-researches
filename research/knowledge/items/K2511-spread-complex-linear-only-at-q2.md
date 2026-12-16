---
id: K2511
title: "spread 複体（面 = W(3,q) の spread）の面どうしは q+1 本まで線を共有し、線型なのは q=2 だけ: q=3 で交わり {1: 360, 4: 270}、q=5 で {1: 15600, 6: 29250}。二重数え上げ sum_線 C(m,2) = sum_対 |S cap T| が非線型性を無条件に与えるので、round 119 の線型判定法は双対側では q >= 3 で一切使えない（doily だけを見て一般化すると偽定理になる）"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the spread complex of W(3,q) is linear only at q = 2"
- "two spreads of W(3,q) share exactly 1 or q+1 lines"
- "the round-119 linearity criterion is not duality invariant"
- "the doily's spread complex is linear, and that is the only board where it is"
- "spread 複体は q=2 でのみ線型"
- "spread どうしは 1 本または q+1 本の線を共有する"
- "線型判定法は双対側で使えない"
relations:
- type: extends
  target: K2502
  note: "K2502 は 4 盤の Δ 側（面 = 極大 cap）で最大共通点 2,4,6,6 を測り、共線複体 Λ は 5 盤すべて線型だと示した。本項は同じ判定法を線側の spread 複体に当て、q=2 以外では線型でないことを示す。K2502 の値を書き換えない"
- type: related
  target: K2501
  note: "線型な複体は H_d = 0 (d >= 2) で H_1 自由という K2501 の定理。本項はその仮定が双対側で q >= 3 では満たされないことを示す。定理の適用外であって反例ではない"
- type: related
  target: K1971
  note: "K1971 が「spread 複体 = 双対盤の cap 複体」という辞書と Q(4,3) の cap スペクトル・極大 partial spread census を持つ。本項はその辞書を使わず、spread を線の集合として直接列挙し、面の交わり方（線型性）だけを測る。混同しやすいので区別する: 双対盤の cap 複体 Δ(GQ*) の面は**極大** partial spread で、本項の spread 複体（面 = spread のみ）はその真の部分複体であり f-vector も異なる"
- type: related
  target: K1832
  note: "W(3,3) の極大 partial spread のサイズ別個数 5:432, 8:135, 10:36 を外部 census として使う。本項の spread 数 36 はその最大層と一致する（ゲートであって入力ではない）"
artifacts:
- path: research/experiments/w3q-order-splitting-20261217/spreads.py
  role: solver
  note: "W(3,q) を symplectic form から構成し、GQ 公理・線数・spread 数（q²(q²−1)/2）をゲートしたうえで、最小未被覆点で分岐する完全被覆で spread を列挙し、全対の交わりを数える。二重数え上げの両辺もゲート"
- path: research/experiments/w3q-order-splitting-20261217/output/spreads.json
  role: data
  note: "q = 2, 3, 5 の盤・spread 数・交わり分布・二重数え上げの両辺・線型性。canonical JSON で 2 回 byte 一致（sha256 0e95eeb79fc8940de199fa8b5947b6d57745c0d6b204dfed1d5d01e381c52fe6）"
- path: research/experiments/w3q-order-splitting-20261217/audit.md
  role: proof
  note: "3 本の独立監査（subagent referee、opencode deepseek、opencode muse）の判定。線型性の反例、二重数え上げ sum_線 C(m,2) = 1440 > 630 = C(36,2)、regulus（4 本の共通線は Q⁺(3,3) の一組の rule）による構造的理由、q=5 の独立計算、q=2 だけ線型という警告"
---
## 主張

`W(3,q)` の **spread** を、`st+1 = q²+1` 本の互いに交わらない線で全点を覆うものとする。
spread 複体の面は spread（線の集合）なので、round 119 の判定法（面どうしが高々 1 点しか
共有しない）を線側で使うには「2 つの spread が高々 1 本の線しか共有しない」が必要になる。

**(1) 交わりの型.** 相異なる 2 つの spread の共通線の本数は `1` か `q+1` のいずれかである。

**(2) 線型性.** `q = 2` では全対がちょうど 1 本を共有し、spread 複体は線型。`q >= 3` では
共有 `q+1` 本の対が実在するので線型でない。よって round 119 の判定法は双対側では `q=2` でしか
使えない。

**(3) 非線型性の無条件証明（計算に依らない）.** 線 `L` を通る spread の本数を `m_L`、spread の
総数を `S` とすると、対 `({X,Y}, L)` を 2 通りに数えて

    sum_L C(m_L, 2) = sum_{X<Y} |X cap Y| .

線型なら右辺は `<= C(S,2)`。`q = 3` では左辺 `= 40·C(9,2) = 1440 > 630 = C(36,2)`、
`q = 5` では左辺 `= 156·C(50,2) = 191100 > 44850 = C(300,2)`。よってどちらも線型でない。
（訂正: 初版は `156·C(25,2) = 46800` と書いていた。spread 数 300・1 spread 26 本・線 156 本から
`m_L = 50` が強制されるので `C(50,2)` が正しく、`46800` は `m_L = 25` に対応して自分自身の
spread 数と矛盾する。結論は変わらない。`m_L = q²(q−1)/2` の導出と一般の分布は K2515。）
（`q=3` の「1440 > 630」は監査の deepseek が文献値だけから出した議論で、本項の計算と独立。）

## 結果

| q | 点 | 線 | spread 数 | spread の大きさ | 交わり（共有線数 → 対の数） | 線型 |
|:--|:--|:--|:--|:--|:--|:--|
| 2 | 15 | 15 | 6 | 5 | {1: 15} | はい |
| 3 | 40 | 40 | 36 | 10 | {1: 360, 4: 270} | いいえ |
| 5 | 156 | 156 | 300 | 26 | {1: 15600, 6: 29250} | いいえ |

- spread 数は `q²(q²−1)/2` と一致（6, 36, 300）。ゲート。
- 交わりの値は `{1, q+1}` に完全に収まる（`q=3` で 4、`q=5` で 6）。ゲート。
- 二重数え上げの両辺は全 `q` で一致（ゲート）。
- `q=3` の 36 は外部 census（K1832 の極大 partial spread の最大層）と一致。
- 独立監査 2 本（deepseek、muse）と subagent referee が、それぞれ別経路で同じ分布
  （`q=3`: {1:360, 4:270}、`q=5`: {1:15600, 6:29250}）に到達した。

## 限界

- 計算したのは `q = 2, 3, 5` のみ。一般 `q` の「1 か q+1」は本項では証明していない。
  監査の構造的説明は「4 本の共通線がちょうど 4 本の共通 transversal を持ち、それが
  `Q⁺(3,3)` の一組の rule（regulus）になる」というもので、`q=3` では計算と合うが、
  本項の主張としては計算された 3 つの `q` に限る。
- 本項の spread 複体は**面 = spread のみ**の複体である。双対盤の cap 複体 `Δ(GQ*)` は面が
  **極大** partial spread で、`W(3,3)` では 603 面（5:432, 8:135, 10:36）あり、本項の 36 面の
  複体とは別物（K1971 が辞書と f-vector を持つ）。両者を混同すると round 119 の判定法の
  適用範囲を読み違える。
- 「doily だけが線型」は `q=2` の 1 点だけを見た結論ではないが、`q=2` の外では `q=3,5` の
  2 点しか見ていない。`q >= 3` の一般証明は上記の二重数え上げが「共有 `q+1` 本の対が存在する」
  ことを示せないため、計算 2 点に依存する。
- 監査は `W(3,3)` の**厳密な** spread 複体（面 = 36 spread）と `Δ(Q(4,3))` の f-vector が
  異なることも指摘した（前者 `(40,540,3240,7290,...)`、後者 `(40,540,3240,9450,...)`）。
  本項の複体は前者である。
