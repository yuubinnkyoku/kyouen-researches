# circle-65-canon-slice-whale-269412-0050z-20261218 — whale攻略第十三レーン（269412 resume継続・cluster 5）

0050z長期レーンセッション（2026-12-18 00:47Z開始）。claim時点の最新main HEAD 5ff6efd1
（2026-12-18T00:47:44Z・2330zレーン進捗push 6）で主張状況を確認し、
**whale rep 269412（k=2・size=8・h=1・e=1,961,960,668,680・cluster 5）のresume grindを本セッションが取得**した。

## claim（着手主張）

- 他レーンと重ならない: 96597（2330zレーン・稼働中・00:46Z再開・完走見積~01:04Z）・
  269414（2230zレーン・57.81%・存命可能性・~00:38Zリセットでworker喪失の可能性もmerge-dedupで安全）・
  269416（1920zレーンclaim・phase Aのみ0%・進捗出版なし）・96599・96603（完走済み）。
  **269412は2130zレーン（第八レーン）が69.41%までgrindし23:24Z push 6を最後に終了**
  （以降のcommitなし・~00:38Z環境リセットで同レーンの未出版進行分は喪失）。
  本レーンが出版chain（1840z seed + 2100z inc1 + 2130z inc2..inc6）からresumeする。
- thresh 1e10（1840z/2100z/2130z系cluster 5レーンと同一）。

## 着手時点の再構築（全SHA一致・検証済み・2026-12-18 00:49-00:55Z）

- エンジン: `canon65par.js`（sha256 `df9bf4617f09fd7c86c4b03bde0944fa8d5297217080b3515838c59e58ef6efc`
  一致・113,910B・1840z parallel kit公刊blob）。
- census65on65再生成: 565,278行・sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
  （K2564公刊値一致・単一プロセス・約5分・16,612,331B）。
- canon-plan65再生成: 71,571軌道・sizeHist {1:14, 2:52, 4:1720, 8:69785}・
  totalE 4,218,855,878,118,032・sumRepE 2,109,423,046,364,023・
  sha256 `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`（K2565公刊値一致）。
- 検証ゲート: rep 273223（k2h1・e=1,221,596,464）`canon-slice65 --thresh 1e8` 完走・
  出力sha256 `8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b` が1720z公刊recordと
  **byte-identical（cmp全バイト一致・第13レーン再現）**。121 done・432 splits・
  leaves 129,174,020・closed 1,492,808・cyclic 0。
- seed chain取得（全sha256公刊値一致）: 1840z kit `output/whale-269412.jsonl`
  （205,632B・`8a1860eb…`・末尾LF確認済み）+ 2100z kit `output/inc1-269412.jsonl`
  （461,396B・`c504e5b7…`）+ 2130z kit `output/inc2..inc6-269412.jsonl`
  （9,688B `452b236f…`・18,797B `83fea819…`・27,278B `c97a4610…`・
  21,499B `b1e62a34…`・40,540B `43412a50…`・すべて末尾LF確認済み）。
- merge-dedup: **1,713 records（splits 1,208・dones 505・dedupIdentical 0・
  splitMismatch 0・doneConflict 0）**。`progress65` で2130z公刊snap6と**全桁一致**:
  doneSlices 505・doneC=1,361,927,687,934・**doneCfrac 69.41%**・pendC=600,032,980,746・
  **cyclic 0**・不変式OK・leaves=89,288,457,337・closed=1,196,988,265・nodes=337,216,763,815。
  （splits 1,208 = cluster 5完全木1,203 + 完了済み葉直下の5 split。進行会計は全桁一致で影響なし。）
- phase A（純split展開・thresh 1e10・--only 空ファイル）: **新規split 0件**
  （merged recordが既に完全分割木・2130z phase Aと整合）。

## 実行構成（2130zレーンproduction recipeの踏襲）

- partition: pending葉（c>0）**528葉** → 2 worker × 264葉（round-robin・disjoint・重複0確認済み）。
- worker: `worker-driver.sh`（2130z kitとverbatim・thresh 1e10）で
  `canon-slice65 --thresh 1e10 --budget-ms 270000 --only` をcomplete=trueまで自動resume。
  workerの --out はmerged seedのコピー起点（resume事前読込で分割木再構築コストなし）。
  1呼び出し1起動・setsid nohup。00:55Zに2 worker起動。
- cgroup CPU quota 1コア（`/sys/fs/cgroup/cpu.max` = `100000 100000`・2130zレーンと同一）。
  2 worker並列は1コアを分割（合計スループットは単一プロセスと同程度）。
- **完走判定はpendC==0**（workerのcomplete=trueは自分のリストの完了のみ・
  maxNodes abort反復に注意・歴代知見継承）。pendC>0なら再partition反復。
- 進捗は環境リセットに備えてincrementを随時出版（increment-extract2.js・2130z方式）。

## 進捗（progress pushごとに更新）

- 第1回push（claim・aaff9a10）: 再構築・ゲート・phase A・merge検証完了・worker 2本起動直後（00:55Z）。
- 第2回push（01:07Z・進捗push 1）: **269412 doneCfrac 72.10%**（590 done slices・doneC=1,414,715,181,032・
  pendC=547,245,487,648・**cyclic 0**・不変式OK・leaves=93,126,321,336・closed=1,244,007,932・
  closedMultSum同値・nodes=351,092,561,628）。snap0起点から+2.69pp（約11.4分）・
  実測合計~7.7e7 c/s（2130z実測1.66e8を下回る・laneBがmaxNodes abort-split 6件で
  ビッグスライスの完了前中断が効いている・abort childrenは再partition反復で回収）。
  出版: `output/inc7-269412.jsonl`（snap0時点chainに含まれないrecord 90件〔split 5・done 85〕・
  49,143B・sha256 `e3f40edc64feda61a3dee7d6e110bd673b82015658752ad8644f47b1f48fdee7`・chainと素）。
- 第3回push（01:17Z・進捗push 2）: **269412 doneCfrac 76.59%**（678 done slices・doneC=1,502,684,330,643・
  pendC=459,276,338,037・**cyclic 0**・不変式OK・leaves=99,094,077,541・closed=1,318,019,151・
  closedMultSum同値・nodes=372,972,665,282）。snap2起点から+4.49pp（約10分）・
  実測合計~1.46e8 c/s（laneBのabort混在期を脱し2130z実測1.66e8に並ぶ）。
  出版: `output/inc8-269412.jsonl`（snap2時点に含まれないrecord 91件〔split 3・done 88〕・
  50,017B・sha256 `dd7273b4c6224c65ae8c80272ccfe50d61c52221aba05fdb37a51494afea9ab2`・inc7と素）。
- 第4回push（01:27Z・進捗push 3）: **269412 doneCfrac 80.68%**（735 done slices・doneC=1,582,981,492,860・
  pendC=378,979,175,820・**cyclic 0**・不変式OK・leaves=104,474,659,430・closed=1,382,909,004・
  closedMultSum同値・nodes=392,866,484,491）。snap3起点から+4.09pp（約10分）・
  実測合計~1.33e8 c/s。出版: `output/inc9-269412.jsonl`（snap3時点に含まれないrecord 59件〔split 2・done 57〕・
  32,603B・sha256 `a182b5985a560064226f6bb4aebeae1fb6eabc83d9ae3b6117062e016852edf7`・inc8と素）。
- 第5回push（01:37Z・進捗push 4）: **269412 doneCfrac 84.96%**（785 done slices・doneC=1,666,979,095,597・
  pendC=294,981,573,083・**cyclic 0**・不変式OK・leaves=110,935,487,432・closed=1,463,081,912・
  closedMultSum同値・nodes=416,519,866,575）。snap4起点から+4.28pp（約10分）・
  実測合計~1.39e8 c/s。出版: `output/inc10-269412.jsonl`（snap4時点に含まれないrecord 51件〔split 1・done 50〕・
  28,317B・sha256 `d2ac1eb5febcffb2cda381d98e24f8ded47141d9991cd4ecff983096aaaf1929`・inc9と素）。
- 第6回push（01:47Z・進捗push 5）: **269412 doneCfrac 90.59%**（821 done slices・doneC=1,777,447,471,007・
  pendC=184,513,197,673・**cyclic 0**・不変式OK・leaves=118,490,707,927・closed=1,556,370,126・
  closedMultSum同値・nodes=444,073,166,405）。snap5起点から+5.63pp（約10分）・
  実測合計~1.84e8 c/s（小粒スライス帯で加速）。完走見積り: 残り9.40%に対し約17分（~02:04Z）。
  出版: `output/inc11-269412.jsonl`（snap5時点に含まれないrecord 36件〔done 36〕・
  sha256 `e00ba6fbc69ff7e16ee20c99d980805f3295a6fb8846700ad3dda738e1d0e9ba`・inc10と素）。
- **~01:48Z環境リセット発生（本セッション1回目）→復旧（証明値損失ゼロ）**:
  作業dir喪失。公刊blob（seed chain + 本kit inc7..inc11）から再構築:
  engine sha256 df9bf461…一致・merge-dedup 2,040 records（dedupIdentical 0・
  splitMismatch 0・doneConflict 0）で **90.59%全桁再現**
  （doneC=1,777,447,471,007・pendC=184,513,197,673・cyclic 0・不変式OK・
  leaves=118,490,707,927・closed=1,556,370,126・nodes=444,073,166,405）。
  損失=snap6（01:46Z出版）からリセットまでの約2分のgrind分（~1pp未満）のみ。
  census/plan65再生成・gate再実行ののちworker 2本を再起動する。
- 第7回push（01:57Z・復旧完了+進捗）: census（8df102ba…一致）・plan65（08ae539a…一致）再生成・
  gate再実行byte-identical（リセット後2回目・第13レーン再々現）・
  再partition（残り223葉→112/111）でworker 2本再開（01:56Z）。
- 第8回push（02:12Z・進捗push 7）: **269412 doneCfrac 95.72%**（941 done slices・
  doneC=1,878,067,641,438・pendC=83,893,027,242・**cyclic 0**・不変式OK・
  leaves=125,971,999,984・closed=1,649,120,876・closedMultSum同値・nodes=471,460,236,319）。
  復旧起点90.59%から+5.13pp（約15分）・実測~1.1e8 c/s（ビッグスライス帯・c~7.8e9が278s/枚）。
  完走見積り: 残り4.27%に対し約10分（~02:21Z）。
  出版: `output/inc12-269412.jsonl`（merged-r0時点に含まれないrecord 125件〔split 5・done 120〕・
  sha256 `29fdbe9833a0e70961300ac35b6883eb8b928bd97fc12b6f4d7b1107c630178f`・inc11と素）。

## 出版形式

1840z seed + 2100z inc1 + 2130z inc2..inc6 + 本kitの `output/incN-269412.jsonl`
（seed・全過去incのすべてに含まれないrecord）から `scripts/merge-dedup.js` で
フルrecordを再構成する（多層出版・歴代規約）。抽出は `scripts/increment-extract2.js`
（2130z kitとverbatim・sha256照合済み）。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。本キットは証明基盤のgrind進捗記録であり
  勝敗の断定要素を含まない。verdicts不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を証明値として扱う。
- 未完了軌道の生スライスrecord（worker別ファイル）はkit外（歴代規約に同じ）。
- 他レーンが存命中だった場合の重複grindについては、決定的エンジンによるbyte-identical recordである
  ためmerge-dedupで安全に統合できる（dedupIdenticalで吸収）。
