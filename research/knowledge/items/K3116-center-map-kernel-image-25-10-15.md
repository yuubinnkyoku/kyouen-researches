---
id: K3116
title: "**Z(C[W]) → End_W(V) の kernel/image 分解**: class-sum center は dim **25** (25 類 / 25 既約の central idempotents); V=⊕_{10 sets} C[S] への像は dim **10**, kernel は dim **15**。V に現れない 15 既約 = rows **[0,2,4,5,7,9,10,12,14,16,18,19,21,22,24]** (degrees [1,6,10,15,15,20,20,24,30,60,60,64,80,81,90]) の e_j が kernel を張る。kernel projector **e_ker=1−e_support** の **mass-weighted 係数 m(C)=|C|·[class-sum K_C 係数]** を exact rational で保存 (C1=587/864 は同じ); e_i の V 上 rank は present で M_i d_i、absent で0 (合計1881)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "kernel of the center map Z(C[W]) -> End_W(V) has dimension 15; image has dimension 10; center dimension 25"
- "absent irreps not occurring in the 10 natural permutation modules: rows [0,2,4,5,7,9,10,12,14,16,18,19,21,22,24], degrees [1,6,10,15,15,20,20,24,30,60,60,64,80,81,90]"
- "kernel projector e_ker = 1 - e_support with exact rational mass-weighted coefficients (|C| times class-sum coefficients)"
relations:
- type: extends
  target: K3113
  note: "10 present idempotents の class-sum 係数; 残り15既約による kernel を追加"
- type: extends
  target: K3107
  note: "center dim10 / idempotent ranks; 全 center dim25 との比較"
- type: extends
  target: K3106
  note: "V=⊕10 C[S] (dim1881) と Hecke algebra dim848"
- type: related
  target: K3054
  note: "25 類・25 既約 character table"
- type: related
  target: K3089
  note: "V に現れる 10 既約 rows の support"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/center_kernel.py
  role: solver
  note: "present/absent rows, kernel projector 1-support の class-sum 係数, ranks_on_V (present M_i d_i, absent0) を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/center_kernel.json
  role: data
  note: "absent_rows/degrees, kernel_projector_coefficients (25 exact rationals), ranks_on_V, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/center_kernel.log
  role: log
  note: "実行ログ: absent/support_ok/ranks/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CTRKER/* ゲート (追加予定)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_hecke_items.py
  role: verifier
  note: "hecke-verifier の独立再計算 script; K3116 は CONFIRM"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_hecke_verify_report.md
  role: verifier
  note: "hecke-verifier レポート: K3116 CONFIRM (ranks 25/10/15, absent rows, kernel projector C1=587/864, trace on V=0)"
---

## 設定

group algebra の center Z(C[W]) は dim25 (25 類; primitive central idempotents e_i,
i=0..24)。V=⊕_{10 natural sets} C[S] への W-同変作用で
`Z(C[W]) → End_W(V)` の像と kernel を調べる。

## 結果 (center_kernel.py)

- **dim Z(C[W]) = 25 = image 10 + kernel 15** (K3107 の image center dim10)。
- **V に現れない 15 既約**:
  rows = **[0,2,4,5,7,9,10,12,14,16,18,19,21,22,24]**
  degrees = **[1,6,10,15,15,20,20,24,30,60,60,64,80,81,90]**。
  - これらの e_j が kernel (dim15) を張る。
- **kernel projector** `e_ker = 1 − e_support = Σ_{j absent} e_j`:
  JSON の係数は **mass-weighted** `m(C)=(1/|W|)Σ_{j absent} d_j χ_j(C)·|C|`
  = |C|·[class-sum K_C の係数]。exact rational で保存 (C1=587/864)。
  - `e_support = Σ_{i present} e_i` との `1−e_support` 一致を確認。
- **e_i の V 上 rank**: present で M_i d_i (K3107), absent で **0**;
  合計 **1881 = dim V**。
- 検証: center25=image10+kernel15, absent rows/degrees, kernel projector,
  ranks — checks all True。
- **独立 DSH subagent `hecke-verifier` が CONFIRM** (round 38): absent rows,
  degrees, central-character ranks 25/10/15, kernel projector 25 係数 (C1=587/864),
  trace on V=0, ranks sum1881 を独立再計算。notation caveat: JSON 値は
  mass-weighted (|C| 倍) であると明記。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3106/K3107/K3113 と整合)。

## 検証

- ゲート `CTRKER/*` (run.py)、テスト `CenterKernelTests`。

## 限界

- kernel の明示 basis は idempotents e_j (absent) の和で書けるが、個別 e_j の
  係数は未出力 (kernel projector のみ; mass-weighted)。
- V 上での e_i の具体的 1881×1881 行列は未出力。
- 独立検証: hecke-verifier が CONFIRM (round 38)。
