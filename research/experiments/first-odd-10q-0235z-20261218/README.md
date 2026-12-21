# first-odd-10q-0235z-20261218 — 奇数帯 minM 既知・first 未確定 10 分母の first() 一括確定キャンペーン

高速レーン s11 (0235z) セッション第 2 弾（K2609 first(191)/first(199) 出版の続き）。
**状態: クレーム（part1）— witness 検証済み・列挙実行中**。

## 着手の判断・並走検出（開示）

- 0445z レーンが「奇数帯 minM FIRSTHIT 走査 [1,4e8] 完走」（commit 2ffc03ab・
  04:28Z）を出版し、その README 計画 3 に「minM 確定 19 分母のうち first 未確定
  分母（105,111,115,117,121,123,125,129,133,139）は witness span 231..315 で
  **後続セッション候補**」と明記・未クレーム。0420z レーンは first(103)、
  0445z レーンは first(101)/107/109/131 をクレーム済みのため、上記 10 分母は
  どのレーンにも握られていない。本セッションが全 10 本をクレームする。
- 本キャンペーンの first() 確定は **0445z 走査の正しさに依存しない**:
  witness は span の上界ヒントとしてのみ使い、first 値自体は
  有限完全列挙 + 括弧両側で独立に確定する（witness が誤りでも列挙が
  NO_CONFIG を返せば s を延長して再列挙するだけ）。

## witness（0445z scanA-4e8.json best・独立機械検証済み）

| q0 | M | span | w0 | minM（0445z） | 備考 |
|---|---|---|---|---|---|
| 105 | 309,491,221 | 315 | (0,79) | 309,491,221 | bestM=minM |
| 111 | 345,153,125 | 299 | (98,85) | 318,934,025 | **bestM≠minM**（loophole 可能性: 0445z 計測の ncut5min(minM)=306 > best 300） |
| 115 | 245,469,289 | 231 | (38,0) | 245,469,289 | bestM=minM |
| 117 | 329,878,625 | 281 | (86,112) | 329,878,625 | bestM=minM |
| 121 | 288,022,585 | 242 | (31,0) | 244,280,881 | **bestM≠minM** |
| 123 | 337,260,365 | 283 | (94,65) | 337,260,365 | bestM=minM |
| 125 | 286,434,889 | 250 | (0,42) | 285,789,769 | **bestM≠minM** |
| 129 | 361,627,825 | 284 | (124,6) | 361,627,825 | bestM=minM |
| 133 | 352,170,625 | 266 | (39,0) | 352,170,625 | bestM=minM |
| 139 | 348,168,925 | 261 | (32,80) | 348,168,925 | bestM=minM |

- 独立機械検証 `scripts/verify_witness_odd5.js`（本キット新規・一般 M 対応）:
  **10 witness × 10 検査 = 100/100 PASS**（原始類 gcd・5 点識別・
  |q0·p−w0|²=M 全点・denomExact・span 一致・族 F 所属）。
  `outputs/witness-verify-odd5.txt` 参照。
- スクリプト類（config_enum_chunk.js・merge_chunks.js・verify_configs.py・
  mut-m2.js・mut-m3odd.js・analyze_winners.py ほか）は 0235z 第 1 弾キット
  `first-odd-191-199-0235z-20261218` の出版済み実装と sha256 完全一致
  （MANIFEST-sha256 参照・列挙コードは K2609 の両側全称確定で実績済み）。

## 手法（K2609 と同一・1 回確定補題）

1. 主列挙: s = witness span（D4 対称化・原点正規化・8 分割 ux チャンク・
   2 並列）で全 config を列挙 → minSpan5。
2. first = minSpan5 + 1（1 回確定補題: s 走査は span≤s の全 config を網羅）。
3. 括弧: s = minSpan5 − 1 で NO_CONFIG を確認（境界 sharp・両側全称）。
4. 検証電池: verify_configs.py 独立 Python 再検証（主 + 括弧）・
   決定性（チャンク再実行 byte-identical）・変異電池 m2/m3odd
   （奇数帯は m3odd・単独実行）・族 F 所属・winner 類分析。
5. loophole 判定: minM の全原始 ≥5 点類の ncut5min を新規実装
   `loophole_scan.py`（本キットで出版）で独立計算し first と比較。
   bestM≠minM の 111/121/125 は特に注目（loophole なら奇数帯で
   119 型の平等集合とは別種の「非 minM 達成」の新例）。

## 実行順序（span 昇順・コスト順）

115 (s=231) → 121 (242) → 125 (250) → 139 (261) → 133 (266) →
117 (281) → 123 (283) → 129 (284) → 111 (299) → 105 (315)。

## エピステミック状態（part1 時点）

- witness 10/10 検証済み（上界の認証）。first は未確定（列挙中）。
- minM 値は 0445z レーンの走査結果の引用（本レーンの first 確定には不要）。
- **11×11 空盤は UNKNOWN 不変**・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。
