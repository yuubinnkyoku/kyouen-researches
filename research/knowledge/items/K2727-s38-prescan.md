---
id: K2727
title: "有限計算 S38-PRESCAN (s=38 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 82 点盤 (k=20) の C(82,5)=27,285,336 部分集合を両窓全既約有理 spot B<=20 (ep− 41 / ep+ 39・計 80 spot・19 億 4283 万評価) で BigInt 完全列挙 (WINDOWS 分割実行モード・kit README 開示)。box_q0 pin (K2685 QG): ep− (t∈(cot(π/76),cot(π/77))) = +g2+g40、ep+ (t∈(cot(π/75),cot(π/76))) = +f40+g40 = 2Im(z^40)。q0count = 3878 (ep−・41/41) = 4·C(19,3)+2 / 2 (ep+・39/39) は窓内定数で k-ladder 第 16 点を全窓で確定。達成 distinct 値 = 795 = 2k²−5・795 形式が全 80 spot 不変 (3444 形式宇宙 (41 原子) で universeMiss 0・10 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 80 spot で大域最小はちょうど 4 subset・ep− = −f36+f40・ep+ = +g36−g40・形式一意 (k=6..20 で不変・15 点)。**claim Notes 予測は核心的中** (famE ep+ 存続・g6/g10 の 13/13 は条件付き相の終了として昇格で構造説明)。**新規構造 5 件**: (1) **famF (−f6+gX) の復帰**: k=17..19 の 3 点欠席後、ep− に −f6+g8 (39/41)・−f6+g30 (35/41) が再登場 (−f_{2j} ラダーは単調でない)。(2) **同一形式 −f6+g30 の両窓条件付き + 逆側 threshold**: ep− では高 t 側 (35/41)・ep+ では低 t 側 (33/39) で、複合 t 範囲の両端で below・中域で above という「谷間」形式 (同一形式 dual-window は −f6+g18 (k=15, K2722) 以来 2 例目)。(3) **条件付き→always 昇格波**: ep− 50 形式・ep+ 56 形式が昇格 (+g6+f32・+g10+f30・k=19 famE2 (f28) 全メンバー・k=19 famE ep+ {+g28+f30, +g8+f30} 等)。g6 (12/12)・g10 (12/12) の条件付き持続則は k=20 で昇格により終了 (後継 +g6+f34/+g10+f32 は条件付きなし)。(4) **famE ep+ 空洞化**: famE (f32 = f_{2K−8}) の ep+ 条件付きはデビュー以来初めて空・全メンバーは ep− {g8 (40/41・ep+ から移動), g30 (39/41・追跡 g28→g30)} または always 昇格。(5) **ep+ rank ハンプ形状**: rank(t) = 427 + #{below} 厳密・428×5→429×7→430×4→431×2 (ピーク)→430×15 (+g38+1 exit dip)→429×6 (−f6+g30 exit 第 2 dip) で上位 t 端が中域より低い初観測。ep− は rank(t) = 432 + #{below} 全 41 spot 厳密・t 単調・2 回の同時 cross +2 ジャンプ (434/436 不現: +g30+f32 と −f6+g8・+f38+1 と −f6+g30 が同一 bracket で同時 cross)。ep− 条件付き 10 (系列 1/1/4/7/4/4/7/10/6/4/4/8/10): always 431 + conditional 10 (famE {g8, g30}・famF {−f6+g8, −f6+g30}・famD +f38+1 35/41・famE2 (f30) {g14 32/41, g24 29/41 (新追跡 g_{2K−16}・事前登録どおり), g16 12/41, g22 9/41}・famG −f8+g14 15/41 (k=19 {g16,g20}→g14 交代)) + never 354。ep+ 条件付き 5 (系列 4→8→7→5): always 425 + conditional 5 (famE2 {g26 34/39 新規, g12 23/39 存続}・famF −f6+g30 33/39 低 t・famA g4 +g4+f34 27/39 (k=19 +g4+f32 は always 昇格)・famC +g38+1 18/39 低 t (系列 1→7→5→15→16→20→24→24→23→18)) + never 365。famE3 (f28 = f_{2K−12}) デビューなし (watch 継続)・famA コア第 2 メンバー (+g32+f34) 復帰なし。always 第 16 点: ep− 431・ep+ 425 (多項式則なし)。独立実装 xcheck 4 spot exact 一致・決定性 窓別 2 回 stripped byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s38-special
- rational-spot
- prescan
- conditional-forms
- cond-migration
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g40、ep+ = +f40+g40 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 80 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=20 では 41 原子・3444 形式で universeMiss 0 (19 億 4283 万評価)・10 点目の拡張検証
- type: extends
  target: K2726
  note: S36-PRESCAN の直接継続 (k-ladder 表の k=20 行)。K2726 log 次回レジューム (claim Notes に事前登録) の予測と突合 (核心的中・famE/g6/g10 交代は昇格で構造説明・新規 5 件)
- type: extends
  target: K2719
  note: COND-MIGRATION の family 枠組みで k=20 の条件付き 10+5 形式を分類。famF の復帰 (非単調ラダー) と条件付き→always 昇格波は COND-MIGRATION の新現象 (昇格は移行様式の第 3 形: 窓移動・退場に続き昇格)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=20 全窓確定。k=6..20 で不変 (15 点)
- type: extends
  target: K2710
  note: k-ladder 表の k=20 延長。ep− 条件付き +f_s+1 の出現 17/17 (k=8..20)
- type: extends
  target: K2718
  note: famA コア法則 (k=8..15 の 8 点則) の k=20 再検証: コア第 2 メンバー復帰なし・g6 の条件付き相は k=19 で終了し k=20 で always 昇格
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 3878 定数としての確認 (4·C(19,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=20)
- type: related
  target: K2722
  note: 同一形式 dual-window (−f6+g18, k=15) の第 2 例 (−f6+g30, k=20)・ただし k=20 は逆側 threshold の谷間形式
artifacts:
- path: research/experiments/s38-prescan-1130z-20261220/prescan38.js
  role: verification-script
  note: 82 点 C(82,5) 完全列挙・below 分類・3444 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + famE2 両窓 probe・famG 存続 probe・famE3 watch・コア破維後 famA probe (全 spot モードで 80 spot)・WINDOWS 分割実行モード (kit README 開示)。famE probe regex は f32 (f_{2K−8} at K=20)。k=19→k=20 編集は全行置換 + 単一出現 assert (s34 corrigendum lesson)
- path: research/experiments/s38-prescan-1130z-20261220/xcheck38.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み・totalSubsets guard)
- path: research/experiments/s38-prescan-1130z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s38-prescan-1130z-20261220/outputs/prescan38.json
  role: verification-output
  note: allOK true・80 spot 全録・決定性 窓別 2 回 stripped byte 一致。pretty 形で出版 (run1 の窓別出力の純粋マージ)
- path: research/experiments/s38-prescan-1130z-20261220/outputs/xcheck38.json
  role: verification-output
  note: 4 spot (ep− 266/11・170/7、ep+ 358/15・24/1) exact 一致・allOK true
- path: research/experiments/s38-prescan-1130z-20261220/outputs/determinism.txt
  role: verification-output
  note: 窓別 2 回実行の byte 一致記録 (elapsedMs 除く・stripped sha256 両 run 同一) + WINDOWS モード開示 + 事前登録結果 + 昇格波の予測突合詳細
- path: research/experiments/s38-prescan-1130z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s38-prescan-1130z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-1130z-s38-prescan-claim.md
  role: claim
- path: research/log/2026-12-20-s38-prescan-1130z.md
  role: session-log
---

# 有限計算 S38-PRESCAN (s=38 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 38 (k = 20)。盤面 model_points(20,A,B) の 82 点、
C(82,5) = 27,285,336 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 41 / ep+ 39・計 80 spot・1,942,826,880 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 窓: ep− t ∈ (cot(π/76), cot(π/77))、ep+ t ∈ (cot(π/75), cot(π/76))。
  spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙 (NSPOTS=999 で
  80 spot 全数・WINDOWS 分割実行モードで窓別に実行)。
- box_q0 pin (K2685 QG): ep− = +g2+g40、ep+ = +f40+g40 = 2Im(z^40)。
- 形式宇宙: 41 原子 (f2..f40, g2..g40, '1')・3444 形式で達成値を同定
  (universeMiss 0・全 80 spot)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 16 点)**: ep− = **3878**
   = 4·C(19,3)+2 (41/41 spot)、ep+ = **2** (39/39 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **795** = 2k²−5・
   795 形式 (値→形式全単射) が全 80 spot 不変。3444 形式宇宙で
   universeMiss 0 (k=11..19 に続き 10 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 20 個 (ep− 820 = 41×20・
   ep+ 780 = 39×20)。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 80 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f36+f40** (f_{2K}−f_{2K−4}) 41/41・
   ep+ = **+g36−g40** (g_{2K−4}−g_{2K}) 39/39。
   k=6..20 で不変 (15 点・全称化は [CONJECTURED])。
4. **ep− below 構造 (条件付き 10・famF 復帰・famE 大規模交代)**:
   always **431** + conditional **10** + never 354 = 795。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/41 | cross bracket | 系 |
   |---|---|---|---|
   | +g8+f32 | 40/41 | (24.1818, 24.1875) | famE・g8 が ep+→ep− 移動 |
   | +g30+f32 | 39/41 | (24.1875, 24.2) | famE・g28→g30 追跡 |
   | −f6+g8 | 39/41 | (24.1875, 24.2) | **famF 復帰 (新規)** |
   | +f38+1 | 35/41 | (24.2222, 24.2308) | famD (系列 →29→35) |
   | −f6+g30 | 35/41 | (24.2222, 24.2308) | **famF 復帰 (新規)** |
   | +g14+f30 | 32/41 | (24.25, 24.2632) | famE2・ep+ から移動 |
   | +g24+f30 | 29/41 | (24.2727, 24.2778) | famE2・新追跡 g24 = g_{2K−16} (事前登録どおり) |
   | −f8+g14 | 15/41 | (24.375, 24.3846) | famG 存続 (g16/g20→g14 交代) |
   | +g16+f30 | 12/41 | (24.4, 24.4118) | famE2・k=19 ep− メンバー存続 |
   | +g22+f30 | 9/41 | (24.4211, 24.4286) | famE2・ep+ から移動 |
   - **famF (−f6+gX) 復帰 (新規)**: k=17..19 の 3 点欠席後、
     −f6+g8・−f6+g30 が ep− 条件付きに再登場。−f_{2j} ラダー
     (famB −f4 k=10..13 → famF −f6 k=14..16 → 欠席 k=17..19 →
     famG −f8 k=19 → famF 再登場 k=20) は単調でない。
   - **famE 大規模交代**: k=19 ep+ {g28, g8} は両者 always 昇格
     (+g28+f30・+g8+f30 が両窓 always)。k=20 famE (f32) は ep−
     のみ {g8 (ep+ から移動), g30 (追跡)}・ep+ famE 条件付きは空
     (デビュー以来初)。g10 の 12/12 条件付き持続則は終了
     (+g10+f30 が両窓 always に昇格・後継 +g10+f32 は条件付きなし)。
   - famE2 (f30): ep− {g14, g16, g22, g24} (g16 存続・g18/g20 退場・
     g14/g22 は ep+ から移動・g24 は事前登録どおり新追跡メンバー)。
   - famA: g6 の条件付き相は終了 (+g6+f32 が両窓 always 昇格・後継
     +g6+f34 は条件付きなし)。コア第 2 メンバー (+g32+f34) 復帰なし。
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/**10** (k=8..20)。
   - **rank(t) = 432 + #{条件付き below} が全 41 spot で厳密成立・
     t 単調**: 432 → 433 → **435×4 (+g30+f32 と −f6+g8 の同時
     cross・434 不現)** → **437×3 (+f38+1 と −f6+g30 の同時 cross・
     436 不現)** → 438×3 → 439×14 → 440×3 → 441×3 → 442×9。
     ep− の同時 cross ジャンプは k=19 に続き 2 点目 (+3×2 → +2×2)。
5. **ep+ below 構造 (条件付き 5・rank ハンプ)**:
   always **425** + conditional **5** + never 365 = 795。条件付き:
   - famE2 (f30): +g26+f30 (34/39・(23.8947, 23.9)・新規)・
     +g12+f30 (23/39・(23.95, 24)・k=19 から存続)。
   - famF: **−f6+g30 (33/39・低 t 側)** — ep− では高 t 側 (35/41)。
     **同一形式が両窓に条件付き出現** (−f6+g18 (k=15) 以来 2 例目)
     かつ逆側 threshold: 複合 t 範囲 (23.87, 24.50) の両端で below・
     中域で above という「谷間」形式。
   - famA: +g4+f34 (27/39・(23.9375, 23.9412)・k=19 の +g4+f32 は
     always 昇格・後継が新条件付き)。
   - famC: +g38+1 (低 t 側 18/39・系列 1→7→5→15→16→20→24→24→
     23→**18 (減少加速)**)。
   - famE (f32): ep+ 条件付きなし (デビュー以来初)。famE3 (f28 =
     f_{2K−12}) デビューなし (watch 継続)。
   - ep+ 条件付き数系列 4 (k=17) → 8 (k=18) → 7 (k=19) → **5** (k=20)。
   - **rank(t) = 427 + #{条件付き below} は厳密成立するが「ハンプ」
     形状 (新規)**: 428×5 → 429×7 → 430×4 → **431×2 (ピーク)** →
     **430×15 (+g38+1 の low-t exit dip)** → **429×6 (−f6+g30 の
     low-t exit による第 2 dip)**。上位 t 端の rank が中域より低い
     初観測。
6. **always 系列 (k-ladder 第 16 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/232/269/309/352/392/**431**・
   ep+ 11/22/37/52/70/90/113/140/168/196/228/264/303/342/383/**425**。
   多項式則なし (第 16 差分は ep− +39・ep+ +42)。
7. **条件付き→always 昇格波 (新規・k=20 の主構造イベント)**:
   k=19 で条件付きだった形式の大部分が k=20 で always に昇格:
   ep− 50 形式・ep+ 56 形式 (両窓共通で +g6+f32・+g10+f30・
   k=19 famE2 (f28) 全メンバー・k=19 famE ep+ {+g28+f30, +g8+f30}・
   −fX+f40/g40 新ブロック等)。昇格は COND-MIGRATION の移行様式の
   第 3 形 (窓移動・退場に続き)。g6 (k=8..19 12/12)・g10
   (k=8..19 12/12) の条件付き持続則の終了機構。
8. **事前登録予測との突合 (claim Notes)**:
   - 的中: q0count(ep−) 3878・q0count(ep+) 2・達成値 795・MIN-FAMILY
     g36−g40 / f40−f36 (minCount 4)・C(82,5) = 27,285,336・+f38+1
     高 t 側 (35/41)・+g38+1 低 t 側 (18/39)・famE2 両窓存続と追跡
     メンバー g24 (ep−)・famE3 デビューなし・famG 存続 (−f8+g14)・
     famA g4 ep+ (27/39)・famA コア第 2 メンバー復帰なし。
   - 外れ (構造説明つき): famE ep+ {g30, g8} 存続 → 両者 always 昇格
     で famE ep+ は空。ep− {g10, g28} → g10 は always 昇格で終了・
     追跡 g30 は ep− に出現。g6 13/13 → always 昇格で条件付き相終了。
   - **新規 5 件 (事前登録なし)**: (1) famF 復帰。(2) 同一形式
     −f6+g30 の両窓条件付き + 逆側 threshold (谷間形式)。(3) 昇格波
     (ep− 50・ep+ 56)。(4) famE ep+ 空洞化。(5) ep+ rank ハンプ。

## 実行方法・検証

kit README (research/experiments/s38-prescan-1130z-20261220/) 参照
(WINDOWS 分割実行モードの開示あり)。独立実装 xcheck38.js (再帰組合列挙 +
model.js box5・増分 min/max なし) が 4 spot (ep− 266/11・170/7、
ep+ 358/15・24/1) で distinct・q0count・below・rank・minVal・minCount・
minEqFormula すべて exact 一致。決定性は窓別 2 回実行 (NSPOTS=999・
WINDOWS モード) elapsedMs 除き byte 一致 (stripped sha256 ep−
6f8a2814…・ep+ 7d12e74b… 両 run 同一)。kit script は公開済み s36 kit
からの k=20 パラメータ編集版 (全行置換 + 単一出現 assert・s34
corrigendum lesson 適用・編集箇所は kit README に開示)。

## エピステミック状態

[COMPUTED] (80 spot・k=20 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。famF の復帰は k=20 の 1 点観測 (k=21 での存続が次回
予測)。昇格波・谷間形式・famE ep+ 空洞・rank ハンプはいずれも k=20 の
1 点観測 (k=21 での継続が次回予測)。g6/g10 の条件付き持続則は
k=8..19 の 12 点有限則として確定 (終了)。famA コア法則は k=8..15 の
8 点有限則のまま。11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
