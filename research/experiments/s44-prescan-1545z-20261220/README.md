# s44-prescan (s=44 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子則有限検証)

fast lane s11, 2026-12-20 1820z セッション (1545z claim db020341 の
takeover・from-scratch restart)。k-ladder 第 19 点 (欠損点の解消)。
94 点盤 (k=23)、C(94,5) = 54,891,018 部分集合を両窓の全既約有理 spot
B ≤ 20 (ep− 42 / ep+ 41・計 83 spot・45 億 5637 万評価) で BigInt 完全列挙
(SPOTSLICE/MERGE 分割実行モード・K2730/K2735/K2739/K2740 kit と同一)。

予測は事前登録済み: (a) 1545z claim
(2026-12-20-1545z-s44-prescan-claim.md・db020341 + C(94,5) 算術訂正
コミット・15:45Z 事前登録・実行は本セッション)、(b) K2728 FAMDEBUT
atlas k=23 行 (atom レベル分類・手法完全独立・約 1/1000 コスト・
12:10Z 事前登録)、(c) K2736 (RUNG-WITNESS) 定理からの単原子則 k=23
予測 (ep− G / ep+ F・n=23・+2f46 常達成)。**atlas k=23 行の全項目
(q0count・達成値・MIN-FAMILY・条件付き 14+5 形式の形式名と below 数・
always 580/574・never・pinRank 593/577) が本実験の全数列挙と完全一致**
— k=21 (K2730)・k=22 (K2735)・k=24 (K2739)・k=25 (K2740) に続き
out-of-sample 相互検証 5 点目・**k-ladder (k=8..25) の欠損点が解消**。

## 実行形態 (SPOTSLICE/MERGE・開示)

k=23 は 1 spot あたり約 6.2-6.8 秒 (単独時)。本ホスト (2 core) では
両窓並列実行が約 4 倍に競合するため**窓ごとの逐次実行**を採用した
(run-1: ep− 42 一括 → ep+ 41 一括・run-2 (決定性) 同構成・
runall44.sh)。run-1 の最初の 6+3 spot は並列試行からの追加行を含むが
MERGE の duplicate-spot guard で重複排除 (spot scan は決定的・
全行 byte 検証済み)。詳細は outputs/determinism.txt。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数 (k-ladder 第 19 点)**: ep− = **6162**
   = 4·C(22,3)+2 (42/42 spot)、ep+ = **2** (41/41 spot)。
   1545z claim の訂正どおり (s42 log レジュームの「6338」は算術誤り・
   claim で訂正事前登録済み)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **1053**
   = 2k²−5・形式同定も 1053 形式で**各窓内の全 spot で不変**
   (値→形式全単射・両窓間は 1046 共通 + 7↔7 交換 (結果 12))。
   **4512 形式宇宙 (47 原子・f2..f46, g2..g46, '1')** で
   universeMiss = 0 (欠損点を埋める 13 点目の拡張検証)。
   達成単原子形式は ±2 系のみで各 spot **k = 23 個** (単原子則・後述)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 83 spot で大域最小は
   ちょうど 4 subset・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f42+f46** (= f_{2K}−f_{2K−4}) 42/42 spot
   - ep+ 窓: **+g42−g46** (= g_{2K−4}−g_{2K}) 41/41 spot
   k=6..25 で不変 (20 点・全称化は [CONJECTURED] のまま)。
4. **K2728 FAMDEBUT atlas k=23 行の out-of-sample 検証成立
   (中心価値・5 点目・欠損点解消)**: 条件付き 14+5 形式の形式名・
   below 数 (下表)・always 580/574・never (achieved) 459/474・
   q0count・distinct・MIN-FAMILY・pinRank (ep− 535/19 = 593・
   ep+ 167/6 = 577) が全件一致。atlas の conditionalUniverse 17/5 と
   conditionalAchieved 14/5 の差 3/0 は universe 条件付きだが未達成の
   形式 (compare44.js の独立再計算で全件一致・差分ゼロ)。
5. **ep− below 構造 (条件付き 14・すべて高 t 側・t 単調)**:
   always **580** + conditional **14** + never 459 = 1053。
   (family ラベルは K2719 正規定義 F_j = +g_{2r}+f_{2K−4−2j} に従う:
   famE = f_{2K−8} = f38 系・famE2 = f_{2K−10} = f36 系・
   famE3 = f_{2K−12} = f34 系。1545z claim は正規定義どおり。)
   | 形式 | below/42 | cross bracket | 系 |
   |---|---|---|---|
   | +f44+1 | 41/42 | (28, 28.05) | famD・**同時 +3 トリオ** |
   | +g20+f34 | 41/42 | (28, 28.05) | famE3 ep− デビュー・**同時 +3 トリオ** |
   | +g24+f34 | 41/42 | (28, 28.05) | famE3 ep− デビュー・**同時 +3 トリオ** |
   | +g22+f34 | 38/42 | (28.0556, 28.0588) | famE3 ep− デビュー |
   | +g12+f36 | 36/42 | (28.0625, 28.0667) | famE2 (f36) |
   | −f10+g20 | 35/42 | (28.0667, 28.0714) | famH ep− デビュー |
   | +g32+f36 | 33/42 | (28.0769, 28.0833) | famE2・**同時 +2 ペア** |
   | −f10+g24 | 33/42 | (28.0769, 28.0833) | famH ep− デビュー・**同時 +2 ペア** |
   | +g8+f38 | 32/42 | (28.0833, 28.0909) | famE (f38) |
   | +g36+f38 | 26/42 | (28.125, 28.1333) | famE |
   | −f8+g12 | 24/42 | (28.1429, 28.15) | famG |
   | −f10+g22 | 22/42 | (28.1538, 28.1579) | famH ep− デビュー |
   | −f6+g8 | 17/42 | (28.1875, 28.2) | famF |
   | −f8+g32 | 5/42 | (28.2857, 28.2941) | famG |
   - **rank(t) = 581 + #{条件付き below} 全 42 spot 厳密・t 単調**:
     581×1 → 584×3 → 585×2 → 586×1 → 587×2 → 589×1 → 590×6 →
     591×2 → 592×2 → 593×5 → 594×12 → 595×5 (rank 582/583 は
     同時 +3 の飛び越し)。
   - **窓左端直後の同時 +3**: +f44+1・+g20+f34・+g24+f34 の 3 形式が
     同一 bracket (28, 28.05) で同時 cross (窓左端 cot(π/88) ≈ 27.9994
     直後・3 形式とも左端 spot t=28 でのみ above)。k=24 (K2739) の
     「同時 +2/+3 ジャンプ」・k=25 (K2740) の消滅と並ぶ k=23 の実測で、
     同時 cross の k-ladder 上の出没パターンは k=22 (K2735) →
     k=23 (+3/+2) → k=24 (+2/+3) → k=25 (ゼロ)。
     同時 +2 ペア (+g32+f36, −f10+g24) も (28.0769, 28.0833) で同時。
6. **ep+ below 構造 (条件付き 5・famE3 ep+ デビュー)**:
   always **574** + conditional **5** + never 474 = 1053。
   | 形式 | below/41 | 備考 |
   |---|---|---|
   | +g44+1 | 29/41 | famC (**NONMONO**: 低 t 側 29 spot で below → 高 t 側 12 spot で above の単調減少型) |
   | +g4+f40 | 27/41 | famA g4 (f 系列 f34→f36→f38→f40) |
   | +g26+f34 | 15/41 | **famE3 (f34) ep+ デビュー** |
   | +g18+f34 | 12/41 | **famE3 (f34) ep+ デビュー** |
   | −f10+g24 | 2/41 | famH ep+ (**NONMONO**: 窓左端 2 spot のみ below の谷間) |
   - **famE (f38) ep+ は不在** — atlas k=20..25 行で不在が継続
     (k=25 で 6 窓連続・K2740 の famE ep+ 系列記述のとおり)。
     famE2 (f36) ep+ も不在 (k=22..24 の 3 窓不在の中央点・
     K2740 の famE2 ep+ 復帰系列と整合)。
   - **rank(t) は左端谷間つきの段差構造**:
     577×2 → 576×12 → 577×14 → 578×15 (max 578 = 574 + 3 + 1)。
     −f10+g24 の左端谷間 (NONMONO) が左端 2 spot の rank を +1 し、
     +g44+1 の単調減少 cross (27.889 付近) が中間の段差を作る。
7. **always 系列 (k-ladder 第 19 点)**: ep− 580 / ep+ 574。
   atlas 予測どおりの増分 **+50/+50** (k=22 の 530/524 から・
   K2740 の「k=22→23 の +50/+50 (atlas)」記述の実測確定)。
   以降は k=23→24 +53/+54・k=24→25 +60/+58 (K2739/K2740 実測)。
8. **単原子達成則 (K2736 RUNG-WITNESS の有限検証・19 点目)**:
   全 83 spot で singleAtomAchieved = **23 = k**。
   singleprobe.js (B 制限なし) で両窓端 + pin 6 spot の全リスト検証:
   ep− = {+2g_2r : r=1..22} ∪ {+2f46} (G-pattern)、
   ep+ = {+2g_2r : r=1..21} ∪ {+2f44, +2f46} (F-pattern)・
   **+2f46 常達成** — K2736 定理 (全称) の k=23 予測と完全一致
   (outputs/singleprobe-1820z.json・lawMatch 全 true)。
9. **K2741 (WITNESS-ABOVE) の out-of-sample 検証を k=23 に拡張
   (新規・1805z バッテリーの欠損点解消)**: 1805z セッションの
   ooscheck/pincheck バッテリー (1,419 spot・k=7..25) は k=23 kit が
   未出版のため k=23 を含んでいなかった。ooscheck44.js で本データ
   (83 spot) を検証: **単原子形式の below 違反 0**・
   neverBelowAchieved の単原子形式が K2736 witness リストと
   両窓とも完全一致 (ep− 23 形式 G / ep+ 23 形式 F) —
   K2741 never-below 定理 (全称証明済み) の out-of-sample 予測が
   k=23 でも成立 (累計 1,502 spot・違反 0)。
10. **事前登録予測との突合**: 1545z claim (C(94,5) 訂正版) +
    atlas k=23 行 + K2736 定理予測の全項目が的中 (条件付き 14+5
    形式の形式名・below 数・bracket・famE3 両窓デビュー・famH ep−
    デビュー 3 形式・famF/G ep+ 不在・famA g4・always +50/+50・
    never・pinRank・単原子則・MIN-FAMILY)。外れなし・訂正不要
    (1545z claim は K2719 正規ラベルを使用しており k=25 claim の
    ラベル逆転問題はなかった)。
11. **未達成 gap 形式の完全特定 (gapforms44.js・K2740 結果 10 の
    k=23 点)**: ep− sometimes-below 未達成 3 {+2f44 41/42, +21 32/42,
    +f44+g44 32/42}・never-below 未達成 0 (neverUniverse 459 =
    neverAchieved 459 — never-below 宇宙形式はすべて達成)・
    ep+ never-below 未達成 3 {+21, +f42+g42, +f44+g44}・
    sometimes-below 未達成 0 — k=25 (K2740) のパターン
    {+21, +2f_{2K−2}, +f_{2K−2}+g_{2K−2}} (ep−) /
    {+21, +f_{2K−4}+g_{2K−4}, +f_{2K−2}+g_{2K−2}} (ep+) と形式名まで
    完全一致 (k=24 ep+ の同型 3 形式 (K2739 追記) と合わせ 3 点目)。
    ep+ sometimes-gap は k=23 で 0 (k=24/25 は 1 (+2g_{2K−2}))・
    +2g44 は k=23 ep+ で always-below 未達成 (41/41 spot で pin 未満)。
12. **両窓 achieved 形式集合の 7↔7 交換 (gapforms44.js・新規計測)**:
    達成 1053 形式の集合は各窓内で全 spot 不変・両窓では 1046 形式共通
    + ep− のみ 7 {+2g44, +f42+g42, +g42+g46, −f36+g46, −f40+g44,
    −f42+f46, −f42+g42} と ep+ のみ 7 {+2f44, +f42+f46, +f46+g46,
    +f46−g46, +g42−g46, −f36+f42, −f40+f44} が交換。K2736 単原子則
    メンバ (+2g44 ep− / +2f44 ep+)・各窓の MIN-FAMILY 形式・
    ep+ pin (+f46+g46) を含む。「1053 形式が全 83 spot 不変」は
    計数と窓内集合としては正しいが両窓の集合一致ではない
    (k=21/22/24/25 の交換サイズは未測定・follow-up)。
13. **宇宙レベルの窓左端同時 cross は quadruple**: 未達成 +2f44 が
    +f44+1・+g20+f34・+g24+f34 と同一 bracket (28, 28.05) で同時
    cross (crossT 28.0290・achieved レベルのトリオ + 1)・
    (28.0833, 28.0909) にも {+21 (28.0844), +f44+g44 (28.0840),
    +g8+f38 (28.0871)} の宇宙レベル同時 +3 (achieved レベルでは
    +g8+f38 のみ)。

## 実行方法・検証

- `node prescan44.js` (SPOTSLICE/SPOTJSONL/MERGE/WINDOWS 環境変数・
  K2730/K2735/K2739/K2740 kit README 参照)。prescan44.js は
  prescan50.js (K2740 kit・sha256 検証付き再取得) を k=23 パラメータ
  (K=23・窓 4k−4 = 88 系・box_q0/MIN-FAMILY インデックス・
  predictionMatch の k=23 事前登録予測) に適合した手書き適用
  (5 重ループ列挙本体・universe 構築・MERGE ロジックは byte 等価・
  適合箇所はヘッダ・定数・W テーブル・pred/predictionMatch)。
- 独立実装 `xcheck44.js` (再帰組合列挙 + model.js box5・増分 min/max なし)
  が 4 spot (ep− 535/19・538/19、ep+ 167/6・559/20) で
  distinct・q0count・below・rank・minVal・minCount・minEqFormula
  すべて exact 一致 (totalSubsets = 54,891,018 guard PASS)。
- `compare44.js`: atlas k=23 行の below 分類 (always 4036/4030・
  conditional 17/5・never 459/477・宇宙 4512) を atlas と独立な
  値比較ロジックで再計算し全件一致・差分ゼロを確認
  (famatlas-k23.json は famatlas-k22-24.json (K2728 kit) から抽出)。
- `gapforms44.js`: 未達成 gap 形式 (結果 11) と両窓 achieved 集合の
  7↔7 交換 (結果 12) を BigInt 直接再計算で特定 (窓内 achieved
  不変の検証・prescan observed との交叉チェック込み・allOK true)。
- `ooscheck44.js`: K2741 never-below の k=23 検証 (結果 9)。
- 決定性: 全 83 spot 2 回独立実行で elapsedMs 正規化後 byte 一致
  (outputs/determinism.txt に正規化定義つき sha256 記録)。
- 単原子則: `PK=23 PA=535 PB=19 node singleprobe.js` 等
  (singleprobe-run44.js に 6 spot ドライバ・allOK 判定込み)。

## エピステミック状態

[COMPUTED] (83 spot・k=23 有限)。MIN-FAMILY 全称化・条件付き形式の
family 則の全称化は [CONJECTURED] のまま。単原子達成則の達成側は
K2736 で全称証明済み (本実験は n=k 正確性の有限検証)・never-below 側は
K2741 で全称証明済み (本実験は out-of-sample 有限検証)。
atlas k=23 行の out-of-sample 検証は atlas の k=26..30 予測の信頼性を
高めるが atlas 自体は [COMPUTED]/[CONJECTURED] のまま。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
