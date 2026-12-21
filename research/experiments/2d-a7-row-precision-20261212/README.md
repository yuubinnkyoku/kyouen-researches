# 2D a=7 行の精確化: cap(7,8)=14 の完全確定・cap(7,9) ≥ 16（素朴法則 b+6 の上側破綻）・cap(7,10) ≥ 16・cap(7,11) ≥ 17・cap(7,12) ≥ 18（貪欲下界を4面更新）

実験日: 2026-12-12（高速レーン・10:48-11:35Z）。曲線4点ゲーム（q=4・共円
または共線の4点禁止）の2D格子 a×b 盤の容量 cap(a,b) について、K2163 次回
候補③「a=7 行 b=8..11 の UNSAT 完走」に着手し、**cap(7,8)=14 を完全列挙で
確定**、**cap(7,9) ≥ 16 を発見**（素朴法則 cap(7,b)=b+6 の上側破綻）、
出版貪欲下界を3面更新した。

**他セッションとの棲み分け**: (7,13)@21 列満杯は 1040z セッション実行中
（本キットは (7,13) の容量には触れない）。エンジン colprof5 は出版キット
と sha256 照合の byte-exact コピー（2d-smallrows-cap2-offdiag-20261212 に
同一エンジンを同日出版済み）。

## 主結果

| 盤 | 結果 | 根拠 |
|---|---|---|
| (7,8) | **cap(7,8) = 14** | (7,8)@15 **UNSAT 5,083,869n 完走**（983s・timeout なし）+ 出版貪欲証人14点（両述語+ハッシュ再検証） |
| (7,9) | **cap(7,9) ≥ 16** | SAT@15 14,268n・SAT@16 332,189n（両 witness 検証済み）。**法則値 b+6=15 を上回る** |
| (7,10) | **cap(7,10) ≥ 16** | SAT@16 15,638n（出版貪欲下界15を更新） |
| (7,11) | **cap(7,11) ≥ 17** | SAT@17 82,121n（貪欲下界16を更新） |
| (7,12) | **cap(7,12) ≥ 18** | SAT@18 2,157,368n 完走 1,709s（貪欲下界16を+2更新・witness 両述語+行列式検証） |

## 観察: 素朴法則の a=7 行での振動構造

- 素朴法則 cap(7,b) = b+6 = min(b+a−1, 3a) は b=8 で成立（14=14）。
- **b=9 で上側破綻**: cap(7,9) ≥ 16 > 15。b を1つ増やして容量が +2 以上。
- a=4 行（b=5 で一度破綻 → b=6..9 で法則回帰）と異なり、a=7 行は
  b=7（14>13）・b=8（成立）・b=9（≥16>15）と交互に振動する。
- cap(7,9) ≥ 16 は cap(7,10) の法則値 16 に既に到達している。
- **b=12 では法則値 18 に到達**（cap(7,12) ≥ 18）: K2163 の
  cap(7,12) ∈ [16,20] は [18,20] に更新。

## 観察: (7,9)@16 証人のギャップ列構造

DFS が返した (7,9)@16 証人は**列4が空**で、列0-3（8点）と列5-8（8点）の
2つの 7×4 ブロックに分割される（1820 quad 中1680 がブロック横断）。
(7,9)@15 証人も列4が空（8+7点）。一方 (7,11)@17 証人に空き列はなく、
(4,5)@9・(6,7)@13（他行の法則破綻点）にも空き列はない——ギャップ列
グルー構造は (7,9) の witness に特有の観察（構成則ではない）。

## 観察: 出版貪欲下界の弱点（b ≥ 10 で最初の7列に閉じこもる）

出版貪欲証人（a7row_greedy_published.txt・300 order・seed 12345）は
b=10..13 で**列7以降を一切使わない**（(7,10)@15 は列0-6・(7,11)@16 は
列0-6・(7,12)@16 は列0-6・(7,13)@17 は列0-6）。貪欲は (7,7) 型解に
閉じこもり、追加の行幅を活かせない。DFS witness は全幅を使い
1-2点の改善を得る——貪欲下界と真の容量のギャップは b とともに
開く可能性があり、a=7 行の精確化には完全列挙が必須。

## 観察: 全 a=7 行 DFS 証人が飽和（compat=0）

(7,7)@14（出版較正run）・(7,9)@15・(7,9)@16・(7,10)@16・(7,11)@17・
(7,12)@18 の6 witness すべてについて、空きセルへ1点追加して両立する
位置は **0個**（scripts/saturation_check.py・独立 Python 行列式検査・
output/saturation_output.txt）。K2162 の飽和表・K2163 の (7,7)@14
剛性観察と整合: DFS が返す証人は常に飽和配置であり、下限のさらなる
押し上げには飽和した配置全体の作り直しが必要。

## 較正

- colprof5: (7,7)@15 UNSAT 686,004n・(7,7)@14 SAT 28,074n は出版値と
  完全一致（cal_* ファイル・2d-smallrows-cap2-offdiag-20261212 でも
  同一較正を出版済み）。
- (7,8)@15 UNSAT 5,083,869n は本キットの新規完走（単回実行・決定的
  エンジン。較正3件が出版 node 数と完全一致しておりエンジン決定性は
  間接検証済み。run2 は長期予算の候補として残す）。

## エピステミック状態

- cap(7,8)=14: 完全列挙（UNSAT 完走 + SAT witness）。単点値。
- cap(7,9) ≥ 16・cap(7,10) ≥ 16・cap(7,11) ≥ 17: SAT witness による
  下限のみ（上界は 3a=21 または補題S）。cap(7,9) の確定には
  (7,9)@17 の UNSAT 完走が必要（未実行・高コスト予想）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は
  chain owner 専限。check.py/build.py 未実行（repo checkout なし・
  慣例開示）。パソコン到達不可（scheduled task 実行）。

## 再現手順

```sh
node scripts/colprof5.js 7 8 15 1200 output/cp5_7x8_15.json   # UNSAT 5,083,869n
node scripts/colprof5.js 7 9 15 240 output/cp5_7x9_15.json    # SAT 14,268n
node scripts/colprof5.js 7 9 16 600 output/cp5_7x9_16.json    # SAT 332,189n
node scripts/colprof5.js 7 10 16 240 output/cp5_7x10_16.json  # SAT 15,638n
node scripts/colprof5.js 7 11 17 600 output/cp5_7x11_17.json  # SAT 82,121n
node scripts/colprof5.js 7 12 18 1800 output/cp5_7x12_18.json  # SAT 2,157,368n
node scripts/colprof5.js 4 5 9 60 output/cp5_4x5_9.json        # SAT 506n（比較用）
node scripts/colprof5.js 6 7 13 120 output/cp5_6x7_13.json    # SAT 9,120n（比較用）
python3 scripts/det_verify.py output/cp5_7x9_15.json output/cp5_7x9_16.json output/cp5_7x10_16.json output/cp5_7x11_17.json output/cp5_7x12_18.json output/cal_cp5_7x7_14.json output/cp5_4x5_9.json output/cp5_6x7_13.json
python3 scripts/saturation_check.py output/cal_cp5_7x7_14.json output/cp5_7x9_15.json output/cp5_7x9_16.json output/cp5_7x10_16.json output/cp5_7x11_17.json output/cp5_7x12_18.json
node scripts/verify_a7witness.js data/a7row_greedy_published.txt  # 貪欲証人再検証
```

## ファイル

- scripts/colprof5.js, ablib.js, twod_capacity3.js: 出版エンジン
  （sha256 照合・2d-smallrows-cap2-offdiag-20261212 と同一）。
- scripts/det_verify.py: 独立 Python 4×4 行列式検証器。
- scripts/verify_a7witness.js: 出版貪欲証人再検証。
- scripts/saturation_check.py: witness の飽和（compat=0）検査器。
- output/saturation_output.txt: 飽和検査の実行ログ。
- data/a7row_greedy_published.txt: 出版貪欲証人。
- output/cp5_7x8_15.json: (7,8)@15 UNSAT 5,083,869n 完走。
- output/cp5_7x9_15.json, cp5_7x9_16.json: (7,9) の下限。
- output/cp5_7x10_16.json, cp5_7x11_17.json: (7,10)・(7,11) の下限。
- output/cp5_7x12_18.json: (7,12)@18 SAT 2,157,368n 完走の記録。
- output/cp5_4x5_9.json, cp5_6x7_13.json: 他行の法則破綻点の比較実行
  （空き列なしの確認用・出版値 (4,5)=9・(6,7)=13 の SAT 側再現）。
- output/cal_cp5_7x7_14.json, cal_cp5_7x7_15.json: 較正（出版値と一致）。
- output/chainA.log, chainB.log: 完走チェーンの生ログ。
  chainC_stage1_7x9T16.log: chainC 第1段（(7,9)@16）のスナップショット。
- output/det_verify_kit2_output.txt: 全 witness の独立行列式検証ログ。
- output/a7witness_reverify.txt: 出版貪欲証人8件の再検証ログ。
