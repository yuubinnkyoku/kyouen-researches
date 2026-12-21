# famdebut-atlas (条件付き形式族の atom レベル cross atlas・全形式宇宙 below 分類 k=8..30・漸近分類法則)

fast lane s11, 2026-12-20 1210z。claim
(research/claims/2026-12-20-1210z-famdebut-atlas-claim.md・commit fafe5cda
12:23Z push) に実行前に事前登録した成果物。K2718 (CROSS-ATLAS) の
「他の条件付き形式の cross の atlas 化」を全形式宇宙に拡張し、
K2719 (COND-MIGRATION) の family ladder を k=8..30 両窓で再計算・
漸近法則化したもの。

## 手法 (spot 独立性・開示)

1. **atom レベル below 分類 (新規手法・部分集合列挙なし)**:
   形式値と pin 値 (ep− = +g2+g{2K} / ep+ = +f{2K}+g{2K}・K2685 QG) の
   BigInt 比較は、両者の N^k·√2 共通因子をくくり出すと θ のみの
   trig 比較に帰着し、**cross は (k, 形式) ごとに窓内単一 t\***
   (spot 依存しない)。よって分類 (always-below / conditional /
   never-below) は窓内全既約有理 spot (B ≤ 20・prescan kits と同一
   pickSpots 規約) で BigInt 厳密に計算し、cross bracket は float
   二分 (60 iter・float であることを出力で明示)。
   k=20 の全 below 構造が部分集合列挙なしに再現できる
   (s38 prescan の 1 spot あたり 2.8-3.2 秒・sum 240.6 秒に対し
   atom レベル分類は約 0.7 秒・~1/1000 コスト)。
2. **achieve モード (独立検証)**: 各 k 各窓 1 spot で C(4k+2,5)
   完全列挙 (prescan kits と同一の 5 重ループ + 増分 min/max) で
   達成値集合・q0count・MIN-FAMILY を第一原理から独立計算
   (k=8..30 両窓・総 22 億 8507 万評価)。
3. **validate モード**: k=8..19 の出版済み条件付き観測
   (K2709/K2710/K2714/K2719/K2721..K2726) の形式集合・below 数・
   bracket を全件再現要求 → **allOK = true** (12/12 k)。
4. **predictions モード**: k=20..30 の予測 (claim 事前登録)。
5. **bigk モード**: K=40/70/100 の family 分類を float 全窓分類で
   機械照合 (漸近法則の [COMPUTED] support)。

## 結果

### A. k=20 は K2727 (s38 prescan・並走セッション) と完全一致 (相互独立検証)

- 達成条件付き **15 形式・15 below 数がすべて完全一致**
  (ep− 10 形式: +g8+f32 40/41・+g30+f32 39/41・−f6+g8 39/41・
  +f38+1 35/41・−f6+g30 35/41・+g14+f30 32/41・+g24+f30 29/41・
  −f8+g14 15/41・+g16+f30 12/41・+g22+f30 9/41。
  ep+ 5 形式: +g26+f30 34/39・+g12+f30 23/39・−f6+g30 33/39・
  +g4+f34 27/39・+g38+1 18/39)。
- distinct = 795 = 2k²−5・q0count(ep−) = 3878 = 4·C(19,3)+2・
  q0count(ep+) = 2・MIN-FAMILY ep− = −f36+f40 / ep+ = +g36−g40
  (minCount 4)・universeMiss 0 も一致。
- 両セッションの予測は相互に事前登録済み (本 claim fafe5cda は
  12:23Z push・s38 claim は 1130z) で、手法は完全独立
  (部分集合列挙 vs atom レベル分類)。k=20 の below 構造は
  二重に独立検証された。

### B. 達成形式集合の 7 形式窓依存 involution (新規・k=8..30 全 23 点)

達成形式集合 (2k²−5 形式) は窓依存で、ep−/ep+ でちょうど 7 形式ずつ
が入れ替わる。入れ替えは **rung 記法 X = 2K で k 普遍の同一 7 対
パターン** (k=8..30 全 23 点で機械検証済み・MIN-FAMILY 両窓形式は
この involution のメンバー):

| # | ep− のみ | ep+ のみ |
|---|---|---|
| 1 | +2g{X−2} | +2f{X−2} |
| 2 | +f{X−4}+g{X−4} | +f{X−4}+f{X} |
| 3 | +g{X−4}+g{X} | +f{X}+g{X} |
| 4 | −f{X−10}+g{X} | +f{X}−g{X} |
| 5 | −f{X−6}+g{X−2} | +g{X−4}−g{X} |
| 6 | −f{X−4}+f{X} | −f{X−10}+f{X−4} |
| 7 | −f{X−4}+g{X−4} | −f{X−6}+f{X−2} |

MIN-FAMILY: ep− = −f{X−4}+f{X} (#6 LHS)・ep+ = +g{X−4}−g{X}
(#5 RHS)。#3 の ep+ 側 +f{X}+g{X} は ep+ pin 自身
(q0count = 2 で達成)。

### C. ep− never⊆achieved / ep+ 3 形式 law (新規・k=8..30 全 23 点)

- **ep−**: never-below 宇宙形式はすべて達成されている
  (never ⊆ achieved・全 k で厳密)。
- **ep+**: never-below 宇宙形式のうち未達成はちょうど 3 形式で、
  k 普遍: **{+2·1, +f{X−4}+g{X−4}, +f{X−2}+g{X−2}}**
  (全 k=8..30 で機械検証済み。+f{X−4}+g{X−4} は involution #2 の
  ep− 側メンバー)。

### D. k-ladder の k=21..30 延長 (achieve モード・各窓 1 spot 完全列挙)

k=8..20 (出版済み) を超える 9 点を新規確定 (各窓 1 spot・
C(86,5)=34,826,302 (k=21) 〜 C(122,5)=190,578,024 (k=30)):

| k | distinct | q0count(ep−) | q0count(ep+) | MIN-FAMILY ep− / ep+ | universeMiss |
|---|---|---|---|---|---|
| 21 | 877 | 4562 | 2 | −f38+f42 / +g38−g42 | 0 |
| 22 | 963 | 5322 | 2 | −f40+f44 / +g40−g44 | 0 |
| 23 | 1053 | 6162 | 2 | −f42+f46 / +g42−g46 | 0 |
| 24 | 1147 | 7086 | 2 | −f44+f48 / +g44−g48 | 0 |
| 25 | 1245 | 8098 | 2 | −f46+f50 / +g46−g50 | 0 |
| 26 | 1347 | 9202 | 2 | −f48+f52 / +g48−g52 | 0 |
| 27 | 1453 | 10402 | 2 | −f50+f54 / +g50−g54 | 0 |
| 28 | 1563 | 11702 | 2 | −f52+f56 / +g52−g56 | 0 |
| 29 | 1677 | 13106 | 2 | −f54+f58 / +g54−g58 | 0 |
| 30 | 1795 | 14618 | 2 | −f56+f60 / +g56−g60 | 0 |

- distinct = 2k²−5 (23/23 点)・q0count(ep−) = 4·C(k−1,3)+2
  (23/23 点・k=8..30 全点で公式成立)・q0count(ep+) = 2
  (23/23 点)・MIN-FAMILY minCount = 4 (23/23 点)・ambiguous = 0。
- **エピステミック注記**: k=21..30 は各窓 1 spot での完全列挙
  (窓内定数性は k≤20 で全 spot 検証済み・k≥21 は [CONJECTURED]。
  s40 prescan (k=21) は本表を事前登録予測として検証できる)。

### E. below 分類の全 k 表 (atlas モード・全 spot)

always-below 達成形式数 (achAlways)・条件付き達成形式数
(achCond)・never (達成) = distinct − achAlways − achCond:

| k | ep− spots | ep− achAlways | ep− achCond | ep+ spots | ep+ achAlways | ep+ achCond |
|---|---|---|---|---|---|---|
| 8 | 39 | 57 | 1 | 43 | 52 | 2 |
| 9 | 44 | 77 | 1 | 39 | 70 | 4 |
| 10 | 41 | 96 | 4 | 43 | 90 | 3 |
| 11 | 37 | 116 | 7 | 42 | 113 | 1 |
| 12 | 39 | 143 | 4 | 42 | 140 | 1 |
| 13 | 42 | 173 | 4 | 36 | 168 | 3 |
| 14 | 44 | 202 | 7 | 40 | 196 | 4 |
| 15 | 40 | 232 | 10 | 40 | 228 | 3 |
| 16 | 42 | 269 | 6 | 39 | 264 | 3 |
| 17 | 42 | 309 | 4 | 44 | 303 | 4 |
| 18 | 46 | 352 | 4 | 41 | 342 | 8 |
| 19 | 39 | 392 | 8 | 42 | 383 | 7 |
| 20 | 41 | 431 | 10 | 39 | 425 | 5 |
| 21 | 41 | 481 | 7 | 43 | 475 | 5 |
| 22 | 35 | 530 | 9 | 42 | 524 | 6 |
| 23 | 42 | 580 | 14 | 41 | 574 | 5 |
| 24 | 42 | 633 | 15 | 35 | 628 | 3 |
| 25 | 42 | 693 | 9 | 41 | 686 | 5 |
| 26 | 39 | 752 | 11 | 41 | 747 | 4 |
| 27 | 42 | 818 | 7 | 39 | 807 | 9 |
| 28 | 41 | 875 | 16 | 46 | 868 | 7 |
| 29 | 45 | 945 | 11 | 41 | 935 | 8 |
| 30 | 39 | 1014 | 9 | 42 | 1005 | 8 |

条件付き全リスト (形式・below/above・cross bracket・crossT) は
outputs/famatlas.json・outputs/predictions.json 参照
(k=21..30 の達成条件付きリストは s40+ prescan の事前登録予測)。

### F. 漸近分類法則 [CONJECTED] + big-k 照合 [COMPUTED]

K→∞ で family F_j = +g_{2r}+f_{2K−4−2j} (m = K−r)・
B_c = −f_{2c}+g_{2r} の below 分類が O(1/K) 展開で導出でき、
K=40/70/100 の float 全窓分類と照合した
(solid 枝の不一致 41 → 9 → 3 に単調収束・残りはすべて
r ≲ √K の遷移帯メンバー F_j:r=j+2・B_c:r=c+1 の鏡像追跡):

- F_j: 両窓 solid always ⟺ r ≤ j ∨ m ≤ j+1・solid never ⟺
  j+2 ≤ r ≤ K−j−3。第 2 次項: m = j+2 → always (j ≥ 1 両窓・
  j=0 は ep− always / ep+ never)。境界 r = j+1: ep− は always・
  ep+ は always→conditional→never へ遷移 (flip k は j とともに
  増大: j=0 は k<8・j=1 は k=14・j=2 は k∈(30,70)・
  j=3 は k∈(70,100))。
- B_c: ep− always ⟺ r ≤ c ∨ m ≤ c (m=c+1 も k≥2c+1 から always)・
  never ⟺ c+1 ≤ r ≤ K−c−2。ep+ always ⟺ r ≤ c−1 ∨ m ≤ c+1
  (r=c も c≥2 から always)・never ⟺ c+1 ≤ r ≤ K−c−2。
- famD (+f{2K−2}+1): ep+ は never (全計算 k)・ep− は境界
  (cross は窓 lo-t 端へ収束・below 率 → 100% = always 極限・
  k=8..30 で条件付き・crossT ≈ cot(π(K+1)/(4K²)))。
- famC (+g{2K−2}+1): ep− は never (全計算 k)・ep+ は境界
  (k ≤ 10 always → k ≥ 11 conditional・below 率は 1 → 31/42 →
  93% と増加し always 極限・cross は lo-t 端へ収束)。
- **谷間形式**: famC ep+ と −f6+g30 ep+ は非単調
  (bracket [maxAbove, minBelow] 逆転・crossT = null)。
  s38 (K2727) の「谷間形式」発見と整合。

### G. q0count 定義の明確化

q0count は pin 値の **重複度 (当該値を取る 5-subset 数)** であり
below 値数ではない (s16 kit の q0count-s8-check.js の実装基準を
踏襲・ep+ q0count = 2 は全 k=8..30 で一定)。

## 実行方法

```sh
node famatlas.js            # 全モード (atlas+achieve+validate+predictions+bigk)
node famatlas.js atlas      # below 分類 k=8..30 両窓全 spot
node famatlas.js achieve    # 1 spot/窓 完全列挙 (チャンク実行は下記)
node famatlas.js validate   # k=8..19 出版観測の全件再現
node famatlas.js predictions# k=20..30 予測
node famatlas.js bigk       # K=40/70/100 family 分類
# achieve チャンク実行 (k≥22 は 300 秒上限を超えるため):
FAM_KMIN=22 FAM_KMAX_ACHIEVE=25 FAM_ACHIEVE_OUT=achieve_22_25.json node famatlas.js achieve
# マージ (純粋な JSON 部品結合・値の変更なし):
node -e "const fs=require('fs');const a=require('./outputs/achieve.json');const b=require('./outputs/achieve_22_25.json');fs.writeFileSync('./outputs/achieve.json',JSON.stringify(Object.assign({},a,b),null,1))"
```

## 検証

- validate allOK = true: k=8..19 の出版済み条件付き観測
  (形式集合・below 数・bracket) を全件再現 (第一原理からの再計算で
  公開 JSON の集計に依存しない)。
- k=20 は K2727 (s38 prescan・独立手法・19 億 4283 万評価) と
  15 形式・15 below 数・MIN-FAMILY・q0count・distinct が完全一致
  (相互独立検証・予測は相互に事前登録)。
- 決定性: 全 5 出力 JSON を 2 回の独立実行で生成し byte 一致
  (outputs/determinism.txt・JSON に時刻フィールドなし・raw byte比較)。
- famatlas.js の係数 2 単一形式 (±2X) の評価バグは開発中に発見・
  修正済み (不足値はすべて 2g_{2r}/2f_{2K} で宇宙内形式)。
  最終版では universeMiss = 0・ambiguous = 0 (全 k 両窓)。

## ファイル

- `famatlas.js` (本体・5 モード・FAM_KMIN/FAM_KMAX_ACHIEVE/
  FAM_ACHIEVE_OUT/FAM_NSPOTS 環境変数対応)
- `model.js` (既存 kit と verbatim・同一 sha256 56eaf81d…)
- `outputs/famatlas-parts/famatlas-k08-16.json` … `famatlas-k28-30.json`
  (below 分類 k=8..30 両窓全 spot・5 部。マージで単一 famatlas.json
  (2,277,852 bytes・sha256 77bdf918…) と同一のオブジェクトを再構成:
  `node -e "const fs=require('fs');const o={};for(const p of ['k08-16','k17-21','k22-24','k25-27','k28-30'])Object.assign(o,JSON.parse(fs.readFileSync('outputs/famatlas-parts/famatlas-'+p+'.json')));fs.writeFileSync('famatlas.json',JSON.stringify(o,null,1))"`)
- `outputs/achieve.json` (1 spot/窓 完全列挙 k=8..30 両窓)
- `outputs/validate.json` (k=8..19 出版観測再現・allOK=true)
- `outputs/predictions.json` (k=20..30 事前登録予測)
- `outputs/bigk.json` (K=40/70/100 family 分類・法則照合)
- `outputs/determinism.txt`
- `MANIFEST-sha256.txt`
