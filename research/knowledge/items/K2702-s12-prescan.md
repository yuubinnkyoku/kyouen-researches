---
id: K2702
title: "有限計算 S12-PRESCAN (s=12 両窓の q0 rank prescan) [COMPUTED]: 30 点盤 (k=7) の C(30,5)=142,506 部分集合を各窓 16 有理 spot (B≤20) で BigInt 完全列挙 (32 spot・456 万評価)。box_q0 pin (K2685 定理 QG): ep− (t∈(cot(π/24),cot(π/25))) は +g2+g14、ep+ (t∈(cot(π/23),cot(π/24))) は +f14+g14、両窓全 spot で達成・q0count = 82 (ep−) / 2 (ep+) は窓内定数。達成 distinct 値 = 93・形式同定 93 形式が全 32 spot で不変 (K2701 有限形式宇宙で universeMiss 0、値重複 0)。ep−: always-below 40 + conditional 2 (+f12+1: below ⟺ t>cross₁∈(7.7368,7.7692)、+g4+f10: below ⟺ t>cross₂∈(7.8889,7.9091)、ともに高 t 側) + never 51 + box、rank(t) = 41/42/43 が t 単調 (観測)。ep+: always-below 37 + conditional 0 + never 56 + box、rank = 38 全 spot 一定 (観測)。s=10 (67 形式・rank 27-30/23-24・q0count 42/2) と平行な構造、s=12 formscan/certify レーンの基礎データ"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s12-special
- rational-spot
- prescan
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g14、ep+ = +f14+g14 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count ≥ 1 の達成性を各 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に一般 k 座標-原子同一性の有限形式宇宙 (support≤2・係数 {±1,±2}) を使用。k=7 で universeMiss 0 (456 万評価)、K2701 系の実証
- type: related
  target: K2698
  note: s=10 ep− formscan (always 320/never 37/conditional 6) との対照。s=12 は達成 93 形式のみの prescan 段階・全 480 形式宇宙の符号構造は次段階の formscan
- type: related
  target: K2694
  note: s=8 ep+ rank 12 一定との対照。s=12 ep+ も rank 38 一定 (16 spot 観測)、s=10 ep+ (23/24) だけが条件付き 1 を持つ系統
artifacts:
- path: research/experiments/s12-prescan-0720z-20261220/prescan12.js
  role: verification-script
  note: 30 点 C(30,5) 完全列挙・below 分類・形式同定・集計 (NSPOTS で spot 数、決定性 2 回一致)
- path: research/experiments/s12-prescan-0720z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim)
- path: research/experiments/s12-prescan-0720z-20261220/outputs/prescan12.json
  role: verification-output
  note: allOK true・achievedInvariant true・q0count 82/2 定数・rank 41/42/43 (ep−)・38 (ep+)・決定性 2 回 byte 一致 (timestamp/elapsed 除く)
- path: research/experiments/s12-prescan-0720z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s12-prescan-0720z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s12-prescan-0720z.md
  role: session-log
---

# 有限計算 S12-PRESCAN (s=12 両窓の q0 rank prescan) [COMPUTED]

## 主張の範囲

s = 12 (k = 7)。盤面 model_points(7,A,B) の 30 点、C(30,5) = 142,506
部分集合。各窓 16 個の既約有理 spot (B ≤ 20) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 原子 (K2701): f_{2r} = N^{7−r}(Im−Re)(z^{2r})、g_{2r} = N^{7−r}(Im+Re)(z^{2r})
  (r = 1..7)、1 = N^7 の 15 原子 (符号付き 30)。
- 窓 (K2685/K2693/K2698 と同じ規約、ep = 2sφ−π の符号):
  - ep−: φ ∈ (π/25, π/24)、t = A/B ∈ (cot(π/24), cot(π/25)) =
    (7.5957541127…, 7.9158150883…)
  - ep+: φ ∈ (π/24, π/23)、t ∈ (cot(π/23), cot(π/24)) =
    (7.2755403221…, 7.5957541127…)
- box_q0 (K2685 定理 QG の pin、全偶数 s で [PROVED]):
  ep− = **+g2+g14**、ep+ = **+f14+g14** = 2·Im((A+Bi)^{14})。

## 結果

1. **box_q0 達成**: 両窓全 spot で box_q0 は達成され、
   **q0count = 82 (ep−) / 2 (ep+) は窓内定数** (s=10 の 42/2 と同様)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値は 93、
   形式同定も 93 形式、全 32 spot で不変。値の重複一致 0。
   **K2701 系の k=7 実証**: 456 万 box 値すべてが support≤2 形式宇宙に
   一致 (universeMiss = 0)。
3. **ep− below 構造**: always-below 40 + conditional 2 + never-below 51
   + box = 93。条件付き (ともに高 t 側で below):
   - +f12+1: below ⟺ t > cross₁、cross₁ ∈ (7.7368, 7.7692)
   - +g4+f10: below ⟺ t > cross₂、cross₂ ∈ (7.8889, 7.9091)
   rank(t) = 41 (8 spot) / 42 (7 spot) / 43 (1 spot) が t 単調増加。
   観測予想: rank(t) = 41 + [t > cross₁] + [t > cross₂]。
4. **ep+ below 構造**: always-below 37 + conditional 0 + never-below 56
   + box = 93。**rank = 38 が全 16 spot で一定**。
5. **s=10 との対照** (k-ladder 系統): 達成形式数 67 (s=10) → 93 (s=12)、
   ep− always 26 → 40、ep− rank 27-30 → 41-43 (観測)、
   ep+ rank 23/24 → 38 一定 (観測)、q0count 42/2 → 82/2。

## 根拠

- `research/experiments/s12-prescan-0720z-20261220/`
  (prescan12.js + model.js + outputs/prescan12.json + README + MANIFEST)。
- 決定性: 2 回実行で byte 一致 (timestamp/elapsedMs 除く)。

## 限界

- [COMPUTED]: 有限 spot の完全列挙。always/conditional/never の全称性、
  rank 公式、cross の精密値 (現状 1e-2 bracket) は次段階の
  formscan (480 形式 vs box_q0 の Sturm 符号構造) と certify で確定。
- ep+ rank 38 一定は 16 spot の観測 (s=10 ep+ は 23/24 だったので
  条件付きの存在は formscan で排他要)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
