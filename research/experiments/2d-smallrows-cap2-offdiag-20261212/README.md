# 2D 小行の完結（cap(3,5)=7・cap(3,6)=8・cap(4,7)=10・行法則 min(b+a−1,3a) の a≤3 での全称成立と a=4 での最初の破綻）+ cap2 非対角しきい値の延長（cap2(a,a+1)=2a を a=7,8 に・cap2(a,a+2)=2a を a=6..9 に）

実験日: 2026-12-12（高速レーン・10:43-11:2xZ）。曲線4点ゲーム（q=4・共円
または共線の4点禁止）の2D格子 a×b 盤の容量 cap(a,b) について、出版済み
精確値表（K2153/K2156/K2160・v3 キット）に残っていた小盤面のギャップ
3面を完全列挙で埋め、**行 a=1..6 が全 b について完結**した。また
制限付き容量 cap2（各列高々2点・K2168）の非対角シャープしきい値
cap2(a,a+1)=2a（出版 a=2..6）を a=7,8 に、b=a+2 側（出版 a=2..5）を
a=6..9 に延長した。

**他セッションとの棲み分け**: (7,13)@21 列満杯（1040z セッション実行中）・
cap2 対角 a=10,11（1030z セッション実行中）・W(3,q)/w33（別レーン）には
本キットは触れない。cap2 キットは 1055z セッションにより第三者検証済み
（XCHECKCAP2_1055Z_OK=241 BAD=0）——本キットの cap2 延長はその検証済み
エンジン・較正値の上に構築する。

## 主結果 1: 小行ギャップ3面の完全確定（新規・完全列挙）

| 盤 | cap | SAT 側（下限） | UNSAT 側（上限・完走） |
|---|---|---|---|
| (3,5) | **7** | SAT@7 4n・witness 両述語+行列式検証 | **UNSAT@8 131n 完走**（2回実行 node 数完全一致） |
| (3,6) | **8** | SAT@8 3n・witness 検証 | **UNSAT@9 85n 完走**（2回一致・出版 colfull5 の 85n と node 数完全一致） |
| (4,7) | **10** | SAT@10 47n・witness 検証 | **UNSAT@11 3,389n 完走**（2回一致） |

- いずれも健全エンジン colprof5（v5 多語マスク・K2164 監査済み・全 n 健全）。
  n=15/18/28 はいずれも v4 健全領域内でもある。
- 証人（(x,y) 座標・両 ablib 述語 C(T,4) 全組検査違反 0 に加え、独立
  Python 4×4 行列式 det[[x²+y²,x,y,1]]=0 検証でも違反 0）:
  - (3,5)@7: [[0,0],[0,1],[0,2],[1,2],[1,3],[1,4],[2,1]]
  - (3,6)@8: [[0,0],[0,1],[0,2],[1,0],[1,4],[1,5],[2,1],[2,5]]
  - (4,7)@10: [[0,0],[0,1],[0,2],[1,1],[1,3],[1,5],[2,4],[2,5],[2,6],[3,6]]

## 主結果 2: 行 a=1..6 の完結と行法則

新値3面 + 転置対称性（cap(a,b)=cap(b,a)）+ 出版値で、**行 a=1..6 が
すべての b ≥ 1 で確定**:

```
b:      1  2  3  4  5  6  7  8  9 10 11 12 13 14 ...
a=1:    1  2  3  3  3  3  3  3  3  3  3  3  3  3
a=2:    2  3  4  5  6  6  6  6  6  6  6  6  6  6
a=3:    3  4  5  6  7  8  9  9  9  9  9  9  9  9
a=4:    3  5  6  7  9  9 10 11 12 12 12 12 12 12
a=5:    3  6  7  9  9 10 11 12 13 14 14 15 15 15
a=6:    3  6  8  9 10 11 13 13 14 15 16 17 18 18
```

（新規3面は (3,5),(3,6),(4,7) とその転置 (5,3),(6,3)。他はすべて出版値
または全称ストリップ定理 cap(a,b)=3a ∀b≥position(a)（position 系列
3,5,7,9,12,13）と cap(1,b)=min(b,3)。）

**行法則（新規の定型化）**: a ∈ {1,2,3} に対し

**cap(a,b) = min(b+a−1, 3a) がすべての b ≥ 1 で成立する。**

- a=1: min(b,3)（ストリップ定理）。
- a=2: min(b+1,6)（b=1..5 は出版精確値・b≥5 はストリップ定理）。
- a=3: min(b+2,9)（b=1..6 は精確値〔b=5,6 が本キット〕・b≥7 はストリップ定理）。
- **この素朴法則の最初の破綻は (4,5)**: min(8,12)=8 < 9 = cap(4,5)
  （出版値）。v3 キットが反証した一般則 cap(a,b)=min(a+b−1,3a) の
  **正確な成立範囲が min(a,b) ≤ 3 と確定**した。
- 観察: a=4 行 7,9,9,10,11,12 は a=3 行の +1 平行版から (4,5) の +2
  ジャンプで外れる。a=5 行 9,10,11,12,13,14,14,15 と a=6 行
  11,13,13,14,15,16,17,18 も単調だが素朴線形則には乗らない。

## 主結果 3: cap2 非対角しきい値の延長（K2168 の延長・新規）

出版済みエンジン colprof5k2（v5 系・kmax=2・1055z 第三者検証済みキット
と byte-exact・sha256 照合）で T=2a の SAT を検索:

| (a,b) | T=2a | nodes | witness | 帰結 |
|---|---|---|---|---|
| (7,8) | 14 | SAT 2,098n | 両述語+行列式検証・全列ちょうど2 | **cap2(7,8) = 14 = 2a** |
| (8,9) | 16 | SAT 12,907n | 同上 | **cap2(8,9) = 16 = 2a** |
| (9,10) | 18 | **SAT 658,311n**（1,800s 予算内で完走） | witness 両述語+行列式検証・全列ちょうど2 | **cap2(9,10) = 18 = 2a** |
| (6,8) | 12 | SAT 35n | 検証済み | **cap2(6,8) = 12 = 2a** |
| (7,9) | 14 | SAT 97n | 検証済み | **cap2(7,9) = 14 = 2a** |
| (8,10) | 16 | SAT 255n | 検証済み | **cap2(8,10) = 16 = 2a** |
| (9,11) | 18 | SAT 19,582n | 検証済み | **cap2(9,11) = 18 = 2a** |

- 上限 2a は自明（kmax・列数）なので SAT@2a で確定。
- **シャープしきい値 cap2(a,a+1) = 2a は a=2..9 に拡大**（出版 a=2..6 +
  本キット a=7,8,9）。b=a+2 側も a=2..9 に拡大（出版 a=2..5 + 本キット
  a=6..9）。
- 全 witness: 両 ablib 述語 C(T,4) 全組検査違反 0 + 独立 Python 行列式
  検証違反 0 + 各列ちょうど2点（kmax 制約充足）を機械確認。

### 観察: (9,10) の証人の深さと DFS 証人の非入れ子性

- **(9,10)@18 の最初の SAT 証人は DFS 658,311n 到達後に発見**
  （(9,11)@18 の 19,582n と対照的——幅が1狭いと証人は探索順序で
  ~33倍深い）。対角 (9,9)@18 UNSAT 748,423n（出版・第三者検証済み）
  と同規模の木であり、cap2(9,10) の決着にはこの規模の探索が必要だった。
  （当初 1,800s の予算内で完走し TIMEOUT にはならなかった。）
- (7,8) 証人の (8,9) 盤への埋め込み+新列2点拡張は 0 通り、(8,9)→(9,10)
  も 0 通り（nest_test.js・全ペア走査）。DFS が返す証人は一般構成の種に
  ならない。cap2(a,a+1)=2a の全称証明には構造化された構成が別途必要
  （予想のまま）。

## 較正（出版値との完全一致）

- colprof5: (7,7)@15 UNSAT **686,004n** == 出版 colprof4/colprof5 値・
  (7,7)@14 SAT **28,074n** == 出版値（witness 逐語一致）・(5,11)@15
  UNSAT **218,022n** == 出版値。
- colprof5k2: (6,7)@12 SAT **407n** == 出版値（K2168 表）。
- (3,6)@9 UNSAT **85n** == 出版 colfull5 値（K2166 機械確認・同一木）。
- エンジン・ライブラリはすべて出版キットから sha256 照合の上で取得
  （colprof5 894cb0ff…・colprof5k2 6cc4cd73…〔訂正後の出版ハッシュ〕・
  ablib 04d82a10…・twod_capacity3 86fc5e20…）。

## 決定性

- (3,5)@8: 131n = 131n（2回）。(3,6)@9: 85n = 85n（2回）。
  (4,7)@11: 3,389n = 3,389n（2回）。いずれも node 数・sumPruned・checks
  完全一致（run2 ファイル参照）。SAT 側は witness 固定で決定的。

## 再現手順

```sh
node scripts/colprof5.js 3 5 8 120 output/cp5_3x5_8.json        # UNSAT 131n
node scripts/colprof5.js 3 5 7 120 output/cp5_3x5_7.json        # SAT 4n
node scripts/colprof5.js 3 6 9 120 output/cp5_3x6_9.json        # UNSAT 85n
node scripts/colprof5.js 3 6 8 120 output/cp5_3x6_8.json        # SAT 3n
node scripts/colprof5.js 4 7 11 240 output/cp5_4x7_11.json      # UNSAT 3,389n
node scripts/colprof5.js 4 7 10 240 output/cp5_4x7_10.json      # SAT 47n
node scripts/colprof5k2.js 7 8 14 600 output/k5_7x8_14.json    # SAT 2,098n
node scripts/colprof5k2.js 8 9 16 900 output/k5_8x9_16.json    # SAT 12,907n
node scripts/colprof5k2.js 6 8 12 240 output/k5_6x8_12.json     # SAT 35n
node scripts/colprof5k2.js 7 9 14 240 output/k5_7x9_14.json     # SAT 97n
node scripts/colprof5k2.js 8 10 16 240 output/k5_8x10_16.json  # SAT 255n
node scripts/colprof5k2.js 9 11 18 2400 output/k5_9x11_18.json  # SAT 19,582n
node scripts/colprof5k2.js 9 10 18 2400 output/k5_9x10_18.json  # SAT 658,311n
python3 scripts/det_verify.py output/cp5_3x5_7.json output/cp5_3x6_8.json output/cp5_4x7_10.json output/k5_*.json
```

## エピステミック状態

- cap(3,5)=7・cap(3,6)=8・cap(4,7)=10: 完全列挙（SAT witness 両述語+
  行列式検証 + UNSAT 完走・2回実行一致）。全称主張ではない（単点値）。
- 行 a=1..6 の完結表: 各マスは精確値（完全列挙）または全称ストリップ
  定理（紙証明）または転置。表全体の正しさはこれらの証拠の寄せ集め。
- 行法則 min(b+a−1,3a)（a≤3）: b ≤ 2a 系の有限部分は精確値の列挙、
  b ≥ position(a) はストリップ定理（全称）。「∀b ≥ 1」はこの2つの
  合成で全称。
- cap2(a,a+1)=2a（a=7,8,9）・cap2(a,a+2)=2a（a=6..9）: 完全列挙（SAT
  witness + 自明上界）。全称予想（∀a）は K2168 の予想のまま拡張され
  続ける（未証明）。
- (9,10)@18: SAT 658,311n 完走（witness 検証済み）。cap2(9,10)=18。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は
  chain owner 専限。check.py/build.py 未実行（repo checkout なし・
  慣例開示）。パソコン到達不可（scheduled task 実行）。

## ファイル

- scripts/colprof5.js, colprof5k2.js, ablib.js, twod_capacity3.js:
  出版キットと sha256 照合済みの byte-exact コピー（MANIFEST 参照）。
- scripts/det_verify.py: 独立 Python 4×4 行列式検証器（本キット新規）。
- scripts/verify_a7witness.js: 出版貪欲証人（a=7 行 SAT 側）の再検証。
- scripts/nest_test.js: DFS 証人の非入れ子性プローブ。
- output/cal_*: 較正実行（出版値との一致）。
- output/cp5_3x5_*, cp5_3x6_*, cp5_4x7_*: 新規精確値の実行記録
  （*_run2 は決定性再実行）。
- output/k5_*: cap2 延長の実行記録（k5_9x10_18.log は (9,10)@18
  658,311n 完走の生ログ・k5_6x7_12_recal.json は出版 407n 値の
  較正再現）。
- data/a7row_greedy_published.txt: 出版貪欲証人（a=7 行 SAT 側・
  verify_a7witness.js の入力）。
- output/a7witness_reverify.txt: 上記8証人の両述語再検証ログ
  （A7WITNESS_VERIFY OK・違反0）。
- output/det_verify_output.txt: 全 witness の独立 Python 4×4 行列式
  検証ログ（detBad=0）。
- output/nest_test_output.txt: DFS 証人非入れ子性プローブのログ
  （全ペア0通り）。
