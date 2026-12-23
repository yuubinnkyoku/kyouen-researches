---
id: K3106
title: "**10 自然 W(E6)-集合の permutation module の Hecke algebra (commutant)**: V=⊕_{10 sets} C[S] (dim **1881**) の分解は χ_i^{M_i} (rows [1,3,6,8,11,13,15,17,20,23], degrees [1,6,15,15,20,24,30,60,64,81]) で **M_i=[11,11,2,6,20,4,7,4,9,2]**; ΣM_i=76。**dim End_W(V)=Σ M_i²=848** で Gram H の全 entries の和 848 と一致; center dim=10。この 848 次元 Hecke algebra に K3086 の 11 incidence maps が住む。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "Hecke algebra End_W(V) of the 10 natural permutation modules has dimension 848"
- "V=direct sum of 10 permutation modules has dim 1881; multiplicities M_i=[11,11,2,6,20,4,7,4,9,2] on 10 irreducibles; sum M_i=76"
- "dim End_W(V)=848 equals the sum of all entries of the Haar Gram matrix H"
relations:
- type: extends
  target: K3070
  note: "Haar 相関 Gram H の全 entries の和 = 848 = dim End_W(V)"
- type: related
  target: K3086
  note: "11 incidence/overlap operators はこの 848 次元 Hecke algebra の元"
- type: related
  target: K3089
  note: "10 既約 rows の multiplicity vector; M_i は scheme 方向の和"
- type: related
  target: K3096
  note: "Gram H の rank7/discriminant37 格子と Hecke algebra の次元"
- type: related
  target: K3105
  note: "ordered-tuple lattice の直交補空間; V の Hecke algebra とは別の格子"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/hecke_algebra_dimension.py
  role: solver
  note: "M_i (10 irreps) を集計し dim End_W(V)=ΣM_i²=848, ΣM_i=76, dimV=1881, Gram 和=848, center=10 を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/hecke_algebra_dimension.json
  role: data
  note: "rows, degrees, multiplicities_Mi, sum_Mi, dim_End_W 848, sum_Gram_H_entries 848, dim_V 1881, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/hecke_algebra_dimension.log
  role: log
  note: "実行ログ: Mi/dim/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "HECKE/* ゲート (追加予定)"
---

## 設定

10 自然 W(E6)-集合 S の permutation module V=⊕_S C[S] (dim 1881) を既約分解:

    V ≅ ⊕_i χ_i^{M_i},   M_i = Σ_S m_{i,S} (10 個の π_S の重複度の和).

Schur's lemma より commutant (Hecke algebra) は
`End_W(V) ≅ ⊕_i Mat_{M_i}(C)` なので `dim End_W(V)=Σ_i M_i²`。
K3070 の Gram H_{S,T}=⟨π_S,π_T⟩ の全 entries の和 = Σ_i M_i² とも一致する。

## 結果 (hecke_algebra_dimension.py)

- V に現れる既約は 10 個: rows **[1,3,6,8,11,13,15,17,20,23]**,
  degrees **[1,6,15,15,20,24,30,60,64,81]**。
- **M_i = [11, 11, 2, 6, 20, 4, 7, 4, 9, 2]**; **Σ M_i = 76** (10 π_S の
  重複度和)。
- **dim End_W(V) = Σ M_i² = 848**。
  - K3070 Gram H の全 entries の和 = **848** と一致 (Σ_{S,T}⟨π_S,π_T⟩)。
  - center dimension = **10** (現れる既約の数)。
- **dim V = 1881**, block sizes M_i = [11,11,2,6,20,4,7,4,9,2]。
- K3086 の 11 incidence maps はこの 848 次元 Hecke algebra の元。
- 検証: rows/Mi, sum76, dim848, Gram和848, dimV1881, center10 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3070/K3086 と整合)。

## 検証

- ゲート `HECKE/*` (run.py)、テスト `HeckeAlgebraDimensionTests`。

## 限界

- Hecke algebra の次元・block sizes のみ; 11 incidence maps が生成する部分代数の
  次元や積構造・中心の明示形は未計算。
- M_i は 10 自然集合の和; 他の集合を加えたら変わる。
- 独立検証は未依頼。
