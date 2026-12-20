# s48-prescan (s=48 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子則有限検証)

fast lane s11, 2026-12-20 1625z。K2735 (S42-PRESCAN) の直接継続で
k-ladder 第 20 点。98 点盤 (k=24)、C(98,5) = 67,910,864 部分集合を両窓の
全既約有理 spot B ≤ 20 (ep− 42 / ep+ 35・計 77 spot・52 億 2913 万評価)
で BigInt 完全列挙 (SPOTSLICE/MERGE 分割実行モード・K2730/K2735 kit と同一)。

予測は事前登録済み: (a) s42 log (K2735) 次回レジューム +
claim 2026-12-20-1625z-s48-prescan-claim.md (d382b511)、(b) K2728 FAMDEBUT
atlas k=24 行 (atom レベル分類・手法完全独立・約 1/1000 コスト・
12:10Z 事前登録)、(c) K2736 (RUNG-WITNESS) 定理からの単原子則 k=24
予測 (ep− G / ep+ F・n=24・+2f48 常達成)。**atlas k=24 行の全項目
(q0count・達成値・MIN-FAMILY・条件付き 15+3 形式の形式名と below 数・
always 633/628・never・pinRank 641/632) が本実験の全数列挙と完全一致**
— k=21 (K2730)・k=22 (K2735) に続き out-of-sample 相互検証 3 点目
(k=23 は 1545z セッションが実行中・重複なし)。

## 実行形態 (SPOTSLICE/MERGE・開示)

k=24 は 1 spot あたり約 7.8-8.2 秒 (単独時・C(98,5)/C(90,5) = 1.545 倍)。
両窓並列実行時は 2 core 分割で約 16-18 秒/spot。実行モードは
K2730/K2735 kit と同一 (SPOTSLICE=a:b + SPOTJSONL=append-only JSONL、
MERGE=1 が出版パス)。run-1: ep− 42 一括 + ep+ 35 一括、run-2 (決定性):
同構成。詳細は outputs/determinism.txt。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数 (k-ladder 第 20 点)**: ep− = **7086**
   = 4·C(23,3)+2 (42/42 spot)、ep+ = **2** (35/35 spot)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **1147** = 2k²−5、
   形式同定も 1147 形式、全 77 spot で不変 (値→形式全単射)。
   **4900 形式宇宙 (49 原子)** で universeMiss = 0 (13 点目の拡張検証)。
   達成単原子形式は ±2 系のみで各 spot **k = 24 個** (単原子則・後述)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 77 spot で大域最小は
   ちょうど 4 subset・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f44+f48** (= f_{2K}−f_{2K−4}) 42/42 spot
   - ep+ 窓: **+g44−g48** (= g_{2K−4}−g_{2K}) 35/35 spot
   k=6..24 で不変 (18 点・全称化は [CONJECTURED] のまま)。
4. **K2728 FAMDEBUT atlas k=24 行の out-of-sample 検証成立 (中心価値)**:
   条件付き 15+3 形式の形式名・below 数 (下表)・always 633/628・
   never 499/516・q0count・distinct・MIN-FAMILY・pinRank (ep− 206/7 =
   641・ep+ 204/7 = 632) が全件一致。atlas の conditionalUniverse 18/4 と
   conditionalAchieved 15/3 の差 3/1 形式は「universe 条件付きだが
   未達成」を意味し、k=23 (差 3/1) と同構造。
5. **ep− below 構造 (条件付き 15・すべて高 t 側・t 単調)**:
   always **633** + conditional **15** + never 499 = 1147。
   | 形式 | below/42 | cross bracket | 系 |
   |---|---|---|---|
   | +f46+1 | 36/42 | (29.3125, 29.3158) | famD (系列 …→41→36) |
   | +g18+f36 | 35/42 | (29.3158, 29.3333) | famE3・**同時 +2 ペア** |
   | +g28+f36 | 35/42 | (29.3158, 29.3333) | famE3・**同時 +2 ペア** |
   | +g8+f40 | 28/42 | (29.375, 29.3846) | famE (f40 = f_{2K−8}) |
   | +g12+f38 | 27/42 | (29.3846, 29.3889) | famE2 (f38 = f_{2K−10}) |
   | −f10+g18 | 26/42 | (29.3889, 29.4) | famH (−f10 系) |
   | +g34+f38 | 23/42 | (29.4118, 29.4167) | famE2 |
   | +g38+f40 | 21/42 | (29.4286, 29.4375) | famE |
   | +g20+f36 | 20/42 | (29.4375, 29.4444) | famE3・**同時 +2 ペア** |
   | −f10+g28 | 20/42 | (29.4375, 29.4444) | famH・**同時 +2 ペア** |
   | +g26+f36 | 18/42 | (29.45, 29.4545) | famE3 |
   | +g22+f36 | 12/42 | (29.5, 29.5263) | famE3・**同時 +3 トリプル** |
   | +g24+f36 | 12/42 | (29.5, 29.5263) | famE3・**同時 +3 トリプル** |
   | −f6+g8 | 12/42 | (29.5, 29.5263) | famF・**同時 +3 トリプル** |
   | −f8+g12 | 11/42 | (29.5263, 29.5294) | famG |
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7/9/14?/15
     (k=8..22 実測・k=23 atlas 14・k=24 実測 15)。
   - **rank(t) = 634 + #{条件付き below} 全 42 spot 厳密・t 単調**:
     634×6 → 635 → **637 (+g18+f36 と +g28+f36 が同一 bracket
     (29.3158, 29.3333) で同時 cross・636 不現・+2 ジャンプ)** →
     638 → 639 → 640 → 641 → 642 → **644 (+g20+f36 と −f10+g28 が同一
     bracket (29.4375, 29.4444) で同時 cross・643 不現)** → 645×7 →
     **648 (+g22+f36・+g24+f36・−f6+g8 の 3 形式が同一 bracket
     (29.5, 29.5263) で同時 cross・646/647 不現・+3 ジャンプ)** →
     649×11。**同時 +3 ジャンプは k-ladder 初観測**
     (k=19..22 は +2 が 4 点連続)。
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
   - **rank(t) = 630×7 {+g46+1} → 632 (+g16+f36 と +g4+f42 が同一 bracket
     (29.0667, 29.0714) で同時 enter・631 不現・ep+ 同時 +2 は 3 点連続) →
     632×15 → 631×13 {+g46+1 exit}**。単峰形 (k=23 atlas は 5 形式)。
7. **always 系列 (k-ladder 第 20 点)**: ep− 633 / ep+ 628。
   atlas k=23 行 (580/574) からの増分は **+53/+54** — k=21→22 の +49/+49・
   k=22→23 の +50/+50 から**加速** (初の増分増加・k=23 実測は 1545z
   s44 セッションの出版待ち)。k=22 実測 (530/524) からは 2 ステップで
   +103/+104。増分の内訳 (新原子 f48/g48 系・昇格・喪失) は k=23 always
   集合の出版後に分析予定。
8. **単原子達成則 (K2736 RUNG-WITNESS の有限検証)**: 全 77 spot で
   singleAtomAchieved = **24 = k** (n=k の正確性・k=25 で 20 点目)。
   singleIdents 先頭は +2g2, +2g4, … (両窓)。singleprobe.js (B 制限なし)
   で両窓端 + pin 6 spot の全リスト検証: ep− = {+2g_2r : r=1..23} ∪
   {+2f48} (G-pattern)、ep+ = {+2g_2r : r=1..22} ∪ {+2f46, +2f48}
   (F-pattern)・+2f48 常達成 — **K2736 定理 (全称) の k=24 予測と完全一致**
   (outputs/singleprobe-1625z.json)。
9. **事前登録予測との突合**: claim (d382b511) + atlas k=24 行 +
   K2736 定理予測の全項目が的中 (famE3 ep− 6 形式拡大・famF/famG/famH
   ep+ 消滅・famC NONMONO 2 点連続・always +53/+54 も外れなし)。

## 実行方法・検証

- `node prescan48.js` (SPOTSLICE/SPOTJSONL/MERGE/WINDOWS 環境変数・
  K2730/K2735 kit README 参照)。prescan48.js は prescan42.js (K2735 kit・
  sha256 検証付き再取得) から adapt48.js (occurrence-count assert 付き
  変換・famH probe 追加を含む全差分 full diff レビュー済み) で生成。
- 独立実装 `xcheck48.js` (再帰組合列挙 + model.js box5・増分 min/max なし)
  が 4 spot (ep− 206/7・527/18、ep+ 204/7・494/17) で
  distinct・q0count・below・rank・minVal・minCount・minEqFormula
  すべて exact 一致 (totalSubsets = 67,910,864 guard PASS)。
- 決定性: 全 77 spot 2 回独立実行で elapsedMs 除き byte 一致
  (stripped merged-output sha256
  f8a1f5861ef261c06a8e364a5db03760f1061c5d39de72b7d4162379d6e933ed・
  run1/run2 で同一)。
- 単原子則: `PK=24 PA=206 PB=7 node singleprobe.js` 等
  (singleprobe-run48.js に 6 spot ドライバ・allOK 判定込み)。

## エピステミック状態

[COMPUTED] (77 spot・k=24 有限)。MIN-FAMILY 全称化・条件付き形式の
family 則の全称化は [CONJECTURED] のまま。単原子達成則の達成側は
K2736 で全称証明済み (本実験は n=k 正確性の有限検証)。
atlas k=24 行の out-of-sample 検証は atlas の k=25..30 予測の信頼性を
高めるが atlas 自体は [COMPUTED]/[CONJECTURED] のまま。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
