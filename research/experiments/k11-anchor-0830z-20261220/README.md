# k11-anchor (s=20 k-ladder 第 7 点 anchor + 大域最小族 MIN-FAMILY)

fast lane s11, 2026-12-20 0830z task 6。
K2713 claim Notes が事前登録した k=11 (s=20) 予測
(q0count(ep−) = 482・q0count(ep+) = 2・達成値 237・
S± index {0,2,4,43,45}/{1,3,5,42,44}) の純 out-of-sample 検証と、
k=6..11 両窓 16 spot の全列挙による**大域最小 (rank-1) の剛族構造の同定**。

## R1 [COMPUTED] k=11 anchor: 事前登録予測 4/4 的中

46 点盤 (K=11)、C(46,5) = 1,370,754。両窓 4 有理 spot
(ep+: 25/2・62/5、ep−: 51/4・13/1) で BigInt 完全列挙:

| 量 | 予測 (事前登録) | 観測 | 判定 |
|---|---|---|---|
| q0count(ep−) = 4·C(10,3)+2 | 482 | 482 (2/2 spot) | 的中 |
| q0count(ep+) = 2 | 2 | 2 (2/2 spot) | 的中 |
| ep+ 達成 subset | S± = {0,2,4,43,45}/{1,3,5,42,44} | index 完全一致 (2/2) | 的中 |
| 達成値総数 2k²−5 | 237 | 237 (4/4 spot・両窓) | 的中 |
| R2 (K2713) の K=11 適用 | box5(S±) = pin | 厳密成立 (4/4) | 的中 |

k-ladder 表は 7 点に (達成値 45/67/93/123/157/195/237・
q0count(ep−) 18/42/82/142/226/338/482・q0count(ep+) 2 が 7/7)。
q0count(ep−) = 4·C(s/2,3)+2 と 2k²−5 は k=11 を fit に使っていない
**純予測**で第 2 回目の的中 (K2710 s=18 に続き)。

## R2 [COMPUTED] MIN-FAMILY: 大域最小の剛族構造 (新規)

k=6..11 両窓 16 spot の全列挙で、各 spot の**大域最小 box は
ちょうど 4 subset**で達成され、index タプルは剛 (spot 間で完全同一):

- **ep+ 窓**: {rung K−2 (q0,q1), rung K−1 (q0,q1), rung K 単点
  (q0 or q1)} × 鏡像 (q2,q3 側)。box = **g_{2K−4} − g_{2K}** (U-span)。
- **ep− 窓**: {rung K−2 単点 (q0 or q1), rung K−1 (q0,q1),
  rung K (q0,q1)} × 鏡像。box = **f_{2K} − f_{2K−4}** (V-span)。

2 原子差公式は 16/16 spot で BigInt 厳密一致
(minFormulaOK・minFamilyExact とも allOK true)。
倍数度 4 = 単点選択 2 × 鏡像 2。
ep+ 側は U-span・ep− 側は V-span が box を与える (minfamily.js
の uspan/vspan 分離で確認)。

**解釈**: 達成値宇宙 (2k²−5 個) の rank-1。pin (box_q0) は
rank 97..101 (k=10 ep−) などの中位に位置し (K2709/K2710)、
min family は pin family (極 + rung-1/rung-K の「広がり」型) と
対になる**頂部 rung 隣接「クラスタ」型**。単点の所属 rung が
窓境界 cot(π/(4K−4)) をまたいで rung K → rung K−2 へ変形する
様式は S± ブリッジ (K2713) と同型 (argmax/argmin 原子の交代)。

## R3 [COMPUTED] belowPinDistinct 観測と prescan との相互検証

各 spot の pin 未満 distinct 値数:

| k | ep+ spot | below | ep− spot | below |
|---|---|---|---|---|
| 6 | 31/5 | 22 | 13/2 | 27 |
| 7 | 37/5 | 37 | 31/4 | 41 |
| 8 | 43/5 | 53 | 9/1 | 57 |
| 9 | 10/1 | 72 | 41/4 | 77 |
| 10 | 45/4, 56/5 | 90, 90 | 23/2, 58/5 | 96, 99 |
| 11 | 25/2, 62/5 | 113, 113 | 51/4, 13/1 | 117, 123 |

- k=8/9/10 の ep− anchor spot (9/1・41/4・23/2) は
  K2708/K2709/K2710 の **always 数 57/77/96 と完全一致**
  (条件付き形式が未トリガーの spot)。
- k=10 ep− 58/5 の 99 = 96+3 は K2710 の条件付き
  (+f18+1・+g8+f14・+g10+f14、cross < 11.6) と整合。
- k=6/7 ep− (13/2・31/4) は always 26/40 の +1 (条件付き 1 個
  トリガー)、k=8/9 ep+ は 52/70 の +1/+2。本列挙と既刊 prescan の
  相互検証として機能。
- k=11 ep+ の 113 は 2 spot で同値 (always 数の候補。
  全窓 prescan での確定は次課題)。

## 実行方法

```sh
node k11-anchor-final.js   # 16 spot 決定版スキャン (allOK true)
node xcheck11.js           # 独立実装 (再帰組合列挙 + model.js box5) 4 spot 再計算
```

## 検証

- 独立実装 xcheck11.js: k=10 23/2・k=11 25/2・51/4・13/1 の 4 spot で
  min・minCount・pinCount・distinct・minSubs すべて exact 一致。
- 決定性: 両 script 2 回実行、ms フィールド除き byte 一致
  (outputs/determinism.txt)。
- 出力: outputs/k11-anchor-final.json (allOK true・16 case 全録)・
  outputs/xcheck11.json。

## ファイル

- `k11-anchor-final.js` (決定版 16 spot スキャン)
- `xcheck11.js` (独立実装)
- `model.js` (model_points/box5/cipow・既存 kit と verbatim・同一 sha256)
- `outputs/k11-anchor-final.json`・`outputs/xcheck11.json`・
  `outputs/determinism.txt`
- `MANIFEST-sha256.txt`
