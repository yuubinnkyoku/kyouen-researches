---
id: K1465
title: "W(3,3) のブロッキング数は 11 — 最小ブロッキング集合は 360 個の C(P,U)（単一 Sp(4,3) 軌道）、最大の直線を含まない集合は 29 点"
kind: proposition
status: computed
topics: [geometry, maximum-safe, statistics, certificates]
aliases:
- blocking number of W(3,3) equals 11
- 360 minimum blocking sets of GQ(3,3)
- largest line-free set of W(3,3) has 29 points
relations:
- type: depends_on
  target: K1463
  note: W(3,3) の最大 partial ovoid が 7 であること（サイズ 10 の ovoid が無いこと）を使う
- type: related
  target: K1365
  note: 補集合双対性。極大安全集合と極小ブロッキング集合の対応
- type: related
  target: K1466
  note: 一様盤のブロッキング数クロスボード表
artifacts:
- path: research/experiments/w33-blocking-20261201/scripts/w33_blocking_family.py
  role: solver
  note: C(P,U) 構成の生成と検証（360 個、各 11 点、全直線と交わり、最大交点数 2）
- path: research/experiments/w33-blocking-20261201/output/w33_blocking_family.json
  role: data
  note: 下界（最大 partial ovoid 7）と上界（360 個の 11 点ブロッキング集合）の検証結果
- path: research/experiments/w33-blocking-20261201/independent_struct2/result.json
  role: certificate
  note: 360 個の完全列挙、C(P,U) との全単射、Sp(4,3) 単一軌道（360・144 = 51,840）
- path: research/experiments/w33-blocking-20261201/independent_dual/result.json
  role: certificate
  note: Q(4,3) の双対模型と ILP による独立再計算（tau 11、360 個）
- path: research/experiments/w33-blocking-20261201/independent_near/result.json
  role: certificate
  note: サイズ別ブロッキング集合数（10 が 0、11 が 360、12 が 10,480、13 が 193,360）
- path: research/experiments/w33-blocking-20261201/independent_maxset/result.json
  role: certificate
  note: 直線を含まない最大集合 29 点と 360 個の独立計算
- path: research/experiments/w33-blocking-20261201/independent_machinery/result.json
  role: verifier
  note: 最小ヒッティング集合エンジンを既知の 3 盤（doily 5/6、PG(2,3) 4/13、AG(2,4) 7/1,120）で検証
- path: research/experiments/w33-blocking-20261201/independent_audit2/AUDIT.md
  role: verifier
  note: 本項の 45 主張を成果物と突き合わせた独立監査（下界・構成・360 個・軌道をすべて再計算）
- path: research/experiments/w33-blocking-20261201/independent_lit/LIT.md
  role: source
  note: 既知の下界 q²+1+(q−1)/3 と q²+q 構成の文献整理（要旨のみ確認）
scope: W(3,3) = GQ(3,3)（40 点、40 直線、各直線 4 点）。全直線と交わる点集合の最小サイズ tau、最小ブロッキング集合の全数と構造、および s = 3（直線を 1 本も含まない）ゲームの最大安全サイズ K と極値集合の個数。
evidence: 下界は incidence 数え上げ 4b ≥ 40 から b ≥ 10、等号はどの 2 点も非共線な 10 点（ovoid）を要求するが、W(3,3) の最大 partial ovoid は 7 なので b ≥ 11（K1463）。上界は明示構成 C(P,U) で、40 点の各 P と極平面 perp(P) 内の P を通らない射影直線 U（各 9 本）から 360 個の 11 点集合が得られ、すべてが全直線と交わり（各直線とは高々 2 点で交わる）、互いに相異なる。よって tau = 11、K = 40 − 11 = 29。完全性はサイズ別全数（10 が 0、11 が 360）を 2 実装と ILP で確認し、360 個がちょうど C(P,U) 族と一致すること、Sp(4,3) の単一軌道（サイズ 360、固定群 144）であることを確認した。
---

# W(3,3) のブロッキング数 11

## 盤

点は `F_3^4` の 1 次元部分空間 40 個、直線はシンプレクティック形式
`B(x,y) = x_0 y_1 − x_1 y_0 + x_2 y_3 − x_3 y_2` に関する等方 2-空間 40 個（各 4 点）。
1 点は 4 直線上にあり、2 点は高々 1 直線を共有する。
全射影直線（2 次元部分空間）は 130 本で、うち 40 本が自己双対（= 直線）、90 本が非退化。

## 下界（証明）

`b` 点のブロッキング集合は高々 `4b` 本の直線を覆うので `4b ≥ 40`、すなわち `b ≥ 10`。
等号 `b = 10` では 40 個の incidence がすべて相異なる必要があり、10 点はどの 2 点も
非共線でなければならない。それはサイズ 10 の ovoid だが、W(3,3) の最大 partial ovoid は
7 である（K1463、40,055 個の全列挙）。よって **`tau ≥ 11`**。
（サイズ 10 のブロッキング集合が存在しないことは、ブロッキング集合の全数計算でも
直接確認されている: サイズ 10 は 0 個。）

## 上界（明示構成）

点 `P` と、`P` の極平面 `perp(P)`（13 点）の内部にあり `P` を通らない射影直線 `U`（4 点）に対し

```
C(P,U) = (perp(P) \ (U ∪ {P}))  ∪  (perp(U) \ {P})
```

と置く。`|perp(P) \ (U ∪ {P})| = 13 − 4 − 1 = 8`、`|perp(U) \ {P}| = 4 − 1 = 3` なので
`|C(P,U)| = 11`。各 `P` について `U` の選び方は 9 通り（`perp(P)/P` の 2 次元空間の
射影直線の数）なので、`40 × 9 = 360` 個の集合が得られる。

- この 360 個は互いに相異なる（全単射）。
- どれも全 40 直線と交わる。しかも**どの直線とも高々 2 点で交わる**ので、
  11 点集合は cap（3 点共線なし）でもある。
  `P` を通る 4 直線はそれぞれ 2 点で交わり、残り 36 直線は 1 点で交わる。
- したがって `tau ≤ 11`。

下界と合わせて **`tau(W(3,3)) = 11`**、そして補集合双対性（K1365）より
**直線を 1 本も含まない最大集合は `40 − 11 = 29` 点**、その極値は 360 個の補集合。

## 完全性と対称性

- サイズ別のブロッキング集合の全数: **10 が 0、11 が 360、12 が 10,480、13 が 193,360**。
  2 つの独立な探索木と、ILP（HiGHS, 360 回の求解）が同じ 360 個を返す。
- 11 個の集合はちょうど `C(P,U)` 族と一致し、`Sp(4,3)`（位数 51,840）の**単一軌道**。
  固定群の位数は 144（射影群では 72）で `360 × 144 = 51,840`。
- 11 点集合の同値類は 1 種類だけ: 直線との交わり方のヒストグラムは
  `(0, 36, 4, 0, 0)`（0 点・3 点・4 点で交わる直線は無い）、誘導共線グラフは `4K_2 + 3K_1`。
- 補集合（29 点）の側: 36 直線が 3 点、`P` を通る 4 直線が 2 点を含む。

## 位置づけ（文献との関係）

- 偶数 `q` では `tau(W(3,q)) = q²+1`（ovoid）であることが知られている。
  奇数 `q` では `tau > q²+1+(q−1)/3` という下界が 2001 年に報告されている。
  `q = 3` では `q²+1+(q−1)/3 = 10.67` なので下界は 11 で、本計算は**この下界を達成**する。
- 極平面から極点を除いた 12 点集合 `perp(P) \ {P}` はブロッキング集合なので `tau ≤ q²+q = 12`
  が初等的に分かる。本計算の 11 はこれを 1 だけ改善する。
  つまり **`q²+q` 構成は `q = 3` で最適ではない**。
- `q ≥ 5` の厳密値は本計算の範囲外（文献の下界は `q = 5` で 28）。

## 限界

- 「360 個で尽きる」ことは有限全数計算（と 2 実装・ILP の一致）に基づく。
  下界 11 と明示構成は証明だが、完全性は計算。
- 文献値は要旨レベルの確認で、`q ≥ 5` の比較は未計算。
- `C(P,U)` の記述は「各直線と高々 2 点で交わる」ことを含むため、11 点集合が
  同時に cap でもあるという強い性質を持つ。この現象が一般の `q` で起きるかは不明。
