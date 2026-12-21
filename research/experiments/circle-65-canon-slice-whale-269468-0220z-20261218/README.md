# circle-65-canon-slice-whale-269468-0220z-20261218 — whale攻略第十五レーン（269468 resume・cluster 3・k2s8h1）

0220z長期レーンセッション（2026-12-18 02:20Z開始）。**whale rep 269468
（k=2・size=8・h=1・e=1,343,022,689,364・cluster 3・1530zレーン着手後環境喪失）の
resume grindを本セッションが取得**した。

## claim（着手主張）

- 他レーンと重ならない: 269412（0050zレーン・95.72%・完走間近）・
  269414+269416（0110zレーン・67.18%復旧+fresh claim）・269466（2330zレーン・32.95%・
  完走見積~03:26Z）・96597/96599/96603（完走済み）。
  **2330zレーン（第十四レーン）が269466取得時に「269468は未主張のまま残す
  （他レーン取得可）」と明記**（2330z kit README）。1530zレーン（2026-12-17）の
  着手後16:05Z環境リセットで喪失して以降、269468への着手主張はない。
  本レーンが出版chain（1530z seed）からresumeする。
- **thresh 1e10**（1530z seedと同一・cluster 3のk2s8h1側の慫例・269466と同一構成）。

## 着手時点の再構築（全SHA一致・検証済み・2026-12-18 02:24-02:32Z）

- エンジン: `canon65par.js` sha256
  `df9bf4617f09fd7c86c4b03bde0944fa8d5297217080b3515838c59e58ef6efc`
  （1840z parallel kit公刊blob一致・113,910B）。
- seed: 1530z kit `output/whale-269468.jsonl`（162,528B・git blob SHA-1
  `975a19cf754e69a5dd074d6d740e98309b22f120` GitHub掲載値一致・501 record
  〔split 461・done 40〕・sha256 `de7cb3a1bb621769a827c088f04ebb65270ba46e77fd115c88439cda759d2863`）。
- `progress65` 検証: **doneCfrac 19.75%**・doneSlices 40・doneC=265,323,216,654・
  pendSlices 462・pendC=1,077,699,472,710・**cyclic 0**・不変式OK・
  leaves=16,763,768,492・closed=243,975,401・closedMultSum同値・nodes=61,806,780,022。
  1530z公刊 `progress-269468.json` と**全フィールド一致**。
  ※2330z kit READMEの「269468（19.61%起点）」は誤記（1530z公刊progress jsonは
  19.75%・本レーンの独立再現も19.75%）。
- census65on65再生成: 565,278行・sha256
  `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
  （K2564公刊値一致・単一プロセス167s・`census65on65 --from 0 --to 565278`）。
- canon-plan65再生成: 71,571軌道・sha256
  `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`
  （K2565公刊値一致・17s）。
- 検証ゲート: rep 273223（k2h1・e=1,221,596,464）`canon-slice65 --thresh 1e8` 完走
  （10.4s）・出力sha256
  `8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b` が
  1720z公刊recordと**byte-identical（cmp全バイト一致・第15レーン再現）**。
- phase A（純split展開・thresh 1e10・--only 空ファイル・5.2s）: **890 split**・
  出力sha256 `60ca67f75d9914d09caeffcfbd2d92211e4b707eaa39402842493b005320e742`
  （349,500B）が**2330z kit README記載の公刊sha256と一致**（269466側も再生成し
  `6432d2d9…` 349,500BでREADME記載値と一致・cluster 3両軌道の全木890/890を
  本レーン環境で独立再現）。
- merge-dedup（phaseA 890 + seed 461/40）: **936 record（splits 896・dones 40・
  dedupIdentical 455・splitMismatch 0・doneConflict 0）**。`progress65`:
  doneCfrac 19.75%・pendC=1,077,699,472,710（不変）・**cyclic 0**・不変式OK。

## erratum（他レーン出版物の切詰め検出・02:30Z）

**2330z kitの `output/phaseA-269466.jsonl`・`output/phaseA-269468.jsonl` は
~64KB truncate prefixとして出版されていた**（両ファイルとも63,859B・293行で終端。
README記載は349,500B・sha256 60ca67f7…/6432d2d9…）。0110zレーンのinc5/inc6切詰め
（~64KB sandbox file readが原因）と同一の障害。**値への影響なし**: 本レーンが
phase Aを独立再生成し両sha256ともREADME記載値と一致（上記）・xcheck
890/890（`xcheck-269466-269468-fulltree.json`・527B・無傷）とも整合。
phase Aは公刊engine+censusから決定的に再生可能のため切詰めファイルの再出版は
必須でないが、本レーンのinc1が全木890 splitのうちseedにない438 splitを
含むため出版chain上の全木は本kit経由で完全になる。

## 実行構成（歴代production recipeの踏襲）

- partition: `scripts/partition65.js`（本kit新規・merge-dedup済recordからpending葉
  c>0を抽出しcost降順round-robinで2分割）: **657葉 → laneA 329 / laneB 328**
  （disjoint・重複0・sumC=1,077,699,472,710=pendC完全一致・
  sumA=540,752,100,665 / sumB=536,947,372,045）。
- worker: `scripts/worker-driver468.sh`（2130z系driverのthresh 1e10・作業dir適応）で
  `canon-slice65 --thresh 1e10 --budget-ms 270000 --only` をcomplete=trueまで自動resume。
  workerの --out はmerged seed（phaseA+seed統合）のコピー起点。
  1呼び出し1起動・setsid nohup。02:31Zに2 worker起動。
- cgroup CPU quota 1コア（`/sys/fs/cgroup/cpu.max` = `100000 100000`・歴代レーンと同一）。
  2 worker並列は1コアを分割。
- **完走判定はpendC==0**（workerのcomplete=trueは自分のリストの完了のみ・
  maxNodes abort反復に注意・歴代知見継承）。
- 進捗は環境リセットに備えてincrementを随時出版（increment-extract2.js方式）。
  **incrementファイルは~57KB単位の行境界分割出版**（0110zレーンのinc5/inc6切詰め
  erratum対策・cat part1..N でbyte-identical再結合を検証済み）。

## 進捗（progress pushごとに更新）

- claim時点（02:26Z・commit 6e45f6da）: engine SHA一致・seed検証（19.75%全桁再現・
  cyclic 0・不変式OK）。census/plan65/gate/phase A検証は追ってpush。
- 第2回push（02:38Z・進捗push 1）: 再構築完了（census 8df102ba…/plan65 08ae539a…/
  gate byte-identical第15レーン/phase A 890 split sha一致・上記）・
  partition 657葉→329/328・worker 2本起動（02:31Z）。
  **269468 doneCfrac 20.42%**（120 done slices・doneC=274,275,105,290・
  pendC=1,068,747,584,074・**cyclic 0**・不変式OK・leaves=17,511,911,320・
  closed=251,842,860・closedMultSum同値・nodes=64,371,478,806）。
  seed起点から+0.67pp（約6分・両workerとも最初のengine runがcost最大葉帯で
  270s budget内・実測レートはbig-slice完了後の安定値を次回pushで報告）。
  出版: `output/inc1-269468-part1..5.jsonl`（seedに含まれないrecord 518件
  〔split 438・done 80〕・257,882B・sha256
  `d8e29adfc518ef315bfb11d68576f8a26c9920ca9120df0b19a0038afa09a661`・
  cat part1..5 > inc1-269468.jsonl でREASSEMBLE-IDENTICAL検証済み）。
- 第3回push（02:49Z・進捗push 2）: **269468 doneCfrac 25.87%**（227 done slices・
  doneC=347,497,794,978・pendC=995,524,894,386・**cyclic 0**・不変式OK・
  leaves=22,839,594,001・closed=315,828,430・closedMultSum同値・nodes=83,615,836,051）。
  push 1起点+5.45pp（約11分・実測レート doneC 約6.7e9/min・このままのレートで
  残り約150分・ETA目安05:15Z前後）。出版: `output/inc2-269468-partaa.jsonl` +
  `inc2-269468-partab.jsonl`（前回snapshotに含まれないrecord 111件
  〔split 4・done 107〕・60,811B・sha256
  `b3cfe4b98d85e9762ad3fefc3dd37754279c901945648430e088315493f0669a`・
  cat partaa partab > inc2-269468.jsonl でREASSEMBLE-IDENTICAL検証済み）。
- 第4回push（02:57Z・環境リセット復旧）: **02:50Zにsandbox環境リセット発生**
  （Koyeb remote command失敗後 /home/user/work 喪失・worker 2本消滅）。
  **出版chainからの完全復旧を実測**: 1530z seed + inc1（5分割）+ inc2（2分割）を
  GitHubから再取得（全13ファイルbyte数一致・seed sha256 de7cb3a1…・inc1再結合
  d8e29adf…・inc2再結合 b3cfe4b9…）→ engine（df9bf461…・113,910B・get_file_contents
  は64KB切詰め無しを今回実測）→ census再生成167s（8df102ba…一致）→
  plan65再生成（08ae539a…一致・71,571行）→ merge-dedup 1130 record
  （splitMismatch 0・doneConflict 0・dedupIdentical 0）→ progress65
  **doneCfrac 25.87%・全フィールドcur-snap2と一致**。
  partition再実行: pending 477葉 → laneA2 239 / laneB2 238
  （sumC=995,524,894,386=pendC完全一致・sumA=501,342,067,615/
  sumB=494,182,826,771・旧657葉から180葉閉鎖分を反映）。
  worker 2本を02:55Zに再起動（laneA2/laneB2・--outはmerged-r1コピー起点）。
  **多層出版chainのクラッシュリカバリ経路が実地検証された**
  （incrementの行境界分割出版規約が復旧を可能にした）。
- 第5回push（03:07Z・進捗push 3・復旧後初）: **269468 doneCfrac 29.27%**（253 done
  slices・doneC=393,151,246,705・pendC=949,871,442,659・**cyclic 0**・不変式OK・
  leaves=26,329,638,725・closed=357,587,365・closedMultSum同値・
  nodes=96,397,590,751）。復旧時点（25.87%）から+3.40pp/約12分
  （実測 doneC 約4.2e9/min・push 2時点の6.7e9/minから低下・cost降順partitionで
  大型葉帯に差し掛かったため・レートは葉サイズ分布に依存しETAは幅をもって
  05:30-07:00Z目安）。出版: `output/inc3-269468.jsonl`（31 record
  〔split 5・done 26〕・17,000B・sha256
  `d84a0e9aee3fb9475b5e43a229e631656eb2396ca6ebbfd0832543c237470830`・
  60KB未満のため単一ファイル出版）。
- 第6回push（03:17Z・進捗push 4）: **269468 doneCfrac 35.93%**（318 done slices・
  doneC=482,638,963,168・pendC=860,383,726,196・**cyclic 0**・不変式OK・
  leaves=32,696,919,184・closed=436,798,875・closedMultSum同値・
  nodes=119,753,216,018）。push 3起点+6.66pp/約10分（実測 doneC 約8.9e9/min・
  レート回復・葉サイズ分布依存の変動を実測）。出版:
  `output/inc4-269468.jsonl`（65 record〔すべてdone〕・36,179B・sha256
  `8328aa423483ef14ca4443650d73021229ad27c7c7091431fc0be0ac8b02fed3`・
  60KB未満のため単一ファイル出版）。
- 第7回push（03:28Z・進捗push 5）: **269468 doneCfrac 42.70%**（360 done slices・
  doneC=573,591,397,642・pendC=769,431,291,722・**cyclic 0**・不変式OK・
  leaves=39,298,615,373・closed=519,356,680・closedMultSum同値・
  nodes=144,200,920,820）。push 4起点+6.77pp/約10分（実測 doneC 約9.1e9/min）。
  出版: `output/inc5-269468.jsonl`（42 record〔すべてdone〕・23,523B・sha256
  `7fe8b58a7a6348fcf67f07ef9bc6a8454175db97a364b3aa7e0bb980212ac3f5`・
  単一ファイル出版）。
- 第8回push（03:38Z・進捗push 6・**50%突破**）: **269468 doneCfrac 50.03%**（396 done
  slices・doneC=671,915,034,740・pendC=671,107,654,624・**cyclic 0**・不変式OK・
  leaves=46,458,056,636・closed=604,932,211・closedMultSum同値・
  nodes=170,792,343,626）。push 5起点+7.33pp/約10分（実測 doneC 約9.8e9/min・
  **doneCがpendCを超過**）。出版: `output/inc6-269468.jsonl`（36 record
  〔すべてdone〕・20,241B・sha256
  `d9ac2c8bf3593c0927059109783ee6ac58ce5e173402c62cdb0b5801847cb125`・
  単一ファイル出版）。
- 第9回push（03:49Z・進捗push 7）: **269468 doneCfrac 56.62%**（426 done slices・
  doneC=760,522,825,463・pendC=582,499,863,901・**cyclic 0**・不変式OK・
  leaves=52,475,083,484・closed=680,469,621・closedMultSum同値・
  nodes=193,358,964,850）。push 6起点+6.59pp/約10分（実測 doneC 約8.9e9/min）。
  出版: `output/inc7-269468.jsonl`（30 record〔すべてdone〕・16,909B・sha256
  `7812963c5b196aef09b5abe7dc8d738de726509a9f5fac8a191dce577bb522a2`・
  単一ファイル出版）。

## 出版形式

1530z seed + 本kitの `output/incN-269468-part*.jsonl`（seed・全過去incのすべてに
含まれないrecord・行境界分割）から `scripts/merge-dedup.js` でフルrecordを再構成する
（多層出版・歴代規約）。抽出は `scripts/increment-extract2.js`（2130z kitとverbatim）。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。本キットは証明基盤のgrind進捗記録であり
  勝敗の断定要素を含まない。verdicts不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を証明値として扱う。
- 未完了軌道の生スライスrecord（worker別ファイル）はkit外（歴代規約に同じ）。
- 他レーンが存命中だった場合の重複grindについては、決定的エンジンによるbyte-identical recordである
  ためmerge-dedupで安全に統合できる（dedupIdenticalで吸収）。
