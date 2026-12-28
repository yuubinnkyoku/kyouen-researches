---
id: K3694
title: "c=j−4 ラインの探索観察 — (m,b,1^j) on c=j−4 は非崩壊 (m-slope +1、偶奇交互の再確認)・2レジーム fit 則・三重スパイク T024 を含む 5 型異常コア・境界スライス A6/S5 (経験的、未証明)"
kind: observation
status: open
topics: [grundy, residual-games]
aliases: [c=j-4 line exploration, two-regime fit law, triple spike T024, slice A6, slice S5]
relations:
- type: extends
  target: K3693
  note: "K3693 の次課題「c=j−4 で崩壊がさらに進むか」への答え: 否。fit 領域の z* は m について増加 (+1)。c=j−s ラインの m 係数は s の偶奇で +1/−1 を交互に繰り返す (s=0,2,4: +1 / s=1,3: −1)。c=j−3 の崩壊は奇数ラインの特異性であり進行ではない"
- type: related
  target: K3687
  note: "境界スライスの構造は cm3 (K3693) と同じ: 全 1 族は (2,1,j) の A 子、単トークンは (m,1,0) の B 子。ただしスライスは 1 つ深い (c=k−6 と c=−5)"
artifacts:
- path: research/experiments/cm4-exploration-2035z-20261228/NOTES-cm4exp.md
  role: notes
  note: 探索メモ (観察 A〜E、master theorem 化の道筋)。すべて有限グリッド (b∈[1,4], m≤18, j≤12, z≤30) 上の経験的観察、未証明
- path: research/experiments/cm4-exploration-2035z-20261228/probe_cm4.py
  role: probe
  note: b=1..3 の c=j−4 全 z≥0 表 (fit/PURE/ANOMALY 分類)
- path: research/experiments/cm4-exploration-2035z-20261228/probe_cm4b.py
  role: probe
  note: 2レジーム fit 則の広域テスト: 341 行 FIT・6 行 FIT_OTHER・33 行 ANOM・465 行 PURE
- path: research/experiments/cm4-exploration-2035z-20261228/probe_cm4c.py
  role: probe
  note: 異常行カタログ: スパイク集合・フィラー・接尾辞の 5 型分類 (D13/S1/D02/T024/D24、フィラーはすべて 0)
- path: research/experiments/cm4-exploration-2035z-20261228/probe_slices4.py
  role: probe
  note: 境界スライス A6 (全 1 族 c=k−6)・S5 (単トークン c=−5) の値テーブル
- path: research/experiments/cm4-exploration-2035z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm4-exploration-2035z-20261228/output/probe4_b1.txt
  role: output
- path: research/experiments/cm4-exploration-2035z-20261228/output/probe4_b2.txt
  role: output
- path: research/experiments/cm4-exploration-2035z-20261228/output/probe4_b3.txt
  role: output
- path: research/experiments/cm4-exploration-2035z-20261228/output/probe_cm4b_wide.txt
  role: output
  note: 広域テスト結果 (counts + ANOM/FIT_OTHER 全リスト)
- path: research/experiments/cm4-exploration-2035z-20261228/output/probe_cm4c_catalog.txt
  role: output
  note: 33 異常行の完全カタログ
- path: research/experiments/cm4-exploration-2035z-20261228/output/probe_slices4.txt
  role: output
  note: スライス A6/S5 の値テーブル
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,b,1^j) on c=j−4 (d=j−4+z, R=m+b+2j+z−4) の有限グリッド b∈[1,4], m≤18, j≤12, z≤30 とスライス A6 (k≤15, z≤19)・S5 (m≤15, z≤19)"
evidence: "有限グリッド上の engine 直接計算のみ。証明なし・全称主張なし。fit 則 (2 レジーム) は 341 行で成立、異常 33 行は 5 型に分類、境界スライス A6/S5 の値テーブルを決定"
---

# c=j−4 ライン探索観察 (経験的、未証明)

## 観察の要約

K3693 (c=j−3) の直後に c=j−4 ラインを探索。グリッド b∈[1,4], m≤18,
j≤12, z≤30 (engine 直接計算) で以下を観察した (**すべて未証明**)。

1. **非崩壊**: c=j−4 の fit 領域の z* は m について +1 で増加。
   c=j−s の m 係数は s 偶奇で +1/−1 交互 (c=j−3 の崩壊は奇数ラインの特異性)。
2. **2 レジーム fit 則**: j≤3: z* = m−(b+1)−2⌊j/2⌋、j≥3: z* = m−2j+(3−b)
   (j=3 で接続)。341 行で成立。j 依存が 2j ごとから j ごとに変わる
   レジーム遷移は新現象。
3. **異常コア**: 33 異常行はすべて j∈{0,1,2}・小 m で、5 型に分類:
   D13 (スパイク {1,3})・S1 ({1}、flip 型)・D02 ({0,2})・**T024 ({0,2,4}
   三重スパイク、m−b=5、全 b)**・D24 ({2,4})。フィラーはすべて 0。
   三重スパイクは (m,b,1^j) 全族で初。
4. **fit-other 6 行**: 小 m で法則の z* が負でもサンドイッチ fit
   ((1,2,1): z*=4、(1,2,3): 2、(1,2,4): 0、(1,3,3): 1、(2,2,3): 1、
   (2,3,3): 0)。小 m 補正項が必要。
5. **境界スライス**: 全 1族 c=k−6 (k≥7: k%2、k=3 は二重スパイク) と
   単トークン c=−5 (m≥6: sandwich(z; m, m%2)、m=5 は三重スパイク
   2@{1,3,5}) の値テーブルを決定。

## 次の道筋

NOTES-cm4exp.md §6: 小 m 補正 → 異常 5 型の発生条件 → A6/S5 スライス証明
(cm3 の prove_slices.py を改造) → prove_cm4.py カバーグリッド帰納 →
遠方一様補題。cm3 と同じ枠組みで master theorem 化の見込み。

## エピステミック定型文

本 item の内容はすべて有限グリッド上の経験的観察であり、いずれも
全称主張ではない。11×11 は範囲外。verdicts は消費しない、全 row は
adoption-pending scratch、WIN/LOSS 判定は chain-owner 専権、
check.py / build.py は未実行 (PC 到達不可、scheduled task)。
