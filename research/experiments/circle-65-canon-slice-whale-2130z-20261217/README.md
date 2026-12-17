# circle-65-canon-slice-whale-2130z-20261217 — whale攻略第八レーン（269412 resume継続・2100zレーンからの引継ぎ）

2130z長期レーンセッション。21:30Z頃の環境リセットで2100zレーン（第七レーン）の作業dirが喪失したと推定し
（21:20:49Zの進捗push 2以降13分間隔のpush習慣に対して新規pushなし・22分経過）、
**whale 269412（cluster 5・e=1,961,960,668,680・k2・size8・h1）のresume grindを2100zレーンの出版recordから再開した**。
269414（同cluster・21.16%）は269412完走後に同一構成で着手予定（2100zレーンの計画を継承）。
1920zレーンの269416 claim（fresh・0%・進捗出版なし）とは重ならない。

## 着手時点の再構築（全SHA一致・検証済み・2026-12-17 21:34-21:41Z）

- エンジン: `canon65par.js`（sha256 `df9bf4617f09fd7c86c4b03bde0944fa8d5297217080b3515838c59e58ef6efc`
  一致・113,910B・1840z parallel kit公刊blob）。
- census65on65再生成: 565,278行・sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
  （K2564公刊値一致・単一プロセス・約4分）。
- canon-plan65再生成: 71,571軌道・sizeHist {1:14, 2:52, 4:1720, 8:69785}・totalE 4,218,855,878,118,032・
  sumRepE 2,109,423,046,364,023・sha256 `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`
  （K2565公刊値一致）。
- 検証ゲート: rep 273223（k2h1・e=1,221,596,464）`canon-slice65 --thresh 1e8` 完走・
  出力sha256 `8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b` が1720z公刊recordと
  **byte-identical（第10レーン再現）**。slicesDone 121・splits 432・leaves 129,174,020・closed 1,492,808・cyclic 0。
- resume取得: 1840z kit `output/whale-269412.jsonl`（205,632B・sha256 `8a1860eb…` 一致）+
  2100z kit `output/inc1-269412.jsonl`（461,396B・sha256 `c504e5b7…` 一致）を
  `merge-dedup.js` で統合 → 1,505 records（seedDones 81・newDones 216・newSplits 708・dedupIdentical 0・
  splitMismatch 0）。`progress65` 不変式OK・全桁2100z公刊progress push 2と一致
  （doneSlices 297・doneC 510,390,133,679・26.01%・pendC 1,451,570,535,001・cyclic 0）。

## 実行構成（2100zレーンのproduction recipe継承）

- phase A（純split展開・thresh 1e10・--only 空ファイル）: **新規split 0件**（merged recordが既に
  1,203 splitの完全分割木を持ち・2100z phase Aと整合）。pending葉 736個（c>0）。
- partition: 736葉 → 2 worker × 368葉（round-robin）。
- worker: `worker-driver.sh`（本kit・2100z kitとverbatim）で`canon-slice65 --thresh 1e10 --budget-ms 270000 --only`
  をcomplete=trueまで自動resume。1呼び出し1起動・setsid nohup。
- cgroup CPU quota 1コア（`/sys/fs/cgroup/cpu.max` = `100000 100000`・2100zレーンと同一）。
  2 worker並列は1コアを分割（合計スループットは単一プロセスと同程度・2100z実測と同じ構成）。
- **完走判定はpendC==0**（workerのcomplete=trueは自分のリストの完了のみ・maxNodes abort反復に注意・2100z知見継承）。

## 進捗（progress pushごとに更新）

- 第1回push（claim・573d454e）: 再構築・ゲート完了・worker 2本起動直後（21:42Z）。
- 第2回push（21:50Z）: **269412 doneCfrac 29.99%**（merge snapshot・314 done slices・doneC=588,558,823,846・
  pendC=1,373,401,844,834・**cyclic 0**・不変式OK・leaves=36,808,304,488・closed=521,009,624・
  closedMultSum同値・nodes=136,377,946,952）。resume起点から+3.98pp（約8分）。
  実測: **合計~1.63e8 c/s**（2100zレーン実測1.26e8の1.3倍・cgroup CPU quota 1コア飽和をcpu.statで確認:
  240s壁時計で240.3s CPU）。完走見積り: 残り70.01%に対し約2.3時間（~00:10Z）。
  出版: `output/inc2-269412.jsonl`（seed・inc1の両方に含まれないrecord 17件・9,688B・
  sha256 `452b236f261561d4e7b2a3421f710b187e82764512adb5a803d3732175c9ec8e`）。
  269414はphase A済み（seed 73 done + 708 split・pendC 1,546,735,524,693・78.83%・partition 955葉→478/477で
  起動準備完了・269412完走後に着手）。
- 第3回push（22:06Z）: **269412 doneCfrac 37.54%**（347 done slices・doneC=736,630,577,193・
  pendC=1,225,330,091,487・**cyclic 0**・不変式OK・leaves=47,054,431,134・closed=656,874,595・
  nodes=175,808,944,617）。inc2起点から+7.55pp（972s）・実測合計~1.52e8 c/s。
  完走見積り: 残り62.45%に対し約2.2時間（~00:20Z）。
  出版: `output/inc3-269412.jsonl`（inc2時点snapshot以降の新規record 33件・18,797B・
  sha256 `83fea819f08d30e16b5479f2e12fbf88a4d52b969494544a92b03511517b509d`）。
  ※inc3はinc2と互いに素（抽出のprevMergedにinc2時点snapshotを使用・再構成時の重複なし）。
- 第4回push（22:27Z）: **269412 doneCfrac 47.86%**（395 done slices・doneC=939,103,651,443・
  pendC=1,022,857,017,237・**cyclic 0**・不変式OK・leaves=60,637,962,116・closed=834,168,961・
  nodes=228,636,772,349）。inc3起点から+10.32pp（1,241s）・実測合計~1.63e8 c/s。
  完走見積り: 残り52.13%に対し約1.75時間（~00:08Z）。
  出版: `output/inc4-269412.jsonl`（inc3時点以降の新規record 48件・27,278B・
  sha256 `c97a461073c01ca1988ef80916ec52c21a31f112e24ad53198646403cbfe5d4d`・inc3と素）。
- 第5回push（22:58Z）: **環境リセット発生と復旧**（~22:35Z・作業dir喪失・9回目のリセット）。
  公刊blob（seed+inc1..inc4）から再構築: engine/census/plan65全SHA一致（census 8df102ba…・
  plan65 08ae539a…）・merged record 1,603 records・**progress65全桁リセット前snap4と一致**
  （395 done・47.86%・pendC 1,022,857,017,237・cyclic 0・不変式OK）。
  **証明値損失ゼロ**（損失=未出版grind約9分分のみ）。worker 2本を22:41Zに再起動
  （partition 638葉→319/319）。復旧後実測~1.66e8 c/s。
  **269412 doneCfrac 56.51%**（433 done slices・doneC=1,108,835,159,761・pendC=853,125,508,919・
  **cyclic 0**・不変式OK・leaves=71,346,278,942・closed=974,765,739・nodes=269,644,034,209）。
  完走見積り: 残り43.48%に対し約1.4時間（~00:23Z）。
  出版: `output/inc5-269412.jsonl`（inc4時点以降の新規record 38件・21,499B・
  sha256 `b1e62a343a9f49d1c10dfa7946fc64cf280632566cc51072f294e2d1fa49b183`・inc4と素）。
- 第6回push（23:24Z）: **269412 doneCfrac 69.41%**（505 done slices・doneC=1,361,927,687,934・
  pendC=600,032,980,746・**cyclic 0**・不変式OK・leaves=89,288,457,337・closed=1,196,988,265・
  nodes=337,216,763,815）。inc5起点から+12.90pp（1,528s）・実測合計~1.66e8 c/s。
  完走見積り: 残り30.58%に対し約1時間（~00:23Z）。
  出版: `output/inc6-269412.jsonl`（inc5時点以降の新規record 72件・40,540B・
  sha256 `43412a5073893d4a4c1ade8a4821b41232b60c0b10f897e90560a516d511a019`・inc5と素）。

## 出版形式

1840z seed + 2100z inc1 + 本kitの `output/inc2-269412.jsonl`・`inc3-…`（seed・inc1・直前incのすべてに
含まれないrecord）から `merge-dedup.js` でフルrecordを再構成する（多層出版・歴代規約）。
抽出は `scripts/increment-extract2.js`（2100z kitとverbatim・sha256照合済み）。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。本キットは証明基盤のgrind進捗記録であり
  勝敗の断定要素を含まない。verdicts不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を証明値として扱う。
- 未完了軌道の生スライスrecord（worker別ファイル）はkit外（歴代規約に同じ）。
- 2100zレーンが存命中だった場合の重複grindについては、決定的エンジンによるbyte-identical recordで
  あるためmerge-dedupで安全に統合できる（dedupIdenticalで吸収）。
