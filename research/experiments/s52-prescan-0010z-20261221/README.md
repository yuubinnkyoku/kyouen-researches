# s52-prescan: s=52 (k=26) 全窓 q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子達成則 (0010z resume)

1815z claim (8342627c・約 6 時間停滞) の takeover resume (0010z claim)。
k-ladder 第 22 点。k=21 (K2730)・k=22 (K2735)・k=24 (K2739)・k=25 (K2740)
に続き、K2728 FAMDEBUT atlas k=26 行の out-of-sample 突合が中心価値 (5 点目)。
成果は K2754 に昇格。

## 計算内容

- 盤面 model_points(26,A,B) の 106 点・**C(106,5) = 101,340,876** 部分集合を
  両窓全既約有理 spot B ≤ 20 で BigInt 完全列挙 (SPOTSLICE/MERGE 分割実行
  モード・K2730/K2735/K2739/K2740 kit と同一)。
- 窓 (K2685 QG 窓則 4k−4): ep− t ∈ (cot(π/100), cot(π/101)) = (31.8205, 32.1389)
  **39 spot**・ep+ t ∈ (cot(π/99), cot(π/100)) = (31.5021, 31.8205) **41 spot**・
  計 80 spot・総評価 80 × 101,340,876 = **8,107,270,080**。
- box_q0 pin (K2685 QG): ep− = +g2+g52、ep+ = +f52+g52 = 2Im(z^52)。
- 形式宇宙: 53 原子 (f2..f52, g2..g52, '1')・**5724 形式**
  (C(53,2)·4 = 5512 pair + 53·4 = 212 single)。
- **claim 算術誤記の訂正開示**: 1815z claim の「C(104,5) = 91,982,720」は
  二重誤記 (点数は 106・C(104,5) 自体も 91,962,520)。0010z resume claim の
  「C(106,5) = 91,982,720」も値が誤り。正しくは
  **C(106,5) = 101,340,876**・ランタイム (prescan52.js ヘッダ・
  totalSubsets guard・xcheck 4 spot で subsetsOK true) は最初から正確。
  予測値・結果には無影響 (determinism.txt に開示)。

## 結果 (allOK true・事前登録予測全項目一致)

1. **q0count 窓内定数 (k-ladder 第 22 点)**: ep− = **9202**
   = 4·C(25,3)+2 (39/39 spot)・ep+ = **2** (41/41 spot)。
2. **達成値不変**: 達成 distinct 値 = **1347** = 2k²−5・1347 形式
   (値→形式全単射) が全 80 spot 不変・5724 形式宇宙で universeMiss 0
   (k=11..25 に続き 15 点目の拡張検証)。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 80 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致 (xcheck 4 spot)・形式一意:
   ep− = **−f48+f52** (f_{2K}−f_{2K−4}) 39/39・
   ep+ = **+g48−g52** (g_{2K−4}−g_{2K}) 41/41。
   k=6..26 で不変 (21 点・全称化は [CONJECTURED])。
4. **atlas k=26 行 out-of-sample 検証成立 (5 点目)**: 条件付き 11+4 形式の
   形式名・below 数・always 752/747・never (achieved) 584/596・q0count・
   distinct・MIN-FAMILY・pinRank (ep− 575/18 = 757・ep+ 633/20 = 751) 全件一致
   (compare52.txt: universe always 5126/5120・cond 14/5・never 584/599 も
   差分ゼロ)。手法は完全独立 (1 spot/窓 atom 分類 vs 80 spot C(106,5) 全列挙)。
5. **ep− below 構造**: always **752** + conditional **11** + never 584 = 1347。
   | 形式 | below/39 | 系 (K2719 正規定義) |
   |---|---|---|
   | +f50+1 | 33/39 | famD (系列 …→41→36→36→33) |
   | +g16+f40 | 33/39 | famE3 (f40 = f_{2K−12}・k=25 の 3 形式から 4 形式に拡大) |
   | +g34+f40 | 33/39 | famE3 |
   | −f10+g16 | 27/39 | famH ep− 復帰 (k=25 不在から) |
   | +g8+f44 | 17/39 | famE (f44 = f_{2K−8}) |
   | −f10+g34 | 17/39 | famH |
   | +g12+f42 | 16/39 | famE2 (f42 = f_{2K−10}) |
   | +g42+f44 | 16/39 | famE |
   | +g18+f40 | 11/39 | famE3 |
   | +g38+f42 | 7/39 | famE2 |
   | +g32+f40 | 4/39 | famE3 |
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7/9/14/15/9/**11** (k=8..26)。
   - **rank(t) = 753 + #{条件付き below} 全 39 spot 厳密・t 単調**:
     753×6 → 756×6 → 757×10 → 759×1 → 761×5 → 762×4 → 763×3 → 764×4
     (jump 構造 +3/+1/+2/+2/+1/+1/+1・crossing 計 11)。**同時 cross 復活**
     (k=25 の同時ゼロから) — 同時 jump 3 組:
     **+3 = {+f50+1, +g16+f40, +g34+f40}** (below 33/39 一致・同一 bracket
     (31.857, 31.867))・**+2 = {+g8+f44, −f10+g34}** (17/39・bracket (31.95, 32))・
     **+2 = {+g12+f42, +g42+f44}** (16/39・bracket (32, 32.05))。
     単独 crossing は −f10+g16 (31.9, 31.909)・+g18+f40・+g38+f42・+g32+f40。
     claim 予測 (3 組の同時 bracket・k=25 の同時ゼロの打破) 的中。
   - **famF (−f6+gX) ep− 不在** — atlas k=20..30 範囲で初観測 (k=25 は
     −f6+g8 5/42・k=20..25 で常に存在・atlas k=27..30 の不在予測と整合)。
     **famH (−f10+gX) ep− 復帰** (k=25 不在から・2 形式)。
     famG (−f8+gX) も ep− 不在 (k=25 に続き・atlas 予測どおり)。
6. **ep+ below 構造**: always **747** + conditional **4** + never 596 = 1347。
   | 形式 | below/41 | 備考 |
   |---|---|---|
   | +g10+f42 | 33/41 | famE2 ep+ 2 窓連続 (k=25 39/41 から) |
   | +g50+1 | 30/41 | famC・**NONMONO 4 点連続** (k=23..26) |
   | +g4+f46 | 25/41 | famA g4 (f 系列 f38→f40→f42→f44→f46 の 5 点目) |
   | −f10+g34 | 13/41 | famH ep+ 復帰 (k=23 以来)・NONMONO |
   - ep+ 条件付き数系列 4→8→7→5→5→6→5→3→5→**4** (k=17..26)。
   - **rank(t) は非単調・両端 750**: 750×8 → 751×5 → **750×3** → 751×14 →
     **750×11**。構造 (per-spot belowForms で完全特定): 低 t 端では
     {+g50+1 (famC), −f10+g34 (famH)} の 2 形式が below → +g10+f42 (famE2)
     が 31.571 で加入 → **−f10+g34 (famH) が 31.611 で脱退 (750×3 の孤立
     区間)** → +g4+f46 (famA) が 31.631 で加入 → **+g50+1 (famC) が
     31.733 で脱退 (末端 750×11)**。famC・famH の below 集合は高 t 側で
     終わる有限区間 (atlas bracket 逆順・NONMONO マークどおり)・famE2/famA
     は高 t 端まで残留。k=25 の単一孤立島 (689×1) から「両端 750 + 中腹
     孤立区間」への拡大。
7. **always 増分 +59/+61 で初の逆行トレンド確定**: ep− 693→**752**
   (k=24→25 の +60 から減速)・ep+ 686→**747** (k=25 +58 から加速)。
   claim 予測 (「ep− 減速・ep+ 加速の初の逆行トレンド観測候補」) 的中。
   **内訳 (always-increment.js・K2740 出版 k=25 集合との差)**:
   - ep−: net +59 = gained 69 − lost 10。gained 69 = 新原子 f52/g52 系
     **46** ({−f_{2r}+f52 : r=1..24} 24 形・{−f_{2r}+g52 : f2..f42} 21 形・
     +g52+1 の 46 形) + 旧宇宙から昇格 **23**。
     lost 10 = {+g50+1, −f10+g16, −f10+g32, −f10+g34, −f2+g46, −f4+g44,
     −f42+f48, −f46+f50, −f6+g42, −f8+g38} (famH 2 形式は conditional 化・
     −f6+g42 は never 化など)。
   - ep+: net +61 = gained 74 − lost 13。gained 74 = 新原子系 **46** +
     旧宇宙昇格 **28**。lost 13 = {+f50−g50, +g2+g50, +g46−g50, +g50+1,
     −f10+g16, −f10+g32, −f10+g34, −f2+g46, −f4+g44, −f40+f46, −f44+f48,
     −f6+g42, −f8+g38}。
   - 新原子系 always が両窓ともちょうど **46 形式** (型の内訳は窓ごとに
     異なる)。k=25 の +g50+1 (旧 top g 原子 +1) は k=26 で両窓とも
     always を離脱 (ep+ conditional NONMO 30/41・ep− never-below) —
     famC = +g_{2K−2}+1 の追跡構造と整合。
8. **単原子達成則 (K2736 の有限検証・22 点目)**: 全 80 spot で
   singleAtomAchieved = **26 = k** (ep− 計 1014 = 26×39・ep+ 計 1066 = 26×41)。
   singleprobe.js (B 制限なし) で両窓端 + pin 6 spot の全リスト検証:
   ep− = {+2g_{2r} : r=1..25} ∪ {+2f52} (G-pattern)、
   ep+ = {+2g_{2r} : r=1..24} ∪ {+2f50, +2f52} (F-pattern)・
   **+2f52 常達成** — K2736 定理 (全称) の k=26 予測と完全一致
   (outputs/singleprobe-0010z.json・lawMatch 全 true・allOK true)。
9. **never-below / sometimes-below 未達成形式の完全特定**
   (gapforms52.js・atlas と prescan の計数差の完全説明):
   - ep−: never-below 未達成 **0** (atlas neverU 584 = achieved-never 584)・
     sometimes-below 未達成 **3** {+2f50, +21, +f50+g50}
     (atlas condU 14 − condA 11 = 3)。
   - ep+ : never-below 未達成 **3** {+21, +f48+g48, +f50+g50}
     (atlas neverU 599 − achieved-never 596 = 3)・sometimes-below
     未達成 **1** {+2g50} (atlas condU 5 − condA 4 = 1)。
   - k=24 (K2739)・k=25 (K2740) の ep+ 差 3 と同構造 (3 点連続)。
10. **事前登録予測との突合**: 1815z claim (8342627c) + 0010z resume claim
    (takeover・予測変更なし) + K2728 atlas k=26 行 + K2736 定理予測の
    形式名・below 数・計数は全項目が的中。claim の C(104,5)/C(106,5) 値は
    算術誤記 (訂正開示・列挙自体は最初から C(106,5) で実行)。

## 検証・決定性

- **独立実装 xcheck52.js** (再帰組合列挙 + model.js box5・構造が異なる
  実装): 4 spot (ep− 575/18 rank 757・191/6 rank 753・ep+ 633/20 rank 751・
  95/3 rank 751) で全指標 exact 一致・minEqFormula true・
  totalSubsets = 101,340,876 guard PASS・allOK true。
- **compare52.js**: atlas k=26 行の below 分類 (universe always 5126/5120・
  conditional 14/5・never 584/599・条件付き below 数込み) を独立な値比較で
  再計算・両窓とも差分ゼロ (compare52.txt)。
- **決定性**: 全 80 spot 2 回独立実行・elapsedMs 正規化で byte 一致
  (JSONL sha 04f9a53d… / a8a9474d…・MERGE 正規化 sha 3c59a936…・
  代替正規化 sha 05236715…・determinism.txt)。
- **経緯開示** (determinism.txt): (a) 0048Z に prescan52.js/xcheck52.js の
  K2714 MIN-FAMILY クロスチェック用 min 原子 index 誤り (names 配列で
  47 = g48・48 = f50 の解釈ずれ) を発見・修正 (列挙自体は正しく atlas と
  一致・修正はガードのみ・修正後 sha256 115976a3… で確定・出版 run は
  すべて修正後)。 (b) 0103Z 環境リセットで作業ディレクトリ消失 —
  公開済み K2740 kit から sha256 検証再取得 + adapt52.js による決定的再生成
  で byte 同一 (sha256 一致) を確認して再実行 (出版 run はいずれも
  リセット後)。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。

## ファイル

- `prescan52.js` — 主列挙 (adapt52.js が prescan50.js から生成・sha256
  115976a31bdae729d0bae17844edc744edd17336e8b970e16db9c5eb8da0adc2)
- `xcheck52.js`・`compare52.js`・`gapforms52.js`・`singleprobe-run52.js`・
  `analyze52.js`・`always-increment.js`・`determinism52.js`・`finalize52.sh`・
  `runall52.sh` — 検証・解析
- `model.js`・`singleprobe.js`・`prescan50.js` — K2740 kit と verbatim
  (sha256 検証再取得: 56eaf81d…・921fa6d2…・f9ced85a…)
- `famatlas-k25-27.json` — K2728 FAMDEBUT atlas (published kit から
  verbatim 取得・59c916e7…・compare52.js が使用)
- `adapt52.js` — prescan50.js → prescan52.js 変換 (occurrence-count assert・
  min-index 修正注記・full diff レビューの開示)
- `outputs/` — prescan52.json (両窓 MERGE・run-1)・xcheck52.json・
  singleprobe-0010z.json・gapforms52.json・determinism.txt・compare52.txt・
  always-increment.txt・analyze52.txt
- `MANIFEST-sha256.txt`

## 関連

- K item: research/knowledge/items/K2754-s52-prescan.md (本キットの成果)
- claims: 2026-12-21-0010z-s52-prescan-resume-claim.md (CLOSED)・
  2026-12-20-1815z-s52-prescan-claim.md (takeover の上 CLOSED)
- log: research/log/2026-12-21-s52-prescan-0010z.md
