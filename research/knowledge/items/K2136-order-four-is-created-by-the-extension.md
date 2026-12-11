---
id: K2136
title: "H_k(L) の 2 部分が elementary なら、H_k(C_H) が位数 4 の元をもつことと蛇の拡大が分裂しないことは同値。よって round 93 が見た 2 個の Z/4 は継承ではなく拡大が作ったものであり、その次数で錐は分裂しない"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "the snake sequence 0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0 has both ends elementary abelian: the cokernel is a quotient of the elementary group H_k(D), and the kernel is a subgroup of H_k(L)"
- "if H_k(L)'s 2-primary part is elementary then H_k(C_H) is elementary exactly when the sequence splits, because an elementary abelian group is an F_2-vector space and a short exact sequence of vector spaces splits"
- "so an element of order 4 in such a degree is created by the extension and is a proof that the cone does not split there; none can be inherited from H_k(L)"
- "this strictly extends K2133's P6, which is the case where H_k(L) has no 2-torsion at all; the equivalence covers H_k(L) = (Z/2)^3, which is where the order 4 actually occurs"
- "over the 90 degrees with an integral answer there is not one where H_k(L) already has a Z/4, so every element of order 4 in H_*(C_H) is extension-created; exactly two degrees in ninety: W(3,3)/M/Sylow2 and W(3,3)/delta/Sylow2, degree 3, [2,4,4] against H_3(L) = Z^3 + (Z/2)^3"
- "correction to K2134: describing those two degrees as sitting where H_3(L) already has three Z/2s suggests inheritance, but (Z/2)^3 has no element of order 4"
- 位数 4 は拡大が作る
- 分裂と elementary の同値
- round 93 の帰属の訂正
relations:
- type: depends_on
  target: K2134
  note: "census の 2 次数を説明する。K2134 の帰属（H_3(L) が既に Z/2 を 3 個もつ次数だから）を機構の面で訂正する"
- type: proves
  target: K2133
  note: "K2133 の P6 を、H_k(L) の 2 部分が elementary という仮定まで広げる。P6 は N_k = 0 の場合にあたる"
- type: supports
  target: K2135
  note: "係数で読めないからこそ、両端が elementary という構造だけで位数 4 の存在が判定できる"
artifacts:
- path: research/experiments/w3q-type-obstruction-20261211/obstruct.py
  role: solver
  note: "extension_created と inherited_four が判定。elementary は 2 部分の指数がすべて 1 以下という整数判定"
- path: research/experiments/w3q-type-obstruction-20261211/output/obstruction.json
  role: data
  note: "theorem_b の節。extension_created は 2 次数、inherited は空。digest 3be1fde37f5809d3658eba209679a1d9a17df9db50840a7371abc9dbf86e1811"
- path: research/experiments/w3q-type-obstruction-20261211/README.md
  role: source
  note: "同値の証明と、W(3,3) の 2 行が分裂しないという独立な線形計算との一致"
---

## 主張

round 93 の蛇の列

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0

の両端は elementary abelian である。`coker(delta_(k+1))` は elementary な `H_k(D)` の商、
`ker(delta_k)` は `H_k(L)` の部分群だからである。

`H_k(L)` の 2 部分が elementary（位数 4 の元をもたない）なら `ker(delta_k)` も elementary
なので、両端が elementary になる。このとき

    H_k(C_H) が位数 4 の元をもたない  <=>  列が分裂する

が成り立つ。理由は 1 行である。elementary abelian 群は `F_2` ベクトル空間であり、ベクトル
空間の短完全列は分裂する。逆に分裂すれば中間項は両端の直和で elementary である。

`K2133` の P6 は `H_k(L)` が 2-torsion をまったくもたない場合で、`Ext^1(Z, F_2) = 0` から
分裂が出る。本項目はそれを `H_k(L) = (Z/2)^3` まで広げる。位数 4 が実際に現れるのは
まさにその場合である。

## 帰結 1：census の位数 4 はすべて拡大が作った

積分の答えがある 90 次数のうち、`H_k(L)` が `Z/4` をもつ次数は 1 つもない。したがって
`H_*(C_H)` に現れる位数 4 の元はすべて拡大由来である。実例は 90 次数中 2 次数だけ。

| 行 | 次数 | `Tor H_k(C_H)` | `Tor H_k(L)` | 判定 |
| --- | --- | --- | --- | --- |
| `W(3,3)/M/Sylow2` | 3 | `[2, 4, 4]` | `[2, 2, 2]` | 拡大が作った |
| `W(3,3)/delta/Sylow2` | 3 | `[2, 4, 4]` | `[2, 2, 2]` | 拡大が作った |

## 帰結 2：round 93 の帰属の訂正

`K2134` はこの 2 次数を「`H_3(L)` が既に `Z/2` を 3 個もつ次数である」と記述した。継承を
示唆する書き方だが、`(Z/2)^3` は位数 4 の元を 1 つももたないので、そこから位数 4 が継承
されることはありえない。正しい機構は拡大であり、`Z/4` の存在はその次数で錐が分裂しない
ことの証明である。

## 独立な確認

round 94 は同じ 2 行について、鎖の水準で `0 -> D -> C_H -> L -> 0` が複体として分裂する
かを `F_2` の線形方程式系として独立に解いた（`K2137`）。両行とも分裂しない。予測は蛇の列
の両端から、判定は鎖写像から出ており、入力が違うので一致は両方の検査になる。

## 限界

- 仮定「`H_k(L)` の 2 部分が elementary」は必要である。`H_k(L)` が `Z/4` をもつ次数では、
  位数 4 が継承されうるので同値は言えない。census にはそのような次数が 1 つもないため、
  現時点で反例はないが、反例の不在は仮定の不要性を意味しない。
- 同値が見るのは「位数 4 の元があるか」という二分法だけである。`[2,4]` と `[8]` はどちらも
  非 elementary で、位数も同じ 8 だが、不変因子は違う。したがって本項目は型を与えない。
- 拡大類そのものは計算していない。`Z/4` の存在から非分裂を結論するだけで、`Ext^1` の元を
  同定してはいない。
