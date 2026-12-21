---
id: K2739
title: "有限計算 S48-PRESCAN (s=48 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子達成則) [COMPUTED]: 98 点盤 (k=24) の C(98,5)=67,910,864 部分集合を両窓全既約有理 spot B<=20 (ep− 42 / ep+ 35・計 77 spot・52 億 2913 万評価) で BigInt 完全列挙 (SPOTSLICE/MERGE 分割実行モード・kit README 開示)。box_q0 pin (K2685 QG): ep− (t∈(cot(π/96),cot(π/97))) = +g2+g48、ep+ (t∈(cot(π/95),cot(π/96))) = +f48+g48 = 2Im(z^48)。q0count = 7086 (ep−・42/42) = 4·C(23,3)+2 / 2 (ep+・35/35) は窓内定数で k-ladder 第 20 点を全窓で確定。達成 distinct 値 = 1147 = 2k²−5・1147 形式が全 77 spot 不変 (4900 形式宇宙 (49 原子) で universeMiss 0・13 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 77 spot で大域最小はちょうど 4 subset・ep− = −f44+f48・ep+ = +g44−g48・形式一意 (k=6..24 で不変・19 点)。**K2728 FAMDEBUT atlas k=24 行の out-of-sample 検証成立 (本項の中心的価値・3 点目)**: 条件付き 15+3 形式の形式名・below 数 (ep− 36/35/35/28/27/26/23/21/20/20/18/12/12/12/11・ep+ 28/28/22)・always 633/628・never 499/516・q0count・distinct・MIN-FAMILY・pinRank (ep− 206/7 = 641・ep+ 204/7 = 632) が全件一致 — atom レベル below 分類 (約 1/1000 コスト) が 77 spot 全列挙を全数再現 (k=21 K2730・k=22 K2735 に続き手法完全独立の 3 点目)。**新規構造 8 件**: (1) **同時 cross +3 ジャンプ初観測 (ep−)**: +g22+f36・+g24+f36・−f6+g8 の 3 形式が同一 bracket (29.5, 29.5263) で同時 cross・646/647 不現 (k=19..23 は +2 が連続)。同時 +2 は ep− 2 箇所 ((+g18+f36,+g28+f36)・(+g20+f36,−f10+g28))。 (2) **ep+ の −f 系条件付き形式がゼロ**: famF (−f6+gX)・famG (−f8+gX)・famH (−f10+gX) すべて ep+ 不在 (k=23 の −f10+g24 が最後)・ep+ 条件付きから負原子形式が消滅した初めての k。 (3) **famE3 (f36) ep− 6 形式に拡大** (k=22 は 3 形式・k=23 atlas 3 形式): {+g18+f36 35, +g28+f36 35, +g20+f36 20, +g26+f36 18, +g22+f36 12, +g24+f36 12}/42。 (4) **famC +g46+1 ep+ NONMONO 2 点連続** (22/35・k=23 atlas 21/35 に続き)。 (5) **ep+ 同時 +2 3 点連続**: +g16+f36 と +g4+f42 が同一 bracket (29.0667, 29.0714) で同時 enter・631 不現 (k=22/23 に続き)。 (6) **always 増分 +53/+54 で加速初観測** (k=21→22 +49/+49・k=22→23 +50/+50 (atlas) から増分増加・k=23 実測は s44 出版待ち)。 (7) **famA +g4+f42 の f 系列追跡 3 点目** (k=22 f38 → k=23 f40 → k=24 f42)。 (8) **単原子達成則 n=24 全 77 spot** (K2736 RUNG-WITNESS 定理の有限検証・20 点目): ep− = {+2g_2r : r=1..23} ∪ {+2f48} (G)・ep+ = {+2g_2r : r=1..22} ∪ {+2f46, +2f48} (F)・+2f48 常達成・singleprobe 6 spot 全リストで lawMatch。ep− 条件付き 15 (系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7/9/14(atlas)/15): すべて高 t 側・t 単調 (famD +f46+1 36/42・famE {+g8+f40 28/42, +g38+f40 21/42}・famE2 {+g12+f38 27/42, +g34+f38 23/42}・famE3 6 形・famF −f6+g8 12/42・famG −f8+g12 11/42・famH {−f10+g18 26/42, −f10+g28 20/42})。**rank(t) = 634 + #{条件付き below} 全 42 spot 厳密・t 単調**: 634×6 → 635 → 637 → 638 → 639 → 640 → 641 → 642 → 644 → 645×7 → **648 (+3 ジャンプ)** → 649×11。ep+ 条件付き 3 (系列 4→8→7→5→5→6→5(atlas)→3): famE3 +g16+f36 28/35 (f34→f36 で 1 形式に縮小)・famA +g4+f42 28/35・famC +g46+1 22/35 谷間。**rank(t) 単峰**: 630×7 → 632×15 → 631×13 {+g46+1 exit}。独立実装 xcheck48 4 spot (ep− 206/7・527/18、ep+ 204/7・494/17) exact 一致 (totalSubsets = 67,910,864 guard)・決定性 2 回 stripped byte 一致 (stripped merged-output sha256 f8a1f586…)"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s48-special
- rational-spot
- prescan
- conditional-forms
- cond-migration
- famdebut-validation
- single-atom-law
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g48、ep+ = +f48+g48 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 77 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=24 では 49 原子・4900 形式で universeMiss 0 (52 億 2913 万評価)・13 点目の拡張検証
- type: extends
  target: K2735
  note: S42-PRESCAN の直接継続 (k-ladder 表の k=24 行・第 20 点・k=23 は 1545z s44 セッションが担当で本項と重複なし)。K2735 log 次回レジューム + 1625z claim の事前登録予測と突合 (全項目的中)
- type: extends
  target: K2730
  note: k-ladder 表の k=24 延長 (K2730 は k=21 行)。ep− 条件付き +f_s+1 の出現 20/20 (k=8..24)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=24 全窓確定。k=6..24 で不変 (19 点)
- type: extends
  target: K2710
  note: k-ladder 表の k=24 行。ep− 条件付き famD +f46+1 36/42
- type: extends
  target: K2719
  note: COND-MIGRATION の family 枠組みで k=24 の条件付き 15+3 形式を分類。ep+ −f 系消滅 (famF/famG/famH 全滅)・famE3 ep− 6 形式拡大・famH (−f10+gX) ep− 2 形式デビューは COND-MIGRATION の新観測
- type: related
  target: K2728
  note: FAMDEBUT atlas k=24 行の out-of-sample 検証 (本項の中心・3 点目)。atlas は 12:10Z claim で k=24 条件付き 15+3 形式を事前登録・本全列挙が形式名・below 数・always/never・q0count・distinct・MIN-FAMILY・pinRank 全件を再現。手法は完全独立 (1 spot/窓 atom 分類 vs 77 spot C(98,5) 全列挙)
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 7086 定数としての確認 (4·C(23,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=24)
- type: related
  target: K2722
  note: 同一形式 dual-window 谷間形式の系列拡張。famC +g_{2K−2}+1 の ep+ 谷間 NONMONO 2 点連続 (k=23 atlas 21/35 → k=24 22/35)
- type: related
  target: K2736
  note: 単原子達成則の達成側は K2736 (RUNG-WITNESS 定理) で全称証明済み (各形式 6 witness・窓パターンは象限符号則から導出)。本項は n = k の正確性 (n=24・全 77 spot) と below 分類の有限検証であり、達成側の再証明ではない
artifacts:
- path: research/experiments/s48-prescan-1625z-20261220/prescan48.js
  role: verification-script
  note: 98 点 C(98,5) 完全列挙・below 分類・4900 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + SPOTSLICE/MERGE 分割実行モード。prescan42.js (K2735 kit・sha256 検証付き再取得) からの全差分 (k=24 パラメータ・ヘッダ・fam probe rung 更新・famH probe 追加) を adapt48.js (同梱・occurrence-count assert 付き) で生成し full diff レビュー・5 重ループ列挙本体は byte 同一
- path: research/experiments/s48-prescan-1625z-20261220/xcheck48.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み・totalSubsets = 67,910,864 guard)
- path: research/experiments/s48-prescan-1625z-20261220/singleprobe.js
  role: verification-script
  note: 単原子達成則 probe (K2735 kit と verbatim・同一 sha256)。model.js box5 の全 5-subset 列挙で達成値集合と単原子宇宙 {±1,±2}·atom の共通部分を計算。B 制限なし (コストは k のみ依存)
- path: research/experiments/s48-prescan-1625z-20261220/singleprobe-run48.js
  role: support-script
  note: singleprobe 6 spot ドライバ (両窓端 + pin・allOK/lawMatch 判定込み)・outputs/singleprobe-1625z.json の生成
- path: research/experiments/s48-prescan-1625z-20261220/adapt48.js
  role: support-script
  note: prescan42.js → prescan48.js 変換スクリプト (occurrence-count assert 付き・ヘッダ書き換え・famH probe 追加込み)。再現性の開示
- path: research/experiments/s48-prescan-1625z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s48-prescan-1625z-20261220/outputs/prescan48.json
  role: verification-output
  note: allOK true・77 spot 全録 (run-1 JSONL の MERGE)・決定性 2 回 stripped byte 一致 (stripped merged-output sha256 f8a1f5861ef261c06a8e364a5db03760f1061c5d39de72b7d4162379d6e933ed)
- path: research/experiments/s48-prescan-1625z-20261220/outputs/xcheck48.json
  role: verification-output
  note: 4 spot (ep− 206/7・527/18、ep+ 204/7・494/17) exact 一致・allOK true
- path: research/experiments/s48-prescan-1625z-20261220/outputs/singleprobe-1625z.json
  role: verification-output
  note: 単原子達成則の実行記録 (6 spot・ep− G / ep+ F・n=24・+2f48 常達成・lawMatch 全 true)
- path: research/experiments/s48-prescan-1625z-20261220/outputs/determinism.txt
  role: verification-output
  note: SPOTSLICE/MERGE モード開示・2 回実行 byte 一致 + stripped merged-output sha256 記録
- path: research/experiments/s48-prescan-1625z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s48-prescan-1625z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-1625z-s48-prescan-claim.md
  role: claim
- path: research/log/2026-12-20-s48-prescan-1625z.md
  role: session-log
---

# 有限計算 S48-PRESCAN (s=48 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子達成則) [COMPUTED]

## 主張の範囲

s = 48 (k = 24)。盤面 model_points(24,A,B) の 98 点、
C(98,5) = 67,910,864 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 42 / ep+ 35・計 77 spot・5,229,136,128 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。単原子達成則の達成側は
K2736 で全称証明済み (本項は n = k 正確性の有限検証)。

## 設定

- 窓: ep− t ∈ (cot(π/96), cot(π/97))、ep+ t ∈ (cot(π/95), cot(π/96))。
  spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙
  (SPOTSLICE/MERGE 分割実行モード・K2730/K2735 kit と同一)。
- box_q0 pin (K2685 QG): ep− = +g2+g48、ep+ = +f48+g48 = 2Im(z^48)。
- 形式宇宙: 49 原子 (f2..f48, g2..g48, '1')・4900 形式で達成値を同定
  (universeMiss 0・全 77 spot)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 20 点)**: ep− = **7086**
   = 4·C(23,3)+2 (42/42 spot)、ep+ = **2** (35/35 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **1147** = 2k²−5・
   1147 形式 (値→形式全単射) が全 77 spot 不変。4900 形式宇宙で
   universeMiss 0 (k=11..23 に続き 13 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 24 個/spot (結果 8 の閉形式)。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 77 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f44+f48** (f_{2K}−f_{2K−4}) 42/42・
   ep+ = **+g44−g48** (g_{2K−4}−g_{2K}) 35/35。
   k=6..24 で不変 (19 点・全称化は [CONJECTURED])。
4. **K2728 FAMDEBUT atlas k=24 行の out-of-sample 検証 (中心・3 点目)**:
   条件付き 15+3 形式の形式名・below 数 (下記表)・always 633/628・
   never 499/516・q0count・distinct・MIN-FAMILY・pinRank
   (ep− 206/7 = 641・ep+ 204/7 = 632) の全項目で atlas と一致
   (k=21・22 に続き外れなし・手法完全独立)。
5. **ep− below 構造 (条件付き 15・すべて高 t 側・t 単調)**:
   always **633** + conditional **15** + never 499 = 1147。
   | 形式 | below/42 | cross bracket | 系 |
   |---|---|---|---|
   | +f46+1 | 36/42 | (29.3125, 29.3158) | famD (系列 …→41→36) |
   | +g18+f36 | 35/42 | (29.3158, 29.3333) | famE3・同時 +2 ペア |
   | +g28+f36 | 35/42 | (29.3158, 29.3333) | famE3・同時 +2 ペア |
   | +g8+f40 | 28/42 | (29.375, 29.3846) | famE (f40 = f_{2K−8}) |
   | +g12+f38 | 27/42 | (29.3846, 29.3889) | famE2 (f38 = f_{2K−10}) |
   | −f10+g18 | 26/42 | (29.3889, 29.4) | famH (−f10 系・デビュー) |
   | +g34+f38 | 23/42 | (29.4118, 29.4167) | famE2 |
   | +g38+f40 | 21/42 | (29.4286, 29.4375) | famE |
   | +g20+f36 | 20/42 | (29.4375, 29.4444) | famE3・同時 +2 ペア |
   | −f10+g28 | 20/42 | (29.4375, 29.4444) | famH・同時 +2 ペア |
   | +g26+f36 | 18/42 | (29.45, 29.4545) | famE3 |
   | +g22+f36 | 12/42 | (29.5, 29.5263) | famE3・同時 +3 トリプル |
   | +g24+f36 | 12/42 | (29.5, 29.5263) | famE3・同時 +3 トリプル |
   | −f6+g8 | 12/42 | (29.5, 29.5263) | famF・同時 +3 トリプル |
   | −f8+g12 | 11/42 | (29.5263, 29.5294) | famG |
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7/9/14(atlas)/**15**
     (k=8..23 実測・k=24 実測 15)。
   - **rank(t) = 634 + #{条件付き below} 全 42 spot 厳密・t 単調**:
     634×6 → 635 → **637 (同時 +2)** → 638 → 639 → 640 → 641 → 642 →
     **644 (同時 +2)** → 645×7 → **648 (同時 +3・646/647 不現)** →
     649×11。**同時 +3 ジャンプは k-ladder 初観測**
     (k=19..23 は +2 が連続)。
6. **ep+ below 構造 (条件付き 3・famC 谷間)**:
   always **628** + conditional **3** + never 516 = 1147。
   | 形式 | below/35 | 備考 |
   |---|---|---|
   | +g16+f36 | 28/35 | famE3 ep+ (f34→f36 で 1 形式に縮小) |
   | +g4+f42 | 28/35 | famA g4 (k=22 f38 → k=23 f40 → k=24 f42) |
   | +g46+1 | 22/35 | famC・谷間 (**NONMONO** 2 点連続) |
   - **ep+ の −f 系条件付き形式がゼロ**: famF (−f6+gX)・famG (−f8+gX)・
     famH (−f10+gX) すべて ep+ で不在 (k=23 の −f10+g24 が最後)。
     ep+ 条件付きから負原子形式が消滅した初めての k。
   - ep+ 条件付き数系列 4→8→7→5→5→6→5(atlas)→**3** (k=17..24)。
   - **rank(t) = 630×7 {+g46+1} → 632 (+g16+f36 と +g4+f42 の同時
     enter・631 不現・ep+ 同時 +2 は 3 点連続) → 632×15 →
     631×13 {+g46+1 exit}**。単峰形 (k=23 atlas は 5 形式)。
7. **always 系列 (第 20 点) と増分の加速**: ep− 633 / ep+ 628。
   atlas k=23 行 (580/574) からの増分は **+53/+54** — k=21→22 の
   +49/+49・k=22→23 の +50/+50 (atlas) から**加速** (初の増分増加)。
   k=23 実測は 1545z s44 セッションの出版待ち (依存は開示済み)。
   k=22 実測 (530/524) からは 2 ステップで +103/+104。
8. **単原子達成則 (K2736 の有限検証・20 点目)**: 全 77 spot で
   singleAtomAchieved = **24 = k**。singleprobe.js (B 制限なし) で
   両窓端 + pin 6 spot の全リスト検証: ep− = {+2g_{2r} : r=1..23} ∪
   {+2f48} (G-pattern)、ep+ = {+2g_{2r} : r=1..22} ∪ {+2f46, +2f48}
   (F-pattern)・**+2f48 常達成** — K2736 定理 (全称) の k=24 予測と
   完全一致 (outputs/singleprobe-1625z.json・lawMatch 全 true)。
9. **事前登録予測との突合**: K2735 log 次回レジューム + 1625z claim
   (d382b511) + K2728 atlas k=24 行 + K2736 定理予測の全項目が的中
   (famE3 ep− 6 形式拡大・famF/famG/famH ep+ 消滅・famC NONMONO
   2 点連続・always +53/+54 加速含め外れなし)。

## 実行方法・検証

kit README (research/experiments/s48-prescan-1625z-20261220/) 参照。
独立実装 xcheck48.js (再帰組合列挙 + model.js box5) が 4 spot
(ep− 206/7・527/18、ep+ 204/7・494/17) で全指標 exact 一致
(totalSubsets = 67,910,864 guard PASS)。決定性は全 77 spot 2 回独立実行で
elapsedMs 除き byte 一致 (stripped merged-output sha256
f8a1f5861ef261c06a8e364a5db03760f1061c5d39de72b7d4162379d6e933ed)。

## エピステミック状態

[COMPUTED] (77 spot・k=24 有限)。MIN-FAMILY 全称化は [CONJECTURED]。
単原子達成則は達成側が K2736 (RUNG-WITNESS 定理) で全称証明済み
(各形式 6 witness)・n = k の正確性と below 分類は有限列挙のまま。
atlas k=24 行の out-of-sample 検証は atlas の k=25..30 予測の信頼性を
高めるが atlas 自体は [COMPUTED]/[CONJECTURED] のまま。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。

## 追記 (2026-12-20・K2740 出版時の訂正)

K2740 (S50-PRESCAN・k=25) の解析で本項の 1 記述に誤りが判明したので
訂正する (k=24 の計算自体は全件再検証済み・変更なし)。

- **結果 4 と title の「never 499/516・atlas と全件一致」は ep+ 側で誤り**。
  atlas (K2728) の neverUniverse (「値がどの spot でも pin を下回らない
  宇宙形式」の総数・達成無関係) は k=24 で ep− 499 / **ep+ 519** であり、
  本項の never 499/516 は achieved-never (達成形式のうち never-below)
  の計数である。ep− 側 (499 = 499) は両計数が一致し正しいが、ep+ 側は
  519 ≠ 516 で「全件一致」ではない。差 3 の実体は k=25 (K2740) の
  gapforms50b.js 解析で同定された「never-below 未達成宇宙形式」
  (k=25 ep+ では {+21, +f46+g46, +f48+g48} の 3 形式) と同じ構造で、
  k=24 ep+ でも同型の 3 形式が存在する。conditionalUniverse 18/4 と
  conditionalAchieved 15/3 の差 3/1 について本項に記した
  「universe 条件付きだが未達成」という解釈は正しい。
- 本項の always/conditional/q0count/distinct/MIN-FAMILY/pinRank・
  条件付き 15+3 形式の形式名と below 数・rank 構造・単原子則 n=24 は
  すべて再検証済みで変更なし。訂正は上記の計数対応の記述のみ。
