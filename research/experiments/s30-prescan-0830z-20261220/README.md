# s30-prescan (s=30 両窓の q0 rank prescan + MIN-FAMILY 全窓検証)

fast lane s11, 2026-12-20 0830z task 13。K2722 (S28-PRESCAN) の直接継続。
66 点盤 (k=16)、C(66,5) = 8,936,928 部分集合を両窓の全既約有理 spot
B ≤ 20 (ep− 42 / ep+ 39・計 81 spot・7 億 1987 万評価) で BigInt 完全列挙。
予測は K2722 claim Notes に実行前に事前登録済み
(C(66,5) = 8,936,928 の記載は正しかった・スリップなし)。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数**: ep− = **1822** = 4·C(15,3)+2 (42/42 spot)、
   ep+ = **2** (39/39 spot)。k-ladder 第 12 点を全窓で確定。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **507** = 2k²−5、
   形式同定も 507 形式、全 81 spot で不変 (値→形式全単射・値重複 0)。
   **2244 形式宇宙 (33 原子)** で universeMiss = 0 (k=11..15 に続き
   6 点目の拡張検証)。達成単原子形式は ±2 系のみで各 k = 16 個。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 81 spot で大域最小は
   ちょうど 4 subset・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f28+f32** (= f_{2K}−f_{2K−4}) 42/42 spot
   - ep+ 窓: **+g28−g32** (= g_{2K−4}−g_{2K}) 39/39 spot
   事前登録どおり。k=6..16 で MIN-FAMILY 不変 (11 点・全称化は
   [CONJECTURED])。
4. **ep− below 構造 (条件付き 10 → 6 に減少・famA コア法則の破綻)**:
   always-below **269** + conditional **6** + never 232 = 507。
   条件付き (すべて高 t 側・t 単調):
   | 形式 | below/42 | cross bracket | 系 |
   |---|---|---|---|
   | +f30+1 (= +f_s+1・事前登録) | 33/42 | (19.1429, 19.1500) | famD (系列 24/29/30/26/33/31/33/31/33) |
   | +g10+f24 | 27/42 | (19.1818, 19.1875) | famE (f24 = f_{2K−8}) |
   | +g20+f24 (新規) | 25/42 | (19.2000, 19.2105) | famE |
   | +g6+f26 | 12/42 | (19.3000, 19.3077) | famA コア g6 |
   | −f6+g10 | 9/42 | (19.3158, 19.3333) | famF (単独化) |
   | +g12+f24 | 5/42 | (19.3571, 19.3636) | famE |
   **famA コア法則は k=16 で破綻 (8/9)**: コア第 2 メンバー
   +g24+f26 (g_{2K−8}+f_{2K−6}) は **never-below に退出**
   (k=8..15 では 8/8 で条件付きだった)。g6 は存続 (12/42)。
   退出経路は always を経由しない直接 never 行き。
   famE ep− 構成員交代: k=15 {g10,g18,g12,g16,g14} →
   k=16 {g10 27/42, g20 25/42 (新規), g12 5/42}
   (g18/g16/g14 は never 行き)。famF は {g10,g18} → {g10} に単独化
   (−f6+g18 は両窓 never = **両窓条件付き現象は k=15 のみの
   1 点イベントとして終了**)。famG (−f8+gX) は条件付きデビューなし
   (全構成員 always・watch 継続)。
   rank(t) = 270 + #{条件付き below} (270..276) が全 42 spot で
   厳密成立 (t 単調)。ep− 条件付き数系列 1/1/4/7/4/4/7/10/**6**
   (k=8..16・単調でない)。
5. **ep+ below 構造 (famE の ep+ 再参入・窓中央ピーク型 rank)**:
   always-below **264** + conditional 3 + never 240 = 507。条件付き:
   - **+g8+f24** (famE・高 t 側): 27/39・cross ∈ (18.8462, 18.8500)。
     **famE の ep+ 再参入** (k=13 {g10,g12} → k=14 {g10,g16} →
     k=15 完全退避 → k=16 {g8})。空席は 1 点で解消・低 index
     メンバー (g8) での再参入は famA g4 (k=14) と同型。
     K2722 Notes の予測「ep+ 空席継続か」は **MISS** (再参入)。
   - **+g4+f26** (famA g4・高 t 側): 34/39・cross ∈ (18.7895, 18.8000)
     が**窓内に上昇** (k=14/15 は窓下端直上・非 below は最低 1 spot
     のみだったが、k=16 では最低 t 側 5 spot が above)。
     below 数系列 39/40 (k=14) → 39/40 (k=15) → **34/39** (k=16)。
   - **+g30+1** (= +g_{2K−2}+1・低 t 側): 20/39・below は最低 t 側
     20 spot (t ∈ [18.7647, 19.0769])。below 数系列 1 (k=11) → 7 →
     5 → 15 → 16 → **20** (k=16)。
   **rank(t) = 265 + #{条件付き below} は全 39 spot で厳密成立
   (rank 266..268) するが t 非単調・新形状 (窓中央ピーク)**:
   266@最低 t 側 5 spot (+g30+1 のみ) → 267 (+g4 追加) →
   **268@窓中央 8 spot (3 形式全部 below)** → 267@高 t 側 19 spot
   (+g30+1 脱退)。上昇→下降のピーク型は k=13..15 の dip 型と
   異なる初観測形状 (低 t 側 1 形式 + 高 t 側 2 形式の重なり)。
6. **always 系列 (k-ladder 第 12 点)**:
   ep− 15/26/40/57/77/96/116/143/173/202/232/**269**・
   ep+ 11/22/37/52/70/90/113/140/168/196/228/**264** (多項式則なし・
   第 12 差分は ep− +37・ep+ +36)。
7. **事前登録予測との突合 (K2722 claim Notes)**:
   - 的中: q0count(ep−) 1822・q0count(ep+) 2・達成値 507・MIN-FAMILY
     (g28−g32 / f32−f28・minCount 4)・+f30+1 高 t 側 (33/42)・
     +g30+1 低 t 側 (20/39・系列 →20)・famF ep− 構成員交代
     ({g10,g18} → {g10})・famA g4 ep+ below 数観察 (34/39)・
     g2 ep+ 参入なし (always)・rank 非単調の再発 (ただし形状は
     予想の多段 dip でなく窓中央ピーク)・C(66,5) = 8,936,928
     (スリップなし・xcheck subsetsOK true)。
   - **MISS 3 件 (いずれも構造的発見)**:
     (1) famE ep+ 空席は継続せず **g8 で再参入** (空席 1 点)。
     (2) −f6+g18 の両窓条件付きは **k=16 で両窓 never に終了**
     (1 点イベントだった)。
     (3) **famA コア法則が破綻** (g_{2K−8} メンバー +g24+f26 が
     never に退出・8/9)。コア法則は k=8..15 の有限則として
     正確に記録され、全称主張ではなかったため反例ではなく
     「有限法則の適用範囲確定」として処理。

## 実行方法

```sh
NSPOTS=999 node prescan30.js   # 全 81 spot (allOK true)
node xcheck30.js               # 独立実装 4 spot 再計算
```

## 検証

- 独立実装 xcheck30.js (再帰組合列挙 + model.js box5・増分 min/max なし):
  ep− 58/3・115/6、ep+ 319/17・248/13 の 4 spot で distinct・q0count・
  below・rank・minVal・minCount・minEqFormula すべて exact 一致
  (totalSubsets = 8,936,928 guard も PASS)。
- 決定性: 2 回実行 (NSPOTS=999)、ms フィールド除き byte 一致
  (outputs/determinism.txt・stripped sha256 両 run 同一)。
- kit script は公開済み s28-prescan kit からの k=16 パラメータ編集版
  (編集箇所: 窓 (π/60, π/61 / π/59, π/60)・原子 index (f32=30, g32=31,
  '1'=32)・宇宙サイズ 2244 (33 原子)・C(66,5)・予測値 (K2722 Notes +
  famE ep+ 空席 probe・−f6+g18 両窓 probe・famG watch probe)・
  xcheck spot)。

## ファイル

- `prescan30.js` (本体・2244 形式宇宙での同定込み)
- `xcheck30.js` (独立実装)
- `model.js` (既存 kit と verbatim・同一 sha256 56eaf81d…)
- `outputs/prescan30.json` (pretty 形で出版)
- `outputs/xcheck30.json`・`outputs/determinism.txt`
- `MANIFEST-sha256.txt`
## 訂正・開示 (2026-12-20 1920z セッション・boxq0 ラベル誤記)

出版済み outputs/prescan30.json の `windows.epminus.boxq0`・
`windows.epplus.boxq0` ラベルが誤記 (`+g2+g30` / `+f30+g30`) だった
ことを開示し、訂正版を出版した。**計算への影響はない**: prescan30.js
の計算は最初から正しい QG pin (boxq0Form = {i:1, j:31} = +g2+g32 /
{i:30, j:31} = +f32+g32・K2685 QG s≥6) を使用しており、誤記は
レポート部のラベル文字列 (251 行目) のみ。このラベル行は s32-prescan
kit (K2724) にもそのまま継承されていた (s32 kit は同日に別コミットで
訂正済み)。k=17..21 の各 prescan (+g34/+g36/+g38/+g40/+g42 系) と
同じ +g_{2k} 規約であり、K2723 本文の記述 (ep− = +g2+g32・
ep+ = +f32+g32) が正しい。

検証: ラベル 1 行を修正した prescan30.js を NSPOTS=999 で全 81 spot
再実行し、出版済み JSON と全フィールドを再帰比較した結果、差分は
**boxq0 ラベル 2 件 + elapsedMs 81 件のみ** (その他 0 件・
below/rank/q0count/min/achieved 系の全数値が完全再現)。訂正版
outputs/prescan30.json はこの再実行の出力 (pretty 形・出版版と
同一フォーマット)。elapsedMs は今回の実行の値に置き換わる
(決定性検証は elapsedMs 除き比較が慣例)。MANIFEST の
prescan30.js・outputs/prescan30.json の sha256 を更新した。
outputs/determinism.txt は元の 2 回実行の記録としてそのまま。
