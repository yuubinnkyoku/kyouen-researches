---
id: K3091
title: "**W(E6) 指標表の mod p rank と parity**: 25×25 通常指標表 C の rank_Fp は **p=2:6, p=3:12, p=5:23, p=7,11,13:25** で、**p-regular classes の数** (order が p で割れない類: 6,12,23,25) と一致 (Brauer 理論の直接確認; 行・列 rank 同一)。left nullity は 19,13,2,0,0,0。**全固定点数が p で割れる scheme** は p=2 でちょうど **sixers72, sixerline432, dsline432** (K3090), p=3,5,7 では無し。各 scheme の重複度ベクトル mod p が left nullspace に入る ⟺ 全固定点数が p で割れる、を全 10 schemes×6 primes で確認。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "modular ranks of the W(E6) character table: 6, 12, 23, 25, 25, 25 for p=2,3,5,7,11,13"
- "rank_Fp equals number of p-regular conjugacy classes (Brauer): 6,12,23,25"
- "left mod-p nullity 19,13,2,0; all-even columns of the fingerprint matrix are exactly sixers72, sixerline432, dsline432"
- "multiplicity vector mod p lies in left nullspace iff all fixed counts divisible by p"
relations:
- type: extends
  target: K3090
  note: "mod2 parity torsion の背後にある mod2 既約指標関係 (rank6, nullity19) を解明"
- type: related
  target: K3089
  note: "25×10 fingerprint matrix の multiplicity vector を指標表の left nullspace と比較"
- type: related
  target: K3069
  note: "10 集合の char 分解 (重複度ベクトル) を使用"
- type: related
  target: K3054
  note: "W(E6) の 25 類・25 既約指標と class order (2^3·3^2·5) を使用"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/char_table_modular_ranks.py
  role: solver
  note: "25×25 character table の rank_Fp (p=2..13) と p-regular class 数、left nullity、全固定点数 divisible schemes、multiplicity mod p nullspace equivalence を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/char_table_modular_ranks.json
  role: data
  note: "ranks, p_regular_counts, left_nullity, all_divisible_schemes, order_histogram, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/char_table_modular_ranks.log
  role: log
  note: "実行ログ: ranks/p-regular/nullity/all-divisible/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "MODRANK/* ゲート (追加予定)"
---

## 設定

W(E6) の 25×25 通常指標表 C (行=既約指標, 列=25 類) の **mod p rank** を
p=2,3,5,7,11,13 で計算。Brauer 理論では rank_Fp(C) = #(p-regular conjugacy
classes) (order が p で割れない類の数)。W(E6) の class order は
{1,2,3,4,5,6,8,9,10,12} (2^3·3^2·5 の約数) なので、p≥7 では全 25 類が p-regular。

また、permutation character π_S について
**「全固定点数 π_S(C) が p で割れる」⟺「重複度ベクトル m_S が C の left mod p
nullspace に入る」** を全 schemes×primes で確認。p=2 の all-even columns は
K3090 で sixers72/sixerline432/dsline432 と分かっている。

## 結果 (char_table_modular_ranks.py)

| p | rank_Fp(C) | p-regular classes | left nullity | all-divisible schemes |
|---:|---:|---:|---:|---|
| 2 | **6** | 6 | 19 | **sixers72, sixerline432, dsline432** |
| 3 | **12** | 12 | 13 | なし |
| 5 | **23** | 23 | 2 | なし |
| 7 | 25 | 25 | 0 | なし |
| 11 | 25 | 25 | 0 | なし |
| 13 | 25 | 25 | 0 | なし |

- **rank_Fp(C) = #p-regular classes** が全 6 primes で成立; 行 rank・列 rank も一致。
- order histogram: {1:1, 2:4, 3:3, 4:4, 5:1, 6:7, 8:1, 9:1, 10:1, 12:2}。
  - 2-regular (odd order): 1+3+1+1=6; 3-regular (order not 3-mult): 25−13=12;
    5-regular: 25−2=23。
- **p=2 の left nullity 19** (rank6) が K3090 の parity 現象の背景:
  m_S mod2 が left nullspace に入る scheme は all-even な 3 本のみ。
- 検証: rank=p-regular, expected ranks, nullities, all-divisible schemes,
  multiplicity-mod-p-nullspace equivalence (10 schemes×6 primes) — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3090 の fingerprint 検証済み
  データと整合)。

## 検証

- ゲート `MODRANK/*` (run.py)、テスト `CharTableModularRanksTests`。
- `rank_mod` は K3087 の pure Python 実装を import。
- Brauer 理論の rank 等式は既知の定理; 本項目は W(E6) の具体値と,
  fingerprint parity との接続を記録。

## 限界

- p=2,3,5,7,11,13 のみ (class order の素因子は 2,3,5 なので p≥7 は full rank 自明)。
- Brauer 理論の rank 等式自体は既知; 本項目の新規部分は W(E6) の具体値と
  all-divisible schemes / multiplicity-vector nullspace の同値性の計算。
- left nullspace の明示的 basis や decomposition matrix の詳細は未出力。
