---
id: K2709
title: "有限計算 S16-PRESCAN (s=16 両窓の q0 rank prescan) [COMPUTED]: 38 点盤 (k=9) の C(38,5)=501,942 部分集合を各窓全有理 spot B<=20 (ep− 44 / ep+ 39・計 83 spot・4,166 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/32),cot(π/33))) = +g2+g18、ep+ (t∈(cot(π/31),cot(π/32))) = +f18+g18 = 2Im(z^18)、q0count = 226 (ep−) / 2 (ep+) は窓内定数。達成 distinct 値 = 157・157 形式が全 83 spot 不変 (K2701 760 形式宇宙で universeMiss 0)。ep−: always-below 77 + conditional 1 (+f16+1 = +f_s+1: below ⟺ t>cross∈(154/15,113/11)・高 t 側) + never 79 (box 込み)、rank = 78/79 が t 単調。ep+: always 70 + conditional 4 (−f4+g8・+g10+f12・+g6+f12・+g8+f12・すべて高 t 側で窓下端寄り) + never 83 (box 込み)、rank = 71..75 が t 単調。K2708 事前登録予測の突合: ①達成値総数 2k²−5 = 157 的中 (5 点) ②ep− always (3k²−11k+10)/2 = 77 的中 (5 点) ③q0count 3 点二次fit 222 は反証 (観測 226) → 再 fit で **q0count(ep−) = 4·C(s/2,3)+2 = s(s−2)(s−4)/12+2 を発見** (42/82/142/226) → s=8 anchor 追加検証 (q0count-s8-check.js: ep− 19 spot で q0count=18・rank 16/17/18・distinct 45、ep+ 17 spot で q0count=2・rank 12 一定 = K2693/K2694 anchor の独立再確認) で **5 点成立** (18/42/82/142/226) ④**+f_s+1 条件付き (高 t 側) 5/5** (s=8/10/12/14/16) ⑤**q0count(ep+) = 2 も 5 点成立**。独立実装 xcheck 4 spot exact 一致・決定性 2 回 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s16-special
- rational-spot
- prescan
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g18、ep+ = +f18+g18 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 83 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に一般 k 座標-原子同一性の有限形式宇宙 (k=9: 19 原子・760 形式) を使用。universeMiss 0 (4,166 万評価)・K2701 系の k=9 実証
- type: extends
  target: K2708
  note: S14-PRESCAN の直接継続。K2708 が事前登録した k-ladder 予測 (達成値総数・ep− always・q0count・+f_s+1) の第 5 点検証。q0count 3 点二次fit の反証 → 4·C(s/2,3)+2 則の発見と k=5..9 の 5 点表
- type: related
  target: K2693
  note: s=8 ep− anchor (常時 15・rank 16/17/18・達成 45)。本 kit の q0count-s8-check.js で独立再確認し q0count=18 を初測定 (4·C(s/2,3)+2 則の k=5 点)
- type: related
  target: K2694
  note: s=8 ep+ anchor (rank 12 一定)。q0count-s8-check.js で独立再確認し q0count=2 を初測定 (q0count(ep+)=2 則の k=5 点)
- type: related
  target: K2702
  note: s=12 prescan。k-ladder 表の k=7 行 (q0count 82 を 4·C(6,3)+2 として則に組み込み)
- type: related
  target: K2707
  note: s=12 certify (ep+ rank 38 一定) と対照的な s=16 ep+ 条件付き 4・rank 71..75
artifacts:
- path: research/experiments/s16-prescan-0830z-20261220/prescan16.js
  role: verification-script
  note: 38 点 C(38,5) 完全列挙・below 分類・760 形式宇宙での形式同定・交差 bracket・K2708 予測突合 (全 spot モードで 83 spot)
- path: research/experiments/s16-prescan-0830z-20261220/xcheck16.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + box5) による 4 spot 完全再計算・exact 突合
- path: research/experiments/s16-prescan-0830z-20261220/q0count-s8-check.js
  role: verification-script
  note: s=8 両窓 anchor 検証 (K2693/K2694 rank の独立再確認 + q0count 18/2 の初測定 = q0count 則の k=5 点)
- path: research/experiments/s16-prescan-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (s12-prescan kit と verbatim)
- path: research/experiments/s16-prescan-0830z-20261220/outputs/prescan16.json
  role: verification-output
  note: allOK true・achievedInvariant true・q0count 226/2 定数・rank 78/79 (ep−)・71..75 (ep+)・always/conditional/never 全リスト込み・決定性 2 回 byte 一致
- path: research/experiments/s16-prescan-0830z-20261220/outputs/xcheck16.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s16-prescan-0830z-20261220/outputs/q0count-s8-check.json
  role: verification-output
  note: s=8 ep− (q0count 18・rank 16/17/18・19 spot)・ep+ (q0count 2・rank 12・17 spot)・lawHolds true
- path: research/experiments/s16-prescan-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く)
- path: research/experiments/s16-prescan-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s16-prescan-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s16-prescan-0830z.md
  role: session-log
---

# 有限計算 S16-PRESCAN (s=16 両窓の q0 rank prescan) [COMPUTED]

## 主張の範囲

s = 16 (k = 9)。盤面 model_points(9,A,B) の 38 点、
C(38,5) = 501,942 部分集合。B ≤ 20 の全既約有理 spot
(ep− 44 / ep+ 39・計 83 spot・41,661,186 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 原子 (K2701): f_{2r} = N^{9−r}(Im−Re)(z^{2r})、g_{2r} = N^{9−r}(Im+Re)(z^{2r})
  (r = 1..9)、1 = N^9 の 19 原子。形式宇宙は support≤2・係数 {±1,±2} の
  760 形式 (単原子 76 + 2 原子 684)。
- 窓 (ep = 16φ−π/2 の符号):
  - ep−: φ ∈ (π/33, π/32)、t ∈ (cot(π/32), cot(π/33)) =
    (10.1531703876…, 10.4724737951…)
  - ep+: φ ∈ (π/32, π/31)、t ∈ (cot(π/31), cot(π/32)) =
    (9.8846477984…, 10.1531703876…)
- box_q0 (K2685 定理 QG の pin、全偶数 s で [PROVED]):
  ep− = **+g2+g18**、ep+ = **+f18+g18** = 2·Im((A+Bi)^18)。

## 結果

1. **box_q0 達成**: 両窓全 83 spot で達成され、
   **q0count = 226 (ep−) / 2 (ep+) は窓内定数**。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値は **157**、
   形式同定も 157 形式、全 83 spot で不変。値重複 0・値→形式全単射。
   K2701 系の k=9 実証: universeMiss = 0。達成単原子形式は ±2 系 9 種のみ
   (ep−: +2g2,+2g4,…,+2g16,+2f18 / ep+: +2g2,…,+2g14,+2f16,+2f18)。
3. **ep− below 構造**: always-below 77 + conditional 1 + never 79 (box 込み)
   = 157。条件付き: **+f16+1** (= +f_s+1・s=16。
   below ⟺ t > cross、cross ∈ (154/15, 113/11) = (10.2667, 10.2727)、
   高 t 側・窓中央)。rank(t) = 78 (15 spot) / 79 (29 spot) が t 単調。
   観測予想: rank(t) = 78 + [t > cross(+f16+1)]。
4. **ep+ below 構造**: always-below 70 + conditional 4 + never 83 (box 込み)
   = 157。条件付き (すべて高 t 側・窓下端寄り):
   - **−f4+g8**: cross ∈ (188/19, 99/10)、30/39 spot below
   - **+g10+f12**: cross ∈ (199/20, 10)、19/39
   - **+g6+f12**: cross ∈ (10, 201/20)、18/39
   - **+g8+f12**: cross ∈ (81/8, 152/15)、3/39
   rank(t) = 71 (9) / 72 (11) / 73 (1) / 74 (15) / 75 (3) が t 単調。
   ep+ 条件付き数は 0/1/0/2/4 (s=8/10/12/14/16) と増加傾向。
   **注意**: 4 bracket とも窓下端 (9.8846…) 側に偏っており、 denser spot
   では追加の条件付きが現れ ep+ always 70 は下方修正されうる
   (formscan で確定)。
5. **K2708 事前登録予測の突合**:
   - 達成値総数 2k²−5 = **157: 的中** (k=5..9 で 45/67/93/123/157・5 点)。
   - ep− always (3k²−11k+10)/2 = **77: 的中** (15/26/40/57/77・5 点)。
   - q0count(ep−) 3 点二次fit (10k²−90k+222 = 222): **反証** (観測 226)。
   - **+f_s+1 条件付き (高 t 側): 5/5 成立**
     (s=8 crossF=f8+1 / s=10 +f10+1 / s=12 +f12+1 / s=14 +f14+1 /
     s=16 +f16+1)。
6. **q0count(ep−) の新則 (本 rung の発見)**: 反証を受けて再 fit すると
   **q0count(ep−) = 4·C(s/2,3) + 2 = s(s−2)(s−4)/12 + 2** が
   s=10/12/14/16 (42/82/142/226) の 4 点で成立。
   **s=8 (k=5) anchor 追加検証** (q0count-s8-check.js): ep− 窓 19 spot で
   q0count = 18 = 4·C(4,3)+2 ✓、rank 16/17/18・distinct 45
   (K2693 anchor の独立再確認)、ep+ 窓 17 spot で q0count = 2・rank 12 一定
   (K2694 anchor の独立再確認) ⟹ **q0count 則は 5 点成立**
   (18/42/82/142/226)、**q0count(ep+) = 2 も 5 点成立**。

## k-ladder 表 (k=5..9 = s=8..16)

| 量 | k=5 | k=6 | k=7 | k=8 | k=9 | 則 |
|---|---|---|---|---|---|---|
| 達成値総数 | 45 | 67 | 93 | 123 | 157 | **2k²−5 = (s²+4s−6)/2** (5/5) |
| ep− always | 15 | 26 | 40 | 57 | 77 | **(3k²−11k+10)/2 = (s−2)(3s−4)/8** (5/5) |
| ep− cond | 2 | 3 | 2 | 1 | 1 | +f_s+1 は 5/5・g 族は 1/2/1/0/0 と縮小 |
| ep− rank | 16-18 | 27-30 | 41-43 | 58/59 | 78/79 | |
| ep+ always | 11 | 22 | 37 | 52 | 70 | 則なし (差分 11/15/15/18) |
| ep+ cond | 0 | 1 | 0 | 2 | 4 | 増加傾向 |
| ep+ rank | 12 | 23/24 | 38 | 53-55 | 71-75 | |
| q0count ep− | 18 | 42 | 82 | 142 | 226 | **4·C(s/2,3)+2 = s(s−2)(s−4)/12+2** (5/5) |
| q0count ep+ | 2 | 2 | 2 | 2 | 2 | **定数 2** (5/5) |

(k=5 欄は K2693/K2694 + 本 kit の q0count-s8-check、k=6..8 欄は
K2698/K2700・K2702/K2707・K2708 から。)

## 交叉検査・決定性

- xcheck16.js (独立実装: 再帰組合列挙 + model.js box5・増分 min/max なし):
  4 spot (ep− 41/4, 51/5・ep+ 99/10, 71/7) の完全再計算で
  distinct/q0count/below/rank が exact 一致。
- q0count-s8-check.js: s=8 両窓 (19+17 spot) で K2693/K2694 の rank・
  達成値 45 を独立再確認しつつ q0count 18/2 を初測定。
- 決定性: 全 spot モード 2 回実行で compact 出力が byte 一致
  (elapsedMs 除く)。出版 JSON は pretty-print (parse 同一)。

## 限界

- [COMPUTED]: B≤20 の有限 spot による観測。always/conditional/never の
  全称性、rank 公式、cross の精密値は formscan・certify で確定する。
  特に ep+ 側の条件付き bracket は窓下端に近く、ep+ always 70 は
  denser spot で下方修正されうる。
- k-ladder 則 (2k²−5・(s−2)(3s−4)/8・4·C(s/2,3)+2・q0count(ep+)=2・
  +f_s+1) は 5 点 [OBSERVED] の一般則候補であり全称定理ではない。
  s=18 (k=10) での反証可能予測: 達成値総数 195・ep− always 100・
  q0count(ep−) 338・+f18+1 条件付き。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 根拠

- `research/experiments/s16-prescan-0830z-20261220/`
  (prescan16.js + xcheck16.js + q0count-s8-check.js + model.js +
  outputs/*.json + README + MANIFEST)。
