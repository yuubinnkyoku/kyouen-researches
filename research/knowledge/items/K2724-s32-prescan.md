---
id: K2724
title: "有限計算 S32-PRESCAN (s=32 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 70 点盤 (k=17) の C(70,5)=12,103,014 部分集合を両窓全既約有理 spot B<=20 (ep− 42 / ep+ 44・計 86 spot・10 億 4086 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/64),cot(π/65))) = +g2+g34、ep+ (t∈(cot(π/63),cot(π/64))) = +f34+g34 = 2Im(z^34)。q0count = 2242 (ep−・42/42) = 4·C(16,3)+2 / 2 (ep+・44/44) は窓内定数で k-ladder 第 13 点を全窓で確定。達成 distinct 値 = 573 = 2k²−5・573 形式が全 86 spot 不変 (K2701 2520 形式宇宙 (35 原子) で universeMiss 0・7 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 86 spot で大域最小はちょうど 4 subset・ep− = −f30+f34・ep+ = +g30−g34・形式一意 (k=6..17 で不変・12 点)。**K2723 claim Notes 予測は核心的中・MISS 3 件**: (1) 達成値の事前登録 578 は**算術スリップ** (正 573 = 2·289−5・−5 の取り忘れ・k-ladder 公式自体は 13/13 成立・開示済み)。(2) **famF (−f6+gX) は ep− 条件付きから完全消失** (k=14 初出 {g12,g14} → k=15 {g10,g18} → k=16 {g10} → k=17 ∅・ep+ もなし = famF 条件付きフェーズは k=14..16 の 3 点で終了)。(3) **ep+ rank 再単調化** (k=13..16 の非単調連鎖が終了・305×8→306→307×35・famC below 集合 (最低 24 spot) が +g8 の cross (20.2) より先に抜けるため 4 形式同時 below が発生しない)。ep− 条件付き 4 (系列 1/1/4/7/4/4/7/10/6/4): always 309 + conditional 4 (高 t 単調) + never 260・rank(t) = 310 + #{below} (310..314) 全 spot 厳密 (t 単調)。famD (+f32+1) 34/42 (系列 24/29/30/26/33/31/33/31/33/34・14/14)・famE ep− {g10 21/42, g22 14/42 (新規)} (g20/g12 退場)・famA g6 存続 (+g6+f28 9/42・10/10) だが**コア破綾 2 点目** (+g26+f28 は never・有限版コア法則は k=8..15 の 8 点則)・famG デビューなし (全構成員 always)。ep+: always 303 + conditional 4 + never 266・**famE ep+ 2 メンバー化 {g24 35/44 (新規), g8 20/44 (存続・予測的中)}** (k=14 {g10,g16} 以来)・famA g4 (+g4+f28 36/44・cross は窓内を更に上昇・系列 39/40→39/40→34/39→36/44)・famC (+g32+1) 低 t 側 24/44 (系列 1→7→5→15→16→20→24)。always 第 13 点: ep− 309・ep+ 303。C(70,5) = 12,103,014 の事前登録は正しかった。独立実装 xcheck 4 spot exact 一致・決定性 2 回 stripped byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s32-special
- rational-spot
- prescan
- conditional-forms
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g34、ep+ = +f34+g34 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 86 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=17 では 35 原子・2520 形式で universeMiss 0 (10 億 4086 万評価)・7 点目の拡張検証
- type: extends
  target: K2723
  note: S30-PRESCAN の直接継続 (k-ladder 表の k=17 行)。K2723 claim Notes の事前登録予測と突合 (核心的中・MISS 3 件は famF ep− 消失・rank 再単調化・達成値事前登録スリップ)
- type: extends
  target: K2719
  note: COND-MIGRATION (出版時 K2718) の family 枠組みで k=17 の条件付き 4+4 形式を分類。famA コア法則は破綾 2 点目 (有限版は k=8..15 の 8 点則)・famF 条件付きフェーズ終了 (k=14..16)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=17 全窓確定。k=6..17 で不変 (12 点)
- type: extends
  target: K2710
  note: k-ladder 表の k=17 延長。ep− 条件付き +f_s+1 の出現 14/14
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 2242 定数としての確認 (4·C(16,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=17)
artifacts:
- path: research/experiments/s32-prescan-0830z-20261220/prescan32.js
  role: verification-script
  note: 70 点 C(70,5) 完全列挙・below 分類・2520 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + famE ep+ g8 存続 probe・famF 存続 probe・famG watch・コア破維後 famA probe (全 spot モードで 86 spot)
- path: research/experiments/s32-prescan-0830z-20261220/xcheck32.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み・totalSubsets guard)
- path: research/experiments/s32-prescan-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s32-prescan-0830z-20261220/outputs/prescan32.json
  role: verification-output
  note: allOK true・86 spot 全録・決定性 2 回 stripped byte 一致。pretty 形で出版
- path: research/experiments/s32-prescan-0830z-20261220/outputs/xcheck32.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s32-prescan-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く・stripped sha256 両 run 同一) + 達成値事前登録スリップ (578→573) 開示
- path: research/experiments/s32-prescan-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s32-prescan-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-0830z-s32-prescan-claim.md
  role: claim
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 有限計算 S32-PRESCAN (s=32 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 32 (k = 17)。盤面 model_points(17,A,B) の 70 点、
C(70,5) = 12,103,014 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 42 / ep+ 44・計 86 spot・1,040,859,204 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 窓: ep− t ∈ (cot(π/64), cot(π/65))、ep+ t ∈ (cot(π/63), cot(π/64))。
  spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙 (NSPOTS=999 で
  86 spot 全数)。
- box_q0 pin (K2685 QG): ep− = +g2+g34、ep+ = +f34+g34 = 2Im(z^34)。
- 形式宇宙: 35 原子 (f2..f34, g2..g34, '1')・2520 形式で達成値を同定
  (universeMiss 0・全 86 spot)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 13 点)**: ep− = **2242**
   = 4·C(16,3)+2 (42/42 spot)、ep+ = **2** (44/44 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **573** = 2k²−5・
   573 形式 (値→形式全単射) が全 86 spot 不変。2520 形式宇宙で
   universeMiss 0 (k=11..16 に続き 7 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 17 個。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 86 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f30+f34** (f_{2K}−f_{2K−4}) 42/42・
   ep+ = **+g30−g34** (g_{2K−4}−g_{2K}) 44/44。
   k=6..17 で不変 (12 点・全称化は [CONJECTURED])。
4. **ep− below 構造 (条件付き 4・famF の ep− 消失)**:
   always **309** + conditional **4** + never 260 = 573。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/42 | cross bracket | 系 |
   |---|---|---|---|
   | +f32+1 | 34/42 | (20.4118, 20.4167) | famD (系列 24/29/30/26/33/31/33/31/33/34) |
   | +g10+f26 | 21/42 | (20.5263, 20.5294) | famE |
   | +g22+f26 (新規) | 14/42 | (20.5625, 20.5714) | famE |
   | +g6+f28 | 9/42 | (20.6000, 20.6111) | famA g6 (10/10) |
   **famF (−f6+gX) は ep− 条件付きから完全消失**: k=14 初出
   {g12,g14} → k=15 {g10,g18} → k=16 {g10} → k=17 **∅** (ep+ も
   条件付きなし = famF 条件付きフェーズは k=14..16 の 3 点で終了)。
   **famA コア破綾 2 点目**: +g26+f28 (g_{2K−8}) は never・
   g6 のみ存続 (9/42・k=8..17 で 10/10)。famE ep− 構成員交代
   {g10,g20,g12} → {g10 21/42, g22 14/42 (新規)}。
   famG (−f8+gX) は条件付きデビューなし (全構成員 always)。
   ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/**4** (k=8..17)。
   rank(t) = 310 + #{条件付き below} (310..314) が全 42 spot で
   厳密成立 (t 単調)。
5. **ep+ below 構造 (famE 2 メンバー化・rank 再単調化)**:
   always **303** + conditional 4 + never 266 = 573。条件付き:
   - **+g24+f26** (famE・高 t 側・新規): 35/44・cross ∈ (20.0833,
     20.0909)。famE ep+ は k=16 {g8} → k=17 **{g24, g8}** と
     2 メンバー化 (k=14 {g10,g16} 以来)。
   - **+g4+f28** (famA g4・高 t 側): 36/44・cross ∈ (20.0769,
     20.0833)・below 数系列 39/40 → 39/40 → 34/39 → **36/44**
     (窓内 cross は更に上昇し維持)。
   - **+g8+f26** (famE・高 t 側): 20/44・cross ∈ (20.1875, 20.2)。
     **g8 存続** (K2723 Notes 予測的中・27/39 → 20/44)。
   - **+g32+1** (= +g_{2K−2}+1・低 t 側): 24/44・below は最低 t 側
     24 spot。below 数系列 1 (k=11) → 7 → 5 → 15 → 16 → 20 →
     **24** (k=17)。
   **rank(t) = 304 + #{条件付き below} は全 44 spot で厳密成立
   (rank 305..307) し t 単調 (305×8 → 306 → 307×35)**。
   **k=13..16 の非単調連鎖が終了** (初の再単調化): famC below
   集合 (最低 24 spot) が +g8 の cross (20.2) より先に抜けるため
   4 形式同時 below が発生せず、単調な段差になる。
6. **always 系列 (k-ladder 第 13 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/232/269/**309**・
   ep+ 11/22/37/52/70/90/113/140/168/196/228/264/**303**。
   多項式則なし (第 13 差分は ep− +40・ep+ +39)。
7. **事前登録予測との突合 (K2723 claim Notes)**:
   - 的中: q0count(ep−) 2242・q0count(ep+) 2・MIN-FAMILY
     g30−g34 / f34−f30 (minCount 4)・+f32+1 高 t 側 (34/42)・
     +g32+1 低 t 側 (24/44)・famE ep+ g8 存続 (20/44)・famA g6
     存続 (9/42)・famA g4 ep+ below 数観察 (36/44)・
     C(70,5) = 12,103,014 (スリップなし・xcheck
     totalSubsets guard PASS)。
   - **MISS 3 件**: (1) 達成値の事前登録数値 **578 は算術スリップ**
   (正 573 = 2·289−5・−5 の取り忘れ・k-ladder 公式自体は 13/13
   成立・K2716/K2722 と同じ慣例で開示)。(2) famF −f6+g10 の存続
   予測は MISS: famF は ep− 条件付きから完全消失 (3 点フェーズ
   終了)。(3) rank 形状予測は MISS: 再単調化 (非単調連鎖の終了)。
   - famG 条件付きデビュー: なし (watch 継続)。

## 実行方法・検証

kit README (research/experiments/s32-prescan-0830z-20261220/) 参照。
独立実装 xcheck32.js (再帰組合列挙 + model.js box5・増分 min/max なし) が
4 spot (ep− 102/5・143/7、ep+ 401/20・221/11) で distinct・q0count・below・
rank・minVal・minCount・minEqFormula すべて exact 一致。
決定性 2 回実行 (NSPOTS=999) elapsedMs 除き byte 一致 (stripped sha256
両 run 同一 9eb15fa4…)。kit script は公開済み s30-prescan kit からの
k=17 パラメータ編集版 (編集箇所は kit README に開示)。

## エピステミック状態

[COMPUTED] (86 spot・k=17 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。famA コア法則は k=8..15 の 8 点有限則として確定 (g6 単独
存続則は k=8..17 で 10/10・全称化は [CONJECTURED])。famF 条件付き
フェーズ終了 (k=14..16)・rank 非単調は恒常的でない (k=13..16 のみ)。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。check.py/build.py 未実施
(repo checkout なし・慣例開示)。

## 追記 (2026-12-20 1920z セッション・kit ラベル誤記の開示と訂正)

本項出版後の 1920z セッションで、kit の outputs/prescan32.json の
`windows.epminus.boxq0`・`windows.epplus.boxq0` **ラベル文字列が誤記**
(`+g2+g30` / `+f30+g30`・正しくは `+g2+g34` / `+f34+g34`) であることを
発見し、訂正版を出版した (kit README「訂正・開示」参照)。
**本項の全結果は影響を受けない**: 誤記は prescan32.js レポート部の
ラベル 1 行のみで、計算は最初から正しい QG pin (boxq0Form
{i:1,j:33} / {i:32,j:33} = +g2+g34 / +f34+g34) を使用していた。
修正版での全 86 spot 再実行が出版済み JSON と **boxq0 ラベル 2 件 +
elapsedMs 85 件以外の全フィールドで完全一致** (below/rank/q0count/
min/achieved 系の全数値が再現) したことで、計算の正しさも独立に
確認された。本項本文の記述 (ep− = +g2+g34・ep+ = +f34+g34 =
2Im(z^34)) が正しい。
