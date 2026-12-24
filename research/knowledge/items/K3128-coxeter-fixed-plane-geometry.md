---
id: K3128
title: "**Coxeter 固定 tritangent plane と regular9 の cycle 幾何**: **C13 (Coxeter) は唯一の tritangent plane を固定**し line は固定しない; 27 lines の cycle type [12,12,3] の **唯一の3-cycle がその固定平面の3本の line** (固定平面の3線は permute され、固定 line なし→3-cycle、他は12-cycle)。**C12=C13² も同じ唯一の平面を固定**し lines [6⁴,3] の3-cycle が同じ平面。**C14 (regular order9) は平面も line も固定せず**、tri45 は [9⁴,3³] の **9 tritangent が3つの3-cycle** をなす = C14³=C11 の固定点 (C11 は tri45 に9点固定, line 0); lines は [9³] で free。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "Coxeter C13 fixes a unique tritangent plane and no lines; the unique 3-cycle of C13 on 27 lines is exactly the three lines of that plane"
- "C12=C13^2 fixes the same unique tritangent plane; its 3-cycle of lines is that plane"
- "regular order-9 C14 fixes no plane or line; its 9 tritangents in three 3-cycles are the fixed points of C14^3=C11"
- "C14 acts freely on 27 lines in three 9-cycles"
relations:
- type: extends
  target: K3124
  note: "Coxeter/regular9 の作用プロファイルから固定平面・3-cycle の幾何を導出"
- type: related
  target: K3122
  note: "C13=Coxeter, C12=Coxeter², C14=regular order9, C11 order3"
- type: related
  target: K3069
  note: "tri45 の cycle type / fixed counts"
- type: related
  target: K3125
  note: "power map C14³=C11 と fixed counts を使用"
- type: related
  target: K3092
  note: "C11 の tri45=9, line=0 の fixed counts"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/coxeter_fixed_plane_geometry.py
  role: solver
  note: "C13/C12/C14/C11 の fixed counts・cycle type から固定平面と3-cycle を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/coxeter_fixed_plane_geometry.json
  role: data
  note: "fixed_counts_and_cycles (C13/C12/C14/C11 ×10), interpretation, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/coxeter_fixed_plane_geometry.log
  role: log
  note: "実行ログ: fixed counts/cycle types/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "COXGEO/* ゲート (追加予定)"
---

## 設定

K3122/K3124 の C13=Coxeter, C12=Coxeter², C14=regular order9 について、
fixed counts と cycle type から固定 tritangent plane・3-cycle の幾何を読む。

## 結果 (coxeter_fixed_plane_geometry.py)

- **C13 (Coxeter)**: tri45 に **1 点**固定・lines 0 固定。
  lines の cycle type `[12,12,3]` の **唯一の3-cycle** が、その唯一の固定
  tritangent plane の3本の line である。
  (固定平面の3線は置換される; 固定 line なし ⇒3-cycle; 3-cycle は1個だけ。)
- **C12 = C13²**: tri45=1・lines=0; lines `[6⁴,3]`。C13 の唯一の固定平面は
  C12 も固定 (C12 が固定する平面も1つ) なので、3-cycle は同じ平面の3線。
  他の24 lines は4つの6-cycle。
- **C14 (regular order9)**: tri45=0・lines=0; tri45 `[9⁴,3³]`; lines `[9³]`。
  - 9 tritangents が3つの3-cycle を作る = **C14³=C11 の固定点**。
    C11 (order3) は tri45 に **9点**固定・lines 0 (fixed counts で確認)。
  - lines は free action (9-cycles×3)。
- 検証: fixed tri/line, cycle type, C14 3-cycles count9=C11 fixed9,
  C13/C12 unique plane — checks all True。
- 独立 DSH subagent 再計算は未依頼 (row3-verifier は partial で failure;
  K3128 は lead exact integer; K3092/K3124/K3125 と整合)。

## 検証

- ゲート `COXGEO/*` (run.py)、テスト `CoxeterFixedPlaneGeometryTests`。

## 限界

- 固定平面の「どの平面か」の明示 (tritangent の番号) は未計算; cycle type からの
  論理的帰結。
- 独立検証は未依頼 (row3-verifier partial failure)。
