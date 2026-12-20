# s26-prescan (s=26 両窓の q0 rank prescan + MIN-FAMILY 全窓検証)

fast lane s11, 2026-12-20 0830z task 11。K2717 (S24-PRESCAN) の直接継続。
58 点盤 (k=14)、C(58,5) = 4,582,116 部分集合を両窓の全既約有理 spot
B ≤ 20 (ep− 44 / ep+ 40・計 84 spot・3 億 8488 万評価) で BigInt 完全列挙。
予測は K2717 claim Notes と K2718 item (COND-MIGRATION) に実行前に事前登録済み。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数**: ep− = **1146** = 4·C(13,3)+2 (44/44 spot)、
   ep+ = **2** (40/40 spot)。k-ladder 第 10 点を全窓で確定。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **387** = 2k²−5、
   形式同定も 387 形式、全 84 spot で不変 (値→形式全単射・値重複 0)。
   K2701 系の k=14 実証: **1740 形式宇宙 (29 原子)** で universeMiss = 0
   (k=11 (1104)・k=12 (1300)・k=13 (1512) に続き 4 点目の拡張検証)。
   達成単原子形式は ±2 系のみで各 k = 14 個。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 84 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f24+f28** (= f_{2K}−f_{2K−4}) 44/44 spot
   - ep+ 窓: **+g24−g28** (= g_{2K−4}−g_{2K}) 40/40 spot
   事前登録どおり。k=6..14 で MIN-FAMILY 不変 (全称化は [CONJECTURED])。
4. **ep− below 構造 (定常署名 4 の崩壊・7 条件付き)**:
   always-below **202** + conditional **7** + never 178 = 387。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/44 | cross bracket | 系 |
   |---|---|---|---|
   | +g12+f20 | 38/44 | (16.5625, 16.5714) | famE (f20 = f_{2K−8}) |
   | +g14+f20 | 38/44 | (16.5625, 16.5714) | famE |
   | **+f26+1** (= +f_s+1・事前登録) | 33/44 | (16.6, 16.6111) | famD |
   | **−f6+g12** (新規) | 32/44 | (16.6111, 16.6154) | **famF (−f6+gX) 初出現** |
   | −f6+g14 (新規) | 31/44 | (16.6154, 16.625) | famF |
   | +g6+f22 | 21/44 | (16.6923, 16.7) | famA コア |
   | +g20+f22 | 13/44 | (16.75, 16.7647) | famA コア (g20 = g_{2K−8}) |
   K2718 の予測「ep− 条件付きちょうど 4 {+f26+1, +g6+f22, +g20+f22,
   −f4+g6}」は **3/4 的中・全体としては MISS** (7 に増加・−f4+g6 は
   両窓 never に退出 = famB 通過完了)。famA コア {g6, g_{2K−8}} の
   条件付き存続は k=8..14 で **7/7**。famE は k=13 の ep+ 初出から
   1 点で ep− に到達 (famA の 3 点より高速)。famF (−f6+gX) は
   k=11..13 で全構成員 always から、**ep+ フェーズなしで直接 ep− に
   初出現** ({g12, g14})。
   rank(t) = 203 + #{条件付き below} (203..210) が全 44 spot で厳密成立
   (t 単調)。
5. **ep+ below 構造 (famA の ep+ 再出現)**:
   always-below **196** + conditional 4 + never 187 = 387。条件付き:
   - **+g4+f22** (famA g4・高 t 側): 39/40・非 below は最低 t spot
     227/14 (t = 16.2143・窓下端 16.2133 の直上) のみ・
     cross ∈ (16.2143, 16.2222)。famA の ep+ 条件付きは
     k=8 {g6,g8} → k=9 {g6,g8,g10} → k=10 {g6,g12} → k=11..13 なし →
     **k=14 {g4}** と、低 index メンバーが最後に窓へ入る形で再出現。
     K2718 予測「famA ep+ 全構成員 never」は MISS。
   - **+g16+f20** (famE・高 t 側): 16/40・cross ∈ (16.3889, 16.4)
   - **+g10+f20** (famE・高 t 側): 12/40・cross ∈ (16.4211, 16.4286)
     (k=13 ep+ では 32/36・30/36 だった g10/g12 のうち g12 は ep− へ
     移動し g10 は below 数を急減、g16 が新規参入)
   - **+g26+1** (= +g_{2K−2}+1・低 t 側): 15/40・below は最低 t 側
     15 spot (t ∈ [16.2143, 16.3158])・mono false (低 t 側 below の
     ため flag は false)。below 数系列 1 (k=11) → 7 (k=12) →
     5 (k=13) → **15 (k=14)**。
   **rank(t) = 197 + #{条件付き below} は全 40 spot で厳密成立するが
   t 非単調** (198@最低 → 199 → 198@16.3333 → 199 → 200@高 t・
   dip は 16.3158→16.3333 で 199→198)。rank 非単調は k=13 に続き
   **2 回目** (famC 低 t 側と famE 高 t 側の重なり機構・K2717 予測的中)。
6. **always 系列 (k-ladder 第 10 点)**:
   ep− 15/26/40/57/77/96/116/143/173/**202**・
   ep+ 11/22/37/52/70/90/113/140/168/**196** (多項式則なし・第 10 差分
   は ep− +29・ep+ +28)。
7. **事前登録予測との突合**:
   - K2717 claim Notes (8 予測): q0count(ep−) 1146・q0count(ep+) 2・
     達成値 387・MIN-FAMILY (g24−g28 / f28−f24・minCount 4)・
     +f26+1 (高 t 側)・+g26+1 (ep+ 低 t 側)・g_{2r}+f20 系 ep+ 非空・
     rank 非単調の再発 = **8/8 的中**。
   - K2718 item (6 予測): partition 387 両窓 ✓・famE ep+ 非空 ✓・
     famC ep+ 低 t ✓・famD ep− 高 t ✓・「ep− 条件付きちょうど 4」✗
     (7)・「famA/famB ep+ 全 never」✗ (famA g4 が ep+ 条件付き・
     famB は全 never で半分的中) = **4/6 的中・2 MISS はいずれも
     構造的発見** (定常署名の崩壊と famA の低 index 再参入)。

## 実行方法

```sh
NSPOTS=999 node prescan26.js   # 全 84 spot (allOK true)
node xcheck26.js               # 独立実装 4 spot 再計算
```

## 検証

- 独立実装 xcheck26.js (再帰組合列挙 + model.js box5・増分 min/max なし):
  ep− 50/3・67/4、ep+ 33/2・49/3 の 4 spot で distinct・q0count・
  below・rank・minVal・minCount・minEqFormula すべて exact 一致。
- 決定性: 2 回実行 (NSPOTS=999)、ms フィールド除き byte 一致
  (outputs/determinism.txt・stripped sha256 両 run 同一)。
- kit script は公開済み s24-prescan kit からの k=14 パラメータ編集版
  (編集箇所: 窓 (π/52, π/53 / π/51, π/52)・原子 index (f28=26, g28=27,
  '1'=28)・宇宙サイズ 1740・C(58,5)・予測値 (K2717 Notes + K2718 の
  epMinusCondSignature・epPlusFamE probe 追加)・xcheck spot)。

## ファイル

- `prescan26.js` (本体・1740 形式宇宙での同定込み)
- `xcheck26.js` (独立実装)
- `model.js` (既存 kit と verbatim・同一 sha256 56eaf81d…)
- `outputs/prescan26.json` (pretty 形で出版)
- `outputs/xcheck26.json`・`outputs/determinism.txt`
- `MANIFEST-sha256.txt`
