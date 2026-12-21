---
id: K2728
title: "有限計算 FAMDEBUT ATLAS (条件付き形式族の atom レベル cross atlas・全形式宇宙 below 分類 k=8..30 両窓) [COMPUTED]: 形式値と pin 値 (K2685 QG) の BigInt 比較は N^k·√2 因子でくくり出せば θ のみの trig 比較に帰着し cross は (k, 形式) ごとに窓内単一 t* で spot 独立 (新規手法・部分集合列挙なし・k=20 全 below 構造を s38 prescan の ~1/1000 コストで再現)。これにより support≤2・係数 {±1,±2} 全形式宇宙 (4(2k+1)(k+1) 形式・k=20 で 3444) の always-below/conditional/never 分類を k=8..30 両窓 (B≤20 全既約 spot・1885 (窓,spot) 分類) で計算し、achieve モード (各窓 1 spot C(4k+2,5) 完全列挙・総 22 億 8507 万評価) で達成集合を独立算出、validate モードで k=8..19 の出版済み条件付き観測を全件再現 (allOK=true)。**k=20 は K2727 (s38 prescan・独立手法・19 億 4283 万評価) と達成条件付き 15 形式・15 below 数・MIN-FAMILY・q0count・distinct が完全一致 (相互独立検証・両セッションの予測は相互に事前登録)**。**新規構造 3 件 (いずれも k=8..30 全 23 点で機械検証)**: (1) **達成形式集合の 7 形式窓依存 involution**: 達成形式集合 (2k²−5 形式) は ep−/ep+ でちょうど 7 形式ずつ入れ替わり、rung 記法 X=2K で k 普遍の同一 7 対パターン (+2g{X−2}↔+2f{X−2}・+f{X−4}+g{X−4}↔+f{X−4}+f{X}・+g{X−4}+g{X}↔+f{X}+g{X}・−f{X−10}+g{X}↔+f{X}−g{X}・−f{X−6}+g{X−2}↔+g{X−4}−g{X}・−f{X−4}+f{X}↔−f{X−10}+f{X−4}・−f{X−4}+g{X−4}↔−f{X−6}+f{X−2})。MIN-FAMILY 両窓形式 (ep− = −f{X−4}+f{X}・ep+ = +g{X−4}−g{X}) はこの involution のメンバー (#6 LHS・#5 RHS)。#3 の ep+ 側 +f{X}+g{X} は ep+ pin 自身 (q0count=2 で達成)。(2) **ep− では never-below 宇宙形式はすべて達成** (never ⊆ achieved・全 k で厳密)・**ep+ では未達成 never-below はちょうど 3 形式 {+2·1, +f{X−4}+g{X−4}, +f{X−2}+g{X−2}}** (k 普遍・+f{X−4}+g{X−4} は involution #2 の ep− 側メンバー)。(3) **k-ladder の k=21..30 延長** (各窓 1 spot 完全列挙・新規 9 点): distinct = 2k²−5・q0count(ep−) = 4·C(k−1,3)+2 (k=8..30 全 23 点で公式成立・21..30 点は 4562/5322/6162/7086/8098/9202/10402/11702/13106/14618)・q0count(ep+) = 2 (全点)・MIN-FAMILY minCount = 4 (k=6..30 で 25 点・全称化は K2714 と同じく [CONJECTURED])・universeMiss = 0・ambiguous = 0。**漸近分類法則 [CONJECTURED] + K=40/70/100 機械照合 [COMPUTED]**: F_j = +g_{2r}+f_{2K−4−2j} (m=K−r) は両窓 solid always ⟺ r≤j ∨ m≤j+1・solid never ⟺ j+2≤r≤K−j−3 (第 2 次項 m=j+2 → always (j≥1 両窓・j=0 は ep− always/ep+ never)・境界 r=j+1 は ep− always・ep+ は always→conditional→never 遷移で flip k は j とともに増大: j=0 k<8・j=1 k=14・j=2 k∈(30,70)・j=3 k∈(70,100))。B_c = −f_{2c}+g_{2r} は ep− always ⟺ r≤c ∨ m≤c・never ⟺ c+1≤r≤K−c−2・ep+ always ⟺ r≤c−1 ∨ m≤c+1・never ⟺ c+1≤r≤K−c−2。famD (+f{2K−2}+1) は ep+ never・ep− 境界 (cross は窓 lo-t 端へ収束・below 率→100% = always 極限・k=8..30 で条件付き)。famC (+g{2K−2}+1) は ep− never・ep+ 境界 (k≤10 always → k≥11 conditional・below 率 1→31/42→93% と増加)。famC ep+ と −f6+g30 ep+ は谷間形式 (非単調・bracket 逆転・crossT=null・K2727 の谷間形式と整合)。q0count は pin 値の重複度 (subset 数) であり below 値数ではない (s16 kit 実装基準の明確化)。決定性: 全 5 出力 JSON 2 回実行 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- conditional-forms
- cond-migration
- cross-atlas
- min-family
- rank-structure
- rational-spot
- asymptotic-law
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g{2K}・ep+ = +f{2K}+g{2K}) は定理 QG の s≥6 両行から適用。cross の spot 独立性 (単一 t*) の導出にも QG の閉形式を使用
- type: depends_on
  target: K2701
  note: GEN-K-ATOMID の有限形式宇宙 (support≤2・係数 {±1,±2}・4(2k+1)(k+1) 形式) を全分類の対象として使用。k=8..30 両窓で universeMiss 0・ambiguous 0
- type: extends
  target: K2718
  note: CROSS-ATLAS の「他の条件付き形式の cross の atlas 化」を全形式宇宙・全 k=8..30 両窓に拡張 (+f{2K−2}+1 の cross 局所化を一般形式の cross atlas に一般化)
- type: extends
  target: K2719
  note: COND-MIGRATION の family ladder (famA..famH) を第一原理再計算で k=8..30 に延長し、F_j/B_c の漸近分類法則 ([CONJECTURED] + K=40/70/100 照合) として精密化
- type: extends
  target: K2725
  note: S34-PRESCAN (k=18) の出版観測を validate モードで全件再現 (allOK)。以降の k-ladder 行の分類表を供給
- type: extends
  target: K2726
  note: S36-PRESCAN (k=19) の出版観測を validate モードで全件再現 (allOK)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4) の両窓形式が 7 形式 involution のメンバーであることを特定し、k=21..30 の 9 点を追加 (k=6..30 で 25 点・全称化は引き続き [CONJECTURED])
- type: related
  target: K2727
  note: S38-PRESCAN (k=20) との完全一致 (達成条件付き 15 形式・15 below 数・MIN-FAMILY・q0count・distinct)。両セッションの予測は相互に事前登録 (本 item の claim fafe5cda は 12:23Z push) で手法は完全独立 (部分集合列挙 vs atom レベル分類)・k=20 の below 構造は二重に独立検証された。s38 の次回レジューム (k=21 予測) は本 item の k=21 行 (q0count 4562・distinct 877・MIN-FAMILY g38−g42/f42−f38・条件付き 7+5 形式) が事前登録予測を供給
- type: related
  target: K2712
  note: ep− q0count = 4·C(k−1,3)+2 が k=21..30 でも成立 (23/23 点・ただし k≥21 は各窓 1 spot)
- type: related
  target: K2713
  note: ep+ q0count = 2 が k=21..30 でも成立 (23/23 点・同上)
artifacts:
- path: research/experiments/famdebut-atlas-1210z-20261220/famatlas.js
  role: verification-script
  note: 5 モード (atlas/achieve/validate/predictions/bigk)。atom レベル below 分類 (BigInt 厳密・cross bracket は float 二分 60 iter で labelled)・achieve は prescan kits と同一構造の 5 重ループ完全列挙 (FAM_KMIN/FAM_KMAX_ACHIEVE/FAM_ACHIEVE_OUT チャンク実行対応)
- path: research/experiments/famdebut-atlas-1210z-20261220/outputs/famatlas-parts/famatlas-k08-16.json
  role: data
  note: k=8..30 両窓全 spot の always/conditional/never 分類 (条件付きは below/above・bracket・crossT 付き)・5 部 (k08-16/k17-21/k22-24/k25-27/k28-30) で出版 (出版チャネルのサイズ制約のため・Object.assign マージで単一 famatlas.json (2,277,852 bytes・sha256 77bdf918…) と JSON 等価・kit README にマージ手順)
- path: research/experiments/famdebut-atlas-1210z-20261220/outputs/achieve.json
  role: data
  note: 各窓 1 spot C(4k+2,5) 完全列挙 (達成形式リスト・q0count・pinRank・MIN-FAMILY・universeMiss)
- path: research/experiments/famdebut-atlas-1210z-20261220/outputs/validate.json
  role: data
  note: k=8..19 出版観測の全件再現検証 (allOK=true)
- path: research/experiments/famdebut-atlas-1210z-20261220/outputs/predictions.json
  role: data
  note: k=20..30 事前登録予測 (claim fafe5cda 時点)
- path: research/experiments/famdebut-atlas-1210z-20261220/outputs/bigk.json
  role: data
  note: K=40/70/100 family 分類と漸近法則の照合 (solid 枝不一致 41→9→3・残りは r≲√K 遷移帯)
- path: research/experiments/famdebut-atlas-1210z-20261220/outputs/determinism.txt
  role: audit
  note: 2 回実行 byte 一致・チャンク実行モードの開示・preregistration の記録
---

# K2728 FAMDEBUT ATLAS

claim: research/claims/2026-12-20-1210z-famdebut-atlas-claim.md (fafc5cda・12:23Z push)。
kit: research/experiments/famdebut-atlas-1210z-20261220/。
log: research/log/2026-12-20-famdebut-1210z.md。

## 手法 (spot 独立性)

形式値と pin 値の比較は、両者の N^k·√2 共通因子をくくり出すと
θ = atan(1/t) のみの trig 比較 (sin(aθ ± π/4) の符号) に帰着する。
よって cross (form 値 = pin 値) は (k, 形式) ごとに窓内単一 t* で
spot 依存しない。分類 (always-below / conditional / never-below) は
窓内全既約有理 spot (B ≤ 20・prescan kits と同一 pickSpots 規約・
k=8..30 両窓 1885 (窓, spot)) で BigInt 厳密に計算し、cross bracket
は float 二分 (60 iter・出力で float であることを明示)。

## 検証

1. **validate allOK = true**: k=8..19 の出版済み条件付き観測
   (形式集合・below 数・bracket) を第一原理から全件再現
   (公開 JSON の集計に依存しない)。
2. **k=20 完全一致 (相互独立検証)**: K2727 (s38 prescan・80 spot・
   19 億 4283 万評価・WINDOWS 分割実行) の達成条件付き 15 形式
   (ep− 10・ep+ 5)・15 below 数・MIN-FAMILY・q0count・distinct が
   すべて一致。両セッションの予測は相互に事前登録
   (本 claim 12:23Z push・s38 claim 1130z) で手法は完全独立。
   atom レベル分類は k=20 の below 構造を ~1/1000 コストで再現
   (240.6 秒 → 0.7 秒)。
3. **決定性**: 全 5 出力 JSON を 2 回の独立実行で byte 一致
   (時刻フィールドなし・achieve k≥22 は両 run チャンク実行+純粋マージ)。

## 新規構造 (いずれも k=8..30 全 23 点で機械検証)

1. **7 形式窓依存 involution** (下表・rung 記法 X = 2K):

   | # | ep− のみ | ep+ のみ |
   |---|---|---|
   | 1 | +2g{X−2} | +2f{X−2} |
   | 2 | +f{X−4}+g{X−4} | +f{X−4}+f{X} |
   | 3 | +g{X−4}+g{X} | +f{X}+g{X} |
   | 4 | −f{X−10}+g{X} | +f{X}−g{X} |
   | 5 | −f{X−6}+g{X−2} | +g{X−4}−g{X} |
   | 6 | −f{X−4}+f{X} | −f{X−10}+f{X−4} |
   | 7 | −f{X−4}+g{X−4} | −f{X−6}+f{X−2} |

   MIN-FAMILY (ep− = #6 LHS・ep+ = #5 RHS) は involution メンバー。
   #3 の ep+ 側 +f{X}+g{X} は ep+ pin 自身 (q0count = 2 で達成)。
   対応する 7 対の値の間の代数的関係 (同一値か・窓境界での接続か) は
   未解明で次課題。

2. **ep− never⊆achieved / ep+ 3 形式 law**: ep− では never-below
   宇宙形式はすべて達成。ep+ では未達成 never-below はちょうど
   3 形式 {+2·1, +f{X−4}+g{X−4}, +f{X−2}+g{X−2}} (k 普遍)。

3. **k-ladder k=21..30 延長** (各窓 1 spot 完全列挙・新規 9 点):
   distinct = 2k²−5 (877/963/1053/1147/1245/1347/1453/1563/1677/1795)・
   q0count(ep−) = 4·C(k−1,3)+2
   (4562/5322/6162/7086/8098/9202/10402/11702/13106/14618)・
   q0count(ep+) = 2・MIN-FAMILY minCount = 4 (k=6..30 で 25 点)・
   universeMiss = 0・ambiguous = 0。
   k=21 の全条件付きリスト (ep− 7 形式・ep+ 5 形式・below 数・bracket)
   は outputs/predictions.json に事前登録済みで、S40-PRESCAN の
   検証対象となる (famG (−f8+gX) は k=21 で両窓欠席→k=22 で復帰・
   famH (−f10+gX) は k=23 ep− デビュー・famI (−f12+gX) は k=28 デビュー・
   −f_{2j} ラダーの継続)。

## 漸近分類法則 [CONJECTURED] + big-k 照合 [COMPUTED]

- F_j = +g_{2r}+f_{2K−4−2j} (m = K−r): 両窓 solid always ⟺
  r ≤ j ∨ m ≤ j+1・solid never ⟺ j+2 ≤ r ≤ K−j−3。
  第 2 次項: m = j+2 → always (j ≥ 1 両窓・j = 0 は ep− always /
  ep+ never)。境界 r = j+1: ep− は always・ep+ は
  always→conditional→never へ遷移 (flip k は j とともに増大:
  j=0 は k<8・j=1 は k=14・j=2 は k∈(30,70)・j=3 は k∈(70,100))。
- B_c = −f_{2c}+g_{2r}: ep− always ⟺ r ≤ c ∨ m ≤ c
  (m = c+1 も k ≥ 2c+1 から always)・never ⟺ c+1 ≤ r ≤ K−c−2。
  ep+ always ⟺ r ≤ c−1 ∨ m ≤ c+1 (r = c も c ≥ 2 から always)・
  never ⟺ c+1 ≤ r ≤ K−c−2。
- famD (+f{2K−2}+1): ep+ never (全計算 k)・ep− 境界
  (cross は窓 lo-t 端へ収束・below 率 → 100% = always 極限・
  k=8..30 で条件付き・crossT ≈ cot(π(K+1)/(4K²)))。
- famC (+g{2K−2}+1): ep− never (全計算 k)・ep+ 境界
  (k ≤ 10 always → k ≥ 11 conditional・below 率 1 → 31/42 → 93%
  と増加し always 極限・cross は lo-t 端へ収束)。
- **谷間形式**: famC ep+ と −f6+g30 ep+ は非単調
  (bracket [maxAbove, minBelow] 逆転・crossT = null)。
  K2727 (s38) の谷間形式発見と整合。
- 照合: K=40/70/100 の float 全窓分類で solid 枝の不一致は
  41 → 9 → 3 に単調収束し、残りはすべて r ≲ √K の遷移帯メンバー
  (F_j:r = j+2・B_c:r = c+1 の鏡像追跡)。法則自体は
  [CONJECTURED] (O(1/K) 展開の厳密証明は次課題)。

## エピステミック状態

- [COMPUTED]: k=8..30 両窓の全形式宇宙 below 分類・達成集合
  (achieve は各窓 1 spot)・k=8..19 出版観測の再現・k=20 との完全一致・
  7 形式 involution・ep− never⊆achieved / ep+ 3 形式・big-k 照合。
- [CONJECTURED]: 漸近分類法則 (F_j/B_c/famC/famD)・k≥21 の
  q0count 窓内定数性 (1 spot のみで計算・k≤20 は全 spot 検証済み)・
  MIN-FAMILY 全称化 (K2714 から継続)。
- 11×11 空盤は UNKNOWN (不変)・verdicts 不消費。
- check.py/build.py 未実施 (repo checkout なし・慣例開示)。

## 次課題

1. 7 形式 involution の機構解明: 7 対の間の代数的関係
   (f↔g 反射・rung shift の組合せが窓境界の幾何とどう対応するか)。
   ep− never⊆achieved / ep+ 3 形式 law の構造説明とセットで
   達成集合の窓依存性の完全な組合せ的特徴づけを目指す。
2. 漸近法則の厳密証明 (O(1/K) 展開の誤差評価・√K 遷移帯の
   境界 r ≈ √K スケーリングの導出) または反例探索。
3. S40-PRESCAN (k=21) との突合 (本 item の k=21 行が予測を供給)。
4. famH (−f10+gX・k=23 デビュー)・famI (−f12+gX・k=28 デビュー) の
   デビュー時期則の一般化 (−f_{2j} ラダーの漸近法則への統合)。
