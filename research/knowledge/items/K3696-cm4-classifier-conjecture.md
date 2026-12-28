---
id: K3696
title: "c=j−4 完全分類予想 — alive しきい値 law ≥ max(0, 3−j)・anomaly は (j,law) 6 ペアで b 非依存・m≤3 有限コア 15 行。明示分類器を 205,779 セルで engine 照合 ALL PASS (未証明)"
kind: conjecture
status: open
topics: [grundy, residual-games]
aliases: [c=j-4 complete classifier, alive threshold law >= max(0,3-j), anomaly pairs (j,law), cm4 classifier conjecture]
relations:
- type: extends
  target: K3694
  note: "K3694 の 2 レジーム fit 則・5 型異常・fit-other 6 行を単一の明示分類器に統合。異常の発生条件が (j, law) 座標の 6 ペア (j≤2 ∧ 3−j≤law≤4−j) で b 非依存に定式化され、fit-other 6 行は m≤3 有限コアに吸収。NOTES-cm4exp §6 タスク 1・2 を経験的に完了"
- type: related
  target: K3695
  note: "prove_cm4.py (タスク 4) の oracle は本分類器 + K3695 の境界スライス A6/S5 で完全になる。族外子は (2,1,j) の A 子 → A6 と (m,1,0) の B 子 → S5 のみ"
- type: related
  target: K3693
  note: "alive しきい値の j 依存 (j が大きいほど緩い) は cm3 と同構造 (cm3: j=0: zstar≥2 / j=1: ≥1 / j≥2: ≥0。cm4 は各 j で +1〜+2 深い)。ただし cm4 は 2 レジーム則のため B 子の law シフトが複雑"
artifacts:
- path: research/experiments/cm4-classifier-2045z-20261228/NOTES-cm4classifier.md
  role: notes
  note: 予想の完全陳述・発見経路 (第 1 仮説 law≥0→FIT の 53 BAD 失敗が本質)・prove_cm4.py 準備メモ
- path: research/experiments/cm4-classifier-2045z-20261228/check_wide4.py
  role: verifier
  note: 明示分類器 vs engine。4 グリッド 205,363 セル ALL PASS BAD=0
- path: research/experiments/cm4-classifier-2045z-20261228/probe_wide4.py
  role: probe
  note: 広域 fit 則テスト (FIT 1,024 = 1,018 law どおり + 6 fit-other、異常 45 行を (d,j) に整理)
- path: research/experiments/cm4-classifier-2045z-20261228/far_spots4.py
  role: verifier
  note: 遠方 8 行 (m≤45, j≤20, z≤60) 416 セル ALL PASS
- path: research/experiments/cm4-classifier-2045z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm4-classifier-2045z-20261228/output/probe_wide4.txt
  role: output
- path: research/experiments/cm4-classifier-2045z-20261228/output/check_wide4.txt
  role: output
- path: research/experiments/cm4-classifier-2045z-20261228/output/far_spots4.txt
  role: output
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,b,1^j) on c=j−4 (R=m+b+2j+z−4) の b∈[1,10], m≤45, j≤20, z≤60 の範囲 (グリッド 4 種 + 遠方スポット)"
evidence: "明示分類器: d=m−b、law=d−1−2⌊j/2⌋ (j≤3) / d−2j+3 (j≥3)。m≥4: alive iff law≥max(0,3−j)、anomaly iff j≤2 ∧ 3−j≤law≤4−j (6 ペア: (0,3) D13, (0,4) T024, (1,2) D02, (1,3) D13, (2,1) S1, (2,2) D02、b 非依存)、他 alive はサンドイッチ 2@law、dead は純 σ。m≤3: 15 特殊行の有限コア。機械照合 205,363 + 416 = 205,779 セル ALL PASS。ただし有限グリッド上の検証のみで全称証明なし"
---

# c=j−4 完全分類予想 (機械検証済み、未証明)

## 予想の内容

K3694 の観察一式 (2 レジーム fit 則・5 型異常・fit-other) を単一の明示
分類器に統合した。d=m−b、σ=(m+b+j)%2、
law = d−1−2⌊j/2⌋ (j≤3) / d−2j+3 (j≥3) として:

1. **alive しきい値**: law ≥ max(0, 3−j) (j=0: ≥3 / j=1: ≥2 / j=2: ≥1 /
   j≥3: ≥0)。dead 行は純 σ。**law≥0 でも dead の行がある**ことが
   第 1 仮説の失敗 (53 セル BAD) で発見された — しきい値は cm3 と同じ
   「j が増えると緩む」構造で各 j +1〜+2 深い。
2. **anomaly は (j,law) 6 ペア**: j≤2 かつ 3−j≤law≤4−j。
   (0,3) D13・(0,4) T024 (三重スパイク)・(1,2) D02・(1,3) D13・
   (2,1) S1・(2,2) D02。d=m−b と j のみで決まり **b 非依存**。
3. **FIT**: 他の alive 行は純サンドイッチ (2@law, prefix 1⊕σ, suffix σ)。
4. **m≤3 有限コア**: 15 特殊行 (D24 (1,2,0) を含む) + 残り純 σ。
   (2,3,0) は law=0 だが純 — m≥4 則は m≤3 に適用不可。

## 検証

check_wide4.py: 4 グリッド (b≤6×m≤26×j≤14×z≤36 / b≤8×m≤18×j≤10×z≤30 /
b≤2×m≤34×j≤16×z≤44 / b≤10×m≤12×j≤18×z≤26) = 205,363 セル、
far_spots4.py: 8 遠方行 416 セル、**すべて ALL PASS / BAD=0**。

## 意義と次歩

NOTES-cm4exp §6 タスク 1 (小 m 補正)・2 (異常発生条件) が経験的に完了。
残るはタスク 4 (prove_cm4.py カバーグリッド帰納) と 5 (遠方一様補題)。
oracle = 本分類器 + K3695 スライス (族外子は A6/S5 のみ) で完全。

## エピステミック定型文

本 item は**予想**であり、全称定理ではない。有限グリッド・遠方スポット
との照合のみ。11×11 は範囲外。verdicts は消費しない、全 row は
adoption-pending scratch、WIN/LOSS 判定は chain-owner 専権、
check.py / build.py は未実行 (PC 到達不可、scheduled task)。
