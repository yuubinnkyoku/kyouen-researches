---
id: K2136
title: "H_k(L) の 2 部分が elementary なら、H_k(C_H) が位数 4 の元をもつことと蛇の拡大が分裂しないことは同値。よって round 93 が見た 2 個の Z/4 は継承ではなく拡大が作ったものであり、その次数で錐は分裂しない"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "the snake sequence 0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0 has the 2-primary parts of both ends elementary: the cokernel is a quotient of the elementary group H_k(D), and the 2-part of the kernel is a subgroup of that of H_k(L); the free and odd summands of the kernel are irrelevant because Ext^1(Z,F_2) = 0 and Ext^1(Z/n,F_2) = 0 for odd n, so the extension class lives in Ext^1((Z/2)^b,(Z/2)^c)"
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
  note: "theorem_b の節。extension_created は 2 次数、inherited は空。digest fa104bb242c8d5917d0a8344044132c1c898c872c5b5b9000be53374225ddef9"
- path: research/experiments/w3q-type-obstruction-20261211/README.md
  role: source
  note: "同値の証明と、W(3,3) の 2 行が分裂しないという独立な線形計算との一致"
---

## 主張

round 93 の蛇の列

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0

の**両端の 2 部分**は elementary abelian である。`coker(delta_(k+1))` は elementary な
`H_k(D)` の商、`ker(delta_k)` の 2 部分は `H_k(L)` の 2 部分の部分群だからである。

`ker(delta_k)` 全体は elementary でないことに注意する。`delta_k` の像は 2 群なので、
`H_k(L)` の自由部分と奇数 torsion は `ker(delta_k)` にそのまま入る。しかし
`Ext^1(Z, F_2) = 0` と（奇数 `n` について）`Ext^1(Z/n, F_2) = 0` なので、拡大類は
`Ext^1((Z/2)^b, (Z/2)^c) = (F_2)^(bc)` に住み、自由部分と奇数部分は寄与しない。

`H_k(L)` の 2 部分が elementary（位数 4 の元をもたない）なら両端の 2 部分が elementary に
なる。このとき

    H_k(C_H) が位数 4 の元をもたない  <=>  列が分裂する

が成り立つ。左から右：両端が有限 2 群なので中間項も有限 2 群で、位数 4 の元がなければ
elementary、すなわち `F_2` ベクトル空間だから分裂する。右から左：分裂すれば中間項は両端の
直和で elementary である。

`K2133` の P6 は `H_k(L)` が 2-torsion をまったくもたない場合で、`Ext^1(Z, F_2) = 0` から
分裂が出る。本項目はそれを `H_k(L) = (Z/2)^3` まで広げる。位数 4 が実際に現れるのは
まさにその場合である。

## 帰結 1：census の位数 4 はすべて拡大が作った

`H_k(L)` が位数 4 をもつ次数は 90 次数のうち 2 つある（`W(3,3)/delta/Sylow2` の次数 2 が
`(Z/2)^8 ⊕ Z/4`、`W(3,3)/delta/G` の次数 2 が `Z/12`）。しかし `H_k(C_H)` が位数 4 をもつ
2 次数はいずれもそのような次数ではなく、どちらも `H_3(L) = (Z/2)^3` である。定理はその
2 次数でだけ仮定を要する。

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

- 仮定「`H_k(L)` の 2 部分が elementary」は必要である。`H_k(L)` が `Z/4` をもつ次数では
  位数 4 が継承されうるので同値は言えない。census にはそのような次数が 2 つある
  （`W(3,3)` の 2 行の次数 2）が、いずれも `H_k(C_H)` に位数 4 をもたない次数である。
- 同値が見るのは「位数 4 の元があるか」という二分法だけである。`[2,4]` と `[8]` はどちらも
  非 elementary で、位数も同じ 8 だが、不変因子は違う。したがって本項目は型を与えない。
- 拡大類そのものは計算していない。`Z/4` の存在から非分裂を結論するだけで、`Ext^1` の元を
  同定してはいない。
