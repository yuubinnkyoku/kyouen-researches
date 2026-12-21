# s34-prescan (s=34 両窓の q0 rank prescan + MIN-FAMILY 全窓検証)

fast lane s11, 2026-12-20 1130z task 1。K2724 (S32-PRESCAN) の直接継続。
74 点盤 (k=18)、C(74,5) = 16,108,764 部分集合を両窓の全既約有理 spot
B ≤ 20 (ep− 46 / ep+ 41・計 87 spot・14 億 0146 万評価) で BigInt 完全列挙。
予測は K2724 claim Notes に実行前に事前登録済み (核心的全的中・
新規構造 2 件は下記開示)。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数 (k-ladder 第 14 点)**: ep− = **2722**
   = 4·C(17,3)+2 (46/46 spot)、ep+ = **2** (41/41 spot)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **643** = 2k²−5、
   形式同定も 643 形式、全 87 spot で不変 (値→形式全単射・値重複 0)。
   **2812 形式宇宙 (37 原子)** で universeMiss = 0 (k=11..17 に続き
   8 点目の拡張検証)。達成単原子形式は ±2 系のみで各 k = 18 個。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 87 spot で大域最小は
   ちょうど 4 subset・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f32+f36** (= f_{2K}−f_{2K−4}) 46/46 spot
   - ep+ 窓: **+g32−g36** (= g_{2K−4}−g_{2K}) 41/41 spot
   事前登録どおり。k=6..18 で MIN-FAMILY 不変 (13 点・全称化は
   [CONJECTURED])。
4. **ep− below 構造 (条件付き 4・famF 消失継続)**:
   always-below **352** + conditional **4** + never 287 = 643。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/46 | cross bracket | 系 |
   |---|---|---|---|
   | +f34+1 (= +f_s+1・事前登録) | 39/46 | (21.6842, 21.6875) | famD (系列 24/29/30/26/33/31/33/31/33/34/39) |
   | +g10+f28 | 15/46 | (21.8571, 21.8667) | famE (f28 = f_{2K−8})・g10 11/11 存続 |
   | +g6+f30 | 10/46 | (21.8947, 21.9000) | famA g6 (11/11 存続) |
   | +g24+f28 | 7/46 | (21.9167, 21.9231) | famE・g22→g24 追跡 (g_{2K−12}) |
   **famA コア第 2 メンバー (+g28+f30 = g_{2K−8}) は復帰なし** (never・
   コア法則の有限版は引き続き k=8..15 の 8 点則・g6 単独存続則は 11/11)。
   famF (−f6+gX) は両窓とも条件付きなし (消失継続・フェーズ終了
   k=14..16 の確認)。famG (−f8+gX) デビューなし (watch 継続)。
   ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/**4** (k=8..18)。
   rank(t) = 353 + #{条件付き below} (353..357) が全 46 spot で
   厳密成立 (t 単調・353×7 → 354×24 → 355×5 → 356×3 → 357×7)。
5. **ep+ below 構造 (famE2 デビュー・条件付き 4→8・rank 再非単調化)**:
   always-below **342** + conditional **8** + never 293 = 643。条件付き:
   - **famE2 (f26 = f_{2K−10}) 4 メンバー同時デビュー (新規・事前登録なし)**:
     +g20+f26 (32/41・cross ∈ (21.3750, 21.3846))・
     +g14+f26 (27/41・(21.4167, 21.4211))・
     +g16+f26 (12/41・(21.5385, 21.5455))・
     +g18+f26 (12/41・(21.5385, 21.5455))。
     ep+ 条件付きへの f_{2K−10} 系の初出現 (k=17 まで f24/f26 系は
     条件付きなし)。ep+ 条件付き数 4→8 の倍増の正体。
   - famE (f28 = f_{2K−8}): **+g26+f28** (20/41・cross ∈ (21.4615, 21.4667)・
     g24→g26 追跡メンバー存続)・**+g8+f28** (14/41・(21.5294, 21.5333)・
     g8 存続・below 数系列 27/39 → 20/44 → 14/41)。
   - famA: **+g4+f30** (33/41・cross ∈ (21.3684, 21.3750)・
     below 数系列 39/40 → 39/40 → 34/39 → 36/44 → 33/41)。
   - famC: **+g34+1** (= +g_{2K−2}+1・低 t 側): 24/41・below は最低 t 側
     24 spot (t ∈ [21.3125, 21.5454])。below 数系列
     1 (k=11) → 7 → 5 → 15 → 16 → 20 → 24 (k=17) → **24** (k=18・停滞)。
   **rank(t) = 343 + #{条件付き below} は全 41 spot で厳密成立するが
   t 非単調 (再非単調化)**: 344×8 → 345 → 346×5 → 347×7 → 348×3 →
   **347×3 (famC below 集合の exit による dip)** → 348×2 →
   **350×12 (+g16+f26 と +g18+f26 の同時 cross による +2 ジャンプ・
   rank 349 は不現)**。k=17 の単調窓は k=17 限りで、dip 形状が復活。
6. **always 系列 (k-ladder 第 14 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/232/269/309/**352**・
   ep+ 11/22/37/52/70/90/113/140/168/196/228/264/303/**342**
   (多項式則なし・第 14 差分は ep− +43・ep+ +39)。
7. **事前登録予測との突合 (K2724 claim Notes)**:
   - 的中: q0count(ep−) 2722・q0count(ep+) 2・達成値 643 (算術スリップ
     なし・スクリプト内公式 2*K*K−5 = 643)・MIN-FAMILY
     (g32−g36 / f36−f32・minCount 4)・C(74,5) = 16,108,764
     (スリップなし・xcheck totalSubsets guard PASS)・+f34+1 高 t 側
     (39/46)・+g34+1 低 t 側 (24/41)・famE ep+ 存続
     {g26 (g24 追跡), g8}・famA g6 存続 (10/46)・famA コア第 2 メンバー
     (g28+f30) 復帰なし・famF 消失継続・famG デビューなし。
   - **新規 2 件 (事前登録なし・構造的発見)**:
     (1) **famE2 (f26 = f_{2K−10} 系) の 4 メンバー同時デビュー**
     (+g20/+g14/+g16/+g18+f26)・ep+ 条件付き 4→8。
     (2) **rank 再非単調化** (dip 復活・famC exit と g16/g18 同時 cross
     による 349 飛ばしジャンプ)。

## 実行方法

```sh
NSPOTS=999 node prescan34.js   # 全 87 spot (allOK true)
node xcheck34.js               # 独立実装 4 spot 再計算
```

## 検証

- 独立実装 xcheck34.js (再帰組合列挙 + model.js box5・増分 min/max なし):
  ep− 109/5・153/7、ep+ 427/20・237/11 の 4 spot で distinct・q0count・
  below・rank・minVal・minCount・minEqFormula すべて exact 一致
  (totalSubsets = 16,108,764 guard も PASS)。
- 決定性: 2 回実行 (NSPOTS=999)、elapsedMs フィールド除き byte 一致
  (outputs/determinism.txt・stripped sha256 両 run 同一)。
- kit script は公開済み s32-prescan kit からの k=18 パラメータ編集版
  (編集箇所: 窓 (π/68, π/69 / π/67, π/68)・原子 index (f36=34, g36=35,
  '1'=36)・宇宙サイズ 2812 (37 原子)・C(74,5)・予測値 (K2724 Notes +
  famE ep+ 追跡メンバー probe・famF 消失 probe・famG watch・コア破維後
  famA probe)・xcheck spot)。
- **xcheck spot 修正開示**: 初版ローカル xcheck34.js は ep+ spot に
  238/11 (t = 21.6364) を指定していたが、ep+ 窓の上端 cot(π/68) =
  21.62967 より大きく ep− 側に位置する。スクリプト自身の inWindow
  guard が allOK false・spot-not-found として検出し、237/11 に置換して
  出版した (全 4 spot exact)。prescan34.js 本体は影響なし (窓境界は
  スクリプト内で厳密計算・pickSpots は正しい 46/41 spot を選択)。

## ファイル

- `prescan34.js` (本体・2812 形式宇宙での同定込み)
- `xcheck34.js` (独立実装)
- `model.js` (既存 kit と verbatim・同一 sha256 56eaf81d…)
- `outputs/prescan34.json` (pretty 形で出版)
- `outputs/xcheck34.json`・`outputs/determinism.txt`
- `MANIFEST-sha256.txt`

## CORRIGENDUM (1130z task 3・同日修正)

出版済み初版 prescan34.js の `epPlusFamENonempty` probe regex が
s32 kit から f26 のまま残っていた (k=18 編集時の置換が黙って失敗・
regex 行の old 文字列に `conditional.some(cd => ` が含まれていなかった
ことが原因)。コメントも "at K=17" のままだった。影響評価:

- k=18 の ep+ 条件付きには famE2 形式 (+g20/+g14/+g16/+g18+f26) が
  実在するため、f26 regex (`/^\+g\d+\+f26$/`) は famE2 形式に一致して
  true を返した。修正版 regex (`/^\+g\d+\+f28$/`・f28 = f_{2K−8} at
  K=18) でも famE 形式 (+g26+f28, +g8+f28) の存在により true。
  **JSON のフィールド値は不変** (両 regex で true)。
- probe は出力 JSON の predictionMatch フィールドにのみ現れ、列挙・
  below 分類・rank・MIN-FAMILY 等の数値結果には一切関与しない。
  **数値結果はすべて不変**。
- 修正版 prescan34.js (regex f26→f28・コメント K=17→K=18) の
  sha256 は MANIFEST 参照。outputs/*.json の再実行は不要 (フィールド
  値が不変であるため) が、修正版での再実行結果も同一であることを
  確認済み (run1/run2 と byte 一致)。

修正版は famE probe を正しく f28 で見るため、k=19 kit (s36-prescan)
の famE probe regex (f30) の基礎としても正しい。
