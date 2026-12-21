# first-odd-113-119-127-0015z-20261218 — 奇数帯 open 3 分母の first 直接確定（K2603 sqMin witness × 1回確定補題）

高速レーン s11 (0015z) セッション第 2 弾。**状態: 完了（part1 クレーム 7d80fa46 → part2 全成果出版）**。

## 主結果

- **first(113) = 227**（K2603 上界 259 は 32 緩い・winner は非平方 M 2 つ）
- **first(119) = 247**（K2603 witness が最適・**平等集合 {7,8,17,30,31,40,49,120} に 119 が追加**）
- **first(127) = 182**（K2603 上界 259 は 77 緩い・winner は非平方 M）

いずれも**両側全称確定**: 1回確定補題（K2554・D4 対称化）により witness span s
での構成列挙 1 回が span ≤ s の全 config（M 上界なし）を網羅し、minSpan5 が
全域最小として得られる。first = minSpan5 + 1。

| 量 | q0=113 | q0=119 | q0=127 |
|---|---|---|---|
| 主列挙 span s | 258 | 246 | 258 |
| verdict | CONFIG_FOUND | CONFIG_FOUND | CONFIG_FOUND |
| configs | 133 | 9 | 117 |
| minSpan5（全域最小 span） | 226 | 246 | 181 |
| **first** | **227** | **247** | **182** |
| 括弧 s | 225 NO_CONFIG | 245 NO_CONFIG | 180 NO_CONFIG |
| pairs | 8,998,702,918 | 7,443,273,126 | 8,998,702,918 |
| dupConflicts / uvFails | 0 / 0 | 0 / 0 | 0 / 0 |
| coverageOK | true | true | true |

## witness（最小 span 達成 config）

- q0=113: g=(−864,13673)・M=187,697,425=5²·17·29·97·157（非平方）・6 点中 5
  ・span 226・[[0,0],[−113,61],[113,109],[113,133],[−113,181]]
  （第 2 の winner M=219,285,625=5⁴·13·137·197 も同 span 達成）
- q0=119: g=(0,14645)・M=214,476,025=14645²（**平方**・5²·29²·101²）・5 点
  ・span 246・[[0,0],[123,119],[−123,119],[44,238],[−44,238]]
  （K2603 witness と同一類・w0=(0,8) 軸 c 類）
- q0=127: g=(−3124,12343)・M=162,109,025=5²·13²·17·37·61（非平方）・5 点
  ・span 181・[[−21,−3],[0,0],[61,45],[−116,56],[−120,128]]

**minM 上界（初認証）**: minM(113) ≤ 187,697,425・minM(119) ≤ 214,476,025・
minM(127) ≤ 162,109,025（奇数帯 113..199 は FIRSTHIT 走査未実施のため
これが初めての認証上界）。

**winner 類一様性**: 3 ターゲットとも winner M の原始 ≥5 類はすべて
ncut5=first（113: M=187,697,425 と 219,285,625 の各 2 類・119: 14645² の
2 類・127: 162,109,025 の 6 類）。

**平方M最適性の分岐**: 119 は sqMin=first（平等集合 9 分母目）。
113 は sqMin−first=32・127 は 77 の gap（非平方 M が勝つ・K2603 の
「平方M類が最適でない」族 {164,168,176,…} に奇数帯から 2 本追加）。

## 検証電池

1. **witness 独立機械検証**（`scripts/verify_witness_odd.js`・列挙コード非共有）:
   K2603 witness 3 本（span 258/246/258 の上界用）は 10/10 PASS×3
   （`outputs/witness-verify-odd.txt`）。円中心 w0/q0・半径 m/q0・
   |q0·p−w0|=m・denomExact・span・m 素因数すべて 1 mod 4。
2. **独立 Python 検証**（`scripts/verify_configs.py`）: 133+9+117 config
   全再検証・all_ok（`outputs/verify-configs-odd.json`）。
3. **決定性**: o113m-r3 再実行 byte-identical（b1cc82e8…・1/1・
   `outputs/determinism-odd-sha256.txt`）。
4. **変異電池**（スポット o113m-r3）:
   - m2（span off-by-one）: 同一 64 g 集合で全 minSpan5 ちょうど +1 → KILL
   - m3odd（denomExact 完全緩和・`scripts/mut-m3odd.js`）: 円数 64→113,532
     ・min minSpan5 226→25 → KILL
   - **開示**: 出版済み m3 変異（gcd ≤ 2）は奇数 q0 では**空振り**（q0 素数
     では gcd(g mod q0, q0) ∈ {1, q0} で 2 になり得ない・実測 same g set・
     diff 0）。奇数用に完全緩和版 m3odd を作成・KILL 確認。
5. **括弧（bracket）**: minSpan5−1 での独立列挙が 3 ターゲットとも
   NO_CONFIG・境界 sharp。

## 着手の判断（part1 クレーム時点）

- K2603（2355z）は奇数帯 q0∈[101,199] の 18 分母に上界としては初の
  first 値を与えたが（sqmin-table.json・firstKnown=false）、確定値なし。
  search_code で first(113)/first(119)/first(127) は K2603 のみにヒット。
- sqMin の小さい 3 分母が最安: 113≤259（span 258）・119≤247（246）・
  127≤259（258）。実行コストは各 ~7-9e9 pairs（168/176 主列挙の 1/4 以下）。
- 残る奇数帯 open: {137,151,161,167,191,199}（span 374..418）ほか
  sqMin null の分母（K2603 で平方M類ゼロ・witness 未知・走査が必要）。

## エピステミック状態

first(113)=227・first(119)=247・first(127)=182 は**全称確定**（1回確定補題+
有限完全列挙+括弧両側+独立Python+決定性+変異）。minM は上界のみ
（奇数帯は FIRSTHIT 走査未実施）。119 の平等集合参加は sqMin=first の
有限確認。113/127 の gap は有限観察。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）・
PC 到達不可（scheduled task）。
