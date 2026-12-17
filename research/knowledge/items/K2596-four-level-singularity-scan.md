---
id: K2596
title: "三次曲面の特異点走査は F_q, F_{q²}, F_{q³}, F_{q⁴} の 4 段で足りる — 特異点集合は Galois 安定な直線か高々 4 点だから。F_q だけでは singular の 13% を取り逃す（F_3 で実測）。F_2 で見つかった「F_16 でのみ特異」は 4 段が tight である証拠"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- scanning partial derivatives up to F_{q^4} detects every singular point of a cubic surface
- a cubic surface has at most four singular points, so four extension levels suffice
- checking smoothness over F_q alone misses about one in eight singular surfaces
relations:
- type: depends_on
  target: K2537
  note: "点数の跡公式と滑らかさの関係。本項は『滑らかさの判定をどこまでやれば十分か』を与える"
- type: related
  target: K2594
  note: "F_2 の国勢調査で『点数が類に一致しない曲面』が 8 個見つかり、そのうち 1 個は F_16 でのみ特異だった。本項の 4 段の bound が tight であることの実例"
- type: related
  target: K2595
  note: "構成した 2 曲面の滑らかさは extensions=3（F_2, F_4, F_8）で確認していた。本項により 4 段（F_16 まで）が正しい基準だと分かる。F_2 では F_16 の走査は 4369 点で安い"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/singularity.py
  role: solver
  note: "部分多項式の共通零点を F_q, F_{q^2}, F_{q^3}, F_{q^4} で探し、最初に見つかる段を記録する。q=3 で 120 標本の実測"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/singularity_levels.json
  role: data
  note: "q=3 の実測: 120 標本で level 1 が 100、level 2 が 13"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "SINGULARITY/* のゲート（level 2 の存在 = F_q だけでは足りない、4 段以内で全部見つかる）"
---

## 主張

`X ⊂ PG(3,q)` を三次曲面とする（滑らかとは限らない）。`X` の特異点集合は

- **直線**（`X` がその直線に沿って特異）か、
- **高々 4 点**（古典的事実: 三次曲面の特異点は高々 4 個。node なら最大 4、より悪い特異点ならより少ない）

のいずれかである。どちらの場合も **`F_q, F_{q²}, F_{q³}, F_{q⁴}` の 4 段を走査すれば必ず見つかる**:

- 直線なら Galois 安定（`X` が `F_q` 上定義されているから）で、線形部分空間の Plücker 座標は
  Galois 不変、よって `F_q` 上有理。**段 1 で見つかる。**
- 有限集合なら、Galois 安定なので軌道の次数の和が 4 以下。よって次数 4 以下の軌道があり、
  **段 4 までに見つかる。**

## 実測（F_3）

`q = 3` で無作為な三次形式 120 個を調べると、特異なものが 113 個、そのうち

| 最初に特異点が見つかる段 | 個数 |
|---|---|
| 1（`F_3`） | 100 |
| 2（`F_9`） | 13 |
| 3, 4 | 0 |

**`F_q` だけを走査すると特異曲面の 11.5%（13/113）を取り逃す。** これは「滑らかさの判定に 1 段では足りない」
ことの直接の証拠である。

## 4 段が tight であること（5 例）

`F_2` の国勢調査を「点数列がどの類にも一致しない曲面」の witness を全部残すようにして
900 標本を回すと、5 個が見つかった。**5 個すべてが `F_16`（段 4）でのみ特異**で、特異点は
それぞれ異なる:

| 点数列 | 特異点（`F_16`） |
|---|---|
| `(1,3,1,3)` | `[1:6:2:11]` |
| `(1,3,1,3)` | `[1:2:13:11]` |
| `(1,3,1,3)` | `[1:9:10:6]` |
| `(1,3,1,3)` | `[1:8:7:13]` |
| `(1,3,1,3)` | `[1:9:14:11]` |

どれも「次数 4 の特異点を 1 個持つ」場合で、段 4 が tight であることの独立な 5 例になる。
点数列が 5 個とも同じ `(1,3,1,3)` なのは、次数 4 の特異点を持つ曲面の特徴的な値かもしれない
（本項では証明していない）。

## 元の 1 例

`K2594` の `F_2` の国勢調査で、点数が 25 類のどれにも一致しない曲面が 8 個見つかり、そのうち 1 個は
**`F_16` でのみ特異**だった（`F_2, F_4, F_8` では滑らか）。`F_16 = F_{2^4}` はまさに段 4 で、
**bound が tight** であることの実例になっている（次数 4 の特異点）。

## 検証

- ゲート `SINGULARITY/*`（`run.py`）。段 2 の存在（`F_q` だけでは足りない）、4 段以内で全部見つかる、
  `q=3` の実測値。
- テスト `SingularityTests`。

## 限界

- 「特異点は高々 4 個」は古典的事実として使っている（repo 内で証明していない）。より悪い特異点
  （直線・平面）は別に扱う必要があるが、直線は段 1、平面は `X` が二重平面になって滑らかでないので
  対象外。
- 走査は `PG(3, q^r)` の全点なので、`q^4` が大きいと（`q=3` で `PG(3,81)` = 538,000 点、177 秒）
  高くつく。`q=2` なら `F_16` は 4,369 点で安い。
- 標数 3 は除く。
- 段 4 が tight であることは 5 例で確認したが、次数 4 の特異点を持つことと点数列
  `(1,3,1,3)` の関係は証明していない。
