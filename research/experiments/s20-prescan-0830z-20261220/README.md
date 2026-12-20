# s20-prescan (s=20 両窓の q0 rank prescan + MIN-FAMILY 全窓検証)

fast lane s11, 2026-12-20 0830z task 7。K2714 (k11-anchor) の直接継続。
46 点盤 (k=11)、C(46,5) = 1,370,754 部分集合を両窓の全既約有理 spot
B ≤ 20 (ep− 37 / ep+ 42・計 79 spot・1 億 829 万評価) で BigInt 完全列挙。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数**: ep− = **482** = 4·C(10,3)+2 (37/37 spot)、
   ep+ = **2** (42/42 spot)。k-ladder 第 7 点を全窓で確定
   (K2714 anchor の 4 spot は本 scan の部分集合・below 値も完全整合)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **237** = 2k²−5、
   形式同定も 237 形式、全 79 spot で不変 (値→形式全単射・値重複 0)。
   K2701 系の k=11 実証: 1104 形式宇宙 (23 原子・support≤2・係数 {±1,±2})
   で universeMiss = 0。達成単原子形式は ±2 系のみで各 k = 11 個
   (s=16/s=18 と同型)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 79 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f18+f22** (= f_{2K}−f_{2K−4}) 37/37 spot
   - ep+ 窓: **+g18−g22** (= g_{2K−4}−g_{2K}) 42/42 spot
   K2714 の 16 spot から 79 spot へ拡張。
4. **ep− below 構造**: always-below **116** + conditional 7 + never 114
   (box 込み) = 237。条件付き (すべて高 t 側・t 単調):
   | 形式 | below/37 | cross bracket |
   |---|---|---|
   | +g6+f16 | 32/37 | (12.7368, 12.75) |
   | +g14+f16 | 31/37 | (12.75, 12.7647) |
   | **+f20+1** (= +f_s+1・事前登録) | 26/37 | (12.7895, 12.80) |
   | −f4+g6 | 26/37 | (12.7895, 12.80) |
   | −f4+g14 | 17/37 | (12.8571, 12.8667) |
   | +g8+f16 | 5/37 | (12.9375, 12.9412) |
   | +g12+f16 | 1/37 | (12.95, 13.0) |
   rank(t) = 117..124 が t 単調で
   rank(t) = 117 + #{cross < t} が成立 (+f20+1 と −f4+g6 は同一
   bracket 内で交差し rank が 2 段飛び)。
5. **ep+ below 構造**: always-below **113** + conditional 1 + never 123
   = 237。条件付きは **+g20+1** のみ・below は最低 spot 223/18
   (t = 12.3889・窓下端直上) の 1/42 spot のみ、cross ∈ (12.3889, 12.4)。
   **k ≤ 10 の ep+ 条件付き (高 t 側) と逆の低 t 側出現** (新規)。
   +g20+1 = +g_{2K−2}+1 は ep− の +f20+1 = +f_{2K−2}+1 の g 版鏡像。
   rank は 114 一定 (最低 spot のみ 115)。
6. **always 系列 (k-ladder)**: ep− 15/26/40/57/77/96/**116**・
   ep+ 11/22/37/52/70/90/**113** (第 7 点・多項式則なしのまま)。

## K2714 anchor との整合

51/4 (12.75) → below 117 = 116+1 (+g6+f16 のみ交差済み)・
13/1 → 123 = 116+7 (全条件付きが交差済み)・
ep+ 25/2・62/5 → 113 (条件付き未トリガー)。
K2714 の belowPinDistinct 観測をすべて説明。

## 実行方法

```sh
NSPOTS=999 node prescan20.js   # 全 79 spot (allOK true)
node xcheck20.js               # 独立実装 4 spot 再計算
```

## 検証

- 独立実装 xcheck20.js (再帰組合列挙 + model.js box5・増分 min/max なし):
  ep− 51/4・13/1、ep+ 25/2・62/5 の 4 spot で distinct・q0count・
  below・rank・minVal・minCount・minEqFormula すべて exact 一致。
- 決定性: 2 回実行 (NSPOTS=999)、ms フィールド除き byte 一致
  (outputs/determinism.txt)。

## ファイル

- `prescan20.js` (本体・1104 形式宇宙での同定込み)
- `xcheck20.js` (独立実装)
- `model.js` (既存 kit と verbatim・同一 sha256 56eaf81d…)
- `outputs/prescan20.json`・`outputs/xcheck20.json`・`outputs/determinism.txt`
- `MANIFEST-sha256.txt`
