# s22-prescan (s=22 両窓の q0 rank prescan + MIN-FAMILY 全窓検証)

fast lane s11, 2026-12-20 0830z task 8。K2715 (S20-PRESCAN) の直接継続。
50 点盤 (k=12)、C(50,5) = 2,118,760 部分集合を両窓の全既約有理 spot
B ≤ 20 (ep− 39 / ep+ 42・計 81 spot・1 億 7162 万評価) で BigInt 完全列挙。
予測は K2715 claim Notes に実行前に事前登録済み (すべて的中・下記)。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数**: ep− = **662** = 4·C(11,3)+2 (39/39 spot)、
   ep+ = **2** (42/42 spot)。k-ladder 第 8 点を全窓で確定
   (事前登録予測どおり)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **283** = 2k²−5、
   形式同定も 283 形式、全 81 spot で不変 (値→形式全単射・値重複 0)。
   K2701 系の k=12 実証: 1300 形式宇宙 (25 原子・support≤2・係数 {±1,±2})
   で universeMiss = 0 (k=11 の 1104 を超える初の拡張検証)。
   達成単原子形式は ±2 系のみで各 k = 12 個 (s=16/18/20 と同型)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 81 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f20+f24** (= f_{2K}−f_{2K−4}) 39/39 spot
   - ep+ 窓: **+g20−g24** (= g_{2K−4}−g_{2K}) 42/42 spot
   事前登録どおり。K2714 の 16 spot (k=6..11) → K2715 の 79 spot に続き
   k=12 全窓でも MIN-FAMILY 不変。
4. **ep− below 構造**: always-below **143** + conditional 4 + never 136
   (box 込み) = 283。条件付き (すべて高 t 側・t 単調):
   | 形式 | below/39 | cross bracket |
   |---|---|---|
   | **+f22+1** (= +f_s+1・事前登録) | 33/39 | (14.0625, 14.0667) |
   | +g6+f18 | 31/39 | (14.0714, 14.0769) |
   | +g16+f18 | 28/39 | (14.0909, 14.1000) |
   | −f4+g6 | 16/39 | (14.1765, 14.1818) |
   +f_s+1 条件付き系列は s=8..22 で **9/9**。
   k=11 の 7 条件付き (g6/g8/g12/g14+f16 系・−f4+g14) から
   **4 に減少**・gX+f_{2K−6} 系の構成員は k=12 では {g6, g16} に変化
   (k=11 は {g6, g8, g12, g14})。−f4+g6 は k=9..12 で存続。
   rank(t) = 144 + #{条件付き below} (144..148) が全 39 spot で厳密成立
   (t 単調)。
5. **ep+ below 構造**: always-below **140** + conditional 1 + never 142
   = 283。条件付きは **+g22+1** のみ (= +g_{2K−2}+1・ep− の
   +f_{2K−2}+1 の g 版鏡像・事前登録どおり出現)。below は最低 t 側
   **7/42 spot** (41/3, 260/19, 219/16, 178/13, 137/10, 233/17, 96/7・
   t ∈ [13.6667, 13.7143])、cross ∈ (13.7143, 13.7222)。
   k=11 (1/42) と同じ**低 t 側**で、below spot 数は 1 → 7 に増加。
   rank(t) = 141 + #{条件付き below} (141..142)。
6. **always 系列 (k-ladder 第 8 点)**: ep− 15/26/40/57/77/96/116/**143**・
   ep+ 11/22/37/52/70/90/113/**140** (多項式則なし・両系列の第 8 差分
   はともに +27)。

## 事前登録予測との突合 (K2715 claim Notes)

- q0count(ep−) = 4·C(11,3)+2 = 662 → **的中** (39/39)
- q0count(ep+) = 2 → **的中** (42/42)
- 達成値 2k²−5 = 283 → **的中** (81/81)
- MIN-FAMILY ep+ = g20−g24 / ep− = f24−f20 (minCount 4) → **的中** (81/81)
- +f22+1 条件付き (高 t 側) → **的中** (33/39)
- +g22+1 (= +g_{2K−2}+1) の ep+ 条件付き出現 → **的中** (7/42・低 t 側)

## 実行方法

```sh
NSPOTS=999 node prescan22.js   # 全 81 spot (allOK true)
node xcheck22.js               # 独立実装 4 spot 再計算
```

## 検証

- 独立実装 xcheck22.js (再帰組合列挙 + model.js box5・増分 min/max なし):
  ep− 57/4・14/1、ep+ 55/4・111/8 の 4 spot で distinct・q0count・
  below・rank・minVal・minCount・minEqFormula すべて exact 一致。
- 決定性: 2 回実行 (NSPOTS=999)、ms フィールド除き byte 一致
  (outputs/determinism.txt)。
- セッション中の sandbox リセット後、kit は公開済み s20-prescan kit の
  script から verbatim 再構築して再実行した (script sha256 は同一・
  全数値結果も再現・xcheck22.json は byte 同一)。

## ファイル

- `prescan22.js` (本体・1300 形式宇宙での同定込み)
- `xcheck22.js` (独立実装)
- `model.js` (既存 kit と verbatim・同一 sha256 56eaf81d…)
- `outputs/prescan22.json` (pretty 形で出版・compact 形は 64KB 読み取り
  上限を超えるため)
- `outputs/xcheck22.json`・`outputs/determinism.txt`
- `MANIFEST-sha256.txt`
