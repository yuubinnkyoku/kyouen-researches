---
id: K2133
title: "H_k(L) が 2-torsion をもたなければ錐は次数 k で分裂する：H_k(C_H) = coker δ_(k+1) ⊕ ker δ_k。よって位数 4 の元は H_k(L) が既に 2-torsion をもつ次数にしか現れない。次元勘定には mod 2 の連結写像を使わねばならず、積分の連結写像とは Tor 類の分だけ異なる"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "if H_k(L) has no 2-torsion then the extension 0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0 splits, because Ext^1(Z, F_2^c) = 0 and Ext^1(Z/n, F_2) = 0 for odd n; hence H_k(C_H) is the direct sum and no element of order 4 exists in degree k"
- "sharpening of K2132's exponent bound: the 2-exponent can rise by one only where H_k(L) already has 2-torsion, which is a statement about which degrees can see a Z/4 at all"
- "the mod-2 connecting map is defined on all of H_k(L;F_2), which carries the Tor classes Tor(H_(k-1)(L)) on top of the reductions of integral cycles, so a matrix built on an integral cycle basis computes a strictly smaller image"
- "K2130's alias already warned that the mod-2 bridge rank must not be read as the rank of the integral map; round 92 built only the integral one and its dimension count then failed on exactly the eight degrees whose predecessor carries 2-torsion"
- "on four degrees of the grid the two ranks differ: GQ(2,4)/M/Sylow2 degree 4 (1 vs 2), W(3,3)/M/Sylow2 and W(3,3)/delta/Sylow2 degree 4 (1 vs 3), H(3,4)/delta/Sylow2 degree 5 (3 vs 4)"
- "the gap is bounded by the even summands of H_(k-1)(L): dim H_k(L;F_2) = rank_k + (#even summands of H_k) + (#even summands of H_(k-1))"
- 分裂判定
- 位数 4 は 2-torsion のある次数にしか出ない
- 連結写像は二つある
- Tor 類は積分の輪体ではない
relations:
- type: depends_on
  target: K2132
  note: "錐の短完全列と蛇の補題、および D が初等アーベル 2 群であることが前提"
- type: depends_on
  target: K2130
  note: "次元勘定に mod 2 の橋を使うべきことは K2130 の alias が既に述べている。本項はそれを実行し、二つの階数が実際に食い違う次数を示す"
artifacts:
- path: research/experiments/w3q-cone-repair-20261211/cone2.py
  role: solver
  note: "connecting() が積分版と mod 2 版の二つの行列を返す。分裂判定は live_splits（H_k(L) の 2 指数が 0 か）と four_torsion_forbidden として各行に載る"
- path: research/experiments/w3q-cone-repair-20261211/test_cone2.py
  role: verifier
  note: "Z --2--> Z の最小例（積分の輪体は 0、mod 2 の輪体は 1）を固定し、二つの連結写像が実際に食い違うことを制御にしている"
---

## 主張

`K2132` の短完全列で、`H_k(L)` の 2-primary torsion が自明であるとする。このとき
`ker(delta_k)` は `H_k(L)` の部分群で 2-torsion をもたず（奇数位数の捻れは残りうる）、
`coker(delta_(k+1))` は初等アーベル 2 群である。`Ext^1(Z, F_2^c) = 0` かつ
奇数 `n` について `Ext^1(Z/n, F_2) = 0` なので、拡大

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0

は分裂する。したがって

    H_k(C_H) = coker(delta_(k+1)) (+) ker(delta_k)      （H_k(L) が 2-torsion をもたないとき）

であり、次数 `k` に位数 4 の元は存在しない。`K2132` の「指数は 1 だけ上がる」は、この形で
**どの次数で上がりうるか**まで強くなる。

## 次元勘定には mod 2 の連結写像を使う

`H_k(L; F_2)` は積分の輪体の還元だけではない：

    dim H_k(L; F_2) = rank_k + #(H_k の偶数位数和因子) + #(H_(k-1) の偶数位数和因子)

第三項は `Tor(H_(k-1)(L), F_2)` で、これらの類は積分の輪体の還元では**ない**。mod 2 の
連結写像 `delta-bar_k` は `H_k(L; F_2)` 全体で定義されるので、積分の輪体基底の上だけで
作った行列は像を厳密に小さく見積もる。だから長完全列の次元勘定は `delta-bar` の階数で
なければならない。一方、位数の公式（`K2132`）はアーベル群の拡大についての主張なので
積分の `delta` の階数を使う。二つは別の量である。

`K2130` の alias は既に「mod 2 の橋の階数を積分の `b` の階数と読んではならない」と
警告していた。round 92 は積分版だけを作り、次元勘定に使い、前次数が 2-torsion をもつ
ちょうど 8 次数で直接計算と食い違った。

食い違う次数は 4 つあり、差は下の次数の 2-torsion で説明できる：

| 行 | 次数 | 積分 `delta` の階数 | mod 2 `delta-bar` の階数 |
| --- | --- | --- | --- |
| `GQ(2,4)/M/Sylow2` | 4 | 1 | 2 |
| `W(3,3)/M/Sylow2` | 4 | 1 | 3 |
| `W(3,3)/delta/Sylow2` | 4 | 1 | 3 |
| `H(3,4)/delta/Sylow2` | 5 | 3 | 4 |

## 状態

証明である。有限側の検証は round 93：`H_k(L)` が 2-torsion をもたない 80 次数で位数 4 の
不在が 80/80 で成立し（位数の等式 P2 も 90/90）、108 次数すべてで mod 2 の次元等式
`dim H_k(C_H;F_2) = (dim H_k(D;F_2) - rank delta-bar_(k+1)) + (dim H_k(L;F_2) - rank delta-bar_k)`
が破れずに成立する（`verify.py` が台の複体から直接計算し直す）。

## 限界

- 仮定の外（`H_k(L)` が 2-torsion をもつ次数）では何も言わない。実際 `W(3,3)/Sylow2` の
  3 次は分裂せず `[2,4,4]` になる。分裂の有無を判定するには拡大類が要り、それは
  `H_*(L)` と `H_*(D)` だけからは決まらない。
- **分裂の等式そのものは測れない。** 位数と不変因子のデータは `F_2^c ⊕ ker` と同じ位数を
  もつ非分裂拡大と区別が付かないので、round 93 が報告するのは P2 と P5 だけである。
- `Ext^1` の消滅はアーベル群の拡大についての議論である。錐の分解が鎖写像として分裂する
  か（`K2130` の `B_* = 0`）とは別の問いで、こちらは群の同型しか主張しない。
