---
id: K3119
title: "**ordered-tuple character の real span の明示的特徴付け**: L_ord=span_R{π^k,(π)_k} (10 schemes, k=1..12) は class-function space の rank23 部分空間で、**`{f∈R²⁵ : f(C14)=0 かつ f(C12)=f(C13)}`** に等しい。K3118 の直交補空間 (f1=−9δ_C14, f2=−36δ_C12+6δ_C13−9δ_C14) より C14=0, C12=C13 が従い、codim2・rank23 なので一致。saturation lattice は e_C (C∉{C12,C13,C14}) 22本 + e_C12+e_C13 (rank23); L_ord の index は90 (SNF [1²¹,3,30])。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the real span of ordered-tuple characters pi^k and (pi)_k equals {f: f(C14)=0 and f(C12)=f(C13)}"
- "ordered-tuple characters vanish on C14 and are equal on C12 and C13 for every S and k"
- "saturation lattice of the ordered-tuple character span: 22 coordinate vectors plus e_C12+e_C13; index 90"
relations:
- type: extends
  target: K3118
  note: "Fourier 像 f1,f2 から class-function の条件 f(C14)=0, f(C12)=f(C13) を導出"
- type: extends
  target: K3103
  note: "ordered-tuple lattice rank23 SNF [1²¹,3,30] index90 と整合"
- type: extends
  target: K3105
  note: "直交補空間 v1,v2 (dim2) の class-function 解釈"
- type: related
  target: K3093
  note: "C12=C13 の fixed-count 一致; C14 π=0"
- type: related
  target: K3092
  note: "C12/C13/C14 の固定点数行"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ordered_tuple_span_characterization.py
  role: solver
  note: "C14=0 と C12=C13 を全120 chars で確認; constraint rank2, span rank23, saturation basis23, index90 を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ordered_tuple_span_characterization.json
  role: data
  note: "span_description, constraint_rank2, rank23, codimension2, saturation basis, index90, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ordered_tuple_span_characterization.log
  role: log
  note: "実行ログ: c14/c12/c13/rank/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "OTSPAN/* ゲート (追加予定)"
---

## 設定

ordered-tuple characters `π_S^k` と `(π_S)_k` (10 schemes, k=1..12) の
real span L_ord⊂R²⁵ (class-function space, class-size 内積) を特徴付ける。

## 結果 (ordered_tuple_span_characterization.py)

- 全 120×2 characters で
  - **C14 で値 0** (C14 は全 π_S=0 のクラス; K3118),
  - **C12 と C13 で同じ値** (fixed-count 行が同一; K3093)。
- よって L_ord は 2 つの線形条件 `f(C14)=0`, `f(C12)=f(C13)` を満たす。
  条件 rank=2, L_ord rank=23=codim2 なので

      span_R{π^k, (π)_k} = { f∈R²⁵ : f(C14)=0 かつ f(C12)=f(C13) }.

- **saturation lattice**: 22 個の `e_C` (C∉{C12,C13,C14}) + `e_C12+e_C13`
  (rank23) が満たす; L_ord の index は **90** (K3103 SNF [1²¹,3,30] と整合)。
- 検証: C14=0, C12=C13, constraint rank2, rank23, kernel equality,
  saturation basis, index90 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3103/K3118 と整合)。

## 検証

- ゲート `OTSPAN/*` (run.py)、テスト `OrderedTupleSpanCharacterizationTests`。

## 限界

- real span (Q/R) の特徴付け; 整数格子 L_ord と saturation の差 (index90) は
  K3103 の SNF に依拠。
- 独立検証は未依頼。
