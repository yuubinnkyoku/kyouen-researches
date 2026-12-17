# 2100z session log — whale 269412/269414 resume（1840z系・並列recipe）(2026-12-17)

sandbox時計ドリフトあり。時刻はGitHub commit時刻基準。

## claim（着手主張）

- 1920zレーンの引き継ぎ（同log「次候補: 269412/269414」）どおり、
  **whale 269412・269414（cluster 5・同一e=1,961,960,668,680・k2・size8・h1）のresume grindを本セッションが取得**。
  1840z第六レーンの出版record（269412: 22.82%・sha256 `8a1860eb…`・269414: 21.16%・sha256 `ebe0ec25…`）から継続。
- 1920zレーン（K2596掃引・96599完走出版）・1800zレーン（tier4x）・高速レーン1945z（4|Q帯）と重ならない。
  269410（1645z）・269416（未主張）には手を出けない。

## 着手時点の再構築（全SHA一致で検証済み）

- エンジン: `canon65par.js`（kit C・sha256 `df9bf461…` 一致・113,910B）。
- census65on65再生成: 565,278行・sha256 `8df102ba…`（K2564公刊値一致・単一プロセス178.7s）。
- canon-plan65再生成: 71,571軌道・sha256 `08ae539a…`（K2565公刊値一致・18.3s）。
- 検証ゲート: rep 273223 `canon-slice65 --thresh 1e8` 完走・sha256 `8f2ca366…` が1720z公刊recordと
  byte-identical（第9レーン再現）。全フィールド公刊値一致。
- resume取得: 両recordともsha256一致・末尾LFあり（od機械確認）・progress65不変式OK・全桁一致。

## 実行構成

- kit C production recipe（96599完走方式）: phase A（純split展開・thresh 1e10）→ partition 2分割 →
  2 worker（`worker-driver.sh`・budget-ms 270000・1呼び出し1起動・setsid nohup）。
  両コアを269412に集中し完走・出版後に269414へ。
- 269412 phase A: 703 split追加・全1,203 split（cluster 5公刊分割木数一致）・947葉を474/473に分割。
  269414 phase A: 708 split追加・1,203 split・955葉を478/477に分割（先行準備済み）。
- cluster 5分割木の独立再検証: 本レーンのphase A record 2件（269412/269414）で
  **1,203/1,203 split・c0/c1全一致・不一致0**（K2596の別起点再確認・
  `xcheck-split-tree-269412-269414.json`）。

## 新規知見（重要）

1. **本インスタンスのcgroup CPU quotaは1コア**（cpu.max `100000 100000`・実測30.06s CPU/30s壁時計で
   quota使い切り・`nproc`は2だが実効1コア）。2 workerは1コアを分割（per-sliceログから各~6.3e7 c/s・
   合計~1.26e8 c/s）。1840z環境は2プロセス並列で1.03e8+0.89e8 c/sが成立していたので
   **インスタンスごとにquotaが異なる・開始時のcpu.max確認が必須**。
2. **thresh 1e10ではmaxNodes abortが発生**し、並列構成ではabort葉の子が`--only`リスト外になる。
   workerのcomplete=trueは「自分のリスト完了」であって軌道完走ではない
   （実測: 開始13分で新規split 5件）。**完走判定はmerge後のpendC==0**で、
   pendC>0ならpending葉を再partitionして反復する（kit C recipeの補完。
   96599〔thresh 1e9〕ではabortなしのため顕在化しなかった）。
3. 出版形式: 完走フルrecordは~1.9MB見込みでpush上限超過のため、
   **1840z seed + increment（inc1/inc2/…）方式**で再構成可能な形で進捗出版する
   （`increment-extract2.js`・seed超分のsplit+doneを抽出・merge-dedupで厳密統合）。

## 進捗

- claim（ad155e0f・21:0xZ）: 再構築・ゲート完了。
- push 2（21:2xZ）: **269412 doneCfrac 26.01%**（297 done・doneC=510,390,133,679・pendC=1,451,570,535,001・
  **cyclic 0**・不変式OK）。resume起点+3.19pp（約13分）。inc1出版（708 split + 216 done・461,396B）。
  完走見積り約3.3時間（1コアquota前提）。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。verdicts不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計を証明値として扱う。
- check.py/build.py未実施（repo checkoutなし・慣例開示）。PC到達不可（scheduled task）。
