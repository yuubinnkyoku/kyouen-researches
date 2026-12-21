# s=16 (k=9) q0 rank prescan — S16-PRESCAN (fast lane s11, 0830z task 2)

有限計算 [COMPUTED]。s=16 両窓の q0 rank prescan。
K2708 (S14-PRESCAN) の直接継続で、K2708 が事前登録した k-ladder
予測の検証が主目的。

## 設定

- 盤面: model_points(9,A,B) の 38 点。C(38,5) = 501,942 部分集合を各 spot で
  BigInt 完全列挙 (増分 min/max 5 重ループ)。
- 原子 (K2701): f_{2r} = N^{9−r}(Im−Re)(z^{2r})、g_{2r} = N^{9−r}(Im+Re)(z^{2r})
  (r=1..9)、1 = N^9 の 19 原子 (符号付き 38)。
- 形式宇宙 (K2701 系): support≤2・係数 {±1,±2}・760 形式
  (単原子 19×4 = 76 + 2 原子 C(19,2)×4 = 684)。
- 窓 (K2685 QG と同じ規約、ep = 16φ−π/2 の符号):
  - ep−: φ ∈ (π/33, π/32)、t ∈ (cot(π/32), cot(π/33)) =
    (10.1531703876…, 10.4724737951…)
  - ep+: φ ∈ (π/32, π/31)、t ∈ (cot(π/31), cot(π/32)) =
    (9.8846477984…, 10.1531703876…)
- box_q0 (K2685 定理 QG の pin、全偶数 s で [PROVED]):
  ep− = **+g2+g18**、ep+ = **+f18+g18** = 2·Im((A+Bi)^18)。
- spot: B≤20 の全既約有理 spot (ep− 44 / ep+ 39、計 83 spot・41,661,186 評価)。

## 結果 (要約)

1. **box_q0 達成**: 両窓全 spot で達成され、**q0count = 226 (ep−) / 2 (ep+) は
   窓内定数**。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値は **157**、形式同定も
   157 形式、全 83 spot で不変。値重複 0・値→形式全単射。
   **K2701 系の k=9 実証**: universeMiss = 0 (760 形式宇宙)。
   単原子形式は ±2 系 9 種 (ep−: +2g2..+2g16, +2f18 / ep+: +2g2..+2g14,
   +2f16, +2f18) のみ。
3. **ep− below 構造**: always-below 77 + conditional 1 + never 79 (box 込み)
   = 157。条件付き: **+f16+1** (= +f_s+1・s=16、below ⟺ t > cross、
   cross ∈ (10.2667, 10.2727) = (154/15, 113/11)、高 t 側・窓中央)。
   rank(t) = 78 (15 spot) / 79 (29 spot) が t 単調。
4. **ep+ below 構造**: always-below 70 + conditional 4 + never 83 (box 込み)
   = 157。条件付き (すべて高 t 側・窓下端寄り):
   - **−f4+g8**: cross ∈ (9.8947, 9.9) = (188/19, 99/10)、30/39 spot below
   - **+g10+f12**: cross ∈ (9.95, 10) = (199/20, 10)、19/39
   - **+g6+f12**: cross ∈ (10, 10.05) = (10, 201/20)、18/39
   - **+g8+f12**: cross ∈ (10.125, 10.1333) = (81/8, 152/15)、3/39
   rank(t) = 71 (9) / 72 (11) / 73 (1) / 74 (15) / 75 (3) が t 単調。
   ep+ 条件付き数は 0/1/0/2/4 (s=8/10/12/14/16) と増加傾向。
5. **K2708 事前登録予測の突合**:
   - 達成値総数 2k²−5 = **157: 的中** (第 5 点・k=5..9 で 45/67/93/123/157)。
   - ep− always (3k²−11k+10)/2 = **77: 的中** (第 5 点・15/26/40/57/77)。
   - q0count(ep−) 3 点二次fit 10k²−90k+222 = 222: **反証** (観測 226)。
   - **+f_s+1 条件付き (高 t 側): 5/5 成立** (s=8 crossF=f8+1 / s=10 +f10+1 /
     s=12 +f12+1 / s=14 +f14+1 / s=16 +f16+1)。
6. **q0count(ep−) の新則 (本 rung の発見)**: 反証を受けて再 fit すると
   **q0count(ep−) = 4·C(s/2,3) + 2 = s(s−2)(s−4)/12 + 2** が
   42/82/142/226 (s=10/12/14/16) の 4 点で成立。
   **s=8 (k=5) anchor 追加検証 (q0count-s8-check.js)**: ep− 窓 19 spot で
   q0count = 18 = 4·C(4,3)+2 ✓・rank 16/17/18・distinct 45
   (K2693 anchor の独立再確認)、ep+ 窓 17 spot で q0count = 2・rank 12 一定
   (K2694 anchor の独立再確認) ⟹ **q0count 則は 5 点成立**
   (18/42/82/142/226)、**q0count(ep+) = 2 も 5 点成立**。

## k-ladder 表 (k=5..9 = s=8..16)

| 量 | k=5 | k=6 | k=7 | k=8 | k=9 | 則 |
|---|---|---|---|---|---|---|
| 達成値総数 | 45 | 67 | 93 | 123 | 157 | **2k²−5** (5/5) |
| ep− always | 15 | 26 | 40 | 57 | 77 | **(3k²−11k+10)/2 = (s−2)(3s−4)/8** (5/5) |
| ep− cond | 2 | 3 | 2 | 1 | 1 | (+f_s+1 は 5/5・g 族は縮小 1/2/1/0/0) |
| ep− rank | 16-18 | 27-30 | 41-43 | 58/59 | 78/79 | |
| ep+ always | 11 | 22 | 37 | 52 | 70 | 則なし (差分 11/15/15/18) |
| ep+ cond | 0 | 1 | 0 | 2 | 4 | 増加傾向 |
| ep+ rank | 12 | 23/24 | 38 | 53-55 | 71-75 | |
| q0count ep− | 18 | 42 | 82 | 142 | 226 | **4·C(s/2,3)+2** (5/5) |
| q0count ep+ | 2 | 2 | 2 | 2 | 2 | **定数 2** (5/5) |

(k=5 欄は K2693/K2694 + 本 kit の q0count-s8-check、k=6..8 欄は
K2698/K2700・K2702/K2707・K2708 から。)

## s=18 (k=10) への反証可能予測 (次 rung)

- 達成値総数: 2·100−5 = **195**。
- ep− always: (300−110+10)/2 = **100**。
- q0count(ep−): 4·C(9,3)+2 = **338**。
- +f18+1 (= +f_s+1) が ep− 条件付き (高 t 側)。
- ep+ always/cond: 則なし (第 6 点の観測)。

## 交叉検証・決定性

- xcheck16.js: 独立実装 (再帰組合列挙 + model.js box5) で 4 spot
  (ep− 41/4, 51/5・ep+ 99/10, 71/7) を完全再計算、exact 一致。
- q0count-s8-check.js: s=8 両窓 anchor 検証 (上記)。
- 決定性: 全 spot 2 回実行で compact 出力 byte 一致 (elapsedMs 除く)。
- 出版 JSON は pretty-print (parse 同一)。

## ファイル

- prescan16.js: 本体 / xcheck16.js: 独立実装 / q0count-s8-check.js: s=8 anchor
- model.js: model_points/box5/cipow (s12-prescan kit と verbatim)
- outputs/prescan16.json・xcheck16.json・q0count-s8-check.json・determinism.txt

## 限界

- [COMPUTED]: B≤20 の有限 spot による観測。always/conditional/never の
  全称性・rank 公式は formscan/certify で確定。特に ep+ の条件付き 4 形式の
  bracket は窓下端 (9.8846…) に近く、より密な spot で追加の条件付きが
  出る可能性が残る (ep+ always 70 は下方修正されうる)。
- k-ladder 則 (2k²−5・(s−2)(3s−4)/8・4·C(s/2,3)+2・+f_s+1) は 5 点
  [OBSERVED] の一般則候補であり全称定理ではない。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
