---
id: K3105
title: "**ordered-tuple character lattice の直交補空間 dim2**: K3103 の rank23 lattice L_ord の直交補空間 W⊂R²⁵ は 2 次元で、その整数格子 W∩Z²⁵ の Z-basis は **v1=[−1,−1,0,0,−1,0,0,0,0,1,1,1,0,0,0,0,0,0,0,−1,−1,1,0,0,0]**, **v2=[−1,−1,−1,−1,0,−1,−1,−1,−1,1,2,2,−1,−1,1,1,−1,−1,2,−1,−1,0,0,0,1]**。両者は全 120 ordered-tuple chars (π^k と (π)_k) および basic 10 π_S に直交; primitive (gcd coords=1, gcd 2×2 minors=1)。**Gram [[9,9],[9,30]], det=189=3³·7**; support sizes 9, 21。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "orthogonal complement of the rank-23 ordered-tuple character lattice has dimension 2 with explicit integer basis v1, v2"
- "v1=[-1,-1,0,0,-1,0,0,0,0,1,1,1,0,0,0,0,0,0,0,-1,-1,1,0,0,0], v2=[-1,-1,-1,-1,0,-1,-1,-1,-1,1,2,2,-1,-1,1,1,-1,-1,2,-1,-1,0,0,0,1]"
- "Gram matrix [[9,9],[9,30]], determinant 189=3^3*7, for the orthogonal complement lattice of ordered tuple characters"
relations:
- type: extends
  target: K3103
  note: "rank23 ordered-tuple lattice の直交補空間 dim2 の明示 basis と Gram"
- type: related
  target: K3096
  note: "basic 10 π_S の Gram/discriminant37 格子; その直交補空間の一部"
- type: related
  target: K3100
  note: "subset/multiset lattice は rank25 (直交補空間0); ordered tuple との差"
- type: related
  target: K3097
  note: "25 既約 character lattice Z^25 の標準内積"
- type: related
  target: K3104
  note: "exterior/symmetric full lattice は rank25; ordered tensor だけ rank23"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ordered_tuple_orthogonal_complement.py
  role: solver
  note: "v1,v2 が全 ordered tuple chars/basic π に直交、primitive (coords gcd, 2×2 minors gcd)、Gram/det/support を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ordered_tuple_orthogonal_complement.json
  role: data
  note: "v1, v2, support_sizes, gram, gram_det 189, gram_det_factor 3^3*7, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ordered_tuple_orthogonal_complement.log
  role: log
  note: "実行ログ: orthogonality/Gram/gcd/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "OTORTH/* ゲート (追加予定)"
---

## 設定

K3103 の ordered-tuple scheme characters (120 π^k, 120 (π)_k) は rank23 部分格子
L_ord⊂Z²⁵ を張る。その直交補空間 W=L_ord^⊥ (standard dot product on Z²⁵) は
dim2。W∩Z²⁵ の整数 basis を求めた。

## 結果 (ordered_tuple_orthogonal_complement.py)

- **v1 = [−1,−1,0,0,−1,0,0,0,0,1,1,1,0,0,0,0,0,0,0,−1,−1,1,0,0,0]**
  (support size **9**)
- **v2 = [−1,−1,−1,−1,0,−1,−1,−1,−1,1,2,2,−1,−1,1,1,−1,−1,2,−1,−1,0,0,0,1]**
  (support size **21**)
- **直交性**: 全 120 ordered-tuple chars π^k、全 120 falling factorial (π)_k、
  および basic 10 π_S の 25 次元 multiplicity vector すべてと直交
  (`dot=0`)。
- **primitive**: gcd(v1 coords)=gcd(v2 coords)=1、かつ **gcd of all 2×2 minors=1**
  ⇒ v1,v2 は W∩Z²⁵ の **Z-basis** (saturated)。
- **Gram**: [[9,9],[9,30]] (norm v1=9, norm v2=30, inner=9);
  **det = 189 = 3³·7**。
- ⇒ L_ord の直交補空間は rank2 格子で、その discriminant は 189。
- 検証: orthogonality (all 120×2 families + basic), independence, primitive,
  coords/minors gcd, Gram 9,9,9,30 det189, support9/21 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3103 と整合)。

## 検証

- ゲート `OTORTH/*` (run.py)、テスト `OrderedTupleOrthogonalComplementTests`。
- v1,v2 は sympy nullspace から取得 (exploratory); script は pure Python で検証。

## 限界

- W∩Z²⁵ の basis 1 組のみ; v1,v2 の表現論的意味は未解明。
- L_ord の saturation / dual lattice との関係は未計算。
- 独立検証は未依頼。
