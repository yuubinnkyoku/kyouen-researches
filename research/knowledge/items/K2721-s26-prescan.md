---
id: K2721
title: "有限計算 S26-PRESCAN (s=26 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 58 点盤 (k=14) の C(58,5)=4,582,116 部分集合を両窓全既約有理 spot B<=20 (ep− 44 / ep+ 40・計 84 spot・3 億 8488 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/52),cot(π/53))) = +g2+g28、ep+ (t∈(cot(π/51),cot(π/52))) = +f28+g28 = 2Im(z^28)。q0count = 1146 (ep−・44/44) = 4·C(13,3)+2 / 2 (ep+・40/40) は窓内定数で k-ladder 第 10 点を全窓で確定。達成 distinct 値 = 387 = 2k²−5・387 形式が全 84 spot 不変 (K2701 1740 形式宇宙 (29 原子) で universeMiss 0・4 点目の拡張検証)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 84 spot で大域最小はちょうど 4 subset・ep− = −f24+f28 = f_{2K}−f_{2K−4}・ep+ = +g24−g28 = g_{2K−4}−g_{2K}・形式一意 (k=6..14 で不変)。**K2717 claim Notes 予測 8/8 的中** (q0count 1146/2・達成値 387・MIN-FAMILY・+f26+1 高 t 側・+g26+1 低 t 側・g_{2r}+f20 系 ep+ 非空・rank 非単調の再発)。**K2718 予測 4/6 的中・2 MISS は構造的発見**: (1) ep− 条件付きは定常署名 4 でなく **7** に増加 (famE {+g12+f20 38/44, +g14+f20 38/44} の ep− 到達 + **famF = −f6+gX の初出現** {−f6+g12 32/44, −f6+g14 31/44} (k=11..13 では全構成員 always・**ep+ フェーズなしで直接 ep− に参入**)・−f4+g6 は両窓 never に退出 = famB 通過完了)。(2) **famA g4 の ep+ 再参入** (+g4+f22 39/40・非 below は最低 t spot 227/14 のみ・cross ∈ (16.2143, 16.2222) は窓下端直上・famA ep+ 条件付き系列 k=8 {g6,g8} → k=9 {g6,g8,g10} → k=10 {g6,g12} → k=11..13 なし → k=14 {g4} と低 index が最後に入る)。famA コア {g6, g_{2K−8}=g20} の条件付き存続は **k=8..14 で 7/7**。famE は k=13 ep+ 初出から 1 点で ep− 到達 (famA の 3 点より高速)・ep+ では {g10 12/40 (k=13 32/36 から急減), g16 16/40 (新規)} と構成員交代。famC (+g26+1) ep+ 低 t 側 15/40 (below 数系列 1→7→5→15)・famD (+f26+1) ep− 高 t 側 33/44 (系列 24/29/30/26/33/31/33)。ep−: always 202 + conditional 7 (すべて高 t 単調) + never 178 = 387・rank(t) = 203 + #{条件付き below} (203..210) が全 spot 厳密 (t 単調)。ep+: always 196 + conditional 4 + never 187・rank(t) = 197 + #{条件付き below} (198..200) は厳密成立するが **t 非単調 (2 回目・dip 16.3158→16.3333 で 199→198・famC 低 t 側と famE 高 t 側の重なり機構)**。always 系列 第 10 点: ep− …/173/202・ep+ …/168/196 (多項式則なし)。独立実装 xcheck 4 spot exact 一致・決定性 2 回 stripped byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s26-special
- rational-spot
- prescan
- conditional-forms
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g28、ep+ = +f28+g28 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 84 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=14 では 29 原子・1740 形式で universeMiss 0 (3 億 8488 万評価)・4 点目の拡張検証
- type: extends
  target: K2717
  note: S24-PRESCAN の直接継続 (k-ladder 表の k=14 行)。K2717 claim Notes の事前登録予測 8 項目と突合 (8/8 的中)
- type: extends
  target: K2718
  note: COND-MIGRATION の k=14 予測 6 項目と突合 (4/6 的中・2 MISS は famF 初出現と famA g4 ep+ 再参入という構造的発見)。famA コア法則は 7/7 で存続
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=14 全窓確定。k=6..14 で不変
- type: extends
  target: K2710
  note: k-ladder 表の k=14 延長。ep− 条件付き +f_s+1 の出現 11/11
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 1146 定数としての確認 (4·C(13,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=14)
artifacts:
- path: research/experiments/s26-prescan-0830z-20261220/prescan26.js
  role: verification-script
  note: 58 点 C(58,5) 完全列挙・below 分類・1740 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 + K2718 移動予測 probe (epMinusCondSignature・epPlusFamE) (全 spot モードで 84 spot)
- path: research/experiments/s26-prescan-0830z-20261220/xcheck26.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み)
- path: research/experiments/s26-prescan-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s26-prescan-0830z-20261220/outputs/prescan26.json
  role: verification-output
  note: allOK true・84 spot 全録・決定性 2 回 stripped byte 一致。pretty 形で出版
- path: research/experiments/s26-prescan-0830z-20261220/outputs/xcheck26.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s26-prescan-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く・stripped sha256 両 run 同一)
- path: research/experiments/s26-prescan-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s26-prescan-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-0830z-s26-prescan-claim.md
  role: claim
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 有限計算 S26-PRESCAN (s=26 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 26 (k = 14)。盤面 model_points(14,A,B) の 58 点、
C(58,5) = 4,582,116 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 44 / ep+ 40・計 84 spot・384,881,744 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 原子 (K2701): f_{2r} = N^{14−r}(Im−Re)(z^{2r})、g_{2r} = N^{14−r}(Im+Re)(z^{2r})
  (r = 1..14)、1 = N^{14} の 29 原子。形式宇宙は support≤2・係数 {±1,±2} の
  1740 形式 (単原子 116 + 2 原子 1624)。
- 窓 (ep = 26φ−π/2 の符号):
  - ep−: φ ∈ (π/53, π/52)、t ∈ (cot(π/52), cot(π/53)) =
    (16.5319717…, 16.8506610…)
  - ep+: φ ∈ (π/52, π/51)、t ∈ (cot(π/51), cot(π/52)) =
    (16.2132662…, 16.5319717…)
- box_q0 (K2685 定理 QG の pin、全偶数 s で [PROVED]):
  ep− = **+g2+g28**、ep+ = **+f28+g28** = 2·Im((A+Bi)^28)。

## 結果

1. **box_q0 達成**: 両窓全 84 spot で達成され、
   **q0count = 1146 (ep−) / 2 (ep+) は窓内定数**。
   k-ladder 第 10 点を全窓で確定。1146 = 4·C(13,3)+2。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値は **387** = 2k²−5、
   形式同定も 387 形式、全 84 spot で不変。値重複 0・値→形式全単射。
   universeMiss = 0 (1740 形式宇宙・k=11 (1104)・k=12 (1300)・k=13 (1512)
   に続き 4 点目の拡張検証)。達成単原子形式は ±2 系のみで各 k = 14 個。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 84 spot で大域最小 box は
   **ちょうど 4 subset**・2 原子差公式が BigInt 厳密一致・形式一意:
   - ep− 窓: **−f24+f28** = f_{2K}−f_{2K−4} (44/44 spot)
   - ep+ 窓: **+g24−g28** = g_{2K−4}−g_{2K} (40/40 spot)
   k=6..14 で MIN-FAMILY 不変 (全称化は引き続き [CONJECTURED])。
4. **ep− below 構造 (K2718 定常署名 4 の崩壊・7 条件付き)**:
   always-below 202 + conditional 7 + never 178 = 387。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/44 | cross bracket | 系 |
   |---|---|---|---|
   | +g12+f20 | 38/44 | (16.5625, 16.5714) | famE (f20 = f_{2K−8}) |
   | +g14+f20 | 38/44 | (16.5625, 16.5714) | famE |
   | **+f26+1** (= +f_s+1) | 33/44 | (16.6, 16.6111) | famD (系列 24/29/30/26/33/31/33・s=8..26 で 11/11) |
   | **−f6+g12** | 32/44 | (16.6111, 16.6154) | **famF (−f6+gX) 初出現** |
   | −f6+g14 | 31/44 | (16.6154, 16.625) | famF |
   | +g6+f22 | 21/44 | (16.6923, 16.7) | famA コア |
   | +g20+f22 | 13/44 | (16.75, 16.7647) | famA コア (g20 = g_{2K−8}) |
   rank(t) = 203 + #{条件付き below at t} が全 44 spot で厳密成立
   (rank 203..210・t 単調)。
   - K2718 予測「ちょうど 4 {+f26+1, +g6+f22, +g20+f22, −f4+g6}」は
     **MISS**: 4 のうち 3 は存在するが −f4+g6 は両窓 never に退出
     (famB −f4+g6 の通過完了: ep+ k=10 → ep− k=11..13 → never k=14・
     famB の条件付きは k=14 で両窓ゼロ)、famE 2 形式と famF 2 形式が
     新規参入して 7 になった。
   - famA コア {g6, g_{2K−8}} の条件付き存続は **k=8..14 で 7/7**
     (K2718 コア法則の更なる確認点)。
   - famE は k=13 の ep+ 初出からわずか 1 点で ep− に到達
     (famA は ep+ (k=8) → ep− (k=11) に 3 点を要した)。
   - **famF (−f6+gX) の初出現**: k=11..13 では全構成員 always
     (g6..g_{2K})・g2/g4 は notAchieved。k=14 で {g12, g14} が
     ep− 条件付きとして初出現し、ep+ では never。**ep+ フェーズを
     経ずに直接 ep− に参入した初めての family** (famA/famB/famE は
     いずれも ep+ から参入した)。
5. **ep+ below 構造 (famA の ep+ 再参入)**:
   always-below 196 + conditional 4 + never 187 = 387。条件付き:
   - **+g4+f22** (famA g4・高 t 側): 39/40 below・非 below は最低 t spot
     227/14 (t = 16.2143・窓下端 16.2133 の直上) のみ・
     cross ∈ (16.2143, 16.2222)。famA の ep+ 条件付き系列は
     k=8 {g6,g8} → k=9 {g6,g8,g10} → k=10 {g6,g12} → k=11..13 なし →
     **k=14 {g4}**。低 index メンバー (g4) が最後に入る形での再参入で、
     K2718 予測「famA ep+ 全構成員 never」は **MISS**。
   - **+g16+f20** (famE・高 t 側・新規): 16/40・cross ∈ (16.3889, 16.4)
   - **+g10+f20** (famE・高 t 側): 12/40・cross ∈ (16.4211, 16.4286)
     (k=13 ep+ {g10 32/36, g12 30/36} から g12 は ep− へ移動・
     g10 は below 数を急減 (32→12)・g16 が新規参入)
   - **+g26+1** (= +g_{2K−2}+1・低 t 側): 15/40 below・below は最低 t 側
     15 spot (t ∈ [16.2143, 16.3158])・mono false (低 t 側 below のため
     flag は false・below 集合は窓下端から連続)。below 数系列は
     1 (k=11) → 7 (k=12) → 5 (k=13) → **15 (k=14)**。
   **rank(t) = 197 + #{条件付き below at t} は全 40 spot で厳密成立
   (rank 198..200) するが t 非単調**: 198@最低 spot → 199@(+g4,+g26+1
   below) → **198@16.3333 (+g26+1 が above に転じ +g4 のみ)** →
   199 → 200@高 t (famE 2 形式が below に加算)。
   dip は 16.3158→16.3333 で 199→198。**rank 非単調は k=13 に続き
   2 回目** (famC 低 t 側条件付きと famE 高 t 側条件付きの重なり機構・
   K2717 予測「rank 非単調の再発」的中)。
6. **always 系列 (k-ladder 第 10 点)**:
   ep− 15/26/40/57/77/96/116/143/173/**202**・
   ep+ 11/22/37/52/70/90/113/140/168/**196**。多項式則なし
   (第 10 差分は ep− +29・ep+ +28)。
7. **事前登録予測との突合**:
   - **K2717 claim Notes (8 予測): 8/8 的中**
     (q0count(ep−) 1146・q0count(ep+) 2・達成値 387・MIN-FAMILY
     g24−g28 / f28−f24 minCount 4・+f26+1 高 t 側・+g26+1 ep+ 低 t 側・
     g_{2r}+f20 系 ep+ 非空・rank 非単調の再発)。
   - **K2718 item (6 予測): 4/6 的中・2 MISS**
     (的中: partition 387 両窓・famE ep+ 非空・famC ep+ 低 t 側・
     famD ep− 高 t 側。MISS: 「ep− 条件付きちょうど 4」→ 7・
     「famA/famB ep+ 全 never」→ famA g4 が ep+ 条件付き
     (famB は全 never で半分的中)。**両 MISS はいずれも構造的発見**:
     定常署名の崩壊 (famE ep− 到達 + famF 初出現) と famA 低 index
     メンバーの ep+ 再参入。K2718 の family ladder 予想の「参入は
     ep+ から」という想定は famF で初めて破れ、ladder の単純形は
     k=14 で不支持。famA コア法則・famC/famD の不変構造・partition 則
     は存続)。

## 実行方法・検証

kit README (research/experiments/s26-prescan-0830z-20261220/) 参照。
独立実装 xcheck26.js (再帰組合列挙 + model.js box5・増分 min/max なし) が
4 spot (ep− 50/3・67/4、ep+ 33/2・49/3) で distinct・q0count・below・
rank・minVal・minCount・minEqFormula すべて exact 一致。
決定性 2 回実行 (NSPOTS=999) elapsedMs 除き byte 一致 (stripped sha256
両 run 同一 9d4d380c…)。kit script は公開済み s24-prescan kit からの
k=14 パラメータ編集版 (編集箇所は kit README に開示)。

## エピステミック状態

[COMPUTED] (84 spot・k=14 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。K2718 family ladder 予想は k=14 の famF 直接 ep− 参入に
より単純形が不支持 (修正版は次課題)。11×11 空盤 UNKNOWN (不変)。
verdicts 不消費。check.py/build.py 未実施 (repo checkout なし・慣例開示)。
