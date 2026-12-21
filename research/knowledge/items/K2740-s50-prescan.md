---
id: K2740
title: "有限計算 S50-PRESCAN (s=50 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子達成則) [COMPUTED]: 102 点盤 (k=25) の C(102,5)=83,291,670 部分集合を両窓全既約有理 spot B<=20 (ep− 42 / ep+ 41・計 83 spot・69 億 1320 万評価) で BigInt 完全列挙 (SPOTSLICE/MERGE 分割実行モード・kit README 開示)。box_q0 pin (K2685 QG): ep− (t∈(cot(π/96),cot(π/97))) = +g2+g50、ep+ (t∈(cot(π/95),cot(π/96))) = +f50+g50 = 2Im(z^50)。q0count = 8098 (ep−・42/42) = 4·C(24,3)+2 / 2 (ep+・41/41) は窓内定数で k-ladder 第 21 点を全窓で確定。達成 distinct 値 = 1245 = 2k²−5・1245 形式が全 83 spot 不変 (5304 形式宇宙 (51 原子) で universeMiss 0・14 点目の拡張検証・claim の「5100 形式」は pair 数との算術誤記でランタイムは正しく 5304・開示済み)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 83 spot で大域最小はちょうど 4 subset・ep− = −f46+f50・ep+ = +g46−g50・形式一意 (k=6..25 で不変・20 点)。**K2728 FAMDEBUT atlas k=25 行の out-of-sample 検証成立 (本項の中心的価値・4 点目)**: 条件付き 9+5 形式の形式名・below 数 (ep− 36/25/22/21/19/15/14/5/4・ep+ 39/30/27/10/6)・always 693/686・never (achieved) 543/554・q0count・distinct・MIN-FAMILY・pinRank (ep− 307/10 = 697・ep+ 395/13 = 690) が全件一致 — atom レベル below 分類 (約 1/1000 コスト) が 83 spot 全列挙を全数再現 (k=21 K2730・k=22 K2735・k=24 K2739 に続き手法完全独立の 4 点目)。**新規構造 8 件**: (1) **famE2 (F_3・f_{2K−10} 系) ep+ 復帰**: +g10+f40 39/41 — atlas k=20..25 行で k=22, 23, 24 の 3 窓連続不在を打破 (k=20, 21 は各 2 形式)。famE (F_2・f_{2K−8} 系) ep+ は k=20..25 の 6 窓連続不在が継続 (claim の「famE ep+ 復帰・4 窓空洞」は famE/famE2 ラベル逆転と窓数え誤り・形式予測自体は的中・訂正開示)。 (2) **ep− 同時 cross 消滅**: 9 条件付き形式の bracket がすべて互いに素で rank が 694→703 へ全 +1 ステップ (k=24 の同時 +2/+3 ジャンプが消滅)。rank(t) = 694 + #{条件付き below} 全 42 spot 厳密・t 単調: 694×6 → 695×11 → 696×3 → 697×1 → 698×2 → 699×4 → 700×1 → 701×9 → 702×1 → 703×4。 (3) **ep+ rank 孤立島・単峰形崩壊初観測**: 688×2 → 689×12 → 690×16 → 689×1 (孤立島) → 690×4 → 691×6 — famC +g48+1 の NONMONO が rank を一時的に戻す (k=24 は 630×7 → 632×15 → 631×13 の単峰形)。 (4) **famC NONMO 3 点連続** (+g48+1 30/41・k=23 +g44+1 → k=24 +g46+1 → k=25 +g48+1)。 (5) **always 増分 +60/+58 で 2 点連続加速** (k=22→23 +50/+50 (atlas)・k=23→24 +53/+54 から増分増加)。 (6) **famE3 (f_{2K−12} = f38 系) ep− 6→3 縮小・ep+ 1→2 拡大** (ep− {+g18+f38 22, +g30+f38 19, +g20+f38 4}/42・ep+ {+g32+f38 10, +g16+f38 6}/41)。 (7) **famG (−f8+gX)・famH (−f10+gX) が両窓とも不在**・ep− 負原子条件付きが famF −f6+g8 5/42 のみに縮小 (k=24 は famF/G/H 4 形式)。famG ep− 不在は k=21 に続き 2 度目・famH ep− 不在は k=20..22 に続き 4 点目 (claim の「初の ep− famG 欠席」は atlas k=21 行で否定)。 (8) **単原子達成則 n=25 全 83 spot** (K2736 RUNG-WITNESS 定理の有限検証・21 点目): ep− = {+2g_2r : r=1..24} ∪ {+2f50} (G)・ep+ = {+2g_2r : r=1..23} ∪ {+2f48, +2f50} (F)・+2f50 常達成・singleprobe 6 spot 全リストで lawMatch。**never-below / sometimes-below 未達成形式の完全特定 (新規・atlas と prescan の計数差の実体)**: atlas neverUniverse (ep− 543 / ep+ 557) と achieved-never (543/554) の差は ep+ の 3 形式 {+21, +f46+g46, +f48+g48} (値が全 spot で pin を下回らない非達成宇宙形式)・conditionalUniverse 12/6 と conditionalAchieved 9/5 の差 3/1 は sometimes-below 未達成 (ep− {+2f48, +21, +f48+g48}・ep+ {+2g48}) — gapforms50b.js (kit 同梱・'1' 原子の命名バグを持つ初版は廃棄) で特定・k=24 (K2739) の ep+ 差 3 と同構造。**K2739 訂正**: K2739 の「never 499/516 が atlas と全件一致」記述は ep+ 側で誤り (atlas k=24 neverUniverse は 519・516 は achieved-never) — K2739 追記セクションで訂正。独立実装 xcheck50 4 spot (ep− 307/10・611/20、ep+ 395/13・393/13) exact 一致 (totalSubsets = 83,291,670 guard)・決定性 2 回 elapsedMs 正規化で byte 一致 (正規化 sha256 06439c2d…)・実行環境リセット (17:20Z) を跨いだ再構築・sha256 検証再取得・決定的再生成を determinism.txt に開示"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s50-special
- rational-spot
- prescan
- conditional-forms
- cond-migration
- famdebut-validation
- single-atom-law
- unachieved-forms
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g50、ep+ = +f50+g50 = 2Im(z^{s})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 83 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=25 では 51 原子・5304 形式で universeMiss 0 (69 億 1320 万評価)・14 点目の拡張検証。claim の「5100 形式」は pair 計数との算術誤記 (ランタイムは 5304 正確・gapforms50b.js が独立再構築で確認)
- type: extends
  target: K2739
  note: S48-PRESCAN の直接継続 (k-ladder 表の k=25 行・第 21 点・k=23 は 1545z s44 セッションが担当で本項と重複なし)。K2739 log 次回レジューム + 1710z claim (窓誤記は計算開始前の 1716Z に訂正済み) の事前登録予測と突合 (形式名・below 数は全項目的中・famE/famE2 ラベル逆転と窓数え・famG 初欠席注記は訂正開示)
- type: extends
  target: K2730
  note: k-ladder 表の k=25 延長 (K2730 は k=21 行)。ep− 条件付き +f_s+1 の出現 21/21 (k=8..25)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=25 全窓確定。k=6..25 で不変 (20 点)
- type: extends
  target: K2710
  note: k-ladder 表の k=25 行。ep− 条件付き famD +f48+1 36/42 (系列 …→41→36→36)
- type: extends
  target: K2719
  note: COND-MIGRATION の family 枠組み (F_j = +g_{2r}+f_{2K−4−2j}) で k=25 の条件付き 9+5 形式を分類。famE2 ep+ 復帰 (3 窓不在の打破)・famE3 ep− 6→3 縮小・famG/famH 両窓不在は COND-MIGRATION の新観測。claim の famE/famE2 ラベルは本項の正規定義で訂正
- type: related
  target: K2728
  note: FAMDEBUT atlas k=25 行の out-of-sample 検証 (本項の中心・4 点目)。atlas は 12:10Z claim で k=25 条件付き 9+5 形式を事前登録・本全列挙が形式名・below 数・always/never・q0count・distinct・MIN-FAMILY・pinRank 全件を再現。手法は完全独立 (1 spot/窓 atom 分類 vs 83 spot C(102,5) 全列挙)。atlas neverUniverse (543/557) / conditionalUniverse (12/6) と achieved 計数 (543/554・9/5) の差 0/3・3/1 は未達成宇宙形式で完全説明 (k=24 の ep+ 差 3 と同構造・K2739 訂正の起源)
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 8098 定数としての確認 (4·C(24,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=25)
- type: related
  target: K2722
  note: 同一形式 dual-window 谷間形式の系列拡張。famC +g_{2K−2}+1 の ep+ 谷間 NONMO 3 点連続 (k=23 29 → k=24 22 → k=25 30)・rank 孤立島 (689×1) の初観測
- type: related
  target: K2736
  note: 単原子達成則の達成側は K2736 (RUNG-WITNESS 定理) で全称証明済み (各形式 6 witness・窓パターンは象限符号則から導出)。本項は n = k の正確性 (n=25・全 83 spot) と below 分類の有限検証であり、達成側の再証明ではない
artifacts:
- path: research/experiments/s50-prescan-1710z-20261220/prescan50.js
  role: verification-script
  note: 102 点 C(102,5) 完全列挙・below 分類・5304 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + SPOTSLICE/MERGE 分割実行モード。prescan48.js (K2739 kit・sha256 検証付き再取得 9afa9140…) からの全差分を adapt50.js (同梱・occurrence-count assert 付き) で生成し full diff レビュー・5 重ループ列挙本体は byte 同一。ヘッダコメントの「5100 forms」は pair 計数との算術誤記 (ランタイム式は 5304 正確)
- path: research/experiments/s50-prescan-1710z-20261220/xcheck50.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み・totalSubsets = 83,291,670 guard)
- path: research/experiments/s50-prescan-1710z-20261220/singleprobe.js
  role: verification-script
  note: 単原子達成則 probe (K2739 kit と verbatim・同一 sha256 921fa6d2…)。model.js box5 の全 5-subset 列挙で達成値集合と単原子宇宙 {±1,±2}·atom の共通部分を計算。B 制限なし
- path: research/experiments/s50-prescan-1710z-20261220/singleprobe-run50.js
  role: support-script
  note: singleprobe 6 spot ドライバ (両窓端 + pin・allOK/lawMatch 判定込み)・outputs/singleprobe-1710z.json の生成
- path: research/experiments/s50-prescan-1710z-20261220/adapt50.js
  role: support-script
  note: prescan48.js → prescan50.js 変換スクリプト (occurrence-count assert 付き・ヘッダ書き換え・窓パラメータ訂正込み)。再現性の開示
- path: research/experiments/s50-prescan-1710z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s50-prescan-1710z-20261220/compare50.js
  role: verification-script
  note: atlas k=25 行の below 分類 (always 4749/4741・conditional 12/6・never 543/557・宇宙 5304) を atlas と独立な値比較ロジックで再計算し全件一致・差分ゼロを確認
- path: research/experiments/s50-prescan-1710z-20261220/gapforms50b.js
  role: verification-script
  note: never-below / sometimes-below 未達成形式の特定 (ep− 0/3・ep+ 3/1)。'1' 原子を誤って f52 と命名した初版 gapforms50.js は廃棄 (出版せず)
- path: research/experiments/s50-prescan-1710z-20261220/analyze50.js
  role: support-script
  note: prescan50.json からの窓レベルサマリ抽出 (README/K item の数値抽出支援)
- path: research/experiments/s50-prescan-1710z-20261220/runall50.sh
  role: support-script
  note: run-1/run-2 両窓並列実行 + MERGE + xcheck/singleprobe ドライバの一括実行スクリプト (runall50.log 参照)
- path: research/experiments/s50-prescan-1710z-20261220/outputs/prescan50.json
  role: verification-output
  note: allOK true・83 spot 全録 (run-1 JSONL の MERGE)・決定性 2 回 elapsedMs 正規化で byte 一致 (正規化 sha256 06439c2d…・determinism.txt に定義)
- path: research/experiments/s50-prescan-1710z-20261220/outputs/xcheck50.json
  role: verification-output
  note: 4 spot (ep− 307/10・611/20、ep+ 395/13・393/13) exact 一致・allOK true
- path: research/experiments/s50-prescan-1710z-20261220/outputs/singleprobe-1710z.json
  role: verification-output
  note: 単原子達成則の実行記録 (6 spot・ep− G / ep+ F・n=25・+2f50 常達成・lawMatch 全 true)
- path: research/experiments/s50-prescan-1710z-20261220/outputs/gapforms50.json
  role: verification-output
  note: never-below / sometimes-below 未達成形式リスト (ep− neverBelow 0・sometimes 3 {+2f48, +21, +f48+g48}・ep+ neverBelow 3 {+21, +f46+g46, +f48+g48}・sometimes 1 {+2g48})
- path: research/experiments/s50-prescan-1710z-20261220/outputs/determinism.txt
  role: verification-output
  note: SPOTSLICE/MERGE モード開示・2 回実行 elapsedMs 正規化 byte 一致 + 正規化 sha256 記録 + 実行環境リセット (17:20Z) の再構築手順開示
- path: research/experiments/s50-prescan-1710z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s50-prescan-1710z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-1710z-s50-prescan-claim.md
  role: claim
  note: 事前登録 (9b39b042 → 窓誤記を 1716Z 計算開始前に訂正した 37d64987) → CLOSED 更新 (結果サマリ・famE/famE2 ラベル逆転と窓数え・famG 初欠席注記の訂正・宇宙 5304 誤記・リセット開示)
- path: research/log/2026-12-20-s50-prescan-1710z.md
  role: session-log
---

# 有限計算 S50-PRESCAN (s=50 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子達成則) [COMPUTED]

## 主張の範囲

s = 50 (k = 25)。盤面 model_points(25,A,B) の 102 点、
C(102,5) = 83,291,670 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 42 / ep+ 41・計 83 spot・6,913,208,810 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。単原子達成則の達成側は
K2736 で全称証明済み (本項は n = k 正確性の有限検証)。

## 設定

- 窓: ep− t ∈ (cot(π/96), cot(π/97))、ep+ t ∈ (cot(π/95), cot(π/96))
  (K2685 QG 窓則 4k−4・claim 初版の窓誤記は計算開始前に訂正)。
  spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙
  (SPOTSLICE/MERGE 分割実行モード・K2730/K2735/K2739 kit と同一)。
- box_q0 pin (K2685 QG): ep− = +g2+g50、ep+ = +f50+g50 = 2Im(z^50)。
- 形式宇宙: 51 原子 (f2..f50, g2..g50, '1')・5304 形式
  (C(51,2)·4 = 5100 pair + 51·4 = 204 single) で達成値を同定
  (universeMiss 0・全 83 spot)。claim の「5100 形式」は pair 計数との
  算術誤記 (ランタイムは正確・開示済み)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 21 点)**: ep− = **8098**
   = 4·C(24,3)+2 (42/42 spot)、ep+ = **2** (41/41 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **1245** = 2k²−5・
   1245 形式 (値→形式全単射) が全 83 spot 不変。5304 形式宇宙で
   universeMiss 0 (k=11..24 に続き 14 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 25 個/spot (結果 8 の閉形式)。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 83 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f46+f50** (f_{2K}−f_{2K−4}) 42/42・
   ep+ = **+g46−g50** (g_{2K−4}−g_{2K}) 41/41。
   k=6..25 で不変 (20 点・全称化は [CONJECTURED])。
4. **K2728 FAMDEBUT atlas k=25 行の out-of-sample 検証 (中心・4 点目)**:
   条件付き 9+5 形式の形式名・below 数 (下記表)・always 693/686・
   never (achieved) 543/554・q0count・distinct・MIN-FAMILY・pinRank
   (ep− 307/10 = 697・ep+ 395/13 = 690) の全項目で atlas と一致
   (k=21/22/24 に続き外れなし・手法完全独立)。
   atlas neverUniverse (543/557)・conditionalUniverse (12/6) との
   計数差 0/3・3/1 は未達成宇宙形式で完全説明 (結果 10)。
5. **ep− below 構造 (条件付き 9・すべて高 t 側・t 単調)**:
   always **693** + conditional **9** + never 543 = 1245。
   family ラベルは K2719 正規定義 (F_j = +g_{2r}+f_{2K−4−2j}) に従う。
   | 形式 | below/42 | 系 |
   |---|---|---|
   | +f48+1 | 36/42 | famD (系列 …→41→36→36) |
   | +g8+f42 | 25/42 | famE (f42 = f_{2K−8}・+g8 系列継続) |
   | +g18+f38 | 22/42 | famE3 (f38 = f_{2K−12}) |
   | +g12+f40 | 21/42 | famE2 (f40 = f_{2K−10}・+g12 系列継続) |
   | +g30+f38 | 19/42 | famE3 |
   | +g40+f42 | 15/42 | famE |
   | +g36+f40 | 14/42 | famE2 |
   | −f6+g8 | 5/42 | famF (系列 …→12→5) |
   | +g20+f38 | 4/42 | famE3 |
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7/9/14/15/**9**
     (k=8..25・k=24 から縮小)。
   - **rank(t) = 694 + #{条件付き below} 全 42 spot 厳密・t 単調**:
     694×6 → 695×11 → 696×3 → 697×1 → 698×2 → 699×4 → 700×1 →
     701×9 → 702×1 → 703×4。**9 形式の bracket がすべて互いに素で
     同時 cross ゼロ** — k=24 の同時 +2/+3 ジャンプ (K2739) が消滅。
   - **famG (−f8+gX)・famH (−f10+gX) が ep− で不在**・ep− 負原子
     条件付きが famF −f6+g8 のみ (k=24 は famF/G/H 4 形式)。
     famG ep− 不在は k=21 に続き 2 度目・famH ep− 不在は k=20..22 に
     続き 4 点目 (claim の「初の ep− famG 欠席」注記は atlas k=21 行で
     否定・訂正開示。atlas k=26 行は famH 両窓復帰予測)。
6. **ep+ below 構造 (条件付き 5・famE2 復帰)**:
   always **686** + conditional **5** + never 554 = 1245。
   | 形式 | below/41 | 備考 |
   |---|---|---|
   | +g10+f40 | 39/41 | **famE2 (F_3・f_{2K−10}) ep+ 復帰** — 3 窓連続不在 (k=22..24) を打破 |
   | +g48+1 | 30/41 | famC・谷間 (**NONMONO** 3 点連続) |
   | +g4+f44 | 27/41 | famA g4 (f 系列 f38→f40→f42→f44 の 4 点目) |
   | +g32+f38 | 10/41 | famE3 ep+ (k=24 の 1 形式から 2 形式に拡大) |
   | +g16+f38 | 6/41 | famE3 ep+ (+g16 系列継続) |
   - ep+ 条件付き数系列 4→8→7→5→5→6→5(atlas)→3→**5** (k=17..25)。
   - **famE (F_2・f_{2K−8}) ep+ は 6 窓連続不在が継続** (k=20..25・
     atlas 行で確認)。claim の「famE ep+ 復帰・4 窓空洞」は
     famE/famE2 ラベル逆転と窓数え誤り (実体は famE2 の 3 窓空洞の
     打破・形式予測自体は的中)。
   - **rank(t) は非単調・famC NONMO による孤立島**:
     688×2 → 689×12 → 690×16 → **689×1 (孤立島)** → 690×4 → 691×6。
     k-ladder で初の「単峰形の崩壊」観測 (k=24 は
     630×7 → 632×15 → 631×13 の単峰形)。
7. **always 系列 (第 21 点) と 2 点連続加速**: ep− 693 / ep+ 686。
   k=24 実測 (633/628) からの増分は **+60/+58** — k=22→23 の +50/+50
   (atlas)・k=23→24 の +53/+54 に続き**2 点連続の増分増加**。
   k=23 実測は 1545z s44 セッションの出版待ち (依存は開示済み)。
8. **単原子達成則 (K2736 の有限検証・21 点目)**: 全 83 spot で
   singleAtomAchieved = **25 = k**。singleprobe.js (B 制限なし) で
   両窓端 + pin 6 spot の全リスト検証: ep− = {+2g_{2r} : r=1..24} ∪
   {+2f50} (G-pattern)、ep+ = {+2g_{2r} : r=1..23} ∪ {+2f48, +2f50}
   (F-pattern)・**+2f50 常達成** — K2736 定理 (全称) の k=25 予測と
   完全一致 (outputs/singleprobe-1710z.json・lawMatch 全 true)。
9. **事前登録予測との突合**: K2739 log 次回レジューム + 1710z claim
   (窓訂正版 37d64987) + K2728 atlas k=25 行 + K2736 定理予測の
   形式名・below 数・計数は全項目が的中。claim の famE/famE2 ラベル
   逆転・「4 窓空洞」(正しくは 3 窓)・「初の ep− famG 欠席」(k=21
   也有) の 3 注記は訂正開示 (予測値そのものには無影響)。
10. **never-below / sometimes-below 未達成形式の完全特定 (新規)**:
    gapforms50b.js で 5304 形式宇宙を全 spot 値比較し、atlas と
    prescan の計数差を完全説明:
    - ep−: never-below 未達成 **0** (atlas neverU 543 = achieved-never
      543)・sometimes-below 未達成 **3** {+2f48, +21, +f48+g48}
      (atlas condU 12 − condA 9 = 3)。
    - ep+ : never-below 未達成 **3** {+21, +f46+g46, +f48+g48}
      (atlas neverU 557 − achieved-never 554 = 3)・sometimes-below
      未達成 **1** {+2g48} (atlas condU 6 − condA 5 = 1)。
    - k=24 (K2739) の ep+ 差 3 と同構造 → **K2739 訂正**:
      K2739 の「never 499/516 が atlas と全件一致」記述は ep+ 側で
      誤り (atlas k=24 neverUniverse は 519・516 は achieved-never)。
      K2739 追記セクションで訂正。

## 実行方法・検証

kit README (research/experiments/s50-prescan-1710z-20261220/) 参照。
独立実装 xcheck50.js (再帰組合列挙 + model.js box5) が 4 spot
(ep− 307/10・611/20、ep+ 395/13・393/13) で全指標 exact 一致
(totalSubsets = 83,291,670 guard PASS)。compare50.js が atlas k=25
below 分類を独立再計算し全件一致。決定性は全 83 spot 2 回独立実行で
elapsedMs 正規化後 byte 一致 (正規化 sha256 06439c2d…・
outputs/determinism.txt に正規化定義つき記録)。実行環境リセット
(17:20Z) を跨いだ再構築 (K2739 kit から sha256 検証再取得・
prescan50.js 決定的再生成・出版 run はいずれもリセット後実行) を
determinism.txt に開示。

## エピステミック状態

[COMPUTED] (83 spot・k=25 有限)。MIN-FAMILY 全称化は [CONJECTURED]。
単原子達成則は達成側が K2736 (RUNG-WITNESS 定理) で全称証明済み
(各形式 6 witness)・n = k の正確性と below 分類は有限列挙のまま。
atlas k=25 行の out-of-sample 検証は atlas の k=26..30 予測の信頼性を
高めるが atlas 自体は [COMPUTED]/[CONJECTURED] のまま。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
