# s24-prescan (s=24 両窓の q0 rank prescan + MIN-FAMILY 全窓検証)

fast lane s11, 2026-12-20 0830z task 9。K2716 (S22-PRESCAN) の直接継続。
54 点盤 (k=13)、C(54,5) = 3,162,510 部分集合を両窓の全既約有理 spot
B ≤ 20 (ep− 42 / ep+ 36・計 78 spot・2 億 4668 万評価) で BigInt 完全列挙。
予測は K2716 claim Notes に実行前に事前登録済み。
**注意**: K2716 Notes の予測「達成値 337」は算術スリップ
(2k²−5 = 2·169−5 = **333** が法則値・系列 45/67/…/283/333)。
本 run は法則値 333 を検証し、スリップは出版時に開示・記録した。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数**: ep− = **882** = 4·C(12,3)+2 (42/42 spot)、
   ep+ = **2** (36/36 spot)。k-ladder 第 9 点を全窓で確定。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **333** = 2k²−5、
   形式同定も 333 形式、全 78 spot で不変 (値→形式全単射・値重複 0)。
   K2701 系の k=13 実証: 1512 形式宇宙 (27 原子・support≤2・係数 {±1,±2})
   で universeMiss = 0 (k=11 (1104)・k=12 (1300) に続き 3 点目の拡張検証)。
   達成単原子形式は ±2 系のみで各 k = 13 個。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 78 spot で大域最小は
   **ちょうど 4 subset**・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f22+f26** (= f_{2K}−f_{2K−4}) 42/42 spot
   - ep+ 窓: **+g22−g26** (= g_{2K−4}−g_{2K}) 36/36 spot
   事前登録どおり。k=6..13 で MIN-FAMILY 不変 (全称化は [CONJECTURED])。
4. **ep− below 構造**: always-below **173** + conditional 4 + never 156
   (box 込み) = 333。条件付き (すべて高 t 側・t 単調):
   | 形式 | below/42 | cross bracket |
   |---|---|---|
   | **+f24+1** (= +f_s+1・事前登録) | 31/42 | (15.3333, 15.3500) |
   | +g6+f20 | 24/42 | (15.3846, 15.3889) |
   | +g18+f20 | 18/42 | (15.4286, 15.4375) |
   | −f4+g6 | 5/42 | (15.5385, 15.5455) |
   +f_s+1 条件付き系列は s=8..24 で **10/10**。
   g_{2r}+f_{2K−6} 系の構成員は k=13 で {g6, g18}
   (k=11 {g6,g8,g12,g14}・k=12 {g6,g16})。**コア {g6, g_{2K−8}} は
   k=11..13 で存続** (g14/g16/g18 = g_{2K−8})。−f4+g6 は k=9..13 で存続。
   rank(t) = 174 + #{条件付き below} (174..178) が全 42 spot で厳密成立
   (t 単調)。
5. **ep+ below 構造 (初の両側混在)**: always-below **168** +
   conditional 3 + never 162 = 333。条件付き:
   - **+g10+f18** (高 t 側・新規): 32/36、cross ∈ (14.95, 15.0)
   - **+g12+f18** (高 t 側・新規): 30/36、cross ∈ (15.05, 15.0526)
   - **+g24+1** (= +g_{2K−2}+1・低 t 側): 5/36・below は最低 t 側
     5 spot (254/17, 269/18, 284/19, 299/20, 15/1・t ∈ [14.9412, 15.0])、
     cross ∈ (15.0, 15.05)。below 数系列 1 (k=11) → 7 (k=12) →
     **5 (k=13)** (非単調)。cross の窓内相対位置は ~0-4% (k=11) →
     16-19% (k=12) → **19-35% (k=13)** と窓の深部へ移動。
   高 t 側の g_{2r}+f_{2K−8} 系 (f18 = f_{2·13−8}) は **k ≤ 10 以来の
   ep+ 高 t 側条件付きの再出現**。k=11/12 は低 t 側のみ・k=13 は両側。
   **rank(t) = 169 + #{条件付き below} は全 36 spot で厳密成立するが
   t 非単調** (170@最低 4 spot → 171@15/1 → 170@(15.0,15.05) → 171@高 t)。
   **rank の t 非単調は k-ladder で初観測** (両側条件付きの重なり機構)。
6. **always 系列 (k-ladder 第 9 点)**:
   ep− 15/26/40/57/77/96/116/143/**173**・
   ep+ 11/22/37/52/70/90/113/140/**168** (多項式則なし・第 9 差分
   は ep− +30・ep+ +28)。
7. **事前登録予測との突合 (K2716 claim Notes)**:
   q0count(ep−) 882・q0count(ep+) 2・MIN-FAMILY (g22−g26 / f26−f22・
   minCount 4)・+f24+1 (高 t 側)・+g24+1 (ep+ 低 t 側出現) は
   **的中**。達成値の登録値 337 は**算術スリップ**で法則値 333 が
   **的中** (スリップの検証も兼ねた開示)。

## 実行方法

```sh
NSPOTS=999 node prescan24.js   # 全 78 spot (allOK true)
node xcheck24.js               # 独立実装 4 spot 再計算
```

## 検証

- 独立実装 xcheck24.js (再帰組合列挙 + model.js box5・増分 min/max なし):
  ep− 46/3・31/2、ep+ 299/20・76/5 の 4 spot で distinct・q0count・
  below・rank・minVal・minCount・minEqFormula すべて exact 一致。
- 決定性: 2 回実行 (NSPOTS=999)、ms フィールド除き byte 一致
  (outputs/determinism.txt)。
- kit script は公開済み s22-prescan kit からの k=13 パラメータ編集版
  (編集箇所: 窓・原子 index・宇宙サイズ・予測値・xcheck spot)。

## ファイル

- `prescan24.js` (本体・1512 形式宇宙での同定込み)
- `xcheck24.js` (独立実装)
- `model.js` (既存 kit と verbatim・同一 sha256 56eaf81d…)
- `outputs/prescan24.json` (pretty 形で出版)
- `outputs/xcheck24.json`・`outputs/determinism.txt`
- `MANIFEST-sha256.txt`
