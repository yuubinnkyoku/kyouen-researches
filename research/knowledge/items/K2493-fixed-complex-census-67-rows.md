---
id: K2493
title: "4 盤の幾何的固定複体 67 行 — 全群は空、Sylow は高々 5 頂点、固定点が最多の類の位数は標数素数。H(3,4) の位数 2 類の固定複体は doily（f=(15,60,80,30,6)・β=(1,0,10,0,0)・1-骨格が doily と同型）で古典的 Baer 部分四辺形の再現、位数 3 類の 9 固定点は最大 cap（9-単体）、W(3,3) の位数 3 類は中心付き平面。χ は共役類の関数だが軌道型の関数ではない（4 型で 1 型が 2 値）"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- 67 rows of geometric fixed complexes on the four boards
- every full collineation group has an empty fixed complex
- every Sylow fixed complex in the table has at most five vertices
- the characteristic prime is the one with the most fixed points on every board
- the H(3,4) involution with 15 fixed points gives the doily's cap complex, f and Betti
- the H(3,4) order-3 element with 9 fixed points fixes a maximum cap
- chi of the fixed complex is a conjugacy class function, not an orbit-type function
- 幾何的固定複体の 67 行
- 全群の固定複体は空
- Sylow の固定複体は小さい
- 標数素数が最大の固定点を持つ
- 固定複体の χ は共役類の関数
relations:
- type: depends_on
  target: K2492
  note: "固定複体の構成（軌道空間の cap 複体）と、ψ = χ−1・Lefschetz 合同式の主張。本項はその 4 盤 67 行の測定値と幾何的同定"
- type: related
  target: K2113
  note: "同じ群・同じ複体の不変鎖複体側の値（W(3,3)/Δ の 2 次 Z/3、H(3,4)/Δ の 4 次 Z/30 と Z/6）。本項の幾何的側は全群で空であり、両者は別の対象だと数値で示す"
- type: depends_on
  target: K1900
  note: "χ(Δ)=11・27・−86・365 と F_2 Betti 数、α。恒等行が Δ を再現することと合同式の右辺に使う"
- type: related
  target: K2115
  note: "Sylow3/Sylow5 の不変行。本項の Sylow 行は同じ部分群を幾何的側から見ており、固定点は高々 2 個・固定複体は高々 5 頂点という対照を与える"
- type: related
  target: K2476
  note: "flag 性と link の census。本項の固定複体が flag であることの背景"
artifacts:
- path: research/experiments/w3q-smith-fixed-20261216/output/fixed.json
  role: data
  note: "67 行 = 恒等 4 + 全群 4 + 素冪位数の共役類 47 + Sylow 12。各行の軌道型・固定点数・cap 軌道数・f-vector・次元・χ・合同式・psi・Lefschetz 総当たり・小さい行の整数 Betti と mod p Betti・共役類サイズ・類内均一性"
- path: research/experiments/w3q-smith-fixed-20261216/output/run.log
  role: data
  note: "同じ実行のログ。Baer 検査（1-骨格が doily と同型、λ=μ=4）と標数素数の集計を含む"
- path: research/experiments/w3q-smith-fixed-20261216/run.py
  role: solver
  note: "13 ゲートすべて通過・57 秒。恒等行が χ(Δ) と dim Δ=α−1 を再現、ψ+1=χ と Lefschetz 総当たり和が全 element 行で一致、合同式が全行と全類メンバーで成立"
- path: research/experiments/w3q-smith-fixed-20261216/brief.md
  role: data
  note: "外部監査ブリーフ（opencode CLI 経由の deepseek-v4.1-flash-free と muse-ember-1.1-free）。どちらも予算内に最終判定を書かなかったため、生ログ output/oc-*.txt は『調査の記録』として保存し、レビュー済みとは主張しない"
---

## 測定

4 盤・全群と Sylow と素冪位数の共役類で 67 行。恒等行は `Δ` 自身を再現し
`χ = 11, 27, −86, 365`・`dim Δ = α−1 = 4, 5, 6, 8` が公表値と一致する（機構のゲート）。

1. **全群の固定複体は空。** 4 盤の共線変換群はすべて点に推移的で、推移的な軌道は cap で
   ないため頂点が 1 つも残らない。同じ作用の不変鎖複体 `C^G` は大きく、K2113 はそこで
   `Z/3`・`Z/30`・`Z/6` を報告している。同じ群・同じ複体で「固定」の 2 つの意味が
   これだけ違う、という最短の実例。
2. **固定点集合は固定点の中の cap ではない。** `W(3,3)` の固定点なし対合は 12 頂点・
   χ=−2、`GQ(2,4)` の固定点なし位数 3 類は 6 頂点・χ=0、逆に `W(3,3)` の Sylow2 は
   固定点 0 で固定複体も空、`H(3,4)` の Sylow2 は固定点 1 個で 1 頂点。
3. **Sylow はほぼ見えない。** 表の Sylow 12 行は固定点が高々 2 個、固定複体が高々 5 頂点
   （2 行は空）。不変側で torsion が住む場所と正反対である。
4. **標数素数が最多の固定点を持つ。** doily 2（7 点）、`GQ(2,4)` 2（15）、`W(3,3)` 3（13）、
   `H(3,4)` 2（15）。
5. **χ は共役類の関数で、軌道型の関数ではない。** 共役は同型な複体を与えるので χ は類内で
   一定（全メンバーで検証）。軌道サイズの型は真に粗く、4 つの型が 2 値を持つ
   （doily の固定点 3 の対合で −1 と 3、`W(3,3)` の固定点 4 の位数 3 で −8 と −2 など）。

## 幾何的同定

- **`H(3,4)` の位数 2・固定点 15**: 固定複体は `f=(15,60,80,30,6)`・`β=(1,0,10,0,0)` で、
  これは doily の `Δ` の f-vector と公表 Betti に一致し、誘導された非共線グラフは
  `(15,8,4,4)` で doily のそれと同型（`graph_isomorphic` が真）。`H(3,4)` の symplectic
  部分四辺形 `W(3,2)=GQ(2,2)`（Baer 対合の固定構造。群は位数 51,840 = 2·|PSU(4,2)| の
  PΓU(4,2)）の再現で、この対合類のサイズは 36 ＝文献が与える部分四辺形の個数に一致する。結果ではなくゲートとして扱う。
- **`H(3,4)` の位数 3・固定点 9**: 9 点は相異なる 2 点が非共線（誘導次数 0）で `α=9`、
  よって最大 cap。固定複体は 9-単体を含み `dim = 8 = α−1` で K2492 の上界を達成する。
- **`W(3,3)` の位数 3・固定点 13**: 誘導共線次数は `{12, 3}`。1 点だけが他の 12 点すべてと
  共線で、残りは 3。これは極平面 `c^⊥ ∋ c`（中心 `c`）で、`13 = q²+q+1`。
- **`H(3,4)` の位数 2・固定点 13**: 誘導次数 `{12, 4}`、`|x^⊥| = 13 = 1 + s(t+1)`。部分四辺形
  ではなく 1 点の perp。
- **`H(3,4)` の位数 5**: 固定点 0 で、5 つの 5-軌道がどれも互いに非整合なため 5 個の孤立頂点。

## 未確立

- 固定複体のホモロジーは面数 600 以下の行だけ厳密に計算した。`H(3,4)` の位数 3・固定点 9
  （1,379 面）は f-vector と χ のみ。
- 位数 5 の 2 つの類が同じ固定複体を与える（`H(3,4)`・`W(3,3)` でも同様）理由は特定していない。
- Sylow 行の固定複体がすべて点の楔である理由（p 群の固定点集合の連結性）は証明していない。
