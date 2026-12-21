# s18-prescan (s=18, k=10) — 両窓 q0 rank prescan [COMPUTED]

fast lane s11, 2026-12-20 0830z task 3。K2709 (S16-PRESCAN) の直接継続。
K2709 が事前登録した k-ladder 予測の**純 out-of-sample 第 6 点検証**。

## 設定

- 盤面: model_points(10, A, B) の 42 点。C(42,5) = 850,668 部分集合/spot。
- 窓 (K2685 定理 QG の box_q0 pin、全偶数 s で [PROVED]):
  - ep−: t ∈ (cot(π/36), cot(π/37)) = (11.4300523…, 11.7491495…)、
    box_q0 = **+g2+g20**
  - ep+: t ∈ (cot(π/35), cot(π/36)) = (11.1109100…, 11.4300523…)、
    box_q0 = **+f20+g20** = 2Im((A+Bi)^20)
- spot: B ≤ 20 の全既約有理点 = **ep− 41 / ep+ 43・計 84 spot**
  (71,456,112 box 評価)。BigInt 完全列挙 (増分 min/max 5 重ループ)。
- 形式宇宙 (K2701): 21 原子 (f2..f20, g2..g20, 1) × support ≤ 2 ×
  係数 {±1, ±2} = **924 形式** (単原子 84 + 2 原子 840)。

## 結果

| 量 | ep− | ep+ |
|---|---|---|
| spots | 41 | 43 |
| q0count (窓内定数) | **338** | **2** |
| 達成 distinct 値 (= 形式数、全 spot 不変) | **195** | **195** |
| always-below | 96 | 90 |
| conditional | 4 | 3 |
| never-below (box 込み) | 95 | 102 |
| rank (t 単調) | 97..101 | 91..94 |
| universeMiss | 0 | 0 |

- always + conditional + never = 195 (両窓で検証)。
- 達成単原子形式は ±2 系のみ:
  ep− = {+2g2, +2g4, …, +2g18} ∪ {+2f20} (10 = k 個)、
  ep+ = {+2g2, …, +2g16} ∪ {+2f18, +2f20} (10 = k 個)。
  (s=16 と同型: ep− {+2g_{2r}: r≤k−1} ∪ {+2f_{2k}}、
  ep+ {+2g_{2r}: r≤k−2} ∪ {+2f_{2k−2}, +2f_{2k}}。)
- ep− 条件付き (すべて高 t 側・t 単調):
  - **+f18+1** (= +f_s+1): below ⟺ t > cross、cross ∈ (196/17, 173/15)、30/41 spot
  - **+g8+f14**: cross ∈ (231/20, 104/9)、26/41
  - **+g10+f14**: cross ∈ (104/9, 185/16)、25/41
  - **−f4+g8**: cross ∈ (82/7, 211/18)、4/41 (窓上端近く)
- ep+ 条件付き (すべて高 t 側・t 単調):
  - **−f4+g6**: cross ∈ (45/4, 214/19)、24/43
  - **+g12+f14**: cross ∈ (205/18, 57/5)、5/43
  - **+g6+f14**: cross ∈ (57/5, 194/17)、4/43
- rank 公式 (全 84 spot で検証):
  rank(t) = always + 1 + #{条件付き c : t > maxAboveT(c)}
  (ep−: 97→98 (+f18+1) →99 (+g8+f14) →100 (+g10+f14) →101 (−f4+g8)、
  ep+: 91→92 (−f4+g6) →93 (+g12+f14) →94 (+g6+f14))。

## K2709 事前登録予測の突合 (第 6 点)

| 予測 | 期待値 | 観測 | 判定 |
|---|---|---|---|
| 達成値総数 2k²−5 | 195 | 195 | **的中 (6/6)** |
| q0count(ep−) = 4·C(s/2,3)+2 | 338 | 338 | **的中 (6/6・初の純予測)** |
| q0count(ep+) = 2 | 2 | 2 | **的中 (6/6)** |
| +f18+1 条件付き (高 t 側) | 出現 | 出現 (30/41) | **的中 (6/6)** |
| ep− always (3k²−11k+10)/2 | 100 | **96** | **反証 (5 点で成立していた則が崩壊)** |
| ep+ always (則なし) | — | 90 (系列 11/22/37/52/70/90) | 観測 |

**ep− always の二次式則 (3k²−11k+10)/2 = (s−2)(3s−4)/8 は k=10 で反証**。
15/26/40/57/77/96 (差分 11/14/17/20/19・第二差分 3/3/3/−1) は
多項式則を持たない。5 点を完全に通る二次式でも 6 点目で崩れる実例
(本レーンで 3 件目の fit 反証: K2708 ep+ always、K2709 q0count fit、本件)。
原因の構造候補: k=10 で ep− 条件付きが 1→4 に増え、うち 3 件
(+f18+1・+g8+f14・+g10+f14) の cross が窓中央 (t≈11.53-11.56) に
密集して rank 階段が密になる。always 側は g+f 系条件付きの増加で
従来則から 4 だけ下振れ。

## 実行方法

```sh
NSPOTS=1000 node prescan18.js > outputs/prescan18-compact.json   # 全 84 spot
node xcheck18.js      # 独立実装で 4 spot 再計算・exact 突合 (要 outputs/prescan18.json)
```

## 検証

- xcheck18.js (独立実装: 再帰組合列挙 + model.js box5・増分 min/max なし):
  ep− 23/2, 35/3・ep+ 34/3, 45/4 の 4 spot で distinct/q0count/below/rank
  が exact 一致・allOK true (各 spot 850,668 部分集合の総数照合込み)。
- 決定性: 全 spot モード 2 回実行、elapsedMs 除去後 byte 一致
  (sha256 5ebe373f…)。
- 値→形式全単射 (belowFormCount = belowDistinct・achievedFormCount =
  distinctValues を全 84 spotで検証・allOK true)。

## ファイル

- `prescan16.js` 相当: `prescan18.js` (本体)、`model.js` (s12/s14/s16 kit と同一 sha256)
- `xcheck18.js` (独立交叉検証)
- `outputs/prescan18.json` (全 spot・pretty-print)、`outputs/xcheck18.json`、
  `outputs/determinism.txt`
- `MANIFEST-sha256.txt`

## エピステミック状態

[COMPUTED] (B≤20 有限 spot の完全列挙)。全称主張は含まない。
k-ladder 則のうち 2k²−5・4·C(s/2,3)+2・q0count(ep+)=2・+f_s+1 は
6 点 [OBSERVED] (うち s=18 は純予測として的中)。ep− always 二次式は
[REFUTED-OBSERVED] (k=10 で反証)。ep+ always は則なし。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
