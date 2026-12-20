---
id: K2735
title: "有限計算 S42-PRESCAN (s=42 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子達成則) [COMPUTED]: 90 点盤 (k=22) の C(90,5)=43,949,268 部分集合を両窓全既約有理 spot B<=20 (ep− 35 / ep+ 42・計 77 spot・33 億 8409 万評価) で BigInt 完全列挙 (SPOTSLICE/MERGE 分割実行モード・kit README 開示)。box_q0 pin (K2685 QG): ep− (t∈(cot(π/84),cot(π/85))) = +g2+g44、ep+ (t∈(cot(π/83),cot(π/84))) = +f44+g44 = 2Im(z^44)。q0count = 5322 (ep−・35/35) = 4·C(21,3)+2 / 2 (ep+・42/42) は窓内定数で k-ladder 第 18 点を全窓で確定。達成 distinct 値 = 963 = 2k²−5・963 形式が全 77 spot 不変 (4140 形式宇宙 (45 原子) で universeMiss 0・12 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 77 spot で大域最小はちょうど 4 subset・ep− = −f40+f44・ep+ = +g40−g44・形式一意 (k=6..22 で不変・17 点)。**K2728 FAMDEBUT atlas k=22 行の out-of-sample 検証成立 (本項の中心的価値・2 点目)**: 条件付き 15 形式の形式名・below 数 (ep− 33/32/32/30/29/27/24/17/1・ep+ 35/30/29/29/27/9)・always 530/524・never 424/433・q0count・distinct・MIN-FAMILY が全件一致 — atom レベル below 分類 (約 1/1000 コスト) が 77 spot 全列挙を全数再現、atlas の k=23..30 予測の信頼性を外的検証で裏付け。**新規構造 7 件**: (1) **famE3 デビュー**: f_{2K−12} rung の条件付き形式は k=8..21 で一度も存在せず k=22 ep+ {+g20+f32 29/42, +g22+f32 30/42} が初出現 (atlas 予測どおり・watch 決着)。 (2) **famG 復帰の正体は always からの降格**: k=21 で「条件付き欠席」だった −f8+gX は k=20 で always に昇格しており k=22 で always → 条件付きに降格 (ep− {−f8+g12 32/35, −f8+g30 30/35}・ep+ −f8+g30 35/42 谷間)。always 喪失リストは famG 3 形 + −f6+g34 + (−f2+g38, −f4+g36) など構造情報が濃い。 (3) **−f6+g_{2K−10} 谷間 3 点連続かつ非対称化**: ep+ −f6+g34 9/42 谷間 (k=20 g30・k=21 g32 に続き 3 点目) だが k=21 にあった ep− 側 dual が k=22 で消滅。 (4) **famE ep+ 空洞 3 点連続** (f36 = f_{2K−8} の ep+ 条件付きなし)。 (5) **同時 cross +2 ジャンプ 4 点連続 (ep−)**: +g30+f34 と −f8+g12 が同一 bracket (26.7368, 26.75) で同時 cross・533 不現 (k=19/20/21/22)。**ep+ でも初の同時 +2**: +g20+f32 と +g4+f38 が同一 bracket (26.5, 26.5263) で同時 enter・529 不現。 (6) **always 増分 +49/+49** (ep− 481→530・ep+ 475→524・k=20→21 の +50/+50 から減速): 内訳 ep− +58 (新原子 f44/g44 系 38 + 昇格 20) − 喪失 9・ep+ +61 (38 + 23) − 喪失 12・新原子系 38 形は両窓で同数。 (7) **単原子達成則 (新規・singleprobe.js)**: 達成単原子形式 (±2 系のみ・各 spot ちょうど k 個) は ep− = {+2g_2r : r=1..k−1} ∪ {+2f_2k} (一様)、ep+ = {+2g_2r : r=1..k−2} ∪ {+2f_2k, +2f_2k−2} (k=21,22 一様) の閉形式 (出版後 sweep で **k=6..23・18 連続 ladder 点** (窓端/中間 54 probe・違反 0) に拡大)。**k=20 ep+ のみ窓内遷移**: t* ∈ (24.177768, 24.177772) で +2g38 ↔ +2f38 が入れ替わり (17 分割 probe・グリッド上単調)、B<=20 spot 格子は (24.176471, 24.1875) に spot を持たず出版済み s38 prescan は原理的にこの遷移を見えない (singleprobe.js は B 制限なし・コストは k のみ依存)。ep− 条件付き 9 (系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7/9): すべて高 t 側・t 単調 (famD +f42+1 29/35・famE {+g8+f36 27/35, +g34+f36 24/35}・famE2 {+g12+f34 33/35, +g14+f34 1/35 (最終 spot のみの新規 1/35 形), +g30+f34 32/35}・famF −f6+g8 17/35・famG 2 形)。ep+ 条件付き 6 (系列 4→8→7→5→5→6): famE3 2 形・famA +g4+f38 29/42・famC +g42+1 27/42 谷間・famF −f6+g34 9/42 谷間・famG −f8+g30 35/42 谷間・**トリプル谷間 rank 形 528→527→528→530→529→528** (k=21 ダブルハンプから発展)。famA g6 コア no-return 確認。独立実装 xcheck 4 spot (ep− 294/11・188/7、ep+ 449/17・186/7) exact 一致・決定性 2 回 stripped byte 一致 (stripped merged-output sha256 3abef5c8…・実行環境リセットを跨いで同一 sha で再現)"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s42-special
- rational-spot
- prescan
- conditional-forms
- cond-migration
- famdebut-validation
- single-atom-law
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g44、ep+ = +f44+g44 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 77 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=22 では 45 原子・4140 形式で universeMiss 0 (33 億 8409 万評価)・12 点目の拡張検証
- type: extends
  target: K2730
  note: S40-PRESCAN の直接継続 (k-ladder 表の k=22 行・第 18 点)。K2730 log 次回レジューム + 1355z claim の事前登録予測と突合 (全項目的中)
- type: related
  target: K2728
  note: FAMDEBUT atlas k=22 行の out-of-sample 検証 (本項の中心・k=21 に続き 2 点目)。atlas は 12:10Z claim で k=22 条件付き 15 形式を事前登録・本全列挙が形式名・below 数・always/never・q0count・MIN-FAMILY 全件を再現。手法は完全独立 (1 spot/窓 atom 分類 vs 77 spot C(90,5) 全列挙)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=22 全窓確定。k=6..22 で不変 (17 点)
- type: extends
  target: K2710
  note: k-ladder 表の k=22 延長。ep− 条件付き +f_s+1 の出現 19/19 (k=8..22)
- type: extends
  target: K2719
  note: COND-MIGRATION の family 枠組みで k=22 の条件付き 9+6 形式を分類。famE3 デビュー・famG always からの降格による復帰・−f6+g_{2K−10} 谷間 3 点連続 + ep− dual 消滅は COND-MIGRATION の新観測
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 5322 定数としての確認 (4·C(21,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=22)
- type: related
  target: K2722
  note: 同一形式 dual-window 谷間形式の系列拡張 (k=20 −f6+g30 → k=21 −f6+g32 → k=22 −f6+g34 = g_{2K−10} で 3 点連続・ただし ep− dual は k=22 で消滅し非対称化)
- type: related
  target: K2736
  note: 単原子達成則の達成側が K2736 (RUNG-WITNESS 定理) で全称証明された (各形式 6 witness・窓パターンは象限符号則から導出)。「k=20 ep+ 窓内遷移」の正体は K2736 系 2 で窓境界 cot(π/76) と判明 (387/16 は ep− 側 spot・窓ラベルの誤り)。n = k の正確性・below 分類は本項の有限列挙のまま
artifacts:
- path: research/experiments/s42-prescan-1355z-20261220/prescan42.js
  role: verification-script
  note: 90 点 C(90,5) 完全列挙・below 分類・4140 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + SPOTSLICE/MERGE 分割実行モード。prescan40.js からの全差分 (k=22 パラメータ・ヘッダ・fam probe rung 更新・famFDual32→Dual34 キー) を adapt.js (同梱・occurrence-count assert 付き) で生成し full diff レビュー・5 重ループ列挙本体は byte 同一
- path: research/experiments/s42-prescan-1355z-20261220/xcheck42.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み・totalSubsets = 43,949,268 guard)
- path: research/experiments/s42-prescan-1355z-20261220/singleprobe.js
  role: verification-script
  note: 単原子達成則 probe (新規ツール)。model.js box5 の全 5-subset 列挙で達成値集合と単原子宇宙 {±1,±2}·atom の共通部分を計算。B 制限なし (コストは k のみ依存)・k=20 ep+ 窓内遷移の分割 probe に使用
- path: research/experiments/s42-prescan-1355z-20261220/singleprobe-run.js
  role: support-script
  note: singleprobe 一括ドライバ (SECTION=spots|bisect)・outputs/singleprobe-1355z.json の生成
- path: research/experiments/s42-prescan-1355z-20261220/ladder-run.js
  role: support-script
  note: 単原子達成則の k=6..23 sweep ドライバ (出版後実施・38 probe・違反 0)。k=23 4 probe は s44 prescan (k-ladder 第 19 点) への事前登録予測
- path: research/experiments/s42-prescan-1355z-20261220/outputs/singleprobe-ladder-1355z.json
  role: verification-output
  note: k=6..23 sweep の実行記録 (38 probe・ep- G / ep+ F・n=k・+2f_2k 常達成・違反 0。k=17..19 ep+ hi-near probe (境界 0.004 以内) では G 層なし — k=20 の G 層は異常に厚い)
- path: research/experiments/s42-prescan-1355z-20261220/adapt.js
  role: support-script
  note: prescan40.js → prescan42.js 変換スクリプト (occurrence-count assert 付き・ヘッダ書き換え込み)。再現性の開示
- path: research/experiments/s42-prescan-1355z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s42-prescan-1355z-20261220/outputs/prescan42.json
  role: verification-output
  note: allOK true・77 spot 全録 (run-1 JSONL の MERGE)・決定性 2 回 stripped byte 一致 (stripped merged-output sha256 3abef5c8…・リセット跨ぎ再現)
- path: research/experiments/s42-prescan-1355z-20261220/outputs/xcheck42.json
  role: verification-output
  note: 4 spot (ep− 294/11・188/7、ep+ 449/17・186/7) exact 一致・allOK true
- path: research/experiments/s42-prescan-1355z-20261220/outputs/determinism.txt
  role: verification-output
  note: SPOTSLICE/MERGE モード開示・2 回実行 byte 一致 + 実行環境リセット跨ぎ再現性 (リセット前後で stripped merged-output sha256 同一) + xcheck 記録
- path: research/experiments/s42-prescan-1355z-20261220/outputs/singleprobe-1355z.json
  role: verification-output
  note: 単原子達成則の実行記録 (窓端/中間 16 spot + k=20 ep+ 遷移分割 17 probe・G/F 分類)
- path: research/experiments/s42-prescan-1355z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s42-prescan-1355z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-1355z-s42-prescan-claim.md
  role: claim
- path: research/log/2026-12-20-s42-prescan-1355z.md
  role: session-log
---

# 有限計算 S42-PRESCAN (s=42 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子達成則) [COMPUTED]

## 主張の範囲

s = 42 (k = 22)。盤面 model_points(22,A,B) の 90 点、
C(90,5) = 43,949,268 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 35 / ep+ 42・計 77 spot・3,384,092,636 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。単原子達成則は
k=6..23 の有限 probe ([COMPUTED]・全称化は [CONJECTURED])。

## 設定

- 窓: ep− t ∈ (cot(π/84), cot(π/85))、ep+ t ∈ (cot(π/83), cot(π/84))。
  spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙
  (SPOTSLICE/MERGE 分割実行モード・K2730 kit と同一)。
- box_q0 pin (K2685 QG): ep− = +g2+g44、ep+ = +f44+g44 = 2Im(z^44)。
- 形式宇宙: 45 原子 (f2..f44, g2..g44, '1')・4140 形式で達成値を同定
  (universeMiss 0・全 77 spot)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 18 点)**: ep− = **5322**
   = 4·C(21,3)+2 (35/35 spot)、ep+ = **2** (42/42 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **963** = 2k²−5・
   963 形式 (値→形式全単射) が全 77 spot 不変。4140 形式宇宙で
   universeMiss 0 (k=11..21 に続き 12 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 22 個/spot (結果 8 の閉形式)。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 77 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f40+f44** (f_{2K}−f_{2K−4}) 35/35・
   ep+ = **+g40−g44** (g_{2K−4}−g_{2K}) 42/42。
   k=6..22 で不変 (17 点・全称化は [CONJECTURED])。
4. **K2728 FAMDEBUT atlas k=22 行の out-of-sample 検証 (中心)**:
   形式名・below 数 (下記表)・always 530/524・never 424/433・
   q0count・distinct・MIN-FAMILY の全項目で atlas と一致 (k=21 に続き
   2 点目・外れなし)。atlas の k=23..30 予測は外的検証された手法に
   よる事前登録として扱える。
5. **ep− below 構造 (条件付き 9・すべて高 t 側・t 単調)**:
   always **530** + conditional **9** + never 424 = 963。
   | 形式 | below/35 | cross bracket | 系 |
   |---|---|---|---|
   | +g12+f34 | 33/35 | (26.7333, 26.7368) | famE2 (f34) |
   | +g30+f34 | 32/35 | (26.7368, 26.75) | famE2・g30 = g_{2K−14} 追跡 |
   | −f8+g12 | 32/35 | (26.7368, 26.75) | famG 復帰 (always から降格) |
   | −f8+g30 | 30/35 | (26.7647, 26.7692) | famG |
   | +f42+1 | 29/35 | (26.7692, 26.7778) | famD (系列 …→36→29) |
   | +g8+f36 | 27/35 | (26.7857, 26.7895) | famE (f36) |
   | +g34+f36 | 24/35 | (26.8125, 26.8182) | famE・g34 = g_{2K−10} 追跡 |
   | −f6+g8 | 17/35 | (26.8571, 26.8667) | famF (系列 …→32→17) |
   | +g14+f34 | 1/35 | (26.95, 27.0) | famE2・最終 spot のみ (新規 1/35 形) |
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7/**9** (k=8..22)。
   - **rank(t) = 531 + #{条件付き below} 全 35 spot 厳密・t 単調**:
     531×2 → 532 → **534 (+g30+f34 と −f8+g12 の同時 cross・533 不現)**
     → 535 → 536 → 537 → 538×7 → 539×16 → 540。
     **同時 cross +2 ジャンプ 4 点連続 (k=19/20/21/22)**。
6. **ep+ below 構造 (条件付き 6・トリプル谷間 + ep+ 初の同時 +2)**:
   always **524** + conditional **6** + never 433 = 963。
   - **famE3 デビュー**: +g20+f32 29/42・+g22+f32 30/42。
     f_{2K−12} rung の条件付き形式は k=8..21 で一度も存在せず
     k=22 ep+ が初出現 (atlas 予測どおり・watch 決着)。
   - famG ep+ −f8+g30 35/42 (谷間・NONMONO)・famA +g4+f38 29/42・
     famC +g42+1 27/42 (谷間・系列 …→26→27)・
     famF −f6+g34 9/42 (谷間・3 点連続・ep− dual 消滅で非対称化)。
   - **rank(t) = 525 + #{条件付き below}・トリプル谷間**:
     528×9 → 527×3 → 528×1 → **530 (+g20+f32 と +g4+f38 の同時
     enter・529 不現・ep+ 初の同時 +2)** → 529×8 → 528×7。
   - famE (f36) ep+ 条件付きは 3 点連続で空 (k=20/21/22)。
   - ep+ 条件付き数系列 4→8→7→5→5→**6** (k=17..22)。
7. **always 系列 (第 18 点) と増分の内訳**:
   ep− …/309/352/392/431/481/**530**・ep+ …/303/342/383/425/475/**524**。
   k=21→22 増分 **+49/+49** (k=20→21 は +50/+50・減速 1 点目)。
   内訳: ep− +58 (新原子 f44/g44 系 38 + 昇格 20) − 喪失 9・
   ep+ +61 (38 + 23) − 喪失 12。喪失は famG 3 形・−f6+g34・
   −f2+g38・−f4+g36 (両窓) + ep+ 固有 6 形
   (+g42+1・+f42−g42・+g2+g42・+g38−g42・−f32+f38・−f36+f40)。
   **famG「復帰」の正体は always からの降格** (k=20 昇格 → k=22 降格)。
8. **単原子達成則 (新規・singleprobe.js)**:
   達成単原子形式 (±2 系のみ・各 spot ちょうど k 個) の中身:
   - ep− (一様): {+2g_{2r} : r=1..k−1} ∪ {+2f_{2k}}
   - ep+ (k=21,22 一様): {+2g_{2r} : r=1..k−2} ∪ {+2f_{2k}, +2f_{2k−2}}
   - **k=20 ep+ のみ窓内遷移**: t* ∈ (24.177768, 24.177772) で
     +2g38 ↔ +2f38 が入れ替わる (17 分割 probe・グリッド上単調)。
     B ≤ 20 spot 格子は (24.176471, 24.1875) に spot を持たず
     **出版済み s38 prescan はこの遷移を原理的に見えない**
     (387/16 = 24.1875 は hi 境界直下の薄い G 層)。
     singleprobe.js は B 制限なし (コストは k のみ依存)。
   - 出版 outputs/prescan4x.json の perSpot は singleIdents 先頭
     8 個のみのため、全リスト確認には singleprobe.js を使用
     (outputs/singleprobe-1355z.json に実行記録)。
9. **事前登録予測との突合**: s40 log レジューム + 1355z claim +
   K2728 atlas k=22 行の全項目が的中 (famG 復帰・famE3 デビュー・
   −f6+g34 谷間 3 点目・famE ep+ 空洞 3 点目・always +49/+49 含め
   外れなし)。

## 実行方法・検証

kit README (research/experiments/s42-prescan-1355z-20261220/) 参照。
独立実装 xcheck42.js (再帰組合列挙 + model.js box5) が 4 spot
(ep− 294/11・188/7、ep+ 449/17・186/7) で全指標 exact 一致
(totalSubsets = 43,949,268 guard PASS)。決定性は全 77 spot 2 回独立実行で
elapsedMs 除き byte 一致。**実行環境リセット跨ぎ再現性**: セッション途中
で環境がリセットされたが、全スクリプトを sha256 検証付きで再取得・
prescan42.js を adapt.js で再生成 (同一 diff) し全 77 spot を再実行した
結果、リセット前実行と stripped merged-output sha256 が bit 一致
(3abef5c80eb282b52ea9f5d17b81874ebfb3009610390775876d8bc1cccaff1e)。

## エピステミック状態

[COMPUTED] (77 spot・k=22 有限 + 単原子則は k=6..23 有限 probe (18 連続 ladder 点))。
MIN-FAMILY 全称化は [CONJECTURED]。単原子達成則は達成側が
K2736 (RUNG-WITNESS 定理) で全称証明済み (各形式 6 witness)・n = k の
正確性と below 分類は有限列挙のまま。「k=20 ep+ 窓内遷移」は K2736
系 2 で窓境界 cot(π/76) = 24.177770864938772 と判明 (窓ラベルの誤り・
387/16 は ep− 側 spot)。atlas k=22 行の out-of-sample 検証は k=23..30 の
atlas 予測の信頼性を高めるが atlas 自体は [COMPUTED]/[CONJECTURED]
のまま。11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。


## 追記 (1355z 第 3 タスク・K2736 による解決)

出版後の同一セッション第 3 タスクで、本項の未解決事項「k=20 ep+
窓内遷移の正体」が解決され、単原子達成則の達成側が全称証明された
(K2736・kit research/experiments/rung-witness-1355z-20261220/)。

- witness の正体: 各 rung r の 6 点集合 {両極} ∪ rung_r の 6 個の
  5 点部分集合がすべて同一値 box5 = 2·M_r を達成 (drop 不変性)。
  ep− では r ≤ k−1 → +2g_{2r}・r = k → +2f_{2k}、ep+ では
  r ≤ k−2 → +2g_{2r}・r = k−1, k → +2f。+2g38 の witness は
  S_19 の 6 subset すべて。
- t* の正体: 窓境界 cot(π/76) = 24.177770864938772 (観測 bracket
  (24.177768, 24.177772) 内・prescan38-remote.json の ep+ tRange
  上端と厳密一致)。「窓内遷移」ではなく r = k−1 の象限境界。
  387/16 (t = 24.1875) は ep− 側 spot であり「ep+ の G 層」は
  窓ラベルの誤り。
