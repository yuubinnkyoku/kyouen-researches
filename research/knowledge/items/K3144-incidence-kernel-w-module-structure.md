---
id: K3144
title: "**incidence atlas の kernel/cokernel の W(E6)-加群構造**: π_lines=1+χ6(row3)+χ20(row11) は multiplicity-free; rank21→image=1+χ20 (coker=χ6 row3), rank27→image=π_lines。**ds36 ker=χ15(row8), coker=χ6(row3)**; **tri45 ker=χ24(row13), coker=χ6**; **sixers72 ker=χ15(row8)+χ30(row15)** (45); **int135/flags135 ker=χ20(row11)+χ24(row13)+χ64(row20)** (108); **skew216 ker=χ15(row8)+χ20(row11)+χ30(row15)+χ60(row17)+χ64(row20)** (189); **pairs351 ker=1+χ6(row3)+χ15(row8)+3χ20(row11)+χ24(row13)+χ30(row15)+χ60(row17)+2χ64(row20)** (324); **sixerline432/dsline432 ker=χ6(row3)+χ15(row6)+χ15(row8)+2χ20+2χ30+χ60+2χ64+χ81(row23)** (405)."
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "W(E6)-module kernel/cokernel of the 10 line-incidence maps: ds36 kernel chi15(row8), tri45 kernel chi24(row13), sixers72 kernel chi15+chi30"
- "incidence images: rank21 sets have image 1+chi20 and cokernel chi6(row3); rank27 sets have image pi_lines and rational cokernel 0"
- "kernel dimensions and irreducible decompositions for int135, skew216, pairs351, flags135, sixerline432, dsline432"
relations:
- type: related
  target: K3086
  note: "11 incidence maps の character_interprets と整合; L→P, L→DS, S→L, F135→L, SF432→L は K3086 の既存分解と一致。新規は L→int135, L→skew216, L→pairs351 (line-incidence) の kernel 分解"
- type: extends
  target: K3143
  note: "incidence atlas の rank/SNF に W(E6)-加群としての kernel/cokernel 分解を追加"
- type: extends
  target: K3142
  note: "tri45 incidence の ker χ24, coker χ6 を atlas 全体に拡張"
- type: related
  target: K3069
  note: "10自然集合の character decomposition を使用"
- type: related
  target: K3141
  note: "ds36/tri45 cokernel χ6(row3) = true reflection; K3140/K3141 の F4 stabilizer と関連"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/incidence_kernel_modules.py
  role: solver
  note: "census character decompositions と incidence atlas rank から image/kernel/coker_Q を W(E6)-加群として計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/incidence_kernel_modules.json
  role: data
  note: "sets (pi,image,kernel,coker_Q,dims,torsion), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/incidence_kernel_modules.log
  role: log
  note: "実行ログ: 全10集合の image/kernel/coker/dims/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "KERMOD/* ゲート (追加予定)"
---

## 設定

K3143 の incidence atlas と K3069 の character decomposition から、
各 B_S (over Q) の image/kernel/cokernel を W(E6)-加群として同定する。
π_lines=1+χ6(row3)+χ20(row11) は multiplicity-free なので、image は rank のみで
一意に決まる:
  rank21 → image=1+χ20(row11) (21), coker=χ6(row3);
  rank27 → image=π_lines, coker=0。
kernel は π_S − image。

## 結果 (incidence_kernel_modules.py)

| S | image | kernel (rows:mult) | ker dim | coker_Q |
|---|---|---|---:|---|
| lines27 | 1+3+11 | 0 | 0 | 0 |
| ds36 | 1+11 | **row8 (15)** | 15 | **row3 (6)** |
| tri45 | 1+11 | **row13 (24)** | 24 | **row3 (6)** |
| sixers72 | 1+3+11 | **row8+row15 (15+30)** | 45 | 0 |
| int135 | 1+3+11 | **row11+row13+row20 (20+24+64)** | 108 | 0 |
| skew216 | 1+3+11 | **row8+row11+row15+row17+row20 (15+20+30+60+64)** | 189 | 0 |
| pairs351 | 1+3+11 | **1+row3+row8+3row11+row13+row15+row17+2row20** | 324 | 0 |
| flags135 | 1+3+11 | **row11+row13+row20** | 108 | 0 |
| sixerline432 | 1+3+11 | **row3+row6+row8+2row11+2row15+row17+2row20+row23** | 405 | 0 |
| dsline432 | 1+3+11 | same as sixerline432 | 405 | 0 |

- **ds36**: kernel χ15(row8), coker χ6(row3)（integral torsion は K3143: 2¹⁶）。
- **tri45**: kernel χ24(row13), coker χ6(row3)（SNFは1²¹）。
- **sixers72**: kernel χ15(row8)+χ30(row15); coker_Q 0（torsion order4374）。
- flags135 は int135 と同じ kernel; sixerline432/dsline432 は同じ kernel。
- 検証: all rank/kernel dims, ds36/tri45/sixers/int/skew/pairs kernel, flags=int,
  sixerline=dsline — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3069/K3142/K3143 と整合)。
- **既存結果との関係**: K3086 が 11 maps (L→P, L→DS, S→L, F135→L,
  SF432→L 等) の image/kernel character を既に与えている。本表の
  ds36/tri45/sixers72/flags135/sixerline432/dsline432 はそれらと一致する。
  **新規部分**は line-incidence の **int135**, **skew216**, **pairs351**
  (K3086 の map 集合には無い) の kernel 分解。

## 検証

- ゲート `KERMOD/*` (run.py)、テスト `IncidenceKernelModulesTests`。

## 限界

- 分解は Q 上の W(E6)-加群; integral torsion の W-module 構造は未計算。
- 独立検証は未依頼。
