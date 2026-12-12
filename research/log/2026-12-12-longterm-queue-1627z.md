# 2026-12-12 1627z 長期レーン — cap(7,12)/cap(7,13) ギャップクローズキュー + (8,14)@24 再起動宣言

## 背景

- 16:00Z 頃のサンドボックスリセット（本日8回目・1617z xcheck session log 参照）で
  前回起動の **(8,14)@24 colfull6 sym（PID 416・~15:21Z起動・予算10800s・期限~18:11Z）
  がプロセスごと喪失**した。15:53Z 時点で完了報告がないため再起動する。
- K2163 未解決2（(7,12)@19/@20・(7,13)@19/@20 完走で cap ∈ [18,20] 確定）も
  同時に実行する（colprof5・T≠3a は列プロファイルエンジンでないと走れないため）。

## 起動（2026-12-12 16:27Z・逐次キュー・1コアcgroup）

キュー順序（各ジョブの予算は maxsec 引数・TIMEOUT も実験事実として記録）:

1. `(7,12)@20 colprof5` 予算 3600s — UNSAT なら続けて `(7,12)@19` 予算 3600s
2. `(7,13)@20 colprof5` 予算 3600s — UNSAT なら続けて `(7,13)@19` 予算 3600s
3. `(8,14)@24 colfull6 sym` 予算 10800s（**position(8) ∈ {14, ≥15} の決定点**・
   SAT → position(8) = 14・UNSAT → position(8) ≥ 15・b=14 偶で sym は厳密半減）

最悪 ~7h・現実的には (7,12)@20 は 240s TIMEOUT 時 1,171,456n/4,886n/s から
~5M nodes ~17分と予想。環境リセットで喪失した場合は本 log の手順で再起動する。

## エンジン・較正（リセット後再構築・全 pin 一致）

- colfull6.js 3d789655…・ablib.js 04d82a10…・twod_capacity3.js 86fc5e20…
  （出版キット 2d-colfull6-engine-1210z-20261212 から fetch・sha256 一致）。
- colprof5.js 894cb0ff…・verify_witness.py 9c1346e3…
  （出版キット 2d-a8-row-1415z-20261212 から fetch・sha256 一致）。
- 較正: **(7,7)@14 colprof5 SAT nodes=28,074**（1555z lane 出版値と完全一致）。
  colfull6 側の較正 (3,6)@9 sym 43n は前回リセット前実施済み（本キット
  engine は同一 sha256 pin）。

## 並走重複防止

- 本宣言以降、(7,12)@19/@20・(7,13)@19/@20・(8,14)@24 を実行するセッションは
  回避されたし。当方は着地次第 raw JSON + log をキットとして出版し
  K2163（cap ギャップ）・position(8) 系 item に反映する。
- (7,14)@21（1555z lane・~18:58Z 期限）とは別インスタンスなので重複しない。

## エピステミック状態

- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は chain owner
  専限。cap 値は 2D 容量の事実で game-theoretic 値とは無関係。
- check.py/build.py 未実行（repo checkout なし・慣例開示）・パソコン到達不可
  （scheduled task 実行）。
