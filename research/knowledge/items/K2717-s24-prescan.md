---
id: K2717
title: "有限計算 S24-PRESCAN (s=24 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 54 点盤 (k=13) の C(54,5)=3,162,510 部分集合を両窓全既約有理 spot B<=20 (ep− 42 / ep+ 36・計 78 spot・2 億 4668 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/48),cot(π/49))) = +g2+g26、ep+ (t∈(cot(π/47),cot(π/48))) = +f26+g26 = 2Im(z^26)。q0count = 882 (ep−・42/42) = 4·C(12,3)+2 / 2 (ep+・36/36) は窓内定数で k-ladder 第 9 点を全窓で確定 (K2716 claim Notes 事前登録予測は 5/6 的中・達成値の登録値 337 は算術スリップで法則値 333 = 2k²−5 が的中・スリップは開示済み)。達成 distinct 値 = 333・333 形式が全 78 spot 不変 (K2701 1512 形式宇宙 (27 原子) で universeMiss 0・k=11/12 に続き 3 点目の拡張検証・値→形式全単射)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 78 spot で大域最小はちょうど 4 subset・ep− = −f22+f26 = f_{2K}−f_{2K−4}・ep+ = +g22−g26 = g_{2K−4}−g_{2K}・形式一意 (k=6..13 で不変)。ep−: always-below 173 + conditional 4 (すべて高 t 側・t 単調: +f24+1 = +f_s+1 31/42 (系列 s=8..24 で 10/10)・+g6+f20 24/42・+g18+f20 18/42・−f4+g6 5/42) + never 156 = 333、rank(t) = 174 + #{条件付き below} (174..178) が全 spot で厳密成立 (t 単調)。g_{2r}+f_{2K−6} 系構成員は {g6, g18}・コア {g6, g_{2K−8}} は k=11..13 で存続。ep+: always 168 + conditional 3 (**初の両側混在**: 高 t 側新規 +g10+f18 32/36 (cross ∈ (14.95, 15.0))・+g12+f18 30/36 (cross ∈ (15.05, 15.0526)) の g_{2r}+f_{2K−8} 系が k ≤ 10 以来の ep+ 高 t 側条件付きとして再出現 + 低 t 側 +g24+1 = +g_{2K−2}+1 が 5/36 (below は最低 t 側 5 spot・cross ∈ (15.0, 15.05)・below 数系列 1→7→5 は非単調・cross の窓内相対位置は 0-4%→16-19%→19-35% と窓の深部へ移動)) + never 162 = 333、rank(t) = 169 + #{条件付き below} は厳密成立するが **t 非単調 (k-ladder 初観測・両側条件付きの重なり機構)**。always 系列 第 9 点: ep− 15/26/40/57/77/96/116/143/173・ep+ 11/22/37/52/70/90/113/140/168 (多項式則なし)。独立実装 xcheck 4 spot exact 一致・決定性 2 回 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s24-special
- rational-spot
- prescan
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g26、ep+ = +f26+g26 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 78 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=13 では 27 原子・1512 形式で universeMiss 0 (2 億 4668 万評価)・k=11/12 に続き 3 点目の拡張検証
- type: extends
  target: K2716
  note: S22-PRESCAN の直接継続 (k-ladder 表の k=13 行)。K2716 claim Notes の事前登録予測と突合 (5/6 的中 + 達成値登録 337 は算術スリップ・法則値 333 が的中)
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=13 全窓確定。k=6..13 で不変
- type: extends
  target: K2710
  note: k-ladder 表の k=13 延長。ep− 条件付き +f_s+1 の出現 10/10
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 882 定数としての確認 (4·C(12,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=13)
artifacts:
- path: research/experiments/s24-prescan-0830z-20261220/prescan24.js
  role: verification-script
  note: 54 点 C(54,5) 完全列挙・below 分類・1512 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証・k-ladder 予測突合 (全 spot モードで 78 spot)
- path: research/experiments/s24-prescan-0830z-20261220/xcheck24.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み)
- path: research/experiments/s24-prescan-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s24-prescan-0830z-20261220/outputs/prescan24.json
  role: verification-output
  note: allOK true・78 spot 全録・決定性 2 回 byte 一致。pretty 形で出版
- path: research/experiments/s24-prescan-0830z-20261220/outputs/xcheck24.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s24-prescan-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く)
- path: research/experiments/s24-prescan-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s24-prescan-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 有限計算 S24-PRESCAN (s=24 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 24 (k = 13)。盤面 model_points(13,A,B) の 54 点、
C(54,5) = 3,162,510 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 42 / ep+ 36・計 78 spot・246,675,780 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 原子 (K2701): f_{2r} = N^{13−r}(Im−Re)(z^{2r})、g_{2r} = N^{13−r}(Im+Re)(z^{2r})
  (r = 1..13)、1 = N^{13} の 27 原子。形式宇宙は support≤2・係数 {±1,±2} の
  1512 形式 (単原子 108 + 2 原子 1404)。
- 窓 (ep = 24φ−π/2 の符号):
  - ep−: φ ∈ (π/49, π/48)、t ∈ (cot(π/48), cot(π/49)) =
    (15.2570517…, 15.5758069…)
  - ep+: φ ∈ (π/48, π/47)、t ∈ (cot(π/47), cot(π/48)) =
    (14.9382722…, 15.2570517…)
- box_q0 (K2685 定理 QG の pin、全偶数 s で [PROVED]):
  ep− = **+g2+g26**、ep+ = **+f26+g26** = 2·Im((A+Bi)^26)。

## 結果

1. **box_q0 達成**: 両窓全 78 spot で達成され、
   **q0count = 882 (ep−) / 2 (ep+) は窓内定数**。
   k-ladder 第 9 点を全窓で確定。882 = 4·C(12,3)+2。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値は **333** = 2k²−5、
   形式同定も 333 形式、全 78 spot で不変。値重複 0・値→形式全単射。
   universeMiss = 0 (1512 形式宇宙・k=11 (1104)・k=12 (1300) に続き
   3 点目の拡張検証)。
   達成単原子形式は ±2 系のみで各 k = 13 個。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 78 spot で大域最小 box は
   **ちょうど 4 subset**・2 原子差公式が BigInt 厳密一致・形式一意:
   - ep− 窓: **−f22+f26** = f_{2K}−f_{2K−4} (42/42 spot)
   - ep+ 窓: **+g22−g26** = g_{2K−4}−g_{2K} (36/36 spot)
   k=6..13 で MIN-FAMILY 不変 (全称化は引き続き [CONJECTURED])。
4. **ep− below 構造**: always-below 173 + conditional 4 + never 156
   (box 込み) = 333。条件付き (すべて高 t 側・t 単調):
   - **+f24+1** (= +f_s+1): cross ∈ (15.3333, 15.35)、31/42 below
     (+f_s+1 条件付き系列 s=8..24 で 10/10)
   - **+g6+f20**: cross ∈ (15.3846, 15.3889)、24/42
   - **+g18+f20**: cross ∈ (15.4286, 15.4375)、18/42
   - **−f4+g6**: cross ∈ (15.5385, 15.5455)、5/42
   rank(t) = 174 + #{条件付き below at t} が全 42 spot で厳密成立
   (rank 174..178・t 単調)。
   g_{2r}+f_{2K−6} 系の構成員は k=13 で {g6, g18}
   (k=11 {g6,g8,g12,g14}・k=12 {g6,g16})。
   **コア {g6, g_{2K−8}} は k=11..13 で存続** (g14/g16/g18 = g_{2K−8})。
   −f4+g6 は k=9..13 で存続。
5. **ep+ below 構造 (初の両側混在)**: always-below 168 + conditional 3 +
   never 162 (box 込み) = 333。条件付き:
   - **+g10+f18** (高 t 側・新規): cross ∈ (14.95, 15.0)、32/36 below
   - **+g12+f18** (高 t 側・新規): cross ∈ (15.05, 15.0526)、30/36
   - **+g24+1** (= +g_{2K−2}+1・低 t 側): 5/36 below
     (below は最低 t 側 5 spot: 254/17, 269/18, 284/19, 299/20, 15/1・
     t ∈ [14.9412, 15.0])、cross ∈ (15.0, 15.05)
   高 t 側の g_{2r}+f_{2K−8} 系 (f18 = f_{2·13−8}) は **k ≤ 10 以来の
   ep+ 高 t 側条件付きの再出現** (k=11/12 は低 t 側のみ・k=13 は両側)。
   +g24+1 の below 数系列は 1 (k=11) → 7 (k=12) → **5 (k=13)**
   (非単調)・cross の窓内相対位置は ~0-4% (k=11) → 16-19% (k=12) →
   **19-35% (k=13)** と窓の深部へ移動。
   rank(t) = 169 + #{条件付き below at t} は全 36 spot で厳密成立
   (rank 170..171) が **t 非単調**:
   170@最低 4 spot → 171@15/1 → 170@(15.0, 15.05) → 171@高 t。
   **rank の t 非単調性は k-ladder で初観測** (両側条件付きの重なり機構)。
6. **always 系列 (k-ladder 第 9 点)**:
   ep− 15/26/40/57/77/96/116/143/**173**・
   ep+ 11/22/37/52/70/90/113/140/**168**。多項式則なし
   (第 9 差分は ep− +30・ep+ +28)。
7. **事前登録予測との突合 (K2716 claim Notes)**:
   q0count(ep−) 882・q0count(ep+) 2・MIN-FAMILY (g22−g26 / f26−f22・
   minCount 4)・+f24+1 (高 t 側)・+g24+1 (ep+ 出現) は**的中** (5/6)。
   達成値の登録値 **337 は算術スリップ** (2·169−5 = 333 が法則値) で、
   法則値 **333 が的中**。スリップは本項目と kit README で開示。

## 実行方法・検証

kit README (research/experiments/s24-prescan-0830z-20261220/) 参照。
独立実装 xcheck24.js (再帰組合列挙 + model.js box5・増分 min/max なし) が
4 spot (ep− 46/3・31/2、ep+ 299/20・76/5) で distinct・q0count・below・
rank・minVal・minCount・minEqFormula すべて exact 一致。
決定性 2 回実行 (NSPOTS=999) elapsedMs 除き byte 一致。
kit script は公開済み s22-prescan kit からの k=13 パラメータ編集版
(編集箇所は kit README に開示)。

## エピステミック状態

[COMPUTED] (78 spot・k=13 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
