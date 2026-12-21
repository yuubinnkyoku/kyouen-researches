# s36-prescan (s=36 両窓の q0 rank prescan + MIN-FAMILY 全窓検証)

fast lane s11, 2026-12-20 1130z task 2。K2725 (S34-PRESCAN) の直接継続。
78 点盤 (k=19)、C(78,5) = 21,111,090 部分集合を両窓の全既約有理 spot
B ≤ 20 (ep− 39 / ep+ 42・計 81 spot・17 億 0999 万評価) で BigInt 完全列挙。
予測は K2725 claim Notes (research/claims/2026-12-20-1130z-s36-prescan-claim.md)
に実行前に事前登録済み (核心的全的中・新規構造 3 件は下記開示)。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数 (k-ladder 第 15 点)**: ep− = **3266**
   = 4·C(18,3)+2 (39/39 spot)、ep+ = **2** (42/42 spot)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **717** = 2k²−5、
   形式同定も 717 形式、全 81 spot で不変 (値→形式全単射・値重複 0)。
   **3120 形式宇宙 (39 原子)** で universeMiss = 0 (k=11..18 に続き
   9 点目の拡張検証)。達成単原子形式は ±2 系のみで各 k = 19 個
   (singleAtomAchieved ep− 741 = 39×19・ep+ 798 = 42×19)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 81 spot で大域最小は
   ちょうど 4 subset・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f34+f38** (= f_{2K}−f_{2K−4}) 39/39 spot
   - ep+ 窓: **+g34−g38** (= g_{2K−4}−g_{2K}) 42/42 spot
   事前登録どおり。k=6..19 で MIN-FAMILY 不変 (14 点・全称化は
   [CONJECTURED])。
4. **ep− below 構造 (条件付き 8・famG デビュー・famE2 窓移動)**:
   always-below **392** + conditional **8** + never 317 = 717。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/39 | cross bracket | 系 |
   |---|---|---|---|
   | +f36+1 (= +f_s+1・事前登録) | 29/39 | (22.95, 23.0) | famD (系列 24/29/30/26/33/31/33/31/33/34/39/29) |
   | +g16+f28 | 28/39 | (23.0, 23.05) | famE2 (f28 = f_{2K−10})・窓移動 (k=18 ep+ → k=19 ep−) |
   | +g18+f28 | 28/39 | (23.0, 23.05) | famE2・窓移動 |
   | +g20+f28 | 28/39 | (23.0, 23.05) | famE2・窓移動 |
   | −f8+g16 | 11/39 | (23.1429, 23.15) | **famG (−f8+gX) デビュー (新規)** |
   | +g10+f30 | 4/39 | (23.1875, 23.2) | famE (f30 = f_{2K−8})・g10 12/12 存続 |
   | +g6+f32 | 4/39 | (23.1875, 23.2) | famA g6 (12/12 存続) |
   | −f8+g20 | 4/39 | (23.1875, 23.2) | **famG (新規・第 2 メンバー)** |
   - **famG (−f_{2j} ラダー第 3 段) の k=19 デビュー**: −f4 (famB)
     k=10..13 → −f6 (famF) k=14..16 → **−f8 (famG) k=19**。K2724
     Notes 推奨 (b) の「famG は k=18..20 でデビュー予測」が的中
     (k=18 は非デビュー・k=19 で 2 メンバー同時デビュー)。
   - **famE2 の両窓展開 (新規)**: k=18 で ep+ に 4 メンバー同時
     デビューした固定 index g16/g18/g20 が、f 原子の前進 (f26→f28)
     とともに ep− 側の条件付きへ移動 (3 メンバー同一 bracket
     (23.0, 23.05)・28/39)。famE2 は ep+ にも存続 (下記) し dual-window
     化。f 系が両窓に同時出現するのは famF の −f6+g18 (k=15, K2722)
     以来。
   - famE ep− 追跡メンバー g26 は退場 (ep− famE は g10 単独 4/39)。
     famA コア第 2 メンバー (+g30+f32) 復帰なし・famF 消失継続。
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/**8** (k=8..19)。
   - **rank(t) = 393 + #{条件付き below} が全 39 spot で厳成立・
     t 単調**: 393×10 → 394 → **397×17 (famE2 trio 同時 cross による
     +3 ジャンプ・rank 395/396 不現)** → 398×7 → **401×4
     (g10/g6/−f8+g20 trio 同一 bracket による +3 ジャンプ・rank
     399/400 不現)**。ep− で同時 cross ジャンプが観測されたのは
     k-ladder で初めて (ep− は k=8..18 単調かつ段差 +1 のみ)。
5. **ep+ below 構造 (条件付き 7・famE2 新メンバー g12・rank dip 継続)**:
   always-below **383** + conditional **7** + never 327 = 717。条件付き:
   - **famE2 (f28): +g12+f28 (41/42・cross ∈ (22.5882, 22.6)) が新規
     デビュー** (k=18 の 4 メンバーのうち g14 は ep+ に存続・
     g16/g18/g20 は ep− へ移動・追跡メンバーは g20→g22 交代)。
     +g14+f28 (4/42・(22.875, 22.8824))・+g22+f28 (4/42・
     (22.875, 22.8824))。
   - famE (f30): +g28+f30 (10/42・(22.8333, 22.8421)・g26→g28 追跡
     メンバー存続)・+g8+f30 (6/42・(22.8571, 22.8667)・g8 存続・
     below 数系列 27/39 → 20/44 → 14/41 → 6/42)。
   - famA: +g4+f32 (32/42・(22.65, 22.6667)・below 数系列
     39/40 → 39/40 → 34/39 → 36/44 → 33/41 → 32/42)。
   - famC: +g36+1 (= +g_{2K−2}+1・低 t 側): 23/42・below は最低 t 側
     23 spot。below 数系列 1 (k=11) → 7 → 5 → 15 → 16 → 20 → 24 →
     24 → **23** (k=19・初の減少)。
   - famE3 (f26 = f_{2K−12}) デビューなし (watch 継続)。
   - ep+ 条件付き数系列 4 (k=17) → 8 (k=18) → **7** (k=19)。
   - **rank(t) = 384 + #{条件付き below} は全 42 spot で厳密成立するが
     t 非単調 (dip 継続)**: 385 → 386×8 → 387×13 → **386×9 (famC
     below 集合の exit による dip)** → 387×5 → 388×2 → **390×4
     (+g14+f28 と +g22+f28 の同時 cross による +2 ジャンプ・rank
     389 不現)**。k=18 と同型の dip + 同時 cross 飛ばし構造。
6. **always 系列 (k-ladder 第 15 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/232/269/309/352/**392**・
   ep+ 11/22/37/52/70/90/113/140/168/196/228/264/303/342/**383**
   (多項式則なし・第 15 差分は ep− +40・ep+ +41)。
7. **事前登録予測との突合 (claim Notes)**:
   - 的中: q0count(ep−) 3266・q0count(ep+) 2・達成値 717
     (スクリプト内公式 2*K*K−5 = 717)・MIN-FAMILY (g34−g38 /
     f38−f34・minCount 4)・C(78,5) = 21,111,090 (xcheck
     totalSubsets guard PASS)・+f36+1 高 t 側 (29/39)・+g36+1 低 t
     側 (23/42)・famE ep+ 存続 {g28 (g26 追跡), g8}・famA g6 存続
     (4/39)・famA g4 ep+ (32/42)・famA コア第 2 メンバー (g30+f32)
     復帰なし・famF 消失継続・rank dip 継続。
   - **新規 3 件 (事前登録なし・構造的発見)**:
     (1) **famG (−f8+gX) の 2 メンバー同時デビュー** (−f8+g16・
     −f8+g20)・−f_{2j} ラダー第 3 段 (K2724 Notes 推奨 (b) の
     予測範囲 k=18..20 内で的中)。
     (2) **famE2 の両窓展開** (g16/g18/g20 の ep+→ep− 移動・ep+ 新規
     g12 デビュー・追跡 g22 交代)。
     (3) **ep− 初の同時 cross ジャンプ** (famE2 trio +3・
     g10/g6/−f8+g20 trio +3・rank 395/396/399/400 不現)。

## 実行方法

```sh
NSPOTS=999 node prescan36.js   # 全 81 spot (allOK true)
node xcheck36.js               # 独立実装 4 spot 再計算
```

## 検証

- 独立実装 xcheck36.js (再帰組合列挙 + model.js box5・増分 min/max なし):
  ep− 277/12・254/11、ep+ 91/4・387/17 の 4 spot で distinct・q0count・
  below・rank・minVal・minCount・minEqFormula すべて exact 一致
  (totalSubsets = 21,111,090 guard も PASS)。
- 決定性: 2 回実行 (NSPOTS=999)、elapsedMs フィールド除き byte 一致
  (outputs/determinism.txt・stripped sha256 両 run 同一)。
- kit script は公開済み s34-prescan kit からの k=19 パラメータ編集版
  (編集箇所: 窓 (π/72, π/73 / π/71, π/72)・原子 index (f38=36, g38=37,
  '1'=38)・宇宙サイズ 3120 (39 原子)・C(78,5)・予測値 (claim Notes +
  famE2 両窓 probe・famG conditional-debut probe・famE3 watch・コア破維後
  famA probe)・xcheck spot)。
- kit script の famE probe regex は s34 kit の corrigendum (f26→f28
  置換) を反映済み (f30 = f_{2K−8} at K=19)。

## ファイル

- `prescan36.js` (本体・3120 形式宇宙での同定込み)
- `xcheck36.js` (独立実装)
- `model.js` (既存 kit と verbatim・同一 sha256 56eaf81d…)
- `outputs/prescan36.json` (pretty 形で出版)
- `outputs/xcheck36.json`・`outputs/determinism.txt`
- `MANIFEST-sha256.txt`
