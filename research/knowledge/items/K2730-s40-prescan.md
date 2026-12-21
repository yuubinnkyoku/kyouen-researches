---
id: K2730
title: "有限計算 S40-PRESCAN (s=40 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 86 点盤 (k=21) の C(86,5)=34,826,302 部分集合を両窓全既約有理 spot B<=20 (ep− 41 / ep+ 43・計 84 spot・29 億 2614 万評価) で BigInt 完全列挙 (SPOTSLICE/MERGE 分割実行モード・kit README 開示)。box_q0 pin (K2685 QG): ep− (t∈(cot(π/80),cot(π/81))) = +g2+g42、ep+ (t∈(cot(π/79),cot(π/80))) = +f42+g42 = 2Im(z^42)。q0count = 4562 (ep−・41/41) = 4·C(20,3)+2 / 2 (ep+・43/43) は窓内定数で k-ladder 第 17 点を全窓で確定。達成 distinct 値 = 877 = 2k²−5・877 形式が全 84 spot 不変 (3784 形式宇宙 (43 原子) で universeMiss 0・11 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 84 spot で大域最小はちょうど 4 subset・ep− = −f38+f42・ep+ = +g38−g42・形式一意 (k=6..21 で不変・16 点)。**K2728 FAMDEBUT atlas k=21 行の out-of-sample 検証成立 (本項の中心的価値)**: atlas 出版 (12:10Z 事前登録・13:08Z 出版) 後の独立全列挙 (13:20-13:30Z 実行) で、条件付き 12 形式の形式名・below 数 (ep− 36/36/35/32/20/14/13・ep+ 31/26/21/17/12)・always 481/475・never 389/397・q0count・distinct・MIN-FAMILY・pinRank が全件一致 — atom レベル below 分類 (約 1/1000 コスト) が 84 spot 全列挙を全数再現、atlas の k=22..30 予測の信頼性を外的検証で裏付け。**新規構造 6 件**: (1) **−f6+g_{2K−10} 谷間形式が 2 点連続**: −f6+g32 は ep+ 低 t 側 (21/43)・ep− 高 t 側 (13/41) で複合 t 範囲両端 below・中域 above (k=20 −f6+g30 と同一 rung パターン・k=15 −f6+g18 とは rung 異なる)。atlas は k=22 でも −f6+g34 を予測 (3 点連続なら則候補)。(2) **famE ep+ 空洞 2 点連続** (f34 = f_{2K−8} の ep+ 条件付きなし・k=20 空洞化の継続)。(3) **famG (−f8+gX) の初欠席** (k=19 デビュー・k=20 存続後・atlas どおり k=22 復帰予測)。(4) **ep+ rank ダブルハンプ + cross-exchange**: rank(t) = 476 + #{below} で 478×12 → 479×9 → 478×10 → 479×12。t∈(25.3157, 25.3333) の同一 spot 間隙で +g40+1 の low-t exit と +g28+f32 の high-t enter が同時発生し rank 不変 (cross-exchange・k=20 単一ハンプから発展)。(5) **always 増分が両窓とも +50** (ep− 431→481・ep+ 425→475・第 16 差分 +39/+42 に対し第 17 差分は一致)。(6) **ep− 同時 cross +2 ジャンプ 3 点連続** (+f40+1 と +g8+f34 が同一 bracket (25.4737, 25.5) で同時 cross・483 不現・rank 482×5→484)。ep− 条件付き 7 (系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7): すべて高 t 側・t 単調 (famD +f40+1 36/41・famE {+g8+f34 36/41, +g32+f34 35/41 (g30→g32 追跡)}・famF {−f6+g8 32/41, −f6+g32 13/41}・famE2 {+g14+f32 20/41, +g26+f32 14/41 (g_{2K−16} 追跡)})。ep+ 条件付き 5 (系列 4→8→7→5→5): 高 t 側 {+g4+f36 31/43 (famA・k=20 +g4+f34 の後継), +g28+f32 17/43, +g12+f32 12/43 (famE2)}・低 t 側 {+g40+1 26/43 (famC・系列 …→18→26), −f6+g32 21/43}。famE3 (f30 = f_{2K−12}) デビューなし・famA g6 コア no-return 確認 (+g6+f36 条件付きなし・k=20 always 昇格の継続)。独立実装 xcheck 4 spot (ep− 280/11・333/13、ep+ 377/15・509/20) exact 一致・決定性 2 回 stripped byte 一致 (sha256 e990fe9a509a781f…)"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s40-special
- rational-spot
- prescan
- conditional-forms
- cond-migration
- famdebut-validation
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g42、ep+ = +f42+g42 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 84 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=21 では 43 原子・3784 形式で universeMiss 0 (29 億 2614 万評価)・11 点目の拡張検証
- type: extends
  target: K2727
  note: S38-PRESCAN の直接継続 (k-ladder 表の k=21 行・第 17 点)。K2727 log 次回レジューム + 1315z claim の事前登録予測と突合 (全項目的中)
- type: related
  target: K2728
  note: FAMDEBUT atlas k=21 行の out-of-sample 検証 (本項の中心)。atlas は 12:10Z claim で k=21 条件付き 12 形式を事前登録・本全列挙 (13:20Z 以降実行) が形式名・below 数・always/never・q0count・MIN-FAMILY・pinRank 全件を再現。手法は完全独立 (1 spot/窓 atom 分類 vs 84 spot C(86,5) 全列挙)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=21 全窓確定。k=6..21 で不変 (16 点)
- type: extends
  target: K2710
  note: k-ladder 表の k=21 延長。ep− 条件付き +f_s+1 の出現 18/18 (k=8..21)
- type: extends
  target: K2719
  note: COND-MIGRATION の family 枠組みで k=21 の条件付き 7+5 形式を分類。famE ep+ 空洞 2 点連続・famG 初欠席・−f6+g_{2K−10} 谷間 2 点連続は COND-MIGRATION の新観測
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 4562 定数としての確認 (4·C(20,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=21)
- type: related
  target: K2722
  note: 同一形式 dual-window 谷間形式の系列拡張 (k=15 −f6+g18 → k=20 −f6+g30 → k=21 −f6+g32 = g_{2K−10} で 2 点連続)
artifacts:
- path: research/experiments/s40-prescan-1315z-20261220/prescan40.js
  role: verification-script
  note: 86 点 C(86,5) 完全列挙・below 分類・3784 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + SPOTSLICE/MERGE 分割実行モード (append-only JSONL・重複 (window,A,B) 排除・kit README/determinism.txt 開示)。famE probe regex は f34 (f_{2K−8} at K=21)。prescan38.js からの全差分 (k=21 パラメータ・ヘッダ・実行モード) を full diff でレビュー・5 重ループ列挙本体は byte 同一
- path: research/experiments/s40-prescan-1315z-20261220/xcheck40.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み・totalSubsets = 34,826,302 guard)。xcheck38.js からの sed 編集 + 残存 grep (s34 corrigendum lesson)
- path: research/experiments/s40-prescan-1315z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s40-prescan-1315z-20261220/outputs/prescan40.json
  role: verification-output
  note: allOK true・84 spot 全録 (run-1 JSONL の MERGE)・決定性 2 回 stripped byte 一致 (sha256 e990fe9a509a781f…)
- path: research/experiments/s40-prescan-1315z-20261220/outputs/xcheck40.json
  role: verification-output
  note: 4 spot (ep− 280/11・333/13、ep+ 377/15・509/20) exact 一致・allOK true
- path: research/experiments/s40-prescan-1315z-20261220/outputs/determinism.txt
  role: verification-output
  note: SPOTSLICE/MERGE モード開示・スライス構成・2 回実行の byte 一致記録 (elapsedMs 除く) + xcheck 記録 + 編集経緯
- path: research/experiments/s40-prescan-1315z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s40-prescan-1315z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-1315z-s40-prescan-claim.md
  role: claim
- path: research/log/2026-12-20-s40-prescan-1315z.md
  role: session-log
---

# 有限計算 S40-PRESCAN (s=40 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 40 (k = 21)。盤面 model_points(21,A,B) の 86 点、
C(86,5) = 34,826,302 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 41 / ep+ 43・計 84 spot・2,926,142,128 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 窓: ep− t ∈ (cot(π/80), cot(π/81))、ep+ t ∈ (cot(π/79), cot(π/80))。
  spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙 (NSPOTS=999・
  SPOTSLICE/MERGE 分割実行モード)。
- box_q0 pin (K2685 QG): ep− = +g2+g42、ep+ = +f42+g42 = 2Im(z^42)。
- 形式宇宙: 43 原子 (f2..f42, g2..g42, '1')・3784 形式で達成値を同定
  (universeMiss 0・全 84 spot)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 17 点)**: ep− = **4562**
   = 4·C(20,3)+2 (41/41 spot)、ep+ = **2** (43/43 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **877** = 2k²−5・
   877 形式 (値→形式全単射) が全 84 spot 不変。3784 形式宇宙で
   universeMiss 0 (k=11..20 に続き 11 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 21 個/spot (ep− 861 = 41×21・
   ep+ 903 = 43×21)。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 84 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f38+f42** (f_{2K}−f_{2K−4}) 41/41・
   ep+ = **+g38−g42** (g_{2K−4}−g_{2K}) 43/43。
   k=6..21 で不変 (16 点・全称化は [CONJECTURED])。
4. **K2728 FAMDEBUT atlas k=21 行の out-of-sample 検証 (本項の中心)**:
   atlas (atom レベル below 分類・1 spot/窓・約 1/1000 コスト) は
   12:10Z claim で k=21 条件付き 12 形式を事前登録し 13:08Z に出版。
   本全列挙 (13:20-13:30Z 実行・手法完全独立) は形式名・below 数・
   always 481/475・never 389/397・q0count・distinct・MIN-FAMILY・pinRank
   (ep− 486 @333/13・ep+ 479 @509/20) の全項目で atlas と一致。
   atlas の k=22..30 予測 (achieve.json) は外的検証された手法による
   事前登録として扱える。
5. **ep− below 構造 (条件付き 7・すべて高 t 側・t 単調)**:
   always **481** + conditional **7** + never 389 = 877。
   | 形式 | below/41 | cross bracket | 系 |
   |---|---|---|---|
   | +f40+1 | 36/41 | (25.4737, 25.5) | famD (系列 …→35→36) |
   | +g8+f34 | 36/41 | (25.4737, 25.5) | famE (f34)・g8 存続 |
   | +g32+f34 | 35/41 | (25.5, 25.5263) | famE・g30→g32 追跡 |
   | −f6+g8 | 32/41 | (25.5333, 25.5385) | famF 存続 |
   | +g14+f32 | 20/41 | (25.6154, 25.625) | famE2 (f32) |
   | +g26+f32 | 14/41 | (25.65, 25.6667) | famE2・g_{2K−16} 追跡 |
   | −f6+g32 | 13/41 | (25.6667, 25.6842) | famF 谷間形式 |
   - famE (f34 = f_{2K−8}): ep− {g8, g32}・**ep+ 条件付きは 2 点連続で空**。
   - famE2 (f32 = f_{2K−10}): ep− {g14, g26}・ep+ {g12, g28}。
   - famE3 (f30 = f_{2K−12}) デビューなし (watch 継続)。
   - famG (−f8+gX): **両窓欠席** (k=19 デビュー以来初・atlas 予測どおり)。
   - famA: g6 (+g6+f36)・コア第 2 メンバー (+g34+f36) とも条件付きなし
     (k=20 always 昇格の継続)。
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/10/**7** (k=8..21)。
   - **rank(t) = 482 + #{条件付き below} 全 41 spot 厳密・t 単調**:
     482×5 → **484 (+f40+1 と +g8+f34 の同時 cross・483 不現)** →
     485×3 → 486×12 → 487×6 → 488×1 → 489×13。
     同時 cross +2 ジャンプは 3 点連続 (k=19/20/21)。
6. **ep+ below 構造 (条件付き 5・ダブルハンプ + cross-exchange)**:
   always **475** + conditional **5** + never 397 = 877。
   - 高 t 側: +g4+f36 (31/43・famA)・+g28+f32 (17/43・famE2)・
     +g12+f32 (12/43・famE2)。低 t 側: +g40+1 (26/43・famC・
     系列 …→18→26)・−f6+g32 (21/43・famF)。
   - **−f6+g32 は谷間形式 (2 点連続)**: ep+ 低 t 側・ep− 高 t 側で
     複合 t 範囲の両端 below・中域 above。**−f6+g_{2K−10}** が
     k=20 (g30)・k=21 (g32) と 2 点連続 (k=15 の −f6+g18 = g_{2K−12}
     とは rung 異なる)。atlas は k=22 で −f6+g34 を予測。
   - ep+ 条件付き数系列 4→8→7→5→**5** (k=17..21)。
   - **rank(t) = 476 + #{条件付き below}・ダブルハンプ (新規)**:
     478×12 {+g40+1, −f6+g32} → 479×9 {+g4+f36 加入} →
     478×10 {−f6+g32 exit → **同一 spot 間隙 (25.3157, 25.3333) で
     +g40+1 exit と +g28+f32 enter の同時 cross-exchange (rank 不変)**} →
     479×12 {+g12+f32 加入}。k=20 の単一ハンプから発展。
7. **always 系列 (k-ladder 第 17 点)**:
   ep− …/309/352/392/431/**481**・ep+ …/303/342/383/425/**475**。
   k=20→21 の増分は両窓とも **+50** (第 16 差分 +39/+42 と対照的・
   一致則の有無は k=22 で判断)。
8. **事前登録予測との突合**: s38 log レジューム + 1315z claim +
   K2728 atlas k=21 行の全項目 (q0count・達成値・MIN-FAMILY・C(86,5)・
   宇宙・famE/famE2/famF/famG/famA/famE3・条件付き 12 形式の形式名と
   below 数) が的中。外れなし。

## 実行方法・検証

kit README (research/experiments/s40-prescan-1315z-20261220/) 参照
(SPOTSLICE/MERGE 分割実行モードの開示あり)。独立実装 xcheck40.js
(再帰組合列挙 + model.js box5・増分 min/max なし) が 4 spot
(ep− 280/11・333/13、ep+ 377/15・509/20) で distinct・q0count・below・
rank・minVal・minCount・minEqFormula すべて exact 一致
(totalSubsets = 34,826,302 guard PASS)。決定性は全 84 spot の 2 回
独立実行で elapsedMs 除き byte 一致 (per-spot 84/84 + MERGE 出力・
stripped sha256 e990fe9a509a781f…)。

## エピステミック状態

[COMPUTED] (84 spot・k=21 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。−f6+g_{2K−10} 谷間 2 点連続・famE ep+ 空洞 2 点連続・
famG 初欠席・cross-exchange・always +50/+50 はいずれも有限観測
(k=22 での継続が atlas により予測済みのものを含む)。atlas k=21 行の
out-of-sample 検証は k=22..30 の atlas 予測の信頼性を高めるが、
atlas 自体は [COMPUTED]/[CONJECTURED] のまま。11×11 空盤 UNKNOWN
(不変)。verdicts 不消費。check.py/build.py 未実施 (repo checkout なし・
慣例開示)。
