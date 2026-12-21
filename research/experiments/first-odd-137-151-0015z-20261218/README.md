# first-odd-137-151-0015z-20261218 — 奇数帯 open 2 分母の first 直接確定（K2603 sqMin witness × 1回確定補題）

高速レーン s11 (0015z) セッション第 3 弾。**状態: 完了（part1 クレーム f6274fda → part2 全成果出版）**。

## 主結果

- **first(137) = 258**（K2603 上界 375 は 117 緩い・winner は非平方 M）
- **first(151) = 280**（K2603 上界 375 は 95 緩い・winner は非平方 M）

いずれも**両側全称確定**: 1回確定補題（K2554・D4 対称化）により witness span s
での構成列挙 1 回が span ≤ s の全 config（M 上界なし）を網羅し、minSpan5 が
全域最小として得られる。first = minSpan5 + 1。

| 量 | q0=137 | q0=151 |
|---|---|---|
| 主列挙 span s | 374 | 374 |
| verdict | CONFIG_FOUND | CONFIG_FOUND |
| configs | 705 | 375 |
| minSpan5（全域最小 span） | 257 | 279 |
| **first** | **258** | **280** |
| 括弧 s | 256 NO_CONFIG | 278 NO_CONFIG |
| pairs | 39,548,581,510 | 39,548,581,510 |
| dupConflicts / uvFails | 0 / 0 | 0 / 0 |
| coverageOK | true | true |

## witness（最小 span 達成 config）

- q0=137: g=(−8861,15352)・M=314,201,225=5²·13·17·29·37·53（**非平方**）・
  5 点・span 257・[[0,0],[22,16],[−194,108],[63,133],[−105,235]]
  （17 config → 8 unit-類・すべて ncut5=258=first）
- q0=151: g=(−881,21058)・M=444,215,525=5²·13·17·37·41·53（**非平方**）・
  5 点・span 279・[[0,0],[96,44],[131,167],[−133,197],[−9,279]]
  （15 config → 8 unit-類・すべて ncut5=280=first）

**minM 初認証上界**: minM(137) ≤ 314,201,225・minM(151) ≤ 444,215,525。

**平方M最適性**: 両ターゲットとも非平方 M winner が勝ち（gap 117/95）。
奇数帯の確定 5 分母のうち平等集合型は 119 のみ（113/127/137/151 は非平方 M
が勝つ・gap 32/77/117/95）。K2603 平方M witness の緩さは奇数帯で
32..117 の範囲に分布。

## 検証電池

1. **witness 独立機械検証**（`scripts/verify_witness_odd2.js`・列挙コード非共有）:
   K2603 witness 2 本（span 374/374 の上界用）は 10/10 PASS×2
   （`outputs/witness-verify-odd2.txt`・q137 m=26869=97·277・
   q151 m=28885=5·53·109・円中心 w0/q0・半径 m/q0・denomExact・
   m 素因数すべて 1 mod 4）。
2. **独立 Python 検証**（`scripts/verify_configs.py`）: 705+375 config
   全再検証・all_ok（`outputs/verify-configs-odd2.json`・
   global minSpan5 再導出一致 257/279）。
3. **決定性**: o137m-r3 再実行 byte-identical（6e3fff07…・1/1・
   `outputs/determinism-odd2-sha256.txt`）。
4. **変異電池**（スポット o137m-r3・`outputs/mut-odd2-spot.json`）:
   - m2（span off-by-one）: 同一 144 g 集合で全 minSpan5 ちょうど +1
     （min 257→258）→ KILL
   - m3odd（denomExact 完全緩和・`scripts/mut-m3odd.js`・K2605 の発見に基づく）:
     円数 144→272,810・min minSpan5 257→32 → KILL
5. **括弧（bracket）**: minSpan5−1 での独立列挙が 2 ターゲットとも
   NO_CONFIG・境界 sharp（`outputs/merged-o137b.json`・`merged-o151b.json`）。

## インシデント開示

- ~01:47Z に本セッション 2 回目の環境リセットで work dir を喪失
（第 3 弾の初回起動直前・第 1〜2 弾は出版済みで証明値への影響ゼロ）。
出版済みキットからスクリプトを再取得（sha256 一致: f230c4a9…/8ec56628…）・
witness 再検証（10/10 PASS×2）の上で列挙をやり直した。第 1 弾の
~00:37Z リセットと合わせ、同一セッションで 2 回のリセットを越えて
5+2 分母の first を確定した。

## エピステミック状態

first(137)=258・first(151)=280 は**全称確定**（1回確定補題+有限完全列挙+
括弧両側+独立Python+決定性+変異）。minM は上界のみ（奇数帯 FIRSTHIT 走査
未実施）。gap 117/95 は有限観察。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）・
PC 到達不可（scheduled task）。
