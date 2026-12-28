---
id: K3701
title: "c=j−6 ライン (m,b,1^j) 族の経験的分類則 — d=m−b 一様性 (d≥5)、2-slope 減衰 w=d−1−2⌊j/2⌋ (j≤6) / d+5−2j (j≥7、シリーズ初の減衰加速)、echo 結晶化帯 d∈{5,6,7} (例外13セル)、dead core d≤4 は m+b≥8 で全 j PURE、有限例外表 10 ペア + (1,1)=A8 (経験的、wide-grid 検証済み、未証明)"
kind: observation
status: open
topics: [grundy, residual-games]
aliases: [c=j-6 family law, d-uniformity, two-slope decay, echo crystallization band, dead core]
relations:
- type: extends
  target: K3694
  note: "観察 A (z* の m 係数は s 偶奇で +1/−1 交互) を s=6 で確認: m-slope +1 で非崩壊 (alive 帯が m 方向非有界)。c=j−5 (s=5) の崩壊 (K3697) と対称"
- type: related
  target: K3700
  note: "境界スライス A8/S7 は証明済み。A8 は本法則の Case C (1,1) として組み込まれる (X=(1,1,1^j)=(1^{j+2}) の構造的必然)。S7 の移動サンドイッチ@z=m は Case A の b→∞ 極限と整合"
- type: related
  target: K3697
  note: "cm5 の (z0,P) 仮則・d≥4 一様性の cm6 対応物。相違点: cm5 は単一 slope + j-plateau、cm6 は 2-slope 減衰 (j≥7 で加速) かつ plateau なし"
artifacts:
- path: research/experiments/cm6-exploration-2026z-20261228/NOTES-cm6exp.md
  role: notes
  note: 法則の陈述・構造の読み方 (d-uniformity、2-slope 減衰、echo 結晶化、dead core)・検証スコープと限界
- path: research/experiments/cm6-exploration-2026z-20261228/probe_cm6.py
  role: probe
  note: c=j−6 全 z≥0 表 (fit/PURE/ANOMALY 分類)、b=1..4
- path: research/experiments/cm6-exploration-2026z-20261228/classify_cm6.py
  role: probe
  note: 行分類器 (SANDWICH@z* / PURE / ECHO(w,lo) / OTHER)、b=1..4 × m≤30 × j≤12 で OTHER=0
- path: research/experiments/cm6-exploration-2026z-20261228/verify_cm6law.py
  role: verification
  note: 統合検証: wide grid b=1..8 × d=0..40 × j=0..16 × z≤70 + deep-z (z≤200) + deep-j (j≤40) + case-B sweep (b≤14)、計 484,977 セル ALL PASS BAD=0
- path: research/experiments/cm6-exploration-2026z-20261228/output/probe6_b1.txt
  role: output
  note: b=1 全行テーブル
- path: research/experiments/cm6-exploration-2026z-20261228/output/probe6_b2.txt
  role: output
  note: b=2 全行テーブル
- path: research/experiments/cm6-exploration-2026z-20261228/output/probe6_b3.txt
  role: output
  note: b=3 全行テーブル
- path: research/experiments/cm6-exploration-2026z-20261228/output/probe6_b4.txt
  role: output
  note: b=4 全行テーブル
- path: research/experiments/cm6-exploration-2026z-20261228/output/verify_cm6law.txt
  role: output
  note: 検証実行ログ (484,977 セル ALL PASS)
- path: research/experiments/cm6-exploration-2026z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm6-exploration-2026z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-28
scope: "(m,b,1^j) 族 on c=j−6 (R=m+b+2j+z−6)、m≥b≥1、m≥2、z≥0、R≥0。検証範囲: b≤8 (wide) / b≤14 (case B)、d≤40、j≤16 (wide) / j≤40 (spots)、z≤70 (wide) / z≤200 (spots)。11×11 は管轄外"
evidence: "有限グリッド検証: verify_cm6law.py 計 484,977 セル ALL PASS BAD=0 (engine pin 447f639d)。経験的・未証明 (d>40、b>14、j>40、z>200 は未検証)"
---

# c=j−6 ライン (m,b,1^j) 族の経験的分類則 (K3701)

c=j−6 (s=6) は K3694 の偶奇交互予想どおり非崩壊 (m-slope +1)。族の全行が
4 ケース (A: d≥5 一様、B: dead core、C: 有限例外表、+ A8) に分類され、
wide-grid 検証 484,977 セル ALL PASS。**経験的・未証明。**

## 法則 (詳細は NOTES-cm6exp.md §1)

d = m−b、σ = (m+b+j)%2、R = m+b+2j+z−6 ≥ 0。

- **Case A (d≥5)**: 行は (d,j) のみに依存 (d-uniformity、b 非依存)。
  w = d−1−2⌊j/2⌋ (j≤6) / d+5−2j (j≥7)。**シリーズ初の 2-slope 減衰**
  (j≥7 で減衰が 2/2j から 2/j に加速、plateau なし)。
  w<0 → PURE。例外 13 セル (d=5,6,7 の小 j) は ECHO(w,0) / PURE
  (echo 結晶化帯: d が大きいほど sandwich に結晶化、d≥8 で例外なし)。
  それ以外 SANDWICH@w。
- **Case B (d≤4, m+b≥8)**: 全 j で PURE。
- **Case C (d≤4, m+b≤7)**: 有限表 10 ペア (3 型 T5/T6S/T4P + (2,1)) +
  (1,1) = A8 (K3700 で証明済み、構造的必然)。

## 意義

1. **非崩壊ラインの完全な行分類**: cm4 (K3696 classifier)・cm5 (K3697 (z0,P) 仮則) に
   続く 3 本目のラインで、cm5 と質的に異なる構造 (2-slope 減衰・plateau なし・
   echo が遷移帯に局在) をもつ。
2. **(1,1) = A8 の組み込み**: 全 1 族スライスが族法則の一部として自然に現れる
   (X=(1,1,1^j)=(1^{j+2}))。cm5 でも (1,1) は A7 に一致していたはずで、
   スライス定理 (K3698/K3700) が族法則の境界条件として機能する構図が確定。
3. **master theorem への道筋**: Case A の (d,j) 帰納 (prove_cm6.py カバーグリッド帰納) が
   次の目標。A8/S7 (証明済み) が境界、Case C の有限表が基底、13 例外セルが
   初期条件。cm5 の prove_cm5.py (未完) と同じ枠組みで cm6 から先に完成させる
   戦略もあり得る (2-slope の方が (z0,P) 遷移より単純かもしれない)。

## エピステミック状態

- 本法則は経験的・未証明 (有限グリッド検証のみ、範囲は scope 参照)。
- 境界スライス A8/S7 は全称定理 (K3700)。
- 11×11 は UNKNOWN のまま。
