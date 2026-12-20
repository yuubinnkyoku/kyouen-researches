---
id: K2710
title: "有限計算 S18-PRESCAN (s=18 両窓の q0 rank prescan) [COMPUTED]: 42 点盤 (k=10) の C(42,5)=850,668 部分集合を各窓全有理 spot B<=20 (ep− 41 / ep+ 43・計 84 spot・7,146 万評価) で BigInt 完全列挙。box_q0 pin (K2685 QG): ep− (t∈(cot(π/36),cot(π/37))) = +g2+g20、ep+ (t∈(cot(π/35),cot(π/36))) = +f20+g20 = 2Im(z^20)、q0count = 338 (ep−) / 2 (ep+) は窓内定数。達成 distinct 値 = 195・195 形式が全 84 spot 不変 (K2701 924 形式宇宙で universeMiss 0)。K2709 事前登録予測の純 out-of-sample 第 6 点検証: ①達成値総数 2k²−5 = 195 的中 (6/6) ②**q0count(ep−) = 4·C(s/2,3)+2 = 338 的中 (6/6・初の純予測)** ③q0count(ep+) = 2 的中 (6/6) ④+f18+1 = +f_s+1 条件付き (高 t 側・cross∈(196/17,173/15)) 出現で 6/6 ⑤**ep− always 二次式則 (3k²−11k+10)/2 = (s−2)(3s−4)/8 は反証** (予測 100・観測 96。15/26/40/57/77/96・第二差分 3/3/3/−1 で多項式則なし。5 点完全通過の二次式が 6 点目で崩れた実例) ⑥ep+ always 90 (系列 11/22/37/52/70/90・差分 11/15/15/18/20・則なし)。ep−: always 96 + conditional 4 (+f18+1 30/41・+g8+f14 26/41・+g10+f14 25/41・−f4+g8 4/41・すべて高 t 側) + never 95、rank 97..101 が t 単調で rank(t) = 97 + #{cross < t} が成立。ep+: always 90 + conditional 3 (−f4+g6 24/43・+g12+f14 5/43・+g6+f14 4/43) + never 102、rank 91..94。達成単原子形式は ±2 系のみで ep− {+2g_{2r}: r≤k−1}∪{+2f_{2k}}・ep+ {+2g_{2r}: r≤k−2}∪{+2f_{2k−2},+2f_{2k}} (各 k=10 個・s=16 と同型)。独立実装 xcheck 4 spot exact 一致・決定性 2 回 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s18-special
- rational-spot
- prescan
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g20、ep+ = +f20+g20 = 2Im(z^{s+2})) は定理 QG の s≥6 両行から適用。q0count >= 1 の達成性を全 84 spot で確認
- type: depends_on
  target: K2701
  note: 達成値の形式同定に一般 k 座標-原子同一性の有限形式宇宙 (k=10: 21 原子・924 形式) を使用。universeMiss 0 (7,146 万評価)・K2701 系の k=10 実証
- type: extends
  target: K2709
  note: S16-PRESCAN の直接継続。K2709 が事前登録した k-ladder 予測の純 out-of-sample 第 6 点検証。q0count(ep−) = 4·C(s/2,3)+2 と 2k²−5 は的中・ep− always 二次式は反証 (5 点則の崩壊)
- type: related
  target: K2708
  note: k-ladder 表の k=8 行。ep− always 則の反証により K2708/K2709 の k-ladder 表の該当列は [REFUTED-OBSERVED] に格下げ
- type: related
  target: K2702
  note: k-ladder 表の k=7 行 (s=12)。達成値総数・q0count 則はなお 6/6 で健在
- type: related
  target: K2693
  note: k=5 anchor (常時 15)。ep− always 系列 15/26/40/57/77/96 の第 1 点
- type: related
  target: K2694
  note: k=5 ep+ anchor。q0count(ep+) = 2 則は s=18 まで 6/6
artifacts:
- path: research/experiments/s18-prescan-0830z-20261220/prescan18.js
  role: verification-script
  note: 42 点 C(42,5) 完全列挙・below 分類・924 形式宇宙での形式同定・交差 bracket・K2709 予測突合 (全 spot モードで 84 spot)
- path: research/experiments/s18-prescan-0830z-20261220/xcheck18.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + box5) による 4 spot 完全再計算・exact 突合
- path: research/experiments/s18-prescan-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (s12/s14/s16 kit と verbatim・同一 sha256)
- path: research/experiments/s18-prescan-0830z-20261220/outputs/prescan18.json
  role: verification-output
  note: allOK true・achievedInvariant true・q0count 338/2 定数・rank 97..101 (ep−)・91..94 (ep+)・always/conditional/never 全リスト込み・決定性 2 回 byte 一致
- path: research/experiments/s18-prescan-0830z-20261220/outputs/xcheck18.json
  role: verification-output
  note: 4 spot exact 一致・allOK true
- path: research/experiments/s18-prescan-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行の byte 一致記録 (elapsedMs 除く・sha256 5ebe373f…)
- path: research/experiments/s18-prescan-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s18-prescan-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s18-prescan-0830z.md
  role: session-log
---

# 有限計算 S18-PRESCAN (s=18 両窓の q0 rank prescan) [COMPUTED]

## 主張の範囲

s = 18 (k = 10)。盤面 model_points(10,A,B) の 42 点、
C(42,5) = 850,668 部分集合。B ≤ 20 の全既約有理 spot
(ep− 41 / ep+ 43・計 84 spot・71,456,112 box 評価) での完全列挙による
**有限計算** ([COMPUTED])。全称主張は含まない。

## 設定

- 原子 (K2701): f_{2r} = N^{10−r}(Im−Re)(z^{2r})、g_{2r} = N^{10−r}(Im+Re)(z^{2r})
  (r = 1..10)、1 = N^{10} の 21 原子。形式宇宙は support≤2・係数 {±1,±2} の
  924 形式 (単原子 84 + 2 原子 840)。
- 窓 (ep = 18φ−π/2 の符号):
  - ep−: φ ∈ (π/37, π/36)、t ∈ (cot(π/36), cot(π/37)) =
    (11.4300523…, 11.7491495…)
  - ep+: φ ∈ (π/36, π/35)、t ∈ (cot(π/35), cot(π/36)) =
    (11.1109100…, 11.4300523…)
- box_q0 (K2685 定理 QG の pin、全偶数 s で [PROVED]):
  ep− = **+g2+g20**、ep+ = **+f20+g20** = 2·Im((A+Bi)^20)。

## 結果

1. **box_q0 達成**: 両窓全 84 spot で達成され、
   **q0count = 338 (ep−) / 2 (ep+) は窓内定数**。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値は **195**、
   形式同定も 195 形式、全 84 spot で不変。値重複 0・値→形式全単射。
   K2701 系の k=10 実証: universeMiss = 0。達成単原子形式は ±2 系のみで
   ep− {+2g2,…,+2g18} ∪ {+2f20}・ep+ {+2g2,…,+2g16} ∪ {+2f18,+2f20}
   (各 10 = k 個・s=16 の同型パターンを再現)。
3. **ep− below 構造**: always-below 96 + conditional 4 + never 95 (box 込み)
   = 195。条件付き (すべて高 t 側・t 単調):
   - **+f18+1** (= +f_s+1): cross ∈ (196/17, 173/15)、30/41 spot below
   - **+g8+f14**: cross ∈ (231/20, 104/9)、26/41
   - **+g10+f14**: cross ∈ (104/9, 185/16)、25/41
   - **−f4+g8**: cross ∈ (82/7, 211/18)、4/41 (窓上端近く)
   rank(t) = 97..101 が t 単調で
   rank(t) = 97 + #{cross(+f18+1), cross(+g8+f14), cross(+g10+f14),
   cross(−f4+g8) < t} が全 41 spot で成立。
4. **ep+ below 構造**: always-below 90 + conditional 3 + never 102 (box 込み)
   = 195。条件付き (すべて高 t 側・t 単調):
   - **−f4+g6**: cross ∈ (45/4, 214/19)、24/43
   - **+g12+f14**: cross ∈ (205/18, 57/5)、5/43
   - **+g6+f14**: cross ∈ (57/5, 194/17)、4/43
   rank(t) = 91..94 が t 単調で同様の階段公式が成立。
5. **K2709 事前登録予測の突合 (純 out-of-sample 第 6 点)**:
   - 達成値総数 2k²−5 = **195: 的中** (k=5..10 で 45/67/93/123/157/195・6/6)。
   - **q0count(ep−) = 4·C(s/2,3)+2 = 4·C(9,3)+2 = 338: 的中**
     (18/42/82/142/226/338・6/6)。s=18 は fit に使っていない**初の純予測**
     で、組み合わせ則が多項式 fit より頑健であることを示す。
   - **q0count(ep+) = 2: 的中** (6/6)。
   - **+f18+1 条件付き (高 t 側): 出現で 6/6**
     (s=8/10/12/14/16/18・cross はすべて窓の中央から上側)。
   - **ep− always (3k²−11k+10)/2 = 100: 反証 (観測 96)**。
     系列 15/26/40/57/77/96 (差分 11/14/17/20/19・第二差分 3/3/3/−1)
     は多項式則を持たない。**5 点を完全に通る二次式でも 6 点目で崩れる**
     実例 (本レーンで 3 件目の fit 反証: K2708 ep+ always 4 点 fit、
     K2709 q0count 3 点 fit、本件 5 点 fit)。
   - ep+ always: **90** (系列 11/22/37/52/70/90・差分 11/15/15/18/20)。
     則なし。

## k-ladder 表 (k=5..10 = s=8..18)

| 量 | k=5 | k=6 | k=7 | k=8 | k=9 | k=10 | 則 |
|---|---|---|---|---|---|---|---|
| 達成値総数 | 45 | 67 | 93 | 123 | 157 | 195 | **2k²−5** (6/6) |
| ep− always | 15 | 26 | 40 | 57 | 77 | 96 | **則なし** (二次式は k=10 で反証) |
| ep− cond | 2 | 3 | 2 | 1 | 1 | 4 | 単調でない |
| ep− rank | 16-18 | 27-30 | 41-43 | 58/59 | 78/79 | 97-101 | |
| ep+ always | 11 | 22 | 37 | 52 | 70 | 90 | 則なし (差分 11/15/15/18/20) |
| ep+ cond | 0 | 1 | 0 | 2 | 4 | 3 | 単調でない |
| ep+ rank | 12 | 23/24 | 38 | 53-55 | 71-75 | 91-94 | |
| q0count ep− | 18 | 42 | 82 | 142 | 226 | 338 | **4·C(s/2,3)+2 = s(s−2)(s−4)/12+2** (6/6) |
| q0count ep+ | 2 | 2 | 2 | 2 | 2 | 2 | **定数 2** (6/6) |
| +f_s+1 条件付き | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **6/6** (高 t 側) |

(k=5 欄は K2693/K2694 + K2709 kit の q0count-s8-check、k=6..9 欄は
K2698/K2700・K2702/K2707・K2708・K2709 から。)

## 交叉検査・決定性

- xcheck18.js (独立実装: 再帰組合列挙 + model.js box5・増分 min/max なし):
  4 spot (ep− 23/2, 35/3・ep+ 34/3, 45/4) の完全再計算で
  distinct/q0count/below/rank が exact 一致 (各 850,668 部分集合の
  総数照合込み)・allOK true。
- 決定性: 全 spot モード 2 回実行で elapsedMs 除去後に byte 一致
  (sha256 5ebe373f…)。出版 JSON は pretty-print (parse 同一)。

## 限界

- [COMPUTED]: B≤20 の有限 spot による観測。always/conditional/never の
  全称性、rank 公式、cross の精密値は formscan・certify で確定する。
  特に ep− の +g8+f14・+g10+f14 の cross (11.55..11.56) は掃き出しの
  隙間が広く、denser spot で always 96 はさらに下方修正されうる
  (ただし 96 ≠ 100 なので二次式則の反証自体は影響を受けない)。
- 生き残った k-ladder 則 (2k²−5・4·C(s/2,3)+2・q0count(ep+)=2・+f_s+1) は
  6 点 [OBSERVED] の一般則候補であり全称定理ではない。
  s=20 (k=11) での反証可能予測: 達成値総数 2k²−5 = 237・
  q0count(ep−) 4·C(10,3)+2 = 482・q0count(ep+) = 2・+f20+1 条件付き。
  ep− always は予測不能 (則なし)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 根拠

- `research/experiments/s18-prescan-0830z-20261220/`
  (prescan18.js + xcheck18.js + model.js + outputs/*.json + README + MANIFEST)。
