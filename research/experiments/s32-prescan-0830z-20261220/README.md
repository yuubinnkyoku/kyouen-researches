# s32-prescan (s=32 両窓の q0 rank prescan + MIN-FAMILY 全窓検証)

fast lane s11, 2026-12-20 0830z task 14。K2723 (S30-PRESCAN) の直接継続。
70 点盤 (k=17)、C(70,5) = 12,103,014 部分集合を両窓の全既約有理 spot
B ≤ 20 (ep− 42 / ep+ 44・計 86 spot・10 億 4086 万評価) で BigInt 完全列挙。
予測は K2723 claim Notes に実行前に事前登録済み。
**算術スリップ開示**: K2723 claim Notes は達成値を 2·17²−5 = **578** と
記載したが正しくは **573** (2·289−5 の −5 が抜けていた)。k-ladder
公式 2k²−5 自体は k=17 でも成立 (13/13) で、スリップは事前登録の
数値のみ。実行は正しい公式 (スクリプト内 2*K*K−5 = 573) で完了。
K2716 (337)・K2722 開示の C(62,5) と同じ慣例で本 README・item・claim・
log に開示する。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数**: ep− = **2242** = 4·C(16,3)+2 (42/42 spot)、
   ep+ = **2** (44/44 spot)。k-ladder 第 13 点を全窓で確定。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **573** = 2k²−5、
   形式同定も 573 形式、全 86 spot で不変 (値→形式全単射・値重複 0)。
   **2520 形式宇宙 (35 原子)** で universeMiss = 0 (k=11..16 に続き
   7 点目の拡張検証)。達成単原子形式は ±2 系のみで各 k = 17 個。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 86 spot で大域最小は
   ちょうど 4 subset・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f30+f34** (= f_{2K}−f_{2K−4}) 42/42 spot
   - ep+ 窓: **+g30−g34** (= g_{2K−4}−g_{2K}) 44/44 spot
   事前登録どおり。k=6..17 で MIN-FAMILY 不変 (12 点・全称化は
   [CONJECTURED])。
4. **ep− below 構造 (条件付き 4・famF の ep− 消失)**:
   always-below **309** + conditional **4** + never 260 = 573。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/42 | cross bracket | 系 |
   |---|---|---|---|
   | +f32+1 (= +f_s+1・事前登録) | 34/42 | (20.4118, 20.4167) | famD (系列 24/29/30/26/33/31/33/31/33/34) |
   | +g10+f26 | 21/42 | (20.5263, 20.5294) | famE (f26 = f_{2K−8}) |
   | +g22+f26 (新規) | 14/42 | (20.5625, 20.5714) | famE |
   | +g6+f28 | 9/42 | (20.6000, 20.6111) | famA g6 (10/10 存続) |
   **famF (−f6+gX) は ep− 条件付きから完全消失** (k=14 初出
   {g12,g14} → k=15 {g10,g18} → k=16 {g10} → k=17 **∅**・
   ep+ も条件付きなし = famF の条件付きフェーズは k=14..16 の
   3 点で終了)。**famA コア破綾は 2 点目** (+g26+f28 (g_{2K−8})
   は never・g6 のみ存続 9/42・コア法則の有限版は k=8..15 の
   8 点則)。famE ep− 構成員交代: k=16 {g10,g20,g12} →
   k=17 {g10 21/42, g22 14/42 (新規)} (g20/g12 は退場)。
   famG (−f8+gX) は条件付きデビューなし (watch 継続)。
   ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/**4** (k=8..17)。
   rank(t) = 310 + #{条件付き below} (310..314) が全 42 spot で
   厳密成立 (t 単調)。
5. **ep+ below 構造 (famE 2 メンバー化・rank 再単調化)**:
   always-below **303** + conditional 4 + never 266 = 573。条件付き:
   - **+g24+f26** (famE・高 t 側・新規): 35/44・cross ∈ (20.0833,
     20.0909)。famE ep+ は k=16 {g8} → k=17 **{g24 35/44, g8 20/44}**
     と 2 メンバー化 (k=14 {g10,g16} 以来)。
   - **+g4+f28** (famA g4・高 t 側): 36/44・cross ∈ (20.0769, 20.0833)。
     below 数系列 39/40 (k=14) → 39/40 (k=15) → 34/39 (k=16) →
     **36/44** (k=17・窓内 cross は更に上昇し維持)。
   - **+g8+f26** (famE・高 t 側): 20/44・cross ∈ (20.1875, 20.2000)。
     **g8 存続** (K2723 Notes 予測的中・27/39 → 20/44)。
   - **+g32+1** (= +g_{2K−2}+1・低 t 側): 24/44・below は最低 t 側
     24 spot (t ∈ [20.05, 20.3529])。below 数系列 1 (k=11) → 7 →
     5 → 15 → 16 → 20 → **24** (k=17)。
   **rank(t) = 304 + #{条件付き below} は全 44 spot で厳密成立
   (rank 305..307) し t 単調 (305×8 → 306 → 307×35)**。
   **k=13..16 の非単調連鎖が終了** (初の再単調化・famC below 集合
   (最低 24 spot) が +g8 の cross (20.2) より先に抜けるため
   4 形式同時 below が発生しない)。
6. **always 系列 (k-ladder 第 13 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/232/269/**309**・
   ep+ 11/22/37/52/70/90/113/140/168/196/228/264/**303**
   (多項式則なし・第 13 差分は ep− +40・ep+ +39)。
7. **事前登録予測との突合 (K2723 claim Notes)**:
   - 的中: q0count(ep−) 2242・q0count(ep+) 2・MIN-FAMILY
     (g30−g34 / f34−f30・minCount 4)・+f32+1 高 t 側 (34/42)・
     +g32+1 低 t 側 (24/44・系列 →24)・famE ep+ g8 存続 (20/44)・
     famA g6 存続 (9/42)・famA g4 ep+ below 数観察 (36/44)・
     C(70,5) = 12,103,014 (スリップなし・xcheck totalSubsets
     guard PASS)。
   - **MISS 3 件**:
     (1) 達成値の事前登録数値 **578 は算術スリップ** (正 573・
     上記開示・k-ladder 公式自体は 13/13 成立)。
     (2) famF −f6+g10 の存続予測は **MISS**: famF は ep− 条件付き
     から完全消失 (条件付きフェーズ k=14..16 の 3 点で終了)。
     (3) rank 形状予測 (dip/ピーク型の次) は **MISS**: 再単調化
     (k=13..16 の非単調連鎖が終了・構造的発見)。
   - famG 条件付きデビュー: なし (全構成員 always・watch 継続)。

## 実行方法

```sh
NSPOTS=999 node prescan32.js   # 全 86 spot (allOK true)
node xcheck32.js               # 独立実装 4 spot 再計算
```

## 検証

- 独立実装 xcheck32.js (再帰組合列挙 + model.js box5・増分 min/max なし):
  ep− 102/5・143/7、ep+ 401/20・221/11 の 4 spot で distinct・q0count・
  below・rank・minVal・minCount・minEqFormula すべて exact 一致
  (totalSubsets = 12,103,014 guard も PASS)。
- 決定性: 2 回実行 (NSPOTS=999)、ms フィールド除き byte 一致
  (outputs/determinism.txt・stripped sha256 両 run 同一)。
- kit script は公開済み s30-prescan kit からの k=17 パラメータ編集版
  (編集箇所: 窓 (π/64, π/65 / π/63, π/64)・原子 index (f34=32, g34=33,
  '1'=34)・宇宙サイズ 2520 (35 原子)・C(70,5)・予測値 (K2723 Notes +
  famE ep+ g8 存続 probe・famF 存続 probe・famG watch・コア破維後
  probe)・xcheck spot)。

## ファイル

- `prescan32.js` (本体・2520 形式宇宙での同定込み)
- `xcheck32.js` (独立実装)
- `model.js` (既存 kit と verbatim・同一 sha256 56eaf81d…)
- `outputs/prescan32.json` (pretty 形で出版)
- `outputs/xcheck32.json`・`outputs/determinism.txt`
- `MANIFEST-sha256.txt`
## 訂正・開示 (2026-12-20 1920z セッション・boxq0 ラベル誤記)

出版済み outputs/prescan32.json の `windows.epminus.boxq0`・
`windows.epplus.boxq0` ラベルが誤記 (`+g2+g30` / `+f30+g30`) だった
ことを開示し、訂正版を出版した。**計算への影響はない**: prescan32.js
の計算は最初から正しい QG pin (boxq0Form = {i:1, j:33} = +g2+g34 /
{i:32, j:33} = +f34+g34・K2685 QG s≥6) を使用しており、誤記は
レポート部のラベル文字列 (251 行目) のみ。k=18..21 の各 prescan
(+g36/+g38/+g40/+g42 系) と同じ +g_{2k} 規約であり、K2724 本文の
記述 (ep− = +g2+g34・ep+ = +f34+g34) が正しい。

検証: ラベル 1 行を修正した prescan32.js を NSPOTS=999 で全 86 spot
再実行し、出版済み JSON と全フィールドを再帰比較した結果、差分は
**boxq0 ラベル 2 件 + elapsedMs 85 件のみ** (その他 0 件・
below/rank/q0count/min/achieved 系の全数値が完全再現)。訂正版
outputs/prescan32.json はこの再実行の出力 (pretty 形・出版版と
同一フォーマット)。elapsedMs は今回の実行の値に置き換わる
(決定性検証は elapsedMs 除き比較が慣例)。MANIFEST の
prescan32.js・outputs/prescan32.json の sha256 を更新した。
outputs/determinism.txt は元の 2 回実行の記録としてそのまま
(元スクリプトの stripped sha256 9eb15fa4… の記録として有効)。
