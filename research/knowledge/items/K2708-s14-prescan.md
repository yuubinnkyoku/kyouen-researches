---
id: K2708
title: "有限計算 S14-PRESCAN (s=14 両窓の q0 rank prescan) [COMPUTED]: 34 点盤 (k=8) の C(34,5)=278,256 部分集合を各窓全有理 spot B<=20 (ep− 39 / ep+ 43・計 82 spot・2,282 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/28),cot(π/29))) = +g2+g16、ep+ (t∈(cot(π/27),cot(π/28))) = +f16+g16 = 2Im(z^16)、両窓全 spot で達成・q0count = 142 (ep−) / 2 (ep+) は窓内定数。達成 distinct 値 = 123・形式同定 123 形式が全 82 spot で不変 (K2701 612 形式宇宙で universeMiss 0・値重複 0・値→形式全単射)。ep−: always-below 57 + conditional 1 (+f14+1: below ⟺ t>cross∈(9,9.05)・高 t 側) + never 64 + box、rank = 58/59 が t 単調。ep+: always 52 + conditional 2 (+g8+f10 cross∈(60/7,163/19)、+g6+f10 cross∈(43/5,155/18)・ともに高 t 側) + never 68 + box、rank = 53/54/55 が t 単調 (s=12 ep+ rank 38 一定と対照的に条件付き再出現)。k-ladder 則検証: ①達成値総数 2k²−5=(s²+4s−6)/2 が k=5..8 の 4 点 (45/67/93/123) で完全成立。②ep− always-below (3s²−10s+8)/8 が s=8/10/12/14 の 4 点 (15/26/40/57) で完全成立 (K2693 の正しい k=5 anchor 15 で再 fit)。③+f_s+1 条件付き (高 t 側) が s=8/10/12/14 で 4/4 成立。④ep+ always-below の二次式則 2k²−11k+16 は k=8 で崩壊 (予測 56 vs 観測 52・事前登録予測の反証)。⑤q0count(ep−) = 42/82/142 (2 次差 20)。独立実装 xcheck 4 spot exact 一致・決定性 2 回 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s14-special
- rational-spot
- prescan
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g16、ep+ = +f16+g16 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 82 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に一般 k 座標-原子同一性の有限形式宇宙 (k=8: 17 原子・612 形式) を使用。universeMiss 0 (2,282 万評価)・K2701 系の k=8 実証
- type: related
  target: K2702
  note: 同一手法の s=12 適用。k-ladder 表 (達成値総数・always/conditional・q0count) の k=8 行を追加
- type: related
  target: K2693
  note: s=8 ep− (常時 15 + 条件付き 2・rank 16/17/18) が ep− always-below 則 (3s²−10s+8)/8 の k=5 anchor を提供
- type: related
  target: K2694
  note: s=8 ep+ rank 12 一定 (always 11) が ep+ always 列 11/22/37/52 の k=5 anchor
- type: related
  target: K2698
  note: s=10 ep− formscan (always 26・条件付き 3・+f10+1) と +f_s+1 パターンで対照
- type: related
  target: K2700
  note: s=10 certify (rank 公式 27..30/23-24) の k=6 行と対照。本項の rank 観測は certify 前の prescan 段階
- type: related
  target: K2707
  note: s=12 certify (ep− 41..43・ep+ 38 一定) の k=7 行と対照。s=14 ep+ の条件付き 2 は ep+ 一定 rank 系統 (s=8/s=12) の例外側
artifacts:
- path: research/experiments/s14-prescan-0830z-20261220/prescan14.js
  role: verification-script
  note: 34 点 C(34,5) 完全列挙・below 分類・612 形式宇宙での形式同定・交差 bracket・k-ladder 予測突合 (NSPOTS で spot 数、全 spot モードで 82 spot)
- path: research/experiments/s14-prescan-0830z-20261220/xcheck14.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + box5) による 4 spot 完全再計算・exact 突合
- path: research/experiments/s14-prescan-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (s12-prescan kit と verbatim)
- path: research/experiments/s14-prescan-0830z-20261220/outputs/prescan14.json
  role: verification-output
  note: allOK true・achievedInvariant true・q0count 142/2 定数・rank 58/59 (ep−)・53/54/55 (ep+)・always/conditional/never 全リスト込み・決定性 2 回 (compact 出力で byte 一致)
- path: research/experiments/s14-prescan-0830z-20261220/outputs/xcheck14.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s14-prescan-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く)
- path: research/experiments/s14-prescan-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s14-prescan-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s14-prescan-0830z.md
  role: session-log
---

# 有限計算 S14-PRESCAN (s=14 両窓の q0 rank prescan) [COMPUTED]

## 主張の範囲

s = 14 (k = 8)。盤面 model_points(8,A,B) の 34 点、
C(34,5) = 278,256 部分集合。B ≤ 20 の全既約有理 spot
(ep− 39 / ep+ 43・計 82 spot・22,816,992 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 原子 (K2701): f_{2r} = N^{8−r}(Im−Re)(z^{2r})、g_{2r} = N^{8−r}(Im+Re)(z^{2r})
  (r = 1..8)、1 = N^8 の 17 原子。形式宇宙は support≤2・係数 {±1,±2} の
  612 形式 (単原子 68 + 2 原子 544)。
- 窓 (K2685/K2693/K2698 と同じ規約、ep = 14φ−π/2 の符号):
  - ep−: φ ∈ (π/29, π/28)、t ∈ (cot(π/28), cot(π/29)) =
    (8.8752454749…, 9.1948481557…)
  - ep+: φ ∈ (π/28, π/27)、t ∈ (cot(π/27), cot(π/28)) =
    (8.5555467810…, 8.8752454749…)
- box_q0 (K2685 定理 QG の pin、全偶数 s で [PROVED]):
  ep− = **+g2+g16**、ep+ = **+f16+g16** = 2·Im((A+Bi)^16)。

## 結果

1. **box_q0 達成**: 両窓全 82 spot で box_q0 は達成され、
   **q0count = 142 (ep−) / 2 (ep+) は窓内定数**。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値は **123**、
   形式同定も 123 形式、全 82 spot で不変。値重複 0
   (belowFormCount === belowDistinct)、値→形式全単射
   (achievedFormCount === distinctValues = 123)。
   **K2701 系の k=8 実証**: universeMiss = 0。達成単原子形式は ±2 系 8 種
   (+2g2, +2g4, +2g6, +2g8, +2g10, +2g12, +2f16, +2g14 (ep−) /
   +2f14 (ep+)) のみで ±1 単原子形式の達成はなし
   (578 形式宇宙 (±1 単原子なし) でも universeMiss 0 になることを意味する)。
3. **ep− below 構造**: always-below 57 + conditional 1 + never 64 + box = 123。
   条件付き: **+f14+1** (below ⟺ t > cross、cross ∈ (9, 9.05)、高 t 側)。
   rank(t) = 58 (15 spot) / 59 (24 spot) が t 単調。
   観測予想: rank(t) = 58 + [t > cross(+f14+1)]。
4. **ep+ below 構造**: always-below 52 + conditional 2 + never 68 + box = 123。
   条件付き (ともに高 t 側):
   - **+g8+f10**: below ⟺ t > cross₁ ∈ (60/7, 163/19) =
     (8.571428…, 8.578947…)
   - **+g6+f10**: below ⟺ t > cross₂ ∈ (43/5, 155/18) =
     (8.6, 8.611111…)
   rank(t) = 53 (3) / 54 (4) / 55 (36 spot) が t 単調。
   **s=12 ep+ (rank 38 一定・K2707) と対照的に s=14 ep+ は条件付き 2 を持つ**
   (s=10 ep+ の 1 (−f2+g8) との系統関係は formscan で確定)。
5. **k-ladder 表 (s=8/10/12/14 = k=5..8)**:

   | 量 | k=5 | k=6 | k=7 | k=8 | 則 |
   |---|---|---|---|---|---|
   | 達成値総数 | 45 | 67 | 93 | 123 | **2k²−5 = (s²+4s−6)/2** (4/4) |
   | ep− always | 15 | 26 | 40 | 57 | **(3k²−11k+10)/2 = (3s²−10s+8)/8** (4/4) |
   | ep− cond | 2 | 3 | 2 | 1 | (不规则) |
   | ep− rank | 16-18 | 27-30 | 41-43 | 58/59 | |
   | ep+ always | 11 | 22 | 37 | 52 | 二次式則なし (差分 11/15/15) |
   | ep+ cond | 0 | 1 | 0 | 2 | |
   | ep+ rank | 12 | 23/24 | 38 | 53/54/55 | |
   | q0count ep− | ? | 42 | 82 | 142 | 2 次差 20 (3 点) |
   | q0count ep+ | ? | 2 | 2 | 2 | 定数 2 |

   (k=5 欄は K2693/K2694、k=6 欄は K2698/K2700、k=7 欄は K2702/K2707 から。
   q0count k=5 は未照合。)

6. **事前登録予測の突合 (0830z claim)**:
   - 達成値総数 2k²−5 = 123: **的中**。
   - ep− always k²+k−16 = 56 (k=5 anchor を 14 と誤想定した fit): **はずれ**
     (観測 57)。正しい K2693 anchor 15 で再 fit すると (3k²−11k+10)/2 が
     4 点完全成立 (上表)。
   - ep+ always 2k²−11k+16 = 56 (anchor 正しい): **反証** (観測 52)。
   - **+f_s+1 条件付きパターン** (高 t 側): s=8 crossF=f8+1 (K2693) /
     s=10 +f10+1 (K2698) / s=12 +f12+1 (K2702) / s=14 +f14+1 で
     **4/4 成立**。k-ladder 一般則候補 (全称証明は formscan/certify 課題)。

## 交叉検査・決定性

- xcheck14.js (独立実装: 再帰組合列挙 + model.js box5・増分 min/max なし):
  4 spot (各窓 2) の完全再計算で distinct/q0count/below/rank が exact 一致。
- 決定性: 全 spot モード 2 回実行で compact 出力が byte 一致
  (elapsedMs 除く)。出版 JSON は pretty-print (parse 同一)。
- 82 spot 中 9/1 (ep−)・43/5, 77/9 (ep+) など手計算可能な小 spot を含む。

## 限界

- [COMPUTED]: B≤20 の有限 spot による観測。always/conditional/never の
  全称性、rank 公式、cross の精密値は formscan (612 形式 vs box_q0 の Sturm
  符号構造・0730z claim OPEN 中) と certify で確定する。
- k-ladder 則 (2k²−5・(3s²−10s+8)/8・+f_s+1) は 4 点 [OBSERVED] の
  一般則候補であり、全称定理ではない。s=16 (k=9) での反証可能予測:
  達成値総数 157・ep− always 77・q0count(ep−) 222 (3 点 fit)・+f16+1 条件付き。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 根拠

- `research/experiments/s14-prescan-0830z-20261220/`
  (prescan14.js + xcheck14.js + model.js + outputs/*.json + README +
  MANIFEST)。
