---
id: K2725
title: "有限計算 S34-PRESCAN (s=34 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 74 点盤 (k=18) の C(74,5)=16,108,764 部分集合を両窓全既約有理 spot B<=20 (ep− 46 / ep+ 41・計 87 spot・14 億 0146 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/68),cot(π/69))) = +g2+g36、ep+ (t∈(cot(π/67),cot(π/68))) = +f36+g36 = 2Im(z^36)。q0count = 2722 (ep−・46/46) = 4·C(17,3)+2 / 2 (ep+・41/41) は窓内定数で k-ladder 第 14 点を全窓で確定。達成 distinct 値 = 643 = 2k²−5・643 形式が全 87 spot 不変 (K2701 2812 形式宇宙 (37 原子) で universeMiss 0・8 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 87 spot で大域最小はちょうど 4 subset・ep− = −f32+f36・ep+ = +g32−g36・形式一意 (k=6..18 で不変・13 点)。**K2724 claim Notes 予測は核心的中 (算術スリップなし)**。**新規構造 2 件**: (1) **famE2 (f26 = f_{2K−10} 系) の ep+ 条件付きへの 4 メンバー同時デビュー** (+g20+f26 32/41・+g14+f26 27/41・+g16+f26 12/41・+g18+f26 12/41・k=17 まで f24/f26 系は条件付きなし・ep+ 条件付き 4→8 の倍増の正体)。(2) **ep+ rank 再非単調化** (344×8→345→346×5→347×7→348×3→347×3 (famC exit dip)→348×2→350×12 (+g16/+g18 同時 cross の +2 ジャンプ・349 不現)・k=17 の単調窓は k=17 限り)。ep− 条件付き 4 (系列 1/1/4/7/4/4/7/10/6/4/4): always 352 + conditional 4 (高 t 単調・+f34+1 39/46 (famD 系列 →39)・famE {g10 15/46, g24 7/46}・famA g6 10/46 (11/11)) + never 287・rank(t) = 353 + #{below} (353..357) 全 spot 厳密 (t 単調)。famF 消失継続 (両窓なし・フェーズ終了 k=14..16 再確認)・famA コア第 2 メンバー (+g28+f30) 復帰なし (有限コア法則は k=8..15 の 8 点則)・famG デビューなし。always 第 14 点: ep− 352・ep+ 342 (多項式則なし)。C(74,5) = 16,108,764 の事前登録は正しかった。独立実装 xcheck 4 spot exact 一致・決定性 2 回 stripped byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s34-special
- rational-spot
- prescan
- conditional-forms
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g36、ep+ = +f36+g36 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 87 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=18 では 37 原子・2812 形式で universeMiss 0 (14 億 0146 万評価)・8 点目の拡張検証
- type: extends
  target: K2724
  note: S32-PRESCAN の直接継続 (k-ladder 表の k=18 行)。K2724 claim Notes の事前登録予測と突合 (核心的中・新規 2 件は famE2 デビューと rank 再非単調化)
- type: extends
  target: K2719
  note: COND-MIGRATION の family 枠組みで k=18 の条件付き 4+8 形式を分類。famE2 (f_{2K−10} 系) は family ladder の新ファミリー (k=18 初出・4 メンバー同時)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=18 全窓確定。k=6..18 で不変 (13 点)
- type: extends
  target: K2710
  note: k-ladder 表の k=18 延長。ep− 条件付き +f_s+1 の出現 15/15 (k=8..18)
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 2722 定数としての確認 (4·C(17,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=18)
artifacts:
- path: research/experiments/s34-prescan-1130z-20261220/prescan34.js
  role: verification-script
  note: 74 点 C(74,5) 完全列挙・below 分類・2812 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + famE ep+ 追跡メンバー probe・famF 消失 probe・famG watch・コア破維後 famA probe (全 spot モードで 87 spot)。**CORRIGENDUM (1130z task 3)**: 初版は epPlusFamENonempty probe regex が s32 kit から f26 のまま残存 (k=18 編集時の置換黙失敗)。k=18 では f26 regex が famE2 形式に一致して true・修正 f28 regex でも famE 形式存在で true のため JSON フィールド値は不変・数値結果はすべて不変。修正版 (sha256 c39e99f5…) で再実行し run1 と stripped byte 一致を確認
- path: research/experiments/s34-prescan-1130z-20261220/xcheck34.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み・totalSubsets guard)
- path: research/experiments/s34-prescan-1130z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s34-prescan-1130z-20261220/outputs/prescan34.json
  role: verification-output
  note: allOK true・87 spot 全録・決定性 2 回 stripped byte 一致。pretty 形で出版
- path: research/experiments/s34-prescan-1130z-20261220/outputs/xcheck34.json
  role: verification-output
  note: 4 spot exact 一致・allOK true (ep+ spot 238/11→237/11 修正は determinism.txt に開示)
- path: research/experiments/s34-prescan-1130z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く・stripped sha256 両 run 同一) + 事前登録結果 + xcheck spot 修正開示
- path: research/experiments/s34-prescan-1130z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s34-prescan-1130z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-1130z-s34-prescan-claim.md
  role: claim
- path: research/log/2026-12-20-s34-prescan-1130z.md
  role: session-log
---

# 有限計算 S34-PRESCAN (s=34 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 34 (k = 18)。盤面 model_points(18,A,B) の 74 点、
C(74,5) = 16,108,764 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 46 / ep+ 41・計 87 spot・1,401,462,468 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 窓: ep− t ∈ (cot(π/68), cot(π/69))、ep+ t ∈ (cot(π/67), cot(π/68))。
  spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙 (NSPOTS=999 で
  87 spot 全数)。
- box_q0 pin (K2685 QG): ep− = +g2+g36、ep+ = +f36+g36 = 2Im(z^36)。
- 形式宇宙: 37 原子 (f2..f36, g2..g36, '1')・2812 形式で達成値を同定
  (universeMiss 0・全 87 spot)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 14 点)**: ep− = **2722**
   = 4·C(17,3)+2 (46/46 spot)、ep+ = **2** (41/41 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **643** = 2k²−5・
   643 形式 (値→形式全単射) が全 87 spot 不変。2812 形式宇宙で
   universeMiss 0 (k=11..17 に続き 8 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 18 個。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 87 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f32+f36** (f_{2K}−f_{2K−4}) 46/46・
   ep+ = **+g32−g36** (g_{2K−4}−g_{2K}) 41/41。
   k=6..18 で不変 (13 点・全称化は [CONJECTURED])。
4. **ep− below 構造 (条件付き 4)**:
   always **352** + conditional **4** + never 287 = 643。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/46 | cross bracket | 系 |
   |---|---|---|---|
   | +f34+1 | 39/46 | (21.6842, 21.6875) | famD (系列 24/29/30/26/33/31/33/31/33/34/39) |
   | +g10+f28 | 15/46 | (21.8571, 21.8667) | famE (g10 11/11 存続) |
   | +g6+f30 | 10/46 | (21.8947, 21.9000) | famA g6 (11/11 存続) |
   | +g24+f28 | 7/46 | (21.9167, 21.9231) | famE・g22→g24 追跡 (g_{2K−12}) |
   famA コア第 2 メンバー (+g28+f30) は never (復帰なし・有限コア法則は
   k=8..15 の 8 点則のまま)。famF 両窓なし (フェーズ終了 k=14..16 の
   再確認)。famG デビューなし。
   ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/**4** (k=8..18)。
   rank(t) = 353 + #{条件付き below} (353..357) が全 46 spot で厳密成立
   (t 単調・353×7 → 354×24 → 355×5 → 356×3 → 357×7)。
5. **ep+ below 構造 (famE2 デビュー・条件付き 4→8・rank 再非単調化)**:
   always **342** + conditional **8** + never 293 = 643。条件付き:
   - **famE2 (f26 = f_{2K−10}) 4 メンバー同時デビュー (新規)**:
     +g20+f26 (32/41・cross ∈ (21.3750, 21.3846))・
     +g14+f26 (27/41・(21.4167, 21.4211))・
     +g16+f26 (12/41・(21.5385, 21.5455))・
     +g18+f26 (12/41・(21.5385, 21.5455))。
     ep+ 条件付きへの f_{2K−10} 系の初出現 (k=17 まで f24/f26 系は
     条件付きなし)。
   - famE (f28 = f_{2K−8}): +g26+f28 (20/41・(21.4615, 21.4667)・
     g24→g26 追跡メンバー存続)・+g8+f28 (14/41・(21.5294, 21.5333)・
     g8 存続・系列 27/39 → 20/44 → 14/41)。
   - famA: +g4+f30 (33/41・(21.3684, 21.3750)・
     系列 39/40 → 39/40 → 34/39 → 36/44 → 33/41)。
   - famC: +g34+1 (低 t 側 24/41・below は最低 t 側 24 spot
     (t ∈ [21.3125, 21.5454])・系列 1→7→5→15→16→20→24→**24** (停滞))。
   **rank(t) = 343 + #{条件付き below} は厳密成立するが t 非単調
   (再非単調化)**: 344×8 → 345 → 346×5 → 347×7 → 348×3 →
   **347×3 (famC exit dip)** → 348×2 → **350×12 (g16/g18 同時 cross
   の +2 ジャンプ・349 不現)**。k=17 の単調窓は k=17 限り。
6. **always 系列 (k-ladder 第 14 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/232/269/309/**352**・
   ep+ 11/22/37/52/70/90/113/140/168/196/228/264/303/**342**。
   多項式則なし (第 14 差分は ep− +43・ep+ +39)。
7. **事前登録予測との突合 (K2724 claim Notes)**:
   - 的中: q0count(ep−) 2722・q0count(ep+) 2・達成値 643 (算術スリップ
     なし)・MIN-FAMILY g32−g36 / f36−f32 (minCount 4)・C(74,5) =
     16,108,764・+f34+1 高 t 側・+g34+1 低 t 側 (24/41)・famE ep+ 存続
     {g26, g8}・famA g6 存続・famA コア第 2 メンバー復帰なし・famF
     消失継続・famG デビューなし。
   - **新規 2 件 (事前登録なし)**: (1) famE2 (f26 系) 4 メンバー同時
     デビュー・ep+ 条件付き 4→8。(2) rank 再非単調化 (dip 復活・
     349 飛ばしジャンプ)。

## 実行方法・検証

kit README (research/experiments/s34-prescan-1130z-20261220/) 参照。
独立実装 xcheck34.js (再帰組合列挙 + model.js box5・増分 min/max なし) が
4 spot (ep− 109/5・153/7、ep+ 427/20・237/11) で distinct・q0count・below・
rank・minVal・minCount・minEqFormula すべて exact 一致。
決定性 2 回実行 (NSPOTS=999) elapsedMs 除き byte 一致 (stripped sha256
両 run 同一 207d2d96…)。kit script は公開済み s32-prescan kit からの
k=18 パラメータ編集版 (編集箇所は kit README に開示)。

## エピステミック状態

[COMPUTED] (87 spot・k=18 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。famA コア法則は k=8..15 の 8 点有限則のまま (g6 単独存続則は
k=8..18 で 11/11・全称化は [CONJECTURED])。famE2 (f_{2K−10}) は k=18 の
1 点観測 (k=19 での存続・交代・famE3 (f_{2K−12}) デビューは次回予測)。
rank 非単調は恒常的でない (k=13..16 と k=18 で dip・k=17 は単調)。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。check.py/build.py 未実施
(repo checkout なし・慣例開示)。
