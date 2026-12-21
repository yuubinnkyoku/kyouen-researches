---
id: K2754
title: "有限計算 S52-PRESCAN (s=52 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子達成則) [COMPUTED]: 106 点盤 (k=26) の C(106,5)=101,340,876 部分集合を両窓全既約有理 spot B<=20 (ep− 39 / ep+ 41・計 80 spot・81 億 727 万評価) で BigInt 完全列挙 (SPOTSLICE/MERGE 分割実行モード・kit README 開示)。box_q0 pin (K2685 QG): ep− (t∈(cot(π/100),cot(π/101))) = +g2+g52、ep+ (t∈(cot(π/99),cot(π/100))) = +f52+g52 = 2Im(z^52)。q0count = 9202 (ep−・39/39) = 4·C(25,3)+2 / 2 (ep+・41/41) は窓内定数で k-ladder 第 22 点を全窓で確定。達成 distinct 値 = 1347 = 2k²−5・1347 形式が全 80 spot 不変 (5724 形式宇宙 (53 原子) で universeMiss 0・15 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 80 spot で大域最小はちょうど 4 subset・ep− = −f48+f52・ep+ = +g48−g52・形式一意 (k=6..26 で不変・21 点)。**K2728 FAMDEBUT atlas k=26 行の out-of-sample 検証成立 (本項の中心的価値・5 点目)**: 条件付き 11+4 形式の形式名・below 数 (ep− 33/33/33/27/17/17/16/16/11/7/4・ep+ 33/30/25/13)・always 752/747・never (achieved) 584/596・q0count・distinct・MIN-FAMILY・pinRank (ep− 575/18 = 757・ep+ 633/20 = 751) が全件一致 — atom レベル below 分類 (約 1/1000 コスト) が 80 spot 全列挙を全数再現 (k=21 K2730・k=22 K2735・k=24 K2739・k=25 K2740 に続き手法完全独立の 5 点目)。**新規構造**: (1) **ep− 同時 cross 復活** (k=25 の同時ゼロから): rank 系列 753×6 → 756×6 → 757×10 → 759×1 → 761×5 → 762×4 → 763×3 → 764×4・jump 構造 +3/+1/+2/+2/+1/+1/+1 — 同時 jump 3 組: +3 = {+f50+1, +g16+f40, +g34+f40} (below 33/39 一致・同一 bracket)・+2 = {+g8+f44, −f10+g34} (17/39)・+2 = {+g12+f42, +g42+f44} (16/39)。claim 予測 (3 組の同時 bracket) 的中。 (2) **famF (−f6+gX) ep− 不在** — atlas k=20..30 範囲で初 (k=25 は −f6+g8 5/42・atlas k=27..30 も不在予測どおり)。 (3) **famH (−f10+gX) 両窓復帰** (ep− −f10+g16 27/39・−f10+g34 17/39・ep+ −f10+g34 13/41 NONMONO — k=25 両窓不在から・atlas k=26 行どおり)。 (4) **famC NONMO 4 点連続** (+g50+1 30/41・k=23..26)。 (5) **ep+ rank 両端 750・中腹孤立区間**: 750×8 → 751×5 → 750×3 → 751×14 → 750×11 — per-spot belowForms で構造を完全特定: 低 t 端は {+g50+1 (famC), −f10+g34 (famH)} below → +g10+f42 (famE2) 31.571 加入 → famH 31.611 脱退 (750×3) → +g4+f46 (famA) 31.631 加入 → famC 31.733 脱退 (末端 750×11)。famC/famH の below 集合は高 t 側で終わる有限区間 (NONMONO)・famE2/famA は高 t 端まで残留 (k=25 の単一孤立島から拡大)。 (6) **always 増分 +59/+61 で初の逆行トレンド確定**: ep− 693→752 (k=25 +60 から減速)・ep+ 686→747 (k=25 +58 から加速) — claim 予測どおり。内訳 (always-increment.js・K2740 出版 k=25 集合との差): ep− net +59 = gained 69 (新原子 f52/g52 系 46 = {−f_2r+f52: r=1..24} 24 + {−f_2r+g52: f2..f42} 21 + +g52+1・旧宇宙昇格 23) − lost 10・ep+ net +61 = gained 74 (新原子系 46・旧宇宙昇格 28) − lost 13。新原子系 always が両窓ともちょうど 46 形式・k=25 の +g50+1 は両窓とも always 離脱 (ep+ conditional NONMO 30/41・ep− never-below — famC 追跡構造と整合)。 (7) **famE3 ep− 拡大** (k=25 3 形式 → k=26 4 形式 {+g16+f40 33, +g34+f40 33, +g18+f40 11, +g32+f40 4})。 (8) **単原子達成則 n=26 全 80 spot** (K2736 RUNG-WITNESS 定理の有限検証・22 点目): ep− = {+2g_2r : r=1..25} ∪ {+2f52} (G)・ep+ = {+2g_2r : r=1..24} ∪ {+2f50, +2f52} (F)・+2f52 常達成・singleprobe 6 spot 全リストで lawMatch。**never-below / sometimes-below 未達成形式の完全特定**: ep− never-below 未達成 0 (atlas neverU 584 = achieved-never 584)・sometimes {+2f50, +21, +f50+g50} (condU 14 − condA 11 = 3)・ep+ never-below {+21, +f48+g48, +f50+g50} (neverU 599 − 596 = 3)・sometimes {+2g50} (condU 5 − 4 = 1) — k=24/25 と同構造。独立実装 xcheck52 4 spot exact 一致 (totalSubsets = 101,340,876 guard)・決定性 2 回 elapsedMs 正規化 byte 一致・min-index 誤り発見修正 (0048Z) と環境リセット (0103Z) を跨いだ決定的再生成 (sha256 一致) を determinism.txt に開示。claim 算術誤記訂正: 1815z/resume claim の「C(104,5)/C(106,5) = 91,982,720」は二重誤記 (正しく C(106,5) = 101,340,876・ランタイムは最初から正確)"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s52-special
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
  note: box_q0 pin (ep− = +g2+g52、ep+ = +f52+g52 = 2Im(z^{s})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 80 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=26 では 53 原子・5724 形式で universeMiss 0 (81 億 727 万評価)・15 点目の拡張検証
- type: extends
  target: K2740
  note: S50-PRESCAN の直接継続 (k-ladder 表の k=26 行・第 22 点)。1815z claim (8342627c・6 時間停滞) を 0010z resume claim が takeover し事前登録予測をそのまま実行・全項目的中。always 増分 +59/+61 は K2740 の k=25 実測 (693/686) から
- type: extends
  target: K2730
  note: k-ladder 表の k=26 延長 (K2730 は k=21 行)。ep− 条件付き +f_s+1 の出現 22/22 (k=8..26)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=26 全窓確定。k=6..26 で不変 (21 点)
- type: extends
  target: K2710
  note: k-ladder 表の k=26 行。ep− 条件付き famD +f50+1 33/39 (系列 …→36→36→33)
- type: extends
  target: K2719
  note: COND-MIGRATION の family 枠組み (F_j = +g_{2r}+f_{2K−4−2j}) で k=26 の条件付き 11+4 形式を分類。famF ep− 不在 (atlas 範囲初)・famH 両窓復帰・famE3 ep− 拡大は COND-MIGRATION の新観測
- type: related
  target: K2728
  note: FAMDEBUT atlas k=26 行の out-of-sample 検証 (本項の中心・5 点目)。atlas は 12:10Z claim で k=26 条件付き 11+4 形式を事前登録・本全列挙が形式名・below 数・always/never・q0count・distinct・MIN-FAMILY・pinRank 全件を再現。手法は完全独立 (1 spot/窓 atom 分類 vs 80 spot C(106,5) 全列挙)。atlas neverUniverse (584/599) / conditionalUniverse (14/5) と achieved 計数 (584/596・11/4) の差 0/3・3/1 は未達成宇宙形式で完全説明 (k=24/25 と同構造)
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 9202 定数としての確認 (4·C(25,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=26)
- type: related
  target: K2722
  note: 同一形式 dual-window 谷間形式の系列拡張。famC +g50+1 の ep+ NONMO 4 点連続 (k=23..26)・rank 両端 750 の二重孤立島構造 (750×3 → 751×14 → 750×11)
- type: related
  target: K2736
  note: 単原子達成則の達成側は K2736 (RUNG-WITNESS 定理) で全称証明済み。本項は n = k の正確性 (n=26・全 80 spot) と below 分類の有限検証であり、達成側の再証明ではない
artifacts:
- path: research/experiments/s52-prescan-0010z-20261221/prescan52.js
  role: verification-script
  note: 106 点 C(106,5) 完全列挙・below 分類・5724 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + SPOTSLICE/MERGE 分割実行モード。prescan50.js (K2740 kit・sha256 検証付き再取得 f9ced85a…) からの全差分を adapt52.js (同梱・occurrence-count assert 付き) で生成し full diff レビュー・5 重ループ列挙本体は byte 同一 (sha256 115976a3…)
- path: research/experiments/s52-prescan-0010z-20261221/xcheck52.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み・totalSubsets = 101,340,876 guard)。0048Z の min 原子 index 誤り (f48/g48・f50/g50 ずれ) を発見・修正 (列挙自体は正しく修正はクロスチェックガードのみ)
- path: research/experiments/s52-prescan-0010z-20261221/singleprobe.js
  role: verification-script
  note: 単原子達成則 probe (K2740 kit と verbatim・同一 sha256 921fa6d2…)
- path: research/experiments/s52-prescan-0010z-20261221/singleprobe-run52.js
  role: support-script
  note: singleprobe 6 spot ドライバ (両窓端 + pin・allOK/lawMatch 判定込み)・outputs/singleprobe-0010z.json の生成
- path: research/experiments/s52-prescan-0010z-20261221/adapt52.js
  role: support-script
  note: prescan50.js → prescan52.js 変換スクリプト (occurrence-count assert 付き・ヘッダ書き換え・MIN-FAMILY index 修正注記込み)。再現性の開示
- path: research/experiments/s52-prescan-0010z-20261221/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s52-prescan-0010z-20261221/compare52.js
  role: verification-script
  note: atlas k=26 行の below 分類 (universe always 5126/5120・conditional 14/5・never 584/599・宇宙 5724) を atlas と独立な値比較ロジックで再計算し全件一致・差分ゼロを確認
- path: research/experiments/s52-prescan-0010z-20261221/gapforms52.js
  role: verification-script
  note: never-below / sometimes-below 未達成形式の特定 (ep− 0/3・ep+ 3/1)
- path: research/experiments/s52-prescan-0010z-20261221/analyze52.js
  role: support-script
  note: prescan52.json からの窓レベルサマリ抽出 (README/K item の数値抽出支援)
- path: research/experiments/s52-prescan-0010z-20261221/always-increment.js
  role: support-script
  note: K2740 出版 k=25 always 集合との差分分析 (新原子 f52/g52 系 vs 旧宇宙形式の内訳・gained/lost の完全リスト)。outputs/always-increment.txt に実行記録
- path: research/experiments/s52-prescan-0010z-20261221/outputs/always-increment.txt
  role: verification-output
  note: always 増分 +59/+61 の内訳 (ep− gained 69 = 新原子系 46 + 昇格 23・lost 10 / ep+ gained 74 = 46 + 28・lost 13)・gained/lost 形式の完全リスト
- path: research/experiments/s52-prescan-0010z-20261221/runall52.sh
  role: support-script
  note: run-1/run-2 両窓逐次実行 + MERGE + xcheck/singleprobe/gapforms ドライバの一括実行スクリプト (pipeline-console.txt 参照)
- path: research/experiments/s52-prescan-0010z-20261221/outputs/prescan52.json
  role: verification-output
  note: allOK true・80 spot 全録 (run-1 JSONL の MERGE)・決定性 2 回 elapsedMs 正規化で byte 一致 (正規化 sha256 は determinism.txt に記録)
- path: research/experiments/s52-prescan-0010z-20261221/outputs/xcheck52.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s52-prescan-0010z-20261221/outputs/singleprobe-0010z.json
  role: verification-output
  note: 単原子達成則の実行記録 (6 spot・ep− G / ep+ F・n=26・+2f52 常達成・lawMatch 全 true)
- path: research/experiments/s52-prescan-0010z-20261221/outputs/gapforms52.json
  role: verification-output
  note: never-below / sometimes-below 未達成形式リスト (ep− neverBelow 0・sometimes 3 {+2f50, +21, +f50+g50}・ep+ neverBelow 3 {+21, +f48+g48, +f50+g50}・sometimes 1 {+2g50})
- path: research/experiments/s52-prescan-0010z-20261221/outputs/determinism.txt
  role: verification-output
  note: SPOTSLICE/MERGE モード開示・2 回実行 elapsedMs 正規化 byte 一致 + 正規化 sha256 記録 + min-index 修正 (0048Z) と実行環境リセット (0103Z) の再構築手順開示
- path: research/experiments/s52-prescan-0010z-20261221/outputs/compare52.txt
  role: verification-output
  note: atlas k=26 below 分類の独立再計算との全件一致記録
- path: research/experiments/s52-prescan-0010z-20261221/README.md
  role: experiment-readme
- path: research/experiments/s52-prescan-0010z-20261221/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-21-0010z-s52-prescan-resume-claim.md
  role: claim
  note: takeover 事前登録 (1815z claim の予測をそのまま実行・変更なし) → CLOSED 更新 (結果サマリ・C(106,5) 算術誤記訂正・min-index 修正とリセット開示)
- path: research/claims/2026-12-20-1815z-s52-prescan-claim.md
  role: claim
  note: 元 claim (8342627c・停滞) — CLOSED/note 更新 (takeover された旨と結果概要)
- path: research/log/2026-12-21-s52-prescan-0010z.md
  role: session-log
---

# 有限計算 S52-PRESCAN (s=52 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子達成則) [COMPUTED]

## 主張の範囲

s = 52 (k = 26)。盤面 model_points(26,A,B) の 106 点、
C(106,5) = 101,340,876 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 39 / ep+ 41・計 80 spot・8,107,270,080 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。単原子達成則の達成側は
K2736 で全称証明済み (本項は n = k 正確性の有限検証)。

1815z claim (8342627c) が停滞したため 0010z resume claim が takeover して
事前登録予測をそのまま実行した (予測変更なし・追加予測なし)。

## 設定

- 窓: ep− t ∈ (cot(π/100), cot(π/101))、ep+ t ∈ (cot(π/99), cot(π/100))
  (K2685 QG 窓則 4k−4)。spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙
  (SPOTSLICE/MERGE 分割実行モード・K2730/K2735/K2739/K2740 kit と同一)。
- box_q0 pin (K2685 QG): ep− = +g2+g52、ep+ = +f52+g52 = 2Im(z^52)。
- 形式宇宙: 53 原子 (f2..f52, g2..g52, '1')・5724 形式
  (C(53,2)·4 = 5512 pair + 53·4 = 212 single) で達成値を同定
  (universeMiss 0・全 80 spot)。
- **claim 算術誤記の訂正開示**: 1815z claim の「C(104,5) = 91,982,720」は
  二重誤記 (点数は 106・C(104,5) = 91,962,520)。0010z resume claim の
  「C(106,5) = 91,982,720」も値が誤り。正しくは C(106,5) = 101,340,876
  (ランタイムの totalSubsets guard は最初から正確・予測値・結果に無影響)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 22 点)**: ep− = **9202**
   = 4·C(25,3)+2 (39/39 spot)、ep+ = **2** (41/41 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **1347** = 2k²−5・
   1347 形式 (値→形式全単射) が全 80 spot 不変。5724 形式宇宙で
   universeMiss 0 (k=11..25 に続き 15 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 26 個/spot。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 80 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f48+f52** (f_{2K}−f_{2K−4}) 39/39・
   ep+ = **+g48−g52** (g_{2K−4}−g_{2K}) 41/41。
   k=6..26 で不変 (21 点・全称化は [CONJECTURED])。
4. **K2728 FAMDEBUT atlas k=26 行の out-of-sample 検証 (中心・5 点目)**:
   条件付き 11+4 形式の形式名・below 数 (下記表)・always 752/747・
   never (achieved) 584/596・q0count・distinct・MIN-FAMILY・pinRank
   (ep− 575/18 = 757・ep+ 633/20 = 751) の全項目で atlas と一致
   (k=21/22/24/25 に続き外れなし・手法完全独立)。
   atlas neverUniverse (584/599)・conditionalUniverse (14/5) との
   計数差 0/3・3/1 は未達成宇宙形式で完全説明 (結果 9)。
5. **ep− below 構造 (条件付き 11)**:
   always **752** + conditional **11** + never 584 = 1347。
   family ラベルは K2719 正規定義 (F_j = +g_{2r}+f_{2K−4−2j}) に従う。
   | 形式 | below/39 | 系 |
   |---|---|---|
   | +f50+1 | 33/39 | famD (系列 …→36→36→33) |
   | +g16+f40 | 33/39 | famE3 (f40 = f_{2K−12}・k=25 の 3 形式から 4 形式に拡大) |
   | +g34+f40 | 33/39 | famE3 |
   | −f10+g16 | 27/39 | famH ep− 復帰 (k=25 不在から) |
   | +g8+f44 | 17/39 | famE (f44 = f_{2K−8}・+g8 系列継続) |
   | −f10+g34 | 17/39 | famH |
   | +g12+f42 | 16/39 | famE2 (f42 = f_{2K−10}・+g12 系列継続) |
   | +g42+f44 | 16/39 | famE |
   | +g18+f40 | 11/39 | famE3 |
   | +g38+f42 | 7/39 | famE2 |
   | +g32+f40 | 4/39 | famE3 |
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7/9/14/15/9/**11**
     (k=8..26)。
   - **rank(t) = 753 + #{条件付き below} 全 39 spot 厳密・t 単調**:
     753×6 → 756×6 → 757×10 → 759×1 → 761×5 → 762×4 → 763×3 → 764×4
     (jump 構造 +3/+1/+2/+2/+1/+1/+1)。**同時 cross 復活** (k=25 の
     同時ゼロから) — 同時 jump 3 組:
     **+3 = {+f50+1, +g16+f40, +g34+f40}** (below 33/39 一致・同一
     bracket (31.857, 31.867))・**+2 = {+g8+f44, −f10+g34}** (17/39・
     同一 bracket (31.95, 32))・**+2 = {+g12+f42, +g42+f44}** (16/39・
     同一 bracket (32, 32.05))。claim 予測 (3 組の同時 bracket・k=25 の
     同時ゼロの打破) 的中。
   - **famF (−f6+gX) ep− 不在** — atlas k=20..30 範囲で初観測
     (k=25 は −f6+g8 5/42・k=20..25 で常に存在)。atlas k=27..30 の
     不在予測と整合。**famH (−f10+gX) ep− 復帰** (k=25 不在から・2 形式)。
6. **ep+ below 構造 (条件付き 4)**:
   always **747** + conditional **4** + never 596 = 1347。
   | 形式 | below/41 | 備考 |
   |---|---|---|
   | +g10+f42 | 33/41 | famE2 ep+ 2 窓連続 (k=25 39/41 から) |
   | +g50+1 | 30/41 | famC・谷間 (**NONMONO 4 点連続** k=23..26) |
   | +g4+f46 | 25/41 | famA g4 (f 系列 f38→f40→f42→f44→f46 の 5 点目) |
   | −f10+g34 | 13/41 | famH ep+ 復帰 (k=23 以来)・NONMONO |
   - ep+ 条件付き数系列 4→8→7→5→5→6→5→3→5→**4** (k=17..26)。
   - **rank(t) は非単調・両端 750**: 750×8 → 751×5 → **750×3** →
     751×14 → **750×11**。構造 (per-spot belowForms で完全特定):
     低 t 端は {+g50+1, −f10+g34} の 2 形式が below → +g10+f42 が
     31.571 で加入 → **−f10+g34 が 31.611 で脱退 (750×3 の孤立区間)** →
     +g4+f46 が 31.631 で加入 → **+g50+1 が 31.733 で脱退 (末端
     750×11)**。famC・famH の below 集合は高 t 側で終わる有限区間
     (atlas bracket 逆順・NONMONO マークどおり)・famE2/famA は高 t 端まで
     残留。k=25 の単一孤立島 (689×1) から「両端 750 + 中腹孤立区間」
     への拡大。
7. **always 系列 (第 22 点) と初の逆行トレンド確定**: ep− 752 / ep+ 747。
   k=25 実測 (693/686) からの増分は **+59/+61** — ep− は k=24→25 の +60
   から減速・ep+ は +58 から加速。claim 予測 (「初の逆行トレンド観測
   候補」) 的中。**内訳 (always-increment.js・K2740 出版 k=25 always
   集合との名前直接比較)**:
   - ep−: net +59 = gained 69 − lost 10。gained 69 = 新原子 f52/g52 系
     **46** ({−f_{2r}+f52 : r=1..24}・{−f_{2r}+g52 : f2..f42}・+g52+1)
     + 旧宇宙から昇格 **23**。lost 10 = {+g50+1, −f10+g16, −f10+g32,
     −f10+g34, −f2+g46, −f4+g44, −f42+f48, −f46+f50, −f6+g42, −f8+g38}
     (famH 2 形式は conditional 化・−f6+g42 は never 化など)。
   - ep+: net +61 = gained 74 − lost 13。gained 74 = 新原子系 **46** +
     旧宇宙昇格 **28**。lost 13 = {+f50−g50, +g2+g50, +g46−g50, +g50+1,
     −f10+g16, −f10+g32, −f10+g34, −f2+g46, −f4+g44, −f40+f46, −f44+f48,
     −f6+g42, −f8+g38}。
   - 新原子系 always は両窓ともちょうど **46 形式** (型の内訳は窓ごとに
     異なる)。k=25 の +g50+1 (旧 top g 原子 +1) は両窓とも always を
     離脱 (ep+ conditional NONMO 30/41・ep− never-below) — famC =
     +g_{2K−2}+1 の追跡構造と整合。
8. **単原子達成則 (K2736 の有限検証・22 点目)**: 全 80 spot で
   singleAtomAchieved = **26 = k**。singleprobe.js (B 制限なし) で
   両窓端 + pin 6 spot の全リスト検証: ep− = {+2g_{2r} : r=1..25} ∪
   {+2f52} (G-pattern)、ep+ = {+2g_{2r} : r=1..24} ∪ {+2f50, +2f52}
   (F-pattern)・**+2f52 常達成** — K2736 定理 (全称) の k=26 予測と
   完全一致 (outputs/singleprobe-0010z.json・lawMatch 全 true)。
9. **never-below / sometimes-below 未達成形式の完全特定**:
   gapforms52.js で 5724 形式宇宙を全 spot 値比較し、atlas と
   prescan の計数差を完全説明:
   - ep−: never-below 未達成 **0** (atlas neverU 584 = achieved-never
     584)・sometimes-below 未達成 **3** {+2f50, +21, +f50+g50}
     (atlas condU 14 − condA 11 = 3)。
   - ep+ : never-below 未達成 **3** {+21, +f48+g48, +f50+g50}
     (atlas neverU 599 − achieved-never 596 = 3)・sometimes-below
     未達成 **1** {+2g50} (atlas condU 5 − condA 4 = 1)。
   - k=24 (K2739)・k=25 (K2740) の ep+ 差 3 と同構造 (3 点連続)。
10. **事前登録予測との突合**: 1815z claim (8342627c) + 0010z resume
    claim + K2728 atlas k=26 行 + K2736 定理予測の形式名・below 数・計数
    は全項目が的中 (takeover 実行・予測変更なし)。claim の C(104,5)/
    C(106,5) 値 91,982,720 は算術誤記 (正しく C(106,5) = 101,340,876・
    予測対象の列挙自体は最初から C(106,5) で実行)。

## 実行方法・検証

kit README (research/experiments/s52-prescan-0010z-20261221/) 参照。
独立実装 xcheck52.js (再帰組合列挙 + model.js box5) が 4 spot
(両窓端 + pin) で全指標 exact 一致 (totalSubsets = 101,340,876 guard
PASS)。compare52.js が atlas k=26 below 分類 (universe always 5126/5120・
cond 14/5・never 584/599) を独立再計算し全件一致。決定性は全 80 spot
2 回独立実行で elapsedMs 正規化後 byte 一致 (正規化 sha256 は
outputs/determinism.txt に記録)。**経緯開示**: (a) 0048Z に
prescan52.js/xcheck52.js の K2714 MIN-FAMILY クスチェック用 min 原子
index 誤り (names 配列で 47 = g48・48 = f50 の解釈ずれ) を発見・修正
(列挙・min 値自体は正しく atlas と一致・修正はクロスチェックガードの
み・修正後 sha256 115976a3… で確定)。 (b) 0103Z 環境リセットで作業
ディレクトリ消失 — 公開済み K2740 kit から sha256 検証再取得 +
adapt52.js による決定的再生成で byte 同一 (sha256 一致) を確認して
再実行 (出版 run はいずれもリセット後)。いずれも determinism.txt に開示。

## エピステミック状態

[COMPUTED] (80 spot・k=26 有限)。MIN-FAMILY 全称化は [CONJECTURED]。
単原子達成則は達成側が K2736 (RUNG-WITNESS 定理) で全称証明済み
(各形式 6 witness)・n = k の正確性と below 分類は有限列挙のまま。
atlas k=26 行の out-of-sample 検証は atlas の k=27..30 予測の信頼性を
高めるが atlas 自体は [COMPUTED]/[CONJECTURED] のまま。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
