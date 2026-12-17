# circle-65-canon-slice-whale-2100z-20261217 — whale攻略第七レーン（269412/269414 resume・並列recipe・進捗push）

2100z長期レーンセッション。claim commit ad155e0f（21:0xZ・GitHub commit時刻基準）で
**whale 269412・269414（cluster 5・同一e=1,961,960,668,680・k2・size8・h1）のresume grindを1840z第六レーンから引き継いだ**。
開始時点: 269412 22.82%（81 done・pendC 1,514,109,581,738）・269414 21.16%（73 done・pendC 1,546,735,524,693）。
1920zレーン（96599完走・K2596掃引）・1800zレーン（tier4x）・高速レーン1945z（4|Q帯）と重ならない。

## 着手時点の再構築（全SHA一致・検証済み）

- エンジン: `canon65par.js`（kit C・sha256 `df9bf4617f09fd7c86c4b03bde0944fa8d5297217080b3515838c59e58ef6efc`
  一致・113,910B）。
- census65on65再生成: 565,278行・sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
  （K2564公刊値一致・単一プロセス178.7s）。
- canon-plan65再生成: 71,571軌道・sha256
  `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`（K2565公刊値一致・18.3s）。
- 検証ゲート: rep 273223（k2h1・e=1,221,596,464）`canon-slice65 --thresh 1e8` 完走・
  sha256 `8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b` が1720z公刊recordと
  byte-identical（第9レーン再現）。全フィールド公刊値一致。
- resume取得: 1840z kit `output/whale-269412.jsonl`（205,632B・sha256 `8a1860eb…` 一致・末尾LFあり・od機械確認）・
  `whale-269414.jsonl`（198,579B・sha256 `ebe0ec25…` 一致・末尾LFあり）。progress65不変式OK・全桁一致。

## 実行構成（kit C production recipe・96599完走方式の適用）

- **phase A（純split展開・thresh 1e10・`--only` 空ファイル）**: 269412は703 split追加で全1,203 split
  （cluster 5公刊分割木数と一致・1.5s）・269414も708 split追加で1,203 split。partition 2分割
  947葉→474/473（269412）・955葉→478/477（269414）。
- worker: `canon65par.js canon-slice65 --thresh 1e10 --budget-ms 270000 --only <list>` を
  `worker-driver.sh`（本kit・driver-worker.shの一般化）でcomplete=trueまで自動resume。
  1呼び出し1起動・setsid nohup。
- **両コアを269412に集中**し完走→出版後に269414へ同一構成（早期の完走証明値出版を優先）。

## 重要な運用事実（本セッションの新規知見）

1. **cgroup CPU quotaは1コア**（`/sys/fs/cgroup/cpu.max` = `100000 100000`・実測30.06s CPU/30s壁時計で
   quota使い切り）。`nproc`は2を返すがquotaは1コア。2 worker並列は1コアを分割するのみで
   合計スループットは単一プロセスと同程度。**セッション開始時にcpu.maxを確認してworker数を決めるべき**
   （1840z環境は実測1.03e8+0.89e8 c/sの2プロセス並列が成立しており、インスタンスごとにquotaが異なる）。
2. **thresh 1e10ではmaxNodes abortが発生する**: `runCaseCanon`がmaxNodes 2.5e9に達すると
   leafはdoneにならずさらにsplitされる（1840z単一プロセスgrindでも同じ）。**並列構成では
   abort葉の子は`--only`リスト外のためworkerはskipし、workerのcomplete=trueは
   「自分のリストの完了」であって軌道完走ではない**。実測: 開始13分で新規split 5件。
   **完走手順は反復**: merge → progress65でpendC>0ならpending葉を再partition → 再grind →
   pendC==0で初めて完走（kit C recipeの補完・96599〔thresh 1e9〕ではabortがなかったため
   顕在化しなかった）。

## 進捗（progress pushごとに更新）

- 第1回push（claim・ad155e0f）: 再構築・ゲート完了・worker起動直前。
- 第2回push（21:2xZ）: **269412 doneCfrac 26.01%**（merge snapshot・297 done slices・
  doneC=510,390,133,679・pendC=1,451,570,535,001・**cyclic 0**・不変式OK・
  leaves=31,336,976,439・closed=447,844,520・closedMultSum=447,844,520）。
  resume起点から+3.19pp（約13分・2 worker/1コアquota）。
  実測: per-sliceログからworker単位~6.3e7 c/s（1コア分割時）・合計~1.26e8 c/s。
  完走見積り: 残り73.98%に対し約3.3時間（1コアquota前提・参考値）。
  **出版形式: 1840z seed + increment方式**（本kit `output/inc1-269412.jsonl` = seed超分の
  split 708件 + done 216件・461,396B）。完走時のフルrecordは~1.9MB見込みでpush上限を超えるため、
  seed + inc1 + inc2 + … から `merge-dedup.js` で再構成する（3層出版・1920z 96599方式の踏襲）。
- cluster 5分割木の独立再検証: 本レーンで再構築したphase A record 2件（269412/269414・
  resume起点22.82%/21.16%）の分割木比較で**1,203/1,203 split・c0/c1全一致・不一致0**
  （`output/xcheck-split-tree-269412-269414.json`・K2596の別起点での再確認）。

## 次回セッションへのresume手順

1. 公刊blobからエンジン・census・plan65を再構築（上記「着手時点の再構築」・sha256検証）。
2. 1840z kit `output/whale-269412.jsonl`（seed）+ 本kitの `output/inc1-269412.jsonl`・
   `inc2-…`（あれば）を `merge-dedup.js seed merged.jsonl inc1.jsonl inc2.jsonl …` で統合
   （末尾LFを機械確認してから）。
3. `node progress65.js merged.jsonl 1961960668680` で不変式検査。
4. phase A（純split展開）→ partition → worker起動（worker数はcpu.max確認後に決定）。
   **完走はpendC==0で判定**（workerのcomplete=trueでなく・abort反復に注意）。
5. 269414は1840z seedから本kit手順どおり（phase A済みの分割木はseedから数秒で再生可能）。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。本キットは証明基盤のgrind進捗記録であり
  勝敗の断定要素を含まない。verdicts不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を証明値として扱う。
- 未完了軌道の生スライスrecord（worker別ファイル）はkit外（歴代規約に同じ）。出版分は
  seed + incrementで完全再構成可能。
