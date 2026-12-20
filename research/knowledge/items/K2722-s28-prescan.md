---
id: K2722
title: "有限計算 S28-PRESCAN (s=28 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 62 点盤 (k=15) の C(62,5)=6,471,002 部分集合を両窓全既約有理 spot B<=20 (ep− 40 / ep+ 40・計 80 spot・5 億 1768 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/56),cot(π/57))) = +g2+g30、ep+ (t∈(cot(π/55),cot(π/56))) = +f30+g30 = 2Im(z^30)。q0count = 1458 (ep−・40/40) = 4·C(14,3)+2 / 2 (ep+・40/40) は窓内定数で k-ladder 第 11 点を全窓で確定。達成 distinct 値 = 445 = 2k²−5・445 形式が全 80 spot 不変 (K2701 1984 形式宇宙 (31 原子) で universeMiss 0・5 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 80 spot で大域最小はちょうど 4 subset・ep− = −f26+f30 = f_{2K}−f_{2K−4}・ep+ = +g26−g30 = g_{2K−4}−g_{2K}・形式一意 (k=6..15 で不変)。**S26-PRESCAN claim Notes (出版時番号 K2719・item は現 K2721) 予測は的中** (q0count 1458/2・達成値 445・MIN-FAMILY・+f28+1 高 t 側 31/40・+g28+1 低 t 側 16/40 (系列 1→7→5→15→16)・rank 非単調の再発)。ただし S26 claim Notes の C(62,5) = 6,284,720 は**算術スリップ** (正しく 6,471,002・本 item で開示)。**新発見 4 件**: (1) **famE (f22 系) は ep+ を完全退避** (ep+ 条件付き 0・全構成員 never・ep+ フェーズは k=13..14 の僅か 2 点) し ep− で 5 メンバー {g10 37/40, g18 36/40, g12 16/40, g16 16/40, g14 15/40} に拡大。(2) **同一形式 −f6+g18 が両窓で条件付き (初観測)**: ep− 高 t 側 28/40 (cross ∈ (17.8889,17.8947)) と ep+ 低 t 側 7/40 (t ∈ [17.5,17.55])・below 向きは逆。famF の ep+ 初参入でもある。(3) famF ep− 構成員交代 {g12,g14} (k=14) → {g10 32/40, g18 28/40} (k=15)。(4) **ep+ rank の多段非単調 (初観測)**: rank 系列 231,232×6,231×9,230×24・2 つの dip (17.55 で −f6+g18 脱退・17.6154 で +g28+1 脱退・低 t 側 2 形式 + 高 t 側 1 形式の重なり機構・k=13/14 の単段から進化)。ep− 条件付きは **10** (系列 1/1/4/7/4/4/7/10・新最大・すべて高 t 単調)・rank(t) = 233 + #{条件付き below} (233..243) 全 spot 厳密 (t 単調)。famA コア {g6, g_{2K−8}=g22} 存続 k=8..15 で **8/8**・famA g4 ep+ 39/40 不変 (cross は窓下端直上に維持)・g2 ep+ 参入なし。famB は 2 点連続で条件付きゼロ。always 第 11 点: ep− 232・ep+ 228。独立実装 xcheck 4 spot exact 一致・決定性 2 回 stripped byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s28-special
- rational-spot
- prescan
- conditional-forms
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g30、ep+ = +f30+g30 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 80 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=15 では 31 原子・1984 形式で universeMiss 0 (5 億 1768 万評価)・5 点目の拡張検証
- type: extends
  target: K2721
  note: S26-PRESCAN の直接継続 (k-ladder 表の k=15 行)。S26-PRESCAN claim Notes の事前登録予測と突合 (的中・ただし C(62,5) 記載値は算術スリップとして開示)。S26-PRESCAN item は出版時 K2719 だったが、K2719 重複解消 (COND-MIGRATION が 0930z により K2718→K2719 に再採番済み) で本コミットで K2721 に再採番
- type: extends
  target: K2719
  note: COND-MIGRATION (0930z セッションにより K2718 から K2719 に再採番済み・commit 95d4266d) の family 枠組みで k=15 の条件付き 10+3 形式を分類。famA コア法則は 8/8 で存続
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=15 全窓確定。k=6..15 で不変
- type: extends
  target: K2710
  note: k-ladder 表の k=15 延長。ep− 条件付き +f_s+1 の出現 12/12
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 1458 定数としての確認 (4·C(14,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=15)
artifacts:
- path: research/experiments/s28-prescan-0830z-20261220/prescan28.js
  role: verification-script
  note: 62 点 C(62,5) 完全列挙・below 分類・1984 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + famE ep+ 退避 probe・famF 両窓 probe (全 spot モードで 80 spot)
- path: research/experiments/s28-prescan-0830z-20261220/xcheck28.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み)
- path: research/experiments/s28-prescan-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s28-prescan-0830z-20261220/outputs/prescan28.json
  role: verification-output
  note: allOK true・80 spot 全録・決定性 2 回 stripped byte 一致。pretty 形で出版
- path: research/experiments/s28-prescan-0830z-20261220/outputs/xcheck28.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s28-prescan-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く・stripped sha256 両 run 同一) + C(62,5) 算術スリップ開示
- path: research/experiments/s28-prescan-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s28-prescan-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-0830z-s28-prescan-claim.md
  role: claim
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 有限計算 S28-PRESCAN (s=28 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 28 (k = 15)。盤面 model_points(15,A,B) の 62 点、
C(62,5) = 6,471,002 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 40 / ep+ 40・計 80 spot・517,680,160 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 窓: ep− t ∈ (cot(π/56), cot(π/57))、ep+ t ∈ (cot(π/55), cot(π/56))。
  spot は B ≤ 20 の既約有理 t = A/B を昇順に全列挙 (NSPOTS=999 で
  80 spot 全数)。
- box_q0 pin (K2685 QG): ep− = +g2+g30、ep+ = +f30+g30 = 2Im(z^30)。
- 形式宇宙: 31 原子 (f2..f30, g2..g30, '1')・1984 形式で達成値を同定
  (universeMiss 0・全 80 spot)。

## 結果

1. **q0count 窓内定数 (k-ladder 第 11 点)**: ep− = **1458**
   = 4·C(14,3)+2 (40/40 spot)、ep+ = **2** (40/40 spot)。
2. **達成値不変**: 各 spot の達成 distinct 値 = **445** = 2k²−5・
   445 形式 (値→形式全単射) が全 80 spot 不変。1984 形式宇宙で
   universeMiss 0 (k=11..14 に続き 5 点目の拡張検証)。
   達成単原子形式は ±2 系のみで 15 個。
3. **MIN-FAMILY 全窓検証 (K2714 R2)**: 全 80 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   ep− = **−f26+f30** (f_{2K}−f_{2K−4}) 40/40・
   ep+ = **+g26−g30** (g_{2K−4}−g_{2K}) 40/40。
   k=6..15 で不変 (10 点・全称化は [CONJECTURED])。
4. **ep− below 構造 (条件付き 10 = 新最大)**:
   always **232** + conditional **10** + never 203 = 445。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/40 | cross bracket | 系 |
   |---|---|---|---|
   | +g10+f22 | 37/40 | (17.8235, 17.8333) | famE |
   | +g18+f22 | 36/40 | (17.8333, 17.8421) | famE |
   | −f6+g10 (新規) | 32/40 | (17.8571, 17.8667) | famF |
   | +f28+1 | 31/40 | (17.8667, 17.8750) | famD (系列 24/29/30/26/33/31/33/31) |
   | −f6+g18 (**両窓**) | 28/40 | (17.8889, 17.8947) | famF |
   | +g12+f22 | 16/40 | (17.95, 18.00) | famE |
   | +g16+f22 | 16/40 | (17.95, 18.00) | famE |
   | +g14+f22 | 15/40 | (18.00, 18.05) | famE |
   | +g6+f24 | 15/40 | (18.00, 18.05) | famA コア |
   | +g22+f24 | 7/40 | (18.0769, 18.0833) | famA コア (g22 = g_{2K−8}) |
   ep− 条件付き数系列 1/1/4/7/4/4/7/**10** (k=8..15)。
   **famE (f22 系) は ep+ を完全退避** (ep+ 条件付き 0・全構成員
   never・ep+ フェーズは k=13..14 の僅か 2 点) し、ep− で
   5 メンバー {g10 37/40, g18 36/40, g12 16/40, g16 16/40, g14 15/40}
   に拡大 (k=14 の {g12, g14} から g10/g18 新規参入)。
   **famF ep− 構成員交代**: {g12, g14} (k=14) → {g10 32/40,
   g18 28/40} (k=15)。famA コア {g6, g_{2K−8}} の条件付き存続は
   k=8..15 で **8/8**。rank(t) = 233 + #{条件付き below}
   (233..243) が全 40 spot で厳密成立 (t 単調・238→240→242 の
   2 段飛びは隣接 spot 間で 2 形式が同時交差)。
5. **ep+ below 構造 (同一形式両窓条件付き・初観測)**:
   always **228** + conditional 3 + never 214 = 445。条件付き:
   - **+g4+f24** (famA g4・高 t 側): 39/40・非 below は最低 t spot
     35/2 (t = 17.5・窓下端 17.4880 の直上) のみ・
     cross ∈ (17.5, 17.5263)。k=14 と同値 39/40 (cross は窓の
     上限側へ移動)。g2 の ep+ 参入はなし (always のまま)。
   - **+g28+1** (= +g_{2K−2}+1・低 t 側): 16/40・below は最低 t 側
     16 spot (t ∈ [17.5, 17.6154])。below 数系列 1 (k=11) → 7 →
     5 → 15 → **16** (k=15)。
   - **−f6+g18** (famF・低 t 側): 7/40・below は最低 t 側 7 spot
     (t ∈ [17.5, 17.55])。**同一形式 −f6+g18 が ep− (高 t 側
     28/40) と ep+ (低 t 側 7/40) の両窓で条件付きになる初観測**
     (below 向きは逆)。famF の ep+ 初参入 (S26 claim Notes の
     未解決問題「famF の ep+ 参入の有無」の解決)。
   **rank(t) = 229 + #{条件付き below} は全 40 spot で厳密成立
   (rank 230..232) するが t 非単調・2 つの dip (初観測の多段)**:
   231@最低 t (+g28+1, −f6+g18 below・+g4 above) → 232@低 t 側
   (3 形式 below) → 231 (+g28+1, +g4) → 230@高 t (+g4 のみ)。
   dip は 17.55 (−f6+g18 脱退) と 17.6154 (+g28+1 脱退)。
   k=13/14 の単段非単調から、低 t 側 2 形式 + 高 t 側 1 形式の
   重なりによる多段へ進化。
6. **always 系列 (k-ladder 第 11 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/**232**・
   ep+ 11/22/37/52/70/90/113/140/168/196/**228**。多項式則なし
   (第 11 差分は ep− +30・ep+ +32)。
7. **事前登録予測との突合 (S26-PRESCAN claim Notes・出版時番号 K2719)**:
   - 的中: q0count(ep−) 1458・q0count(ep+) 2・達成値 445・
     MIN-FAMILY g26−g30 / f30−f26 (minCount 4)・+f28+1 高 t 側
     (31/40)・+g28+1 低 t 側 (16/40)・rank 非単調の再発。
   - 未解決問題の解決: famE は ep+ 完全退避・ep− 拡大 (k=14
     ep− {g12, g14} は残留し g10/g18 追加)。famF の ep+ 参入は
     あり (−f6+g18・同一形式両窓条件付きという新形)。famA g4
     ep+ below 数は 39/40 不変・g2 の ep+ 参入はなし。
   - **算術スリップ開示**: S26-PRESCAN claim Notes は C(62,5) =
     6,284,720 と記載したが正しくは **6,471,002**
     (62·61·60·59·58/120)。列挙自体は総数記載に依存せず
     正しい subset ストリームで実行済み (K2716 の 337 スリップと
     同じ慣例で開示)。

## 実行方法・検証

kit README (research/experiments/s28-prescan-0830z-20261220/) 参照。
独立実装 xcheck28.js (再帰組合列挙 + model.js box5・増分 min/max なし) が
4 spot (ep− 107/6・125/7、ep+ 35/2・53/3) で distinct・q0count・below・
rank・minVal・minCount・minEqFormula すべて exact 一致。
決定性 2 回実行 (NSPOTS=999) elapsedMs 除き byte 一致 (stripped sha256
両 run 同一 964d3405…)。kit script は公開済み s26-prescan kit からの
k=15 パラメータ編集版 (編集箇所は kit README に開示)。

## エピステミック状態

[COMPUTED] (80 spot・k=15 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。同一形式両窓条件付き (−f6+g18) は k=15 の 1 点観測で
機構は未解明 (K2713 辞書での解析的導入が次課題)。11×11 空盤 UNKNOWN
(不変)。verdicts 不消費。check.py/build.py 未実施 (repo checkout なし・
慣例開示)。
