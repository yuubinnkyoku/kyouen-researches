---
id: K2726
title: "有限計算 S36-PRESCAN (s=36 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 78 点盤 (k=19) の C(78,5)=21,111,090 部分集合を両窓全既約有理 spot B<=20 (ep− 39 / ep+ 42・計 81 spot・17 億 1000 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/72),cot(π/73))) = +g2+g38、ep+ (t∈(cot(π/71),cot(π/72))) = +f38+g38 = 2Im(z^38)。q0count = 3266 (ep−・39/39) = 4·C(18,3)+2 / 2 (ep+・42/42) は窓内定数で k-ladder 第 15 点を全窓で確定。達成 distinct 値 = 717 = 2k²−5・717 形式が全 81 spot 不変 (3120 形式宇宙 (39 原子) で universeMiss 0・9 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 81 spot で大域最小はちょうど 4 subset・ep− = −f34+f38・ep+ = +g34−g38・形式一意 (k=6..19 で不変・14 点)。**claim Notes 予測は核心的中 (算術スリップなし)**。**新規構造 3 件**: (1) **famG (−f8+gX・−f_{2j} ラダー第 3 段) の k=19 デビュー** (−f8+g16 11/39・−f8+g20 4/39・famB(−f4) k=10..13 → famF(−f6) k=14..16 → famG(−f8) k=19・K2724 Notes 推奨 (b) の予測範囲 k=18..20 内で的中)。(2) **famE2 (f28 = f_{2K−10} 系) の両窓展開**: k=18 ep+ の固定 index g16/g18/g20 が f 原子前進 (f26→f28) とともに ep− 条件付きへ移動 (3 メンバー同一 bracket (23.0,23.05)・28/39)・ep+ は新規 g12 デビュー (41/42) + g14 存続 (4/42) + 追跡 g22 交代 (4/42)・dual-window 化は famF の −f6+g18 (k=15, K2722) 以来。(3) **ep− 初の同時 cross ジャンプ** (rank(t) = 393 + #{below} は全 39 spot 厳密・t 単調だが 393×10→394→397×17 (famE2 trio 同時 +3・395/396 不現)→398×7→401×4 (g10/g6/−f8+g20 trio 同一 bracket (23.1875,23.2) で同時 +3・399/400 不現)・ep− で同時 cross は k-ladder 初観測)。ep+ は rank(t) = 384 + #{below} 厳密・非単調 (385→386×8→387×13→386×9 (famC exit dip)→387×5→388×2→390×4 (g14/g22 同時 cross +2・389 不現)・dip 継続)。ep− 条件付き 8 (系列 1/1/4/7/4/4/7/10/6/4/4/8): always 392 + conditional 8 (高 t 単調・+f36+1 29/39 (famD)・famE2 {g16,g18,g20} 28/39・famG {−f8+g16 11/39, −f8+g20 4/39}・famE g10 4/39 (g26 追跡退場・12/12)・famA g6 4/39 (12/12)) + never 317。ep+ 条件付き 7 (系列 4→8→7): always 383 + conditional 7 (famE2 {g12 41/42 新規, g14 4/42, g22 4/42}・famE {g28 10/42 追跡存続, g8 6/42 (系列 27/39→20/44→14/41→6/42)}・famA g4 32/42 (系列 →33/41→32/42)・famC +g36+1 低 t 23/42 (系列 1→7→5→15→16→20→24→24→23 初の減少)) + never 327。famE3 (f26 = f_{2K−12}) デビューなし (watch 継続)・famF 消失継続・famA コア第 2 メンバー (+g30+f32) 復帰なし。always 第 15 点: ep− 392・ep+ 383 (多項式則なし)。C(78,5) = 21,111,090 の事前登録は正しかった。独立実装 xcheck 4 spot exact 一致・決定性 2 回 stripped byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s36-special
- rational-spot
- prescan
- conditional-forms
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g38、ep+ = +f38+g38 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 81 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=19 では 39 原子・3120 形式で universeMiss 0 (17 億 1000 万評価)・9 点目の拡張検証
- type: extends
  target: K2725
  note: S34-PRESCAN の直接継続 (k-ladder 表の k=19 行)。K2725 log 次回レジューム (claim Notes に事前登録) の予測と突合 (核心的中・新規 3 件は famG デビュー・famE2 両窓展開・ep− 初の同時 cross ジャンプ)
- type: extends
  target: K2724
  note: K2724 Notes 推奨 (b) の famG (−f8) デビュー予測 (k=18..20) が k=19 で的中。−f_{2j} ラダー (famB −f4 k=10..13 → famF −f6 k=14..16 → famG −f8 k=19) の第 3 段を確定
- type: extends
  target: K2719
  note: COND-MIGRATION の family 枠組みで k=19 の条件付き 8+7 形式を分類。famE2 の両窓展開 (dual-window 化) は family ladder の新現象 (famF の −f6+g18 (k=15) 以来)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=19 全窓確定。k=6..19 で不変 (14 点)
- type: extends
  target: K2710
  note: k-ladder 表の k=19 延長。ep− 条件付き +f_s+1 の出現 16/16 (k=8..19)
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 3266 定数としての確認 (4·C(18,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=19)
artifacts:
- path: research/experiments/s36-prescan-1130z-20261220/prescan36.js
  role: verification-script
  note: 78 点 C(78,5) 完全列挙・below 分類・3120 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + famE2 両窓 probe・famG conditional-debut probe・famE3 watch・コア破維後 famA probe (全 spot モードで 81 spot)。famE probe regex は s34 corrigendum (f26→f28) を反映した f30 版
- path: research/experiments/s36-prescan-1130z-20261220/xcheck36.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み・totalSubsets guard)
- path: research/experiments/s36-prescan-1130z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s36-prescan-1130z-20261220/outputs/prescan36.json
  role: verification-output
  note: allOK true・81 spot 全録・決定性 2 回 stripped byte 一致。pretty 形で出版
- path: research/experiments/s36-prescan-1130z-20261220/outputs/xcheck36.json
  role: verification-output
  note: 4 spot (ep− 277/12・254/11、ep+ 91/4・387/17) exact 一致・allOK true
- path: research/experiments/s36-prescan-1130z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く・stripped sha256 両 run 同一) + 事前登録結果
- path: research/experiments/s36-prescan-1130z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s36-prescan-1130z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-1130z-s36-prescan-claim.md
  role: claim
- path: research/log/2026-12-20-s36-prescan-1130z.md
  role: session-log
---

# 有限計算 S36-PRESCAN (s=36 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 36 (k = 19)。盤面 model_points(19,A,B) の 78 点、
C(78,5) = 21,111,090 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 39 / ep+ 42・計 81 spot・1,709,998,290 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 窓: ep− t ∈ (cot(π/72), cot(π/73))、ep+ t ∈ (cot(π/71), cot(π/72))。
  spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙 (NSPOTS=999 で
  81 spot 全数)。
- box_q0 pin (K2685 QG): ep− = +g2+g38、ep+ = +f38+g38 = 2Im(z^38)。
- 形式宇宙: 39 原子 (f2..f38, g2..g38, '1')・3120 形式で達成値を同定
  (universeMiss 0・全 81 spot)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 15 点)**: ep− = **3266**
   = 4·C(18,3)+2 (39/39 spot)、ep+ = **2** (42/42 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **717** = 2k²−5・
   717 形式 (値→形式全単射) が全 81 spot 不変。3120 形式宇宙で
   universeMiss 0 (k=11..18 に続き 9 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 19 個 (ep− 741 = 39×19・
   ep+ 798 = 42×19)。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 81 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f34+f38** (f_{2K}−f_{2K−4}) 39/39・
   ep+ = **+g34−g38** (g_{2K−4}−g_{2K}) 42/42。
   k=6..19 で不変 (14 点・全称化は [CONJECTURED])。
4. **ep− below 構造 (条件付き 8・famG デビュー・famE2 窓移動)**:
   always **392** + conditional **8** + never 317 = 717。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/39 | cross bracket | 系 |
   |---|---|---|---|
   | +f36+1 | 29/39 | (22.95, 23.0) | famD (系列 24/29/30/26/33/31/33/31/33/34/39/29) |
   | +g16+f28 | 28/39 | (23.0, 23.05) | famE2・窓移動 (k=18 ep+ → k=19 ep−) |
   | +g18+f28 | 28/39 | (23.0, 23.05) | famE2・窓移動 |
   | +g20+f28 | 28/39 | (23.0, 23.05) | famE2・窓移動 |
   | −f8+g16 | 11/39 | (23.1429, 23.15) | **famG デビュー (新規)** |
   | +g10+f30 | 4/39 | (23.1875, 23.2) | famE (g10 12/12 存続・g26 追跡退場) |
   | +g6+f32 | 4/39 | (23.1875, 23.2) | famA g6 (12/12 存続) |
   | −f8+g20 | 4/39 | (23.1875, 23.2) | **famG (新規・第 2 メンバー)** |
   - **famG (−f8+gX) デビュー**: −f_{2j} ラダー famB (−f4)
     k=10..13 → famF (−f6) k=14..16 → **famG (−f8) k=19**
     (K2724 Notes 推奨 (b) の予測範囲 k=18..20 内で的中・2 メンバー
     同時デビュー)。
   - **famE2 両窓展開 (新規)**: k=18 ep+ の固定 index g16/g18/g20 が
     f 原子前進 (f26→f28) とともに ep− へ移動 (3 メンバー同一
     bracket (23.0, 23.05)・28/39)。ep+ にも存続し dual-window 化
     (famF の −f6+g18 (k=15, K2722) 以来)。
   - famE ep− 追跡メンバー g26 退場 (g10 単独)・famA コア第 2
     メンバー (+g30+f32) 復帰なし・famF 消失継続。
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/**8** (k=8..19)。
   - **rank(t) = 393 + #{条件付き below} が全 39 spot で厳密成立・
     t 単調**: 393×10 → 394 → **397×17 (famE2 trio 同時 cross の
     +3 ジャンプ・395/396 不現)** → 398×7 → **401×4
     (g10/g6/−f8+g20 trio 同一 bracket の +3 ジャンプ・399/400
     不現)**。ep− で同時 cross ジャンプは k-ladder 初観測
     (k=8..18 は単調かつ段差 +1 のみ)。
5. **ep+ below 構造 (条件付き 7・famE2 新メンバー g12・dip 継続)**:
   always **383** + conditional **7** + never 327 = 717。条件付き:
   - **famE2 (f28): +g12+f28 (41/42・(22.5882, 22.6)) 新規デビュー**・
     +g14+f28 (4/42・(22.875, 22.8824))・+g22+f28 (4/42・
     (22.875, 22.8824)・g20→g22 追跡交代)。
   - famE (f30): +g28+f30 (10/42・(22.8333, 22.8421)・g26→g28
     追跡存続)・+g8+f30 (6/42・(22.8571, 22.8667)・g8 存続・
     系列 27/39 → 20/44 → 14/41 → 6/42)。
   - famA: +g4+f32 (32/42・(22.65, 22.6667)・
     系列 39/40 → 39/40 → 34/39 → 36/44 → 33/41 → 32/42)。
   - famC: +g36+1 (低 t 側 23/42・系列 1→7→5→15→16→20→24→24→
     **23 (初の減数)**)。
   - famE3 (f26 = f_{2K−12}) デビューなし (watch 継続)。
   - ep+ 条件付き数系列 4 (k=17) → 8 (k=18) → **7** (k=19)。
   - **rank(t) = 384 + #{条件付き below} は厳密成立するが t 非単調
     (dip 継続)**: 385 → 386×8 → 387×13 → **386×9 (famC exit
     dip)** → 387×5 → 388×2 → **390×4 (g14/g22 同時 cross の
     +2 ジャンプ・389 不現)**。k=18 と同型の dip + 同時 cross
     飛ばし構造。
6. **always 系列 (k-ladder 第 15 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/232/269/309/352/**392**・
   ep+ 11/22/37/52/70/90/113/140/168/196/228/264/303/342/**383**。
   多項式則なし (第 15 差分は ep− +40・ep+ +41)。
7. **事前登録予測との突合 (claim Notes)**:
   - 的中: q0count(ep−) 3266・q0count(ep+) 2・達成値 717・MIN-FAMILY
     g34−g38 / f38−f34 (minCount 4)・C(78,5) = 21,111,090・+f36+1
     高 t 側 (29/39)・+g36+1 低 t 側 (23/42)・famE ep+ 存続
     {g28, g8}・famA g6 存続 (4/39)・famA g4 ep+ (32/42)・famA
     コア第 2 メンバー復帰なし・famF 消失継続・rank dip 継続。
   - **新規 3 件 (事前登録なし)**: (1) famG (−f8+gX) 2 メンバー
     同時デビュー。(2) famE2 両窓展開 (g16/g18/g20 の ep+→ep−
     移動・ep+ 新規 g12・追跡 g22 交代)。(3) ep− 初の同時 cross
     ジャンプ (2 回の +3 ジャンプ)。

## 実行方法・検証

kit README (research/experiments/s36-prescan-1130z-20261220/) 参照。
独立実装 xcheck36.js (再帰組合列挙 + model.js box5・増分 min/max なし) が
4 spot (ep− 277/12・254/11、ep+ 91/4・387/17) で distinct・q0count・below・
rank・minVal・minCount・minEqFormula すべて exact 一致。
決定性 2 回実行 (NSPOTS=999) elapsedMs 除き byte 一致 (stripped sha256
両 run 同一 52f8dd1a…)。kit script は公開済み s34-prescan kit からの
k=19 パラメータ編集版 (編集箇所は kit README に開示・famE probe regex
は s34 corrigendum を反映した f30 版)。

## エピステミック状態

[COMPUTED] (81 spot・k=19 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。famA コア法則は k=8..15 の 8 点有限則のまま (g6 単独存続則は
k=8..19 で 12/12・全称化は [CONJECTURED])。famG (−f8) は k=19 の 1 点
観測 (k=20 での存続が次回予測)。famE2 の dual-window 化は k=19 の 1 点
観測。famE3 (f_{2K−12}) は k=19 でデビューなし (k=20 watch 継続)。
rank の同時 cross ジャンプは k=18 (ep+)・k=19 (両窓) の 2 点観測。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。check.py/build.py 未実施
(repo checkout なし・慣例開示)。
