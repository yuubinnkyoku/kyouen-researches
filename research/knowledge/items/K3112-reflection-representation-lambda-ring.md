---
id: K3112
title: "**reflection representation V=χ6 (row2) の exterior / symmetric powers**: Adams power sums p_d(g)=χ6(g^d) と Newton identities で **Λ^k V (k=1..6) はすべて既約**: rows [2,6,9,5,3,0], degrees [6,15,20,15,6,1] = χ6, χ15, χ20, χ15', χ6', sign。**Sym^k V (k=1..6)** は k=1:χ6; k=2:1+χ20(row11); k=3:χ6+χ20(row10)+χ30; k=4:1+χ6(row3)+χ15(row8)+2χ20+χ64; k=5:sign+2χ6+χ15+2χ20+2χ30+χ60+χ64; k=6:2·1+2χ6+χ15+2χ15'+4χ20+χ24+χ30+χ60+2χ64+χ81。**27 lines = 1+χ6(row3)+χ20(row11) = 1 + Λ⁵V + Sym²V**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "exterior powers of the 6-dimensional reflection representation chi6 of W(E6) are all irreducible: chi6, chi15, chi20, chi15', chi6', sign"
- "symmetric powers Sym^k chi6 decomposition for k=1..6; Sym^2 chi6 = 1 + chi20, Sym^3 chi6 = chi6 + chi20 + chi30"
- "27 lines = 1 + Lambda^5 V + Sym^2 V for the reflection representation V"
relations:
- type: related
  target: K3097
  note: "representation ring の tensor/Sym²/Λ² データ; reflection V の λ-ring 計算"
- type: related
  target: K3104
  note: "exterior/symmetric power schemes の characters との関係 (λ-ring)"
- type: related
  target: K3069
  note: "π_lines27 = 1+χ6(row3)+χ20(row11) の char 分解"
- type: related
  target: K3054
  note: "25 既約指標 character table / class power map を使用"
- type: related
  target: K3072
  note: "同様に Adams power sums / trace_word による classpow"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/reflection_lambda_ring.py
  role: solver
  note: "p_d(g)=χ6(g^d) から Newton identities で Λ^k/Sym^k (k=1..6) の character を計算、25 既約に分解; dimension check, π_lines の同定"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/reflection_lambda_ring.json
  role: data
  note: "lambda_powers, symmetric_powers, dims, pi_lines27, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/reflection_lambda_ring.log
  role: log
  note: "実行ログ: Lambda/Sym decompositions, dims, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "REFLAM/* ゲート (追加予定)"
---

## 設定

W(E6) の 6 次元 reflection representation V=χ6 (row 2) について、
Adams power sums `p_d(g)=χ6(g^d)` (g^d は classpow; trace_word + cycle type から)
から Newton identities で exterior power Λ^k V と symmetric power Sym^k V の
character を計算し (k=1..6)、25 既約に分解した。

## 結果 (reflection_lambda_ring.py)

- **Λ^k V (k=1..6) はすべて既約**:
  | k | row | degree | irrep |
  |---:|---:|---:|---|
  | 1 | 2 | 6 | χ6 |
  | 2 | 6 | 15 | χ15 |
  | 3 | 9 | 20 | χ20 |
  | 4 | 5 | 15 | χ15' (other) |
  | 5 | 3 | 6 | χ6' (other) |
  | 6 | 0 | 1 | sign |
  - dims: [6,15,20,15,6,1] = C(6,k) と一致; Λ⁶V = sign。
- **Sym^k V (k=1..6)** (rows→multiplicity):
  - k=1: {2:1} (χ6)
  - k=2: {1:1, 11:1} = **1+χ20(row11)**
  - k=3: {2:1, 10:1, 14:1} = χ6+χ20(row10)+χ30
  - k=4: {1:1, 3:1, 8:1, 11:2, 20:1} = 1+χ6(row3)+χ15(row8)+2χ20+χ64
  - k=5: {0:1, 2:2, 5:1, 10:2, 14:2, 16:1, 19:1}
    = sign+2χ6+χ15+2χ20+2χ30+χ60+χ64
  - k=6: {1:2, 3:2, 6:1, 8:2, 11:4, 13:1, 15:1, 17:1, 20:2, 23:1}
    = 2·1+2χ6+χ15+2χ15'+4χ20+χ24+χ30+χ60+2χ64+χ81
  - dims: [6,21,56,126,252,462] = C(6+k−1,k)。
- **27 lines = 1+χ6(row3)+χ20(row11) = 1 + Λ⁵V + Sym²V**。
- 検証: Λ expected, Sym expected, dims, Λ irreducible, Λ⁶=sign,
  π_lines 同定 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3069/K3097 と整合)。

## 検証

- ゲート `REFLAM/*` (run.py)、テスト `ReflectionLambdaRingTests`。

## 限界

- reflection V の k≤6 の exterior/symmetric powers のみ; Schur functors 一般や
  他の既約表現の λ-ring は未計算。
- row は character table の行 index; χ15/χ15' 等の同定は rows で表示。
- 独立検証は未依頼。
