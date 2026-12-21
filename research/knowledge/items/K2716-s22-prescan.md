---
id: K2716
title: "有限計算 S22-PRESCAN (s=22 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 50 点盤 (k=12) の C(50,5)=2,118,760 部分集合を両窓全既約有理 spot B<=20 (ep− 39 / ep+ 42・計 81 spot・1 億 7162 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/44),cot(π/45))) = +g2+g24、ep+ (t∈(cot(π/43),cot(π/44))) = +f24+g24 = 2Im(z^24)。q0count = 662 (ep−・39/39) = 4·C(11,3)+2 / 2 (ep+・42/42) は窓内定数で k-ladder 第 8 点を全窓で確定 (K2715 claim Notes 事前登録予測 6/6 的中)。達成 distinct 値 = 283 = 2k²−5・283 形式が全 81 spot 不変 (K2701 1300 形式宇宙 (25 原子・support≤2・係数 {±1,±2}) で universeMiss 0・k=11 (1104 形式) を超える初の拡張検証・値→形式全単射)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 81 spot で大域最小はちょうど 4 subset・2 原子差公式厳密一致・形式一意 (ep− = −f20+f24 = f_{2K}−f_{2K−4}・ep+ = +g20−g24 = g_{2K−4}−g_{2K})。ep−: always-below 143 + conditional 4 (すべて高 t 側・t 単調: +f22+1 = +f_s+1 33/39 (系列 s=8..22 で 9/9)・+g6+f18 31/39・+g16+f18 28/39・−f4+g6 16/39) + never 136 = 283、rank(t) = 144 + #{条件付き below} (144..148) が全 39 spot で厳密成立。ep+: always 140 + conditional 1 (**+g22+1 = +g_{2K−2}+1・below は最低 t 側 7/42 spot (41/3..96/7・cross ∈ (13.7143, 13.7222))・k=11 (1/42) と同じ低 t 側で below 数は 1→7 に増加**) + never 142 = 283、rank(t) = 141 + #{条件付き below} (141..142)。always 系列 第 8 点: ep− 15/26/40/57/77/96/116/143・ep+ 11/22/37/52/70/90/113/140 (多項式則なし)。ep− 条件付きは k=11 の 7 から **4 に減少**・g_{2r}+f_{2K−6} 系の構成員は k=12 で {g6, g16} (k=11 は {g6,g8,g12,g14}) に変化・−f4+g6 は k=9..12 で存続。独立実装 xcheck 4 spot exact 一致・決定性 2 回 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s22-special
- rational-spot
- prescan
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g24、ep+ = +f24+g24 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 81 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に有限形式宇宙を使用。k=12 では 25 原子・1300 形式で universeMiss 0 (1 億 7162 万評価)・k=11 (1104 形式) を超える初の拡張検証
- type: extends
  target: K2715
  note: S20-PRESCAN の直接継続 (k-ladder 表の k=12 行)。K2715 claim Notes に事前登録された予測 6 項目がすべて的中
- type: extends
  target: K2714
  note: MIN-FAMILY (minCount 4・2 原子差公式) の k=12 全窓確定。16 spot (k=6..11) → 79 spot (k=11) → 81 spot (k=12)
- type: extends
  target: K2710
  note: k-ladder 表 (k=5..11) の k=12 延長。ep− 条件付き +f_s+1 の出現 9/9・rank 階段公式の再現 (窓内位置は k 依存)
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 662 定数としての確認 (4·C(11,3)+2)
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認 (k=12)
artifacts:
- path: research/experiments/s22-prescan-0830z-20261220/prescan22.js
  role: verification-script
  note: 50 点 C(50,5) 完全列挙・below 分類・1300 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証 (minCount/minEqFormula/minFormUnique guard)・k-ladder 予測突合 (全 spot モードで 81 spot)
- path: research/experiments/s22-prescan-0830z-20261220/xcheck22.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み)
- path: research/experiments/s22-prescan-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s22-prescan-0830z-20261220/outputs/prescan22.json
  role: verification-output
  note: allOK true・81 spot 全録 (q0count・rank・below・always/conditional/never・MIN-FAMILY)・決定性 2 回 byte 一致。pretty 形で出版 (compact 形は 64KB 読み取り上限超過のため・s20 kit corrigendum b3cd12f6 後の慣例)
- path: research/experiments/s22-prescan-0830z-20261220/outputs/xcheck22.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s22-prescan-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く)
- path: research/experiments/s22-prescan-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s22-prescan-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 有限計算 S22-PRESCAN (s=22 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 22 (k = 12)。盤面 model_points(12,A,B) の 50 点、
C(50,5) = 2,118,760 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 39 / ep+ 42・計 81 spot・171,619,560 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 原子 (K2701): f_{2r} = N^{12−r}(Im−Re)(z^{2r})、g_{2r} = N^{12−r}(Im+Re)(z^{2r})
  (r = 1..12)、1 = N^{12} の 25 原子。形式宇宙は support≤2・係数 {±1,±2} の
  1300 形式 (単原子 100 + 2 原子 1200)。
- 窓 (ep = 22φ−π/2 の符号):
  - ep−: φ ∈ (π/45, π/44)、t ∈ (cot(π/44), cot(π/45)) =
    (13.9818270…, 14.3006663…)
  - ep+: φ ∈ (π/44, π/43)、t ∈ (cot(π/43), cot(π/44)) =
    (13.6629630…, 13.9818270…)
- box_q0 (K2685 定理 QG の pin、全偶数 s で [PROVED]):
  ep− = **+g2+g24**、ep+ = **+f24+g24** = 2·Im((A+Bi)^24)。

## 結果

1. **box_q0 達成**: 両窓全 81 spot で達成され、
   **q0count = 662 (ep−) / 2 (ep+) は窓内定数**。
   k-ladder 第 8 点を全窓で確定。662 = 4·C(11,3)+2。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値は **283** = 2k²−5、
   形式同定も 283 形式、全 81 spot で不変。値重複 0・値→形式全単射。
   K2701 系の k=12 実証: universeMiss = 0 (1300 形式宇宙・k=11 の
   1104 を超える初の拡張検証)。
   達成単原子形式は ±2 系のみで各 k = 12 個 (s=16/18/20 と同型)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 81 spot で大域最小 box は
   **ちょうど 4 subset** で達成され、2 原子差公式が BigInt 厳密一致
   (minEqFormula)・形式は一意 (minFormUnique):
   - ep− 窓: **−f20+f24** = f_{2K}−f_{2K−4} (39/39 spot)
   - ep+ 窓: **+g20−g24** = g_{2K−4}−g_{2K} (42/42 spot)
   K2714 の 16 spot (k=6..11)・K2715 の 79 spot (k=11) に続き
   k=12 全窓でも MIN-FAMILY 不変 (全称化は引き続き [CONJECTURED])。
4. **ep− below 構造**: always-below 143 + conditional 4 + never 136
   (box 込み) = 283。条件付き (すべて高 t 側・t 単調):
   - **+f22+1** (= +f_s+1): cross ∈ (14.0625, 14.0667)、33/39 spot below
     (+f_s+1 条件付き系列 s=8..22 で 9/9)
   - **+g6+f18**: cross ∈ (14.0714, 14.0769)、31/39
   - **+g16+f18**: cross ∈ (14.0909, 14.1000)、28/39
   - **−f4+g6**: cross ∈ (14.1765, 14.1818)、16/39
   rank(t) = 144 + #{条件付き below at t} が全 39 spot で厳密成立
   (rank 144..148・t 単調)。
   **k=11 の 7 条件付きから 4 に減少**。g_{2r}+f_{2K−6} 系の構成員は
   k=12 では {g6, g16} (k=11 は {g6, g8, g12, g14})。−f4+g6 は
   k=9..12 で存続、−f4+g14 (k=11) は k=12 では不出現。
5. **ep+ below 構造**: always-below 140 + conditional 1 + never 142
   (box 込み) = 283。条件付きは **+g22+1** のみ:
   below は最低 t 側 7/42 spot (41/3, 260/19, 219/16, 178/13, 137/10,
   233/17, 96/7・t ∈ [13.6667, 13.7143])、cross ∈ (13.7143, 13.7222)。
   k=11 (1/42) と同じ**低 t 側** (ep− の高 t 側と逆) で、
   **below spot 数は 1 → 7 に増加**。
   +g22+1 = +g_{2K−2}+1 は ep− の +f22+1 = +f_{2K−2}+1 の g 版鏡像。
   rank(t) = 141 + #{条件付き below at t} (141..142)。
6. **always 系列 (k-ladder 第 8 点)**:
   ep− 15/26/40/57/77/96/116/**143**・ep+ 11/22/37/52/70/90/113/**140**。
   多項式則なし (第 8 差分はともに +27)。
7. **事前登録予測との突合 (K2715 claim Notes・6/6 的中)**:
   q0count(ep−) 662・q0count(ep+) 2・達成値 283・MIN-FAMILY
   (g20−g24 / f24−f20・minCount 4)・+f22+1 条件付き (高 t 側)・
   +g22+1 の ep+ 条件付き出現 (低 t 側)。

## 実行方法・検証

kit README (research/experiments/s22-prescan-0830z-20261220/) 参照。
独立実装 xcheck22.js (再帰組合列挙 + model.js box5・増分 min/max なし) が
4 spot (ep− 57/4・14/1、ep+ 55/4・111/8) で distinct・q0count・below・
rank・minVal・minCount・minEqFormula すべて exact 一致。
決定性 2 回実行 (NSPOTS=999) elapsedMs 除き byte 一致。
セッション中の sandbox リセット後、kit script は公開済み s20 kit から
verbatim 再構築して再実行した (script sha256 同一・全数値結果再現・
xcheck22.json は byte 同一)。

## エピステミック状態

[COMPUTED] (81 spot・k=12 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
