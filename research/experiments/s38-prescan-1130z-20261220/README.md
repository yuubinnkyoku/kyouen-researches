# s38-prescan (s=38 両窓の q0 rank prescan + MIN-FAMILY 全窓検証)

fast lane s11, 2026-12-20 1130z task 4。K2726 (S36-PRESCAN) の直接継続。
82 点盤 (k=20)、C(82,5) = 27,285,336 部分集合を両窓の全既約有理 spot
B ≤ 20 (ep− 41 / ep+ 39・計 80 spot・19 億 4283 万評価) で BigInt 完全列挙。
予測は K2726 log (research/log/2026-12-20-s36-prescan-1130z.md) 次回
レジューム + claim (research/claims/2026-12-20-1130z-s38-prescan-claim.md)
に実行前に事前登録済み (核心的全的中・famE/g6/g10 の交代は昇格として
構造説明・新規構造 5 件は下記開示)。

## 実行形態 (WINDOWS 分割実行モード・開示)

k=20 は 1 spot あたり 2.8-3.2 秒・全 80 spot で 1 実行約 240 秒 +
初期化約 20 秒となり、単一シェル呼び出しの 300 秒上限に近いため、
prescan38.js に WINDOWS 環境変数による窓フィルタ実行モードを追加した
(例: WINDOWS=epminus は ep− 窓のみ実行・デフォルトは従来どおり両窓)。
決定性は窓ごとに 2 回実行で確認 (下記・stripped byte 一致)。
出版済み outputs/prescan38.json は run1 の ep− と ep+ のマージ
(構造: {script, k, s, universeForms, subsetsPerSpot, windows:
{epminus, epplus}, allOK}・マージは純粋な JSON 部品結合で値の変更なし)。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数 (k-ladder 第 16 点)**: ep− = **3878**
   = 4·C(19,3)+2 (41/41 spot)、ep+ = **2** (39/39 spot)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **795** = 2k²−5、
   形式同定も 795 形式、全 80 spot で不変 (値→形式全単射・値重複 0)。
   **3444 形式宇宙 (41 原子)** で universeMiss = 0 (k=11..19 に続き
   10 点目の拡張検証)。達成単原子形式は ±2 系のみで各 k = 20 個
   (singleAtomAchieved ep− 820 = 41×20・ep+ 780 = 39×20)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 80 spot で大域最小は
   ちょうど 4 subset・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f36+f40** (= f_{2K}−f_{2K−4}) 41/41 spot
   - ep+ 窓: **+g36−g40** (= g_{2K−4}−g_{2K}) 39/39 spot
   事前登録どおり。k=6..20 で MIN-FAMILY 不変 (15 点・全称化は
   [CONJECTURED])。
4. **ep− below 構造 (条件付き 10・famF 復帰・famE 大規模交代)**:
   always-below **431** + conditional **10** + never 354 = 795。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/41 | cross bracket | 系 |
   |---|---|---|---|
   | +g8+f32 | 40/41 | (24.1818, 24.1875) | famE (f32 = f_{2K−8})・g8 が ep+→ep− 移動 |
   | +g30+f32 | 39/41 | (24.1875, 24.2) | famE・g28→g30 追跡 (g_{2K−10}) |
   | −f6+g8 | 39/41 | (24.1875, 24.2) | **famF 復帰 (新規・第 1 メンバー)** |
   | +f38+1 | 35/41 | (24.2222, 24.2308) | famD (系列 →29→35) |
   | −f6+g30 | 35/41 | (24.2222, 24.2308) | **famF 復帰 (新規・第 2 メンバー)** |
   | +g14+f30 | 32/41 | (24.25, 24.2632) | famE2 (f30 = f_{2K−10})・ep+ から移動 |
   | +g24+f30 | 29/41 | (24.2727, 24.2778) | famE2・新追跡メンバー g24 = g_{2K−16} (事前登録どおり) |
   | −f8+g14 | 15/41 | (24.375, 24.3846) | famG 存続 (k=19 {g16, g20} → g14 交代) |
   | +g16+f30 | 12/41 | (24.4, 24.4118) | famE2・k=19 ep− メンバー存続 |
   | +g22+f30 | 9/41 | (24.4211, 24.4286) | famE2・ep+ から移動 |
   - **famF (−f6+gX) の 3 点欠席 (k=17..19) を経ての復帰 (新規)**:
     −f6+g8 (39/41)・−f6+g30 (35/41)。−f_{2j} ラダーは単調ではなく、
     famG (−f8) デビュー後も famF が再登場しうる。
   - **famE の大規模交代**: k=19 ep+ {g28, g8} は両者 always 昇格
     (+g28+f30・+g8+f30 が両窓 always に)。k=20 の famE (f32) は
     ep− のみ {g8 (ep+ から移動), g30 (追跡)}・**ep+ の famE 条件付きは
     空 (デビュー以来初)**。g10 の 12/12 持続則は終了 (+g10+f30 が
     両窓 always に昇格・後継 +g10+f32 は条件付きなし)。
   - famE2 (f30): ep− {g14, g16, g22, g24} 4 メンバー (k=19 ep−
     {g16, g18, g20} から g16 存続・g18/g20 退場・g14/g22 は ep+ から
     移動・g24 は事前登録どおり新追跡メンバー)。
   - famA: g6 の条件付き相は終了 (+g6+f32 が両窓 always に昇格・
     後継 +g6+f34 は条件付きなし)。コア第 2 メンバー (+g32+f34)
     復帰なし。k=19 の famE2 (f28) ブロック (+g16/+g18/+g20+f28)
     は ep− always に昇格。
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/**10** (k=8..20)。
   - **rank(t) = 432 + #{条件付き below} が全 41 spot で厳密成立・
     t 単調**: 432 → 433 → **435×4 (+g30+f32 と −f6+g8 の同時 cross
     による +2 ジャンプ・434 不現)** → **437×3 (+f38+1 と −f6+g30 の
     同時 cross による +2 ジャンプ・436 不現)** → 438×3 → 439×14 →
     440×3 → 441×3 → 442×9。ep− の同時 cross ジャンプは k=19 に
     続き 2 点目 (k=19 は +3×2・k=20 は +2×2)。
5. **ep+ below 構造 (条件付き 5・rank ハンプ形状)**:
   always-below **425** + conditional **5** + never 365 = 795。条件付き:
   - famE2 (f30): +g26+f30 (34/39・(23.8947, 23.9)・新規)・
     +g12+f30 (23/39・(23.95, 24)・k=19 から存続)。
   - famF: **−f6+g30 (33/39・低 t 側 threshold)** — ep− では高 t 側
     (35/41) で**同一形式が両窓に条件付き出現** (同一形式の dual-window
     は −f6+g18 (k=15, K2722) 以来 2 例目)。しかも ep− では高 t 側・
     ep+ では低 t 側と**逆側 threshold** (複合 t 範囲の両端で below・
     中域で above という「谷間」形式)。
   - famA: +g4+f34 (27/39・(23.9375, 23.9412)・k=19 の +g4+f32 は
     always 昇格・後継が新条件付き)。
   - famC: +g38+1 (低 t 側 18/39・系列 1→7→5→15→16→20→24→24→23→
     **18 (減少加速)**)。
   - famE (f32): **ep+ 条件付きなし (famE デビュー以来初)**。
     famE3 (f28 = f_{2K−12}) デビューなし (watch 継続)。
   - ep+ 条件付き数系列 4 (k=17) → 8 (k=18) → 7 (k=19) → **5** (k=20)。
   - **rank(t) = 427 + #{条件付き below} は厳密成立するが「ハンプ」形状
     (新規)**: 428×5 → 429×7 → 430×4 → **431×2 (ピーク)** →
     **430×15 (+g38+1 の low-t exit による dip)** → **429×6
     (−f6+g30 の low-t exit による第 2 dip)**。上位 t 端の rank が
     中域より低い初観測 (k=19 までは dip 後に高 t 形式の cross で
     上昇して終端が最高だった)。
6. **always 系列 (k-ladder 第 16 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/232/269/309/352/392/**431**・
   ep+ 11/22/37/52/70/90/113/140/168/196/228/264/303/342/383/**425**
   (多項式則なし・第 16 差分は ep− +39・ep+ +42)。
7. **条件付き→always 昇格波 (新規・k=20 の主構造イベント)**:
   k=19 で条件付きだった形式の大部分が k=20 で always に昇格:
   ep− 50 形式・ep+ 56 形式 (両窓共通: +g6+f32・+g10+f30・
   k=19 famE2 (f28) 全メンバー・k=19 famE ep+ {+g28+f30, +g8+f30}・
   −fX+f40/g40 ブロック等)。条件付き→always 昇格は k-ladder で
   大量観測されるのは k=20 が初めて (f_{2K} の更新による新 always
   ブロック形成 + 旧条件付き形式の窓外 cross 移動)。
8. **事前登録予測との突合 (claim Notes)**:
   - 的中: q0count(ep−) 3878・q0count(ep+) 2・達成値 795・MIN-FAMILY
     g36−g40 / f40−f36 (minCount 4)・C(82,5) = 27,285,336
     (xcheck totalSubsets guard PASS)・+f38+1 高 t 側
     (35/41)・+g38+1 低 t 側 (18/39)・famE2 両窓存続と追跡メンバー
     g24 (ep−)・famE3 デビューなし・famG 存続 (−f8+g14)・famA g4
     ep+ (27/39)・famA コア第 2 メンバー復帰なし。
   - **外れた予測 (構造説明つき)**: famE ep+ {g30 (追跡), g8} の存続 →
     両者 always 昇格・famE ep+ 条件付きは空。ep− {g10, g28} →
     g10 は always 昇格で終了・追跡 g30 は ep− に出現 (famE ep−
     {g8, g30})。g6 存続 13/13 → always 昇格で条件付き相は終了。
   - **新規 5 件 (事前登録なし・構造的発見)**:
     (1) **famF (−f6+gX) の復帰** (3 点欠席後・−f6+g8/−f6+g30)。
     (2) **同一形式 −f6+g30 の両窓条件付き + 逆側 threshold** (谷間形式)。
     (3) **条件付き→always 昇格波** (ep− 50・ep+ 56 形式・g6/g10
     持続則の終了機構)。
     (4) **famE ep+ 空洞化** (デビュー以来初) と famE ep− {g8 移動,
     g30 追跡} への全移動。
     (5) **ep+ rank ハンプ形状** (ピーク 431 → 終端 429・上位端が
     中域より低い初観測)。

## 実行方法

```sh
NSPOTS=999 node prescan38.js                    # 両窓 (約 260 秒)
NSPOTS=999 WINDOWS=epminus node prescan38.js    # ep− 窓のみ (約 145 秒)
NSPOTS=999 WINDOWS=epplus node prescan38.js     # ep+ 窓のみ (約 130 秒)
node xcheck38.js                                # 独立実装 4 spot 再計算
```

## 検証

- 独立実装 xcheck38.js (再帰組合列挙 + model.js box5・増分 min/max なし):
  ep− 266/11・170/7、ep+ 358/15・24/1 の 4 spot で distinct・q0count・
  below・rank・minVal・minCount・minEqFormula すべて exact 一致
  (totalSubsets = 27,285,336 guard も PASS)。xcheck spot は
  pickSpots 出力から選択 (s34 lesson 適用・inWindow 検出なし)。
- 決定性: 窓ごとに 2 回実行 (NSPOTS=999・WINDOWS モード)、
  elapsedMs フィールド除き byte 一致 (outputs/determinism.txt・
  stripped sha256 両 run 同一)。
- kit script は公開済み s36-prescan kit からの k=20 パラメータ編集版
  (編集箇所: 窓 (π/76, π/77 / π/75, π/76)・原子 index (f40=38, g40=39,
  '1'=40)・宇宙サイズ 3444 (41 原子)・C(82,5)・予測値 (claim Notes +
  famE2 両窓 probe・famG 存続 probe・famE3 watch・コア破維後 famA probe)・
  xcheck spot・**WINDOWS 分割実行モード (上記開示)**)。famE probe
  regex は f32 (f_{2K−8} at K=20)。
- 置換検証: s34 corrigendum の lesson を適用し、全 21 箇所の k=19→k=20
  編集を「置換前文字列の出現回数 = 1 を assert する全行置換」で実施
  (黙失敗なし・grep で f26/f28/K=19 残存を確認)。

## ファイル

- `prescan38.js` (本体・3444 形式宇宙での同定込み・WINDOWS モード付き)
- `xcheck38.js` (独立実装)
- `model.js` (既存 kit と verbatim・同一 sha256 56eaf81d…)
- `outputs/prescan38.json` (pretty 形で出版・run1 の窓別出力のマージ)
- `outputs/xcheck38.json`・`outputs/determinism.txt`
- `MANIFEST-sha256.txt`
