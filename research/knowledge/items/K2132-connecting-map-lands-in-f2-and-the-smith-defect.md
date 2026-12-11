---
id: K2132
title: "連結写像 δ_k: H_k(L) → H_(k-1)(D) は F_2 加群に落ちるので、捻れの奇素数成分は H_*(L) のそれに一致し、2 指数は L の指数 +1 を超えない。今回の計算は撤回（自前の Smith 標準形が rank を誤る）"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "delta_k: H_k(L) -> H_(k-1)(D) lands in an F_2-vector space because every chain module of D is an elementary abelian 2-group, so coker(delta_k) is elementary abelian and coker(delta_(k+1)) injects into H_k(C_H) as an exponent-2 subgroup"
- "consequence: the odd part of Tor H_k(C_H) equals the odd part of Tor H_k(L), and exponent_2(H_k(C_H)) <= 1 + exponent_2(H_k(L)); no odd prime and no 2-exponent more than one above L's can be created by the extension"
- "this is a mechanism, where round 90 had only a count: 39 of 58 torsion degrees sat where the untwisted complex is acyclic and nothing said why"
- "withdrawn computation: the round-92 driver reported 76/76 agreement on H_*(L), rank and odd part and 75/76 on torsion order, but all of it came from a transform-tracked Smith form that miscomputes rank, so none of it is evidence"
- "the defect was found by an internal invariant, not by an external one: E_3 E_4 = 0 and rank E_4 = 12 inside a 22-dimensional space force rank E_3 <= 10, while the Smith form returned 12 and the mod-2 rank is exactly 10; the correct dimension formula 22 - 10 - 12 = 0 then makes H_3(D) = 0 and removes the single mismatch"
- "gate worth keeping: rank d_k + rank d_(k+1) <= dim C_k for every claimed complex, and rank over Q checked against rank mod p at two primes, on matrices of the sizes actually used"
- 連結写像は F_2 に落ちる
- 奇素数成分は L が持つ
- 2 指数は 1 しか増えない
- Smith 標準形の rank 誤り
- 内部不変量が欠陥を見つける
relations:
- target: K2130
  type: extends
- target: K2127
  type: supports
artifacts:
- research/experiments/w3q-connecting-map-20261211
---

## 主張

`K2130` の短完全列 `0 -> D[-1] -> C_H -> L -> 0` に対し、`D` の各鎖加群は
奇数置換を安定化群に含む軌道が担うため、すべて位数 2 の初等アーベル群である。
したがって連結写像

    delta_k: H_k(L) -> H_(k-1)(D)

の像は `F_2` ベクトル空間に入り、`coker(delta_k)` は初等アーベル 2 群になる。
蛇の補題が与える

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0

において、左の項は指数 2 の部分群、右の項は `H_k(L)` の部分群である。よって

- `Tor H_k(C_H)` の奇数部分は `Tor H_k(L)` の奇数部分に等しい。
- `exponent_2(H_k(C_H)) <= 1 + exponent_2(H_k(L))`。
- 位数は `2^dim coker(delta_(k+1)) · abs(Tor ker(delta_k))`。

これは「捻れがどの次数に入りうるか」の機構である。round 90 は 58 個の torsion 次数の
うち 39 個が台の非輪体次数にあると数えただけで、理由を持たなかった。

## 状態

上の 3 点は証明である。一方この round の**計算は撤回**する。駆動器は `H_*(L)` の一致
76/76、rank 76/76、奇数部分 76/76、torsion 位数 75/76 を報告したが、それらはすべて
今回書いた変換付き Smith 標準形によるもので、その実装が rank を誤る。

証拠: 問題の行は `dead_counts = [0, 5, 17, 22, 20, 4]`、`E_3 E_4 = 0`、`rank E_4 = 12`
（22 次元空間内）。ゆえに `rank E_3 <= 10`。mod 2 の独立実装（round 91 のビット消去）は
10 を与えるが、Smith 標準形は 12 を返した。正しい次元式は `22 - 10 - 12 = 0` で
`H_3(D) = 0`、`coker(delta_4) = 0` となり、唯一の不一致は消える。つまり定理ではなく
実装の欠陥である。

`output/connecting.json` は実行記録として残すが、数値を引用してはならない。
`output/snf_rank_fixture.json` が反例行列で、`test_bridge.py` に `expectedFailure`
として入っている。修復すると unexpected success になり、この項目の更新を強制する。

## 次

`smith_full` を、実際に使うサイズで mod `p` rank（2 素数以上）と突き合わせて検証した
実装に置き換え、駆動器をそのまま再実行する。予測側のコードは変更不要。
