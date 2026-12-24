---
id: K3130
title: "**tritangent plane 固定点の二重数え上げ**: W(E6) は45 tritangent planes に推移的 (BFS で確認); 各類 C の固定 plane 数 f_C (tri45 固定点数) について total pairs |C|f_C は45で割れ、**1 plane あたり |C|f_C/45 個の C 要素が固定**。C13: 4320/45=**96** Coxeter 要素/plane; C12: 720/45=**16**; C11: 80·9/45=**16**; C14: f=0 で0。Burnside Σ_C |C|f_C=**51840**=1 orbit。45 planes を固定する類は20類 (C1,C2–C13,C16–C20,C22,C23)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "W(E6) is transitive on the 45 tritangent planes; each plane is fixed by exactly 96 Coxeter elements (C13), 16 C12 elements and 16 C11 elements"
- "double counting of pairs (g, fixed tritangent plane): 4320=45*96 for Coxeter, 720=45*16 for C12 and for C11, 0 for C14"
- "20 of the 25 classes fix at least one tritangent plane; Burnside sum |C| f_C = 51840 = |W|"
relations:
- type: extends
  target: K3129
  note: "explicit Coxeter fixed plane index41 を class-level の二重数え上げに拡張"
- type: extends
  target: K3128
  note: "Coxeter/regular9 の fixed plane 構造を class size と合わせる"
- type: related
  target: K3124
  note: "C13/C12/C11/C14 の tri45 fixed counts を使用"
- type: related
  target: K3125
  note: "fixed counts/power maps と整合"
- type: related
  target: K3069
  note: "45 planes の fixed counts (tri45) / class sizes"
- type: related
  target: K3122
  note: "C13=Coxeter, C12=Coxeter², C11 order3, C14 regular9"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/tritangent_plane_incidence.py
  role: solver
  note: "e6 generators で45 planes 推移性を BFS 確認; 全類の f_C, |C|f_C/45, Burnside 51840 を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tritangent_plane_incidence.json
  role: data
  note: "transitive, total_pairs, rows_classes_fixing_planes (20 classes), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tritangent_plane_incidence.log
  role: log
  note: "実行ログ: transitive/total/C11-C13 per-plane/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TRIPLANE/* ゲート (追加予定)"
---

## 設定

45 tritangent planes への W(E6) 作用について、`f_C` = 類 C の固定 plane 数
(we6_set_census の tri45 固定点数)、class size を組み合わせて二重数え上げする。
e6.generators() による planes 上の BFS で推移性を確認。

## 結果 (tritangent_plane_incidence.py)

- W(E6) は **45 planes に推移的** (BFS orbit size45)。
- 各類 C で pairs = |C|·f_C は 45 で割り切れ、
  **1 plane あたり pairs/45 個の C 要素が固定**。抜粋:

  | C | f_C | |C| | pairs | per plane |
  |---|---:|---:|---:|---:|
  | C1 | 45 | 1 | 45 | 1 |
  | C11 | 9 | 80 | 720 | **16** |
  | C12 | 1 | 720 | 720 | **16** |
  | C13 (Coxeter) | 1 | 4320 | 4320 | **96** |
  | C14 (regular9) | 0 | 5760 | 0 | 0 |

- **C13: 各 plane はちょうど 96 個の Coxeter 要素に固定** (4320/45=96)。
- **C12: 16** (720/45); **C11: 16** (80·9/45)。
- **Burnside**: Σ_C |C| f_C = **51840** = |W| → 1 orbit。
- 45 planes を固定する類は **20 類**
  (C1,C2–C13,C16–C20,C22,C23); C14,C15,C21,C24,C25 は0。
- 検証: transitivity, Burnside sum, divisibility, C13=96, C12=16, C11=16,
  C14 absent — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead; K3069/K3124/K3129 と整合)。

## 検証

- ゲート `TRIPLANE/*` (run.py)、テスト `TritangentPlaneIncidenceTests`。

## 限界

- 推移性は e6.generators() による BFS; class size/fixed counts は既存 data。
- 「どの plane がどの C 要素に固定されるか」の個別対応は K3129 の1例のみ。
- 独立検証は未依頼。
