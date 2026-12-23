---
id: K3107
title: "**V の isotypic decomposition と Hecke algebra の中心**: K3106 の V=⊕_{10 sets} C[S] (dim1881) について、既約 χ_i^{M_i} の isotypic 次元 **M_i·d_i = [11,66,30,90,400,96,210,240,576,162]** (sum1881); center End_W(V) は 10 次元で primitive central idempotents E_i (rank=trace=M_i d_i) が basis。**M_1=11** は V 上の W-orbit 数: pairs351 のみ2 orbit (=int135+skew216), 他9 sets は transitive。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "isotypic dimensions of the 10-set permutation module V: [11,66,30,90,400,96,210,240,576,162], sum 1881"
- "center of End_W(V) is 10-dimensional with primitive central idempotents of ranks [11,66,30,90,400,96,210,240,576,162]"
- "V has 11 W-orbits: 9 transitive schemes plus pairs351 = int135 + skew216 (2 orbits)"
relations:
- type: extends
  target: K3106
  note: "M_i/dim End_W(V)=848 から isotypic dimensions と center を計算"
- type: related
  target: K3069
  note: "pairs351 = int135 + skew216 (2 orbits) の関係"
- type: related
  target: K3070
  note: "Haar 相関 / Gram H と isotypic 次元"
- type: related
  target: K3089
  note: "multiplicity matrix / M_i は scheme 方向の和"
- type: related
  target: K3096
  note: "Gram H の rank7 / discriminant37 と isotypic 分解"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/isotypic_decomposition_center.py
  role: solver
  note: "Mi*d_i, sum, orbit counts (trivial multiplicity per scheme), center idempotent ranks を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/isotypic_decomposition_center.json
  role: data
  note: "isotypic_dims_Mi_di, central_idempotent_ranks, orbit_counts_per_scheme, num_W_orbits_on_V 11, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/isotypic_decomposition_center.log
  role: log
  note: "実行ログ: isotypic dims/orbit/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ISOCTR/* ゲート (追加予定)"
---

## 設定

K3106 の V=⊕_{10 sets} C[S] (dim1881) の既約分解 χ_i^{M_i} から、
isotypic component の次元 M_i·d_i と commutant End_W(V) の中心を記録する。

## 結果 (isotypic_decomposition_center.py)

- rows/degrees: [1,3,6,8,11,13,15,17,20,23] / [1,6,15,15,20,24,30,60,64,81];
  M_i = [11,11,2,6,20,4,7,4,9,2]。
- **isotypic 次元 M_i·d_i = [11, 66, 30, 90, 400, 96, 210, 240, 576, 162]**
  (sum **1881** = dim V)。
- **center End_W(V)**: 10 次元; primitive central idempotents E_i
  (χ_i-isotypic への射影) が basis; **rank(E_i)=trace(E_i)=M_i d_i**。
- **M_1 = 11 = V 上の W-orbit 数**:
  - pairs351 のみ trivial multiplicity 2 (pairs351 = int135 + skew216 の
    2 orbit); 他の 9 sets は transitive (1 orbit)。
  - 9 + 2 = 11。
- 検証: isotypic dims, sum1881, center10, orbit sum11, pairs2/others1 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3106/K3069 と整合)。

## 検証

- ゲート `ISOCTR/*` (run.py)、テスト `IsotypicDecCenterTests`。

## 限界

- isotypic 次元と中心の rank のみ; 中心 idempotents の明示行列や、中心の生成元
  (独立な class sums) は未計算。
- 独立検証は未依頼。
