---
id: K3129
title: "**explicit Coxeter element と固定 tritangent plane**: e6.generators() の random product から order12・lines cycle type [12,12,3] の Coxeter 要素 p を構成し、45 tritangent planes への作用を計算。**p が固定する plane は唯一 (index 41; lines [9,14,15])**、その3線は p の lines 上の唯一の3-cycle と完全一致; p² (C12) も同じ plane を固定し 3-cycle も同じ。**order9 regular 要素 q** は fixed plane 0; planes 上の cycle type [9⁴,3³]; q³ (order3, C11) が固定する **9 planes** はちょうど q の 3-cycle をなす planes。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "explicit Coxeter element p (order 12, line cycle type 12,12,3) from e6 generators fixes exactly one tritangent plane index 41 with lines [9,14,15]"
- "the three lines of the Coxeter-fixed tritangent plane are the unique 3-cycle of p on the 27 lines"
- "explicit regular order-9 element q fixes no plane; its 9 planes in 3-cycles are exactly the fixed planes of q^3 (C11)"
relations:
- type: extends
  target: K3128
  note: "K3128 の固定平面・3-cycle を実際の W(E6) permutation で明示化 (plane index 41, lines [9,14,15])"
- type: extends
  target: K3124
  note: "C13/C12/C14 の作用プロファイルを explicit element で確認"
- type: related
  target: K3122
  note: "C13=Coxeter, C12=Coxeter², C14=regular9, C11 order3 と整合"
- type: related
  target: K3125
  note: "power map q³=C11 の fixed counts と整合"
- type: related
  target: K3069
  note: "tritangent planes / cycle types のデータ"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/explicit_coxeter_action.py
  role: solver
  note: "e6.generators() から random product で Coxeter p (order12, [12,12,3]) と regular9 q (order9, [9,9,9]) を構成; 45 planes への作用, fixed plane, 3-cycle, q³ fixed planes を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/explicit_coxeter_action.json
  role: data
  note: "coxeter_permutation, coxeter_fixed_plane_index 41, lines [9,14,15], cycle types, regular9 permutation, q3 fixed planes, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/explicit_coxeter_action.log
  role: log
  note: "実行ログ: fixed plane/lines/tri ct/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "EXCOX/* ゲート (追加予定)"
---

## 設定

K3128 の Coxeter 固定平面・3-cycle の主張を、W(E6) の実際の permutation
(27 lines) で明示化する。`e6.generators()` (6 個の 27-line permutation) の
random product (seed 1) から:

- **p**: order12, lines cycle type [12,12,3] → Coxeter (C13);
- **q**: order9, lines cycle type [9,9,9] → regular order9 (C14);
- 45 tritangent planes への作用を計算。

## 結果 (explicit_coxeter_action.py)

- **p (Coxeter)**: 45 planes 上の cycle type [12,12,6,6,4,4,1] →
  **固定 plane は唯一 (index 41)**。その lines は **[9,14,15]**。
  - p の 27 lines 上の唯一の3-cycle は **[[9,14,15]]** で、固定 plane の3線と
    完全一致。
- **p² (C12)**: order6, lines [6,6,6,6,3]; **同じ unique plane (index 41)** を固定;
  3-cycle も同じ [9,14,15]; planes cycle type [6,6,6,6,3,3,3,3,2,2,2,2,1]。
- **q (regular order9, C14)**: fixed plane **0**; planes cycle type **[9⁴,3³]**;
  q³ (order3, C11) が固定する **9 planes** が、ちょうど q の 3-cycle をなす
  9 planes と一致。
- checks: p order12/[12,12,3], p unique plane & tri cycle, 3cycle=plane lines,
  p² order6/same plane, q order9/no fixed plane/9³ lines, q tri [9⁴,3³] &
  q³ fixes 9 = 3-cycle planes — all True。
- 独立 DSH subagent 再計算は未依頼 (lead; e6 generators と一致)。

## 検証

- ゲート `EXCOX/*` (run.py)、テスト `ExplicitCoxeterActionTests`。

## 限界

- p, q は seed1 の random product; 全ての Coxeter / regular9 要素についての
  一般論ではない (共役性より class level の結論と整合)。
- plane index/lines は e6.lines()・tritangent_planes() の indexing に依存。
- 独立検証は未依頼。
