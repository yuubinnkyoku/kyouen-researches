---
id: K2123
title: "余不変複体・自由商・不変複体の整ホモロジーは三つとも異なる — 自由階数と奇数部分は一致するが 2 進部分は動き、30 行中 11 行で C_H は両方と違う群になる"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "H_*(C_H) computed integrally on the 32-row grid: the odd-primary part agrees with the free quotient L on all 30 known rows, the free rank agrees, and the 2-primary part generally does not"
- "on 11 of 30 rows the coinvariant complex has an integral homology type different from both the free quotient and the invariant complex"
- "W(3,3)/Delta/G is one line of the theorem: H_*(L) = Z + Z/12, H_*(C_H) = Z + Z/6, H_*(C^H) = Z + Z/3, so the odd Z/3 survives and the 2-part runs Z/4, Z/2, 0"
- "round 88's W(3,3)/M under Sylow 3 example is misplaced: both halves carry Z/9 + 7 x Z/3, in degrees 2,4,5 against 0,1,2,3"
- "every torsion prime of every homology vector in the grid divides the order of the group acting, on 90 vectors"
- "余不変複体と自由商と不変複体の整ホモロジーは三つとも違う。階数と奇数部分だけが一致する"
relations:
- type: depends_on
  target: K2122
  note: "整ホモロジーの算法。本項はその出力"
- type: verifies
  target: K2118
  note: "K2118 の「奇数部分は一致する」という主張を、H_*(C_H) を実際に計算して 30/30 行で確かめた"
- type: related
  target: K2119
  note: "round 88 の表と同じ 32 行。C^H 側の値は K2119 の成果物から読んでいる"
artifacts:
- path: research/experiments/w3q-coinvariant-integral-20261211/output/integral.json
  role: data
  note: "30 行の整ホモロジー（2 行は null）、経路（computed / dead-free 恒等 / skipped）、6 つのゲートの結果、digest 2afa262380c7858a3e497b1b3b6049a405402b8360a22bc5a31cb676024c8c0a"
- path: research/experiments/w3q-coinvariant-integral-20261211/run.py
  role: source
  note: "駆動部。ブロック関係、基底順序不変性、階数、奇数部分、mod-2 Betti をゲートにし、セル数の予算で計算経路を決める"
---

# 計算

K2122 の算法で、round 88 と同じ 32 行（4 盤 × 2 側 × `{G, Sylow2, Sylow3, Sylow5}`）の
`H_*(C_H)` を整係数で計算した。20 行は厳密に計算し、10 行は死んだ軌道が無いので
`C_H = L` の恒等で与え、2 行（`H(3,4)/Δ/Sylow2` の 1033 セルと `H(3,4)/M/Sylow2` の
725 セル）は予算外として skipped と記録した。恒等は近似ではなく、
`verify.py` は死んだ軌道を持つ行でこの経路を拒否する。ただし恒等経路の行では検査する
ベクトルが round 88 の `H_*(L)` そのものなので `H_*(L)` との比較は恒真である。駆動部は
その行を `gates_meaningful: false` と記録し、成果物は `30 / 30` ではなく
`odd_parts_agree_computed = 20` と `odd_parts_agree_by_identity = 10` を別々に出す。

| ゲート | 結果 |
|---|---|
| ブロック関係式と `C = 0` | 32 / 32 行 |
| 自由階数が `H_*(L)` と一致 | 計算 20 / 20 行 |
| 奇数部分が `H_*(L)` と一致 | 計算 20 / 20 行、うち死んだ軌道を持つ 14 行 |
| mod-2 Betti が round 88 の独立計算と一致 | 32 / 32 行 |
| 自明部分群が round 84 を再現 | 2 / 2 側 |
| 基底順序の反転で不変 | 予算内 18 / 18 行 |

## 三つ組

`H_*(L)`・`H_*(C_H)`・`H_*(C^H)` は同じ複体から出る三つの群である。自由階数は
決して食い違わない。奇数部分も `C_H` と `L` の間では決して食い違わない（K2118）。
それ以外は安定でない。

| 盤 / 側 / `H` | `H_*(L)` | `H_*(C_H)` | `H_*(C^H)` |
|---|---|---|---|
| `doily/Δ/G` | `Z` | `Z ⊕ Z/2`（2 次） | `Z` |
| `doily/Δ/Sylow2` | `Z` | `Z ⊕ (Z/2)^4`（2 次） | `Z ⊕ Z/2 ⊕ Z/4`（0 次） |
| `W(3,3)/Δ/G` | `Z^3 ⊕ Z/12` | `Z^3 ⊕ Z/6` | `Z^3 ⊕ Z/3` |
| `H(3,4)/Δ/G` | `Z ⊕ Z/18` | `Z ⊕ (Z/2)^4 ⊕ Z/18`（2/4/6 次） | `Z ⊕ Z/30` |
| `H(3,4)/M/G` | `Z ⊕ Z/9` | `Z ⊕ Z/9 ⊕ (Z/2)^2` | `Z ⊕ Z/6` |
| `GQ(2,4)/M/Sylow2` | `Z ⊕ Z/2 ⊕ Z/2` | `Z ⊕ (Z/2)^5`（2/3/5 次） | `Z ⊕ Z/2 ⊕ Z/8`（0 次） |

`W(3,3)/Δ/G` が定理を一行で示している。奇数 `Z/3` は三つとも同じで、2 進部分だけが
`Z/4`・`Z/2`・`0` と動く。mod-2 の計算が奇数類を見ないこと、片側だけの整計算が
もう片側の 2 進部分を見ないことが、この一行に現れている。

30 既知行の内訳は、`C_H = L` が 19 行、`C_H = C^H` が 5 行（いずれも `C_H = L` でも
ある）、**両方と違う**のが 11 行。

## round 88 の記述の訂正

round 88 の README は `W(3,3)/M`（Sylow 3）を「死んだ軌道なしで、余不変側 `7 × Z/3`
に対し不変側 `Z/9 ⊕ 7 × Z/3`」と書いたが、両側とも `Z/9 ⊕ 7 × Z/3` を持つ。次数が
余不変側 2, 4, 5 次、不変側 0, 1, 2, 3 次で違うだけである。しかもこの行は grid 全体で
**唯一**「総 torsion の多重集合が一致し、配置だけが違う」行であって、round 88 が
主張したいことの最も典型でない例を選んでいた。doily の例（`doily/M/Sylow3`：
`L` は torsion なし、`C^H` は `Z/3`）は正しく、そちらが良い例である。

## grid が検証しないこと

grid の 90 本のホモロジーベクトルすべてで、torsion の素因子は作用群の位数を割る。
これは 32 行の観察であって定理ではなく、機構も本ラウンドでは分かっていない。
そのため局所化 `H_*(C_H) ⊗ Z[1/|H|] ≅ H_*(C^H) ⊗ Z[1/|H|]` は依然としてこの grid で
中身を持たない：Sylow 2 の 6 既知行はどちら側にも奇数 torsion を持たず、Sylow 3 の
8 行は 2 も 5 も持たない。round 88 は「grid の群位数がすべて 2, 3, 5 で割れるから
検証不能」と書いたが、より正確には、Sylow 行は局所化を適用可能にするのに torsion が
単色のままである。

## 限界

2 進部分の指数は K2122 の算法自身しか与えない。自由階数と mod-2 次元では決まらず、
独立な第二算法を本ラウンドは書いていない。基底順序の反転は 20 計算行のうち 18 行で
確かめ、残る 2 行は順列予算外である。
