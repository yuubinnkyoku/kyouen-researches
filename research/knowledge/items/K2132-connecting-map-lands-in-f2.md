---
id: K2132
title: "連結写像 δ_k: H_k(L) → H_(k-1)(D) は F_2 加群に落ちるので、捻れの奇素数成分は H_*(L) のそれに一致し、2 指数は L の指数 +1 を超えない（round 92 の撤回理由は訂正済み：Smith 標準形は正しく、欠陥は剰余ブロックへの整数線形代数）"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "delta_k: H_k(L) -> H_(k-1)(D) lands in an F_2-vector space because every chain module of D is an elementary abelian 2-group, so coker(delta_k) is elementary abelian and coker(delta_(k+1)) sits in H_k(C_H) as an exponent-2 subgroup"
- "consequence: the odd part of Tor H_k(C_H) equals the odd part of Tor H_k(L), and exponent_2(H_k(C_H)) <= 1 + exponent_2(H_k(L))"
- "|Tor H_k(C_H)| = 2^dim coker(delta_(k+1)) * |Tor ker(delta_k)|, where |Tor ker(delta_k)| = |Tor H_k(L)| / 2^hit and hit is the rank of the image of the torsion subgroup of H_k(L); the kernel of a map onto an elementary abelian group can lose 2-torsion, so this is not |Tor H_k(L)|"
- "corrected diagnosis of round 92: the Smith form was not broken. U A V = S holds entry for entry on its own saved fixture, and an independent elimination over Q gives rank 12. The block is a *residue* matrix whose integer rank is 12 while its F_2 rank is 10, and round 92 ran an integer kernel on it, so the quotient basis of H_3(D) was two dimensions short"
- "the recorded numbers were withdrawn in round 92 and are published in round 93: the four consequences hold on 90 of 90 degrees with an integral answer, and the gates pass on 108 of 108"
- "gate worth keeping: rank d_k + rank d_(k+1) <= dim C_k for every claimed complex; it is what exposed the defect, not any external comparison"
- 連結写像は F_2 に落ちる
- 奇素数成分は L が持つ
- 2 指数は 1 しか増えない
- 剰余ブロックは整数行列ではない
- 内部不変量が欠陥を見つける
relations:
- type: depends_on
  target: K2130
  note: "錐の短完全列 0 -> D[-1] -> C_H -> L -> 0 と、D が F_2 加群の複体であることが前提。本項はその列に蛇の補題を当てるだけ"
- type: depends_on
  target: K2118
  note: "死んだ軌道が Z/2 になり、C = 0 と E^2 = 0 が成り立つことが前提"
artifacts:
- path: research/experiments/w3q-cone-repair-20261211/cone2.py
  role: solver
  note: "L は整数で、D はビットセットの F_2 で計算する再構成。整数と剰余の二つの線形代数を関数名で分離。δ を積分版と mod 2 版の二つ持つ"
- path: research/experiments/w3q-cone-repair-20261211/certify.py
  role: solver
  note: "証明書付き整数線形代数。Smith 標準形は A V = Uinv S の厳密検証と二つの逆行列の検証を通ってからしか数を返さない。剰余ブロック用の F_2 演算はビットセットのみ"
- path: research/experiments/w3q-connecting-map-20261211/output/snf_rank_fixture.json
  role: data
  note: "round 92 が保存した 17x22 の剰余ブロック。整数 rank 12・mod 2 rank 10 で、両者が異なってよいことの恒久的な証拠"
---

## 主張

`K2130` の短完全列 `0 -> D[-1] -> C_H -> L -> 0` に対し、`D` の各鎖加群は
奇数置換を安定化群に含む軌道が担うため、すべて位数 2 の初等アーベル群である。
したがって連結写像

    delta_k: H_k(L) -> H_(k-1)(D)

の像は `F_2` ベクトル空間に入り、`coker(delta_k)` は初等アーベル 2 群になる。蛇の補題が与える

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0

において、左の項は指数 2 の部分群、右の項は `H_k(L)` の部分群である。よって

- `Tor H_k(C_H)` の奇数部分は `Tor H_k(L)` の奇数部分に等しい。
- `exponent_2(H_k(C_H)) <= 1 + exponent_2(H_k(L))`。
- 位数は `2^dim coker(delta_(k+1)) · abs(Tor ker(delta_k))`。

3 点目で `abs(Tor ker(delta_k))` は `abs(Tor H_k(L))` では**ない**。初等アーベル群への
全射の核は 2-torsion を落としうる。`ker(delta_k)` の `H_k(L)` における指数は
`2^rank(delta_k)` だが、捻れの位数が減る分は `T = Tor H_k(L)` の像だけで決まる：
`T/(T ∩ ker(delta_k)) ≅ im(T → coker(delta_k))` なので、`hit` を `T` の像の次元とすると

    abs(Tor ker(delta_k)) = abs(Tor H_k(L)) / 2^hit.

指数 `2^rank(delta_k)` のうち自由部分が吸収する分は捻れを減らさない（`Z --2--> Z` の核は
`2Z ≅ Z` で捻れを持たない）。これは「捻れがどの次数に入りうるか」の機構である。round 90 は 58 個の torsion 次数の
うち 39 個が台の非輪体次数にあると数えただけで、理由を持たなかった。

## 撤回の訂正

round 92 は計算を撤回し、理由を「自前の Smith 標準形が rank を誤る」とした。**これは誤り。**
同じ行列について三つの計算が一致する。

| 命題 | 値 |
| --- | --- |
| `U A V = S`（round 92 自身の変換で） | 厳密に成立 |
| `Q` 上の rank（素朴な分数消去） | 12 |
| `F_2` 上の rank | 10 |

12 は渡した行列の**整数** rank であり、Smith 標準形は正しい。二つの数が違うのは、
ブロック記録が微分の**dead 行**を法 2 の剰余として保存しているからである（dead な
target 座標は法 2 でしか定義されない。round 88 の模型、round 89 の `chain_matrices`
docstring）。剰余ブロックは整数行列ではなく、その整数核は何の核でもない。当該ブロックの
整数核は次元 10、`F_2` 核は次元 12 で、round 92 の `dead_homology_basis` はそこに
`kernel_basis`（整数演算）を呼んだ。`H_3(D)` の商基底が 2 次元足りず、その上に作った
`delta` がすべて同じ誤差を受け継いだ。撤回のきっかけになった 1 次数の不一致は実在したが、
診断が誤っていた。

## 状態

上の 3 点は証明である。計算は round 93 で公開した：死軌道をもつ 16 行 108 次元のうち
積分の答えがある 90 次元で 4 つの帰結がすべて成立（rank 90/90、位数 90/90、奇数部分
90/90、指数上界 90/90）。入力側のゲートは `H_*(L)` 108/108（round 89 の保存値）、
`dim H_*(D;F_2)` 108/108（round 91）、`dim H_*(C_H;F_2)` 108/108（round 88 の
台からの直接計算）で、四つのブロック関係の法 2 の破れは 0。

## 限界

- 位数の公式は `ker(delta_k)` の格子を要する。round 93 はそれを `L` の側だけで計算する
  （`L` は自由なので整数演算が正当）。`C_H` 全体の Smith 標準形は不要で、それが
  `H(3,4)` の Sylow-2 の 2 行に手が届いた理由である。
- `dim coker(delta_(k+1))` を次元勘定に使うときは **mod 2 の** `delta` の階数でなければ
  ならない（`K2133`）。積分の `delta` の階数は `H_(k-1)(L)` の 2-torsion の分だけ小さい。

## 追記（round 94）：mod 4 の処方は原理的に不可能

round 93 は次の段階として、mod 4 あるいは Bockstein による第 2 の計算経路を挙げた。これは
実行可能性の問題ではなく、原理的に不可能である（`K2135`）。

`C_H` の鎖加群は `Z^(live) (+) (Z/2)^(dead)` で、`dead` は死軌道をもつ 16 行で非零である。
したがって `Tor_1(C_k, F_2) = C_k[2] != 0` で、係数完全列を `C_k` でテンソルした列は完全で
ない。`0 -> Z --2--> Z -> F_2` でも `0 -> F_2 -> Z/4 -> F_2` でも同じで、`Z/2` 上の `·2` が
零写像であることが原因である。ホモロジーの長完全列が存在しないので、Bockstein は定義
できない。

帰結として、この項目の指数上界 `P4` は錐の列から出る最良の構造的言明である。不変因子
（型）は鎖の格子演算を経なければ得られず、それは `K2137` が分裂する 8 行で一部を肩代わり
している。
