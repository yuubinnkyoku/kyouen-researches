---
id: K2715
title: "有限計算 S20-PRESCAN (s=20 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]: 46 点盤 (k=11) の C(46,5)=1,370,754 部分集合を両窓全既約有理 spot B<=20 (ep− 37 / ep+ 42・計 79 spot・1 億 829 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/40),cot(π/41))) = +g2+g22、ep+ (t∈(cot(π/39),cot(π/40))) = +f22+g22 = 2Im(z^22)。q0count = 482 (ep−・37/37) / 2 (ep+・42/42) は窓内定数で k-ladder 第 7 点を全窓で確定 (K2714 anchor 4 spot は部分集合・below 値も完全整合)。達成 distinct 値 = 237 = 2k²−5・237 形式が全 79 spot 不変 (K2701 1104 形式宇宙で universeMiss 0・値→形式全単射)。**MIN-FAMILY (K2714 R2) の全窓検証**: 全 79 spot で大域最小はちょうど 4 subset・2 原子差公式厳密一致・形式一意 (ep− = −f18+f22 = f_{2K}−f_{2K−4}・ep+ = +g18−g22 = g_{2K−4}−g_{2K})。ep−: always-below 116 + conditional 7 (すべて高 t 側・t 単調: +g6+f16 (32/37)・+g14+f16 (31/37)・+f20+1 = +f_s+1 (26/37・事前登録予測どおり)・−f4+g6 (26/37)・−f4+g14 (17/37)・+g8+f16 (5/37)・+g12+f16 (1/37)) + never 114 = 237、rank(t) = 117..124 が t 単調で rank(t) = 117 + #{cross < t} 成立 (+f20+1 と −f4+g6 は同一 bracket 内交差で rank 2 段飛び)。ep+: always 113 + conditional 1 (**+g20+1・below は最低 spot 223/18 のみ 1/42・cross ∈ (12.3889, 12.4)・k ≤ 10 と逆の低 t 側出現**・+g_{2K−2}+1 は ep− の +f_{2K−2}+1 の g 版鏡像) + never 123 = 237、rank 114 一定。always 系列: ep− 15/26/40/57/77/96/116・ep+ 11/22/37/52/70/90/113 (第 7 点)。K2714 の belowPinDistinct 観測 (117@51/4 = 116+1・123@13/1 = 116+7・113@ep+) を条件付き構造で完全説明。独立実装 xcheck 4 spot exact 一致・決定性 2 回 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- min-family
- rank-structure
- s20-special
- rational-spot
- prescan
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g22、ep+ = +f22+g22 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 79 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に一般 k 座標-原子同一性の有限形式宇宙 (k=11: 23 原子・1104 形式) を使用。universeMiss 0 (1 億 829 万評価)・K2701 系の k=11 実証
- type: extends
  target: K2714
  note: k11-anchor の直接継続。anchor 4 spot を含む全 79 spot で q0count 482/2・達成値 237・MIN-FAMILY (minCount 4・2 原子差公式) を確定。belowPinDistinct 観測を条件付き構造で説明
- type: extends
  target: K2710
  note: S18-PRESCAN の直接継続 (k-ladder 表の k=11 行)。ep− 条件付き +f_s+1 の出現 7/7・rank 階段公式の再現
- type: extends
  target: K2709
  note: k-ladder 表 (k=5..9) の延長。達成値 2k²−5・q0count(ep−) = 4·C(s/2,3)+2 の 7 点化
- type: related
  target: K2712
  note: ep− q0-subset 構造則の全窓 q0count 482 定数としての確認
- type: related
  target: K2713
  note: ep+ q0count = 2 の全窓確認。S± index は K2714 anchor で同定済
artifacts:
- path: research/experiments/s20-prescan-0830z-20261220/prescan20.js
  role: verification-script
  note: 46 点 C(46,5) 完全列挙・below 分類・1104 形式宇宙での形式同定・交差 bracket・MIN-FAMILY 検証 (minCount/minEqFormula/minFormUnique guard)・k-ladder 予測突合 (全 spot モードで 79 spot)
- path: research/experiments/s20-prescan-0830z-20261220/xcheck20.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + model.js box5) による 4 spot 完全再計算・exact 突合 (min 込み)
- path: research/experiments/s20-prescan-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/s20-prescan-0830z-20261220/outputs/prescan20.json
  role: verification-output
  note: allOK true・79 spot 全録 (q0count・rank・below・always/conditional/never・MIN-FAMILY)・決定性 2 回 byte 一致
  corrigendum: 0cecf924 では 64KB 読み取り上限で切断出版 (不正 JSON) だったのを b3cd12f6 で完全 pretty 形 (sha256 c0cf8db8…) に修復 (compact 形と意味等価・数値不変)
- path: research/experiments/s20-prescan-0830z-20261220/outputs/xcheck20.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s20-prescan-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く)
- path: research/experiments/s20-prescan-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s20-prescan-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 有限計算 S20-PRESCAN (s=20 両窓の q0 rank prescan + MIN-FAMILY 全窓検証) [COMPUTED]

## 主張の範囲

s = 20 (k = 11)。盤面 model_points(11,A,B) の 46 点、
C(46,5) = 1,370,754 部分集合。両窓の全既約有理 spot B ≤ 20
(ep− 37 / ep+ 42・計 79 spot・108,289,566 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 原子 (K2701): f_{2r} = N^{11−r}(Im−Re)(z^{2r})、g_{2r} = N^{11−r}(Im+Re)(z^{2r})
  (r = 1..11)、1 = N^{11} の 23 原子。形式宇宙は support≤2・係数 {±1,±2} の
  1104 形式 (単原子 92 + 2 原子 1012)。
- 窓 (ep = 20φ−π/2 の符号):
  - ep−: φ ∈ (π/41, π/40)、t ∈ (cot(π/40), cot(π/41)) =
    (12.7062047…, 13.0251539…)
  - ep+: φ ∈ (π/40, π/39)、t ∈ (cot(π/39), cot(π/40)) =
    (12.3872227…, 12.7062047…)
- box_q0 (K2685 定理 QG の pin、全偶数 s で [PROVED]):
  ep− = **+g2+g22**、ep+ = **+f22+g22** = 2·Im((A+Bi)^22)。

## 結果

1. **box_q0 達成**: 両窓全 79 spot で達成され、
   **q0count = 482 (ep−) / 2 (ep+) は窓内定数**。
   k-ladder 第 7 点を全窓で確定 (K2714 anchor の 4 spot は本 scan の
   部分集合)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値は **237** = 2k²−5、
   形式同定も 237 形式、全 79 spot で不変。値重複 0・値→形式全単射。
   K2701 系の k=11 実証: universeMiss = 0 (1104 形式宇宙)。
   達成単原子形式は ±2 系のみで各 k = 11 個 (s=16/s=18 と同型)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 79 spot で大域最小 box は
   **ちょうど 4 subset** で達成され、2 原子差公式が BigInt 厳密一致
   (minEqFormula)・形式は一意 (minFormUnique):
   - ep− 窓: **−f18+f22** = f_{2K}−f_{2K−4} (37/37 spot)
   - ep+ 窓: **+g18−g22** = g_{2K−4}−g_{2K} (42/42 spot)
   K2714 の 16 spot (k=6..11) から k=11 全窓 79 spot への拡張。
4. **ep− below 構造**: always-below 116 + conditional 7 + never 114
   (box 込み) = 237。条件付き (すべて高 t 側・t 単調):
   - **+g6+f16**: cross ∈ (12.7368, 12.75)、32/37 spot below
   - **+g14+f16**: cross ∈ (12.75, 12.7647)、31/37
   - **+f20+1** (= +f_s+1): cross ∈ (12.7895, 12.80)、26/37
     (K2709/K2710 以来の +f_s+1 条件付き系列 s=8..20 で 8/8)
   - **−f4+g6**: cross ∈ (12.7895, 12.80)、26/37
   - **−f4+g14**: cross ∈ (12.8571, 12.8667)、17/37
   - **+g8+f16**: cross ∈ (12.9375, 12.9412)、5/37
   - **+g12+f16**: cross ∈ (12.95, 13.0)、1/37
   rank(t) = 117..124 が t 単調で
   rank(t) = 117 + #{cross < t} が全 37 spot で成立
   (+f20+1 と −f4+g6 は同一 bracket 内で交差し rank が 2 段飛び)。
5. **ep+ below 構造**: always-below 113 + conditional 1 + never 123
   (box 込み) = 237。条件付きは **+g20+1** のみ:
   below は最低 spot 223/18 (t = 12.3889・窓下端 12.3872 直上) の
   1/42 spot のみ、cross ∈ (12.3889, 12.4)。
   **k ≤ 10 の ep+ 条件付き (すべて高 t 側) と逆の低 t 側出現** (新規)。
   +g20+1 = +g_{2K−2}+1 は ep− の +f20+1 = +f_{2K−2}+1 の g 版鏡像。
   rank は 114 一定 (最低 spot のみ 115)。
6. **always 系列 (k-ladder 第 7 点)**:
   ep− 15/26/40/57/77/96/**116**・ep+ 11/22/37/52/70/90/**113**。
   多項式則なし (ep− 差分 11/14/17/20/19/20・ep+ 差分 11/15/15/18/20/23)。
7. **K2714 anchor との整合**: 51/4 (12.75) → below 117 = 116+1
   (+g6+f16 のみ交差済み)・13/1 → 123 = 116+7 (全条件付き交差済み)・
   ep+ 25/2・62/5 → 113 (条件付き未トリガー)。
   K2714 の belowPinDistinct 観測をすべて説明。

## 実行方法・検証

kit README (research/experiments/s20-prescan-0830z-20261220/) 参照。
独立実装 xcheck20.js (再帰組合列挙 + model.js box5・増分 min/max なし) が
4 spot (ep− 51/4・13/1、ep+ 25/2・62/5) で distinct・q0count・below・
rank・minVal・minCount・minEqFormula すべて exact 一致。
決定性 2 回実行 (NSPOTS=999) elapsedMs 除き byte 一致。

## エピステミック状態

[COMPUTED] (79 spot・k=11 有限)。MIN-FAMILY の全称化は K2714 と同じく
[CONJECTURED]。11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
