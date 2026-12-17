# circle-65-canon-slice-band3-tier4x-1800z-20261217 — band3残り58軌道 + tier4x残り67軌道の攻略取得・進捗push

1800z長期レーンセッション。18:06Z時点の最新main（HEAD cb716798）で主張状況を確認し、
**だれも継続していない2つの未完帯の残り**を本セッションが取得する。

- **band3（5e9<e<=1e10・125軌道・sumE 855,724,846,263）の残り58軌道**
  （remE 438,341,638,399）。1230zセッションが67軌道を完走・出版
  （`circle-65-canon-grind-tier3hi-1230z-20261217/output/band3-records.jsonl`）した後、
  15:38Z以降のどのセッションも継続していない（1530z台帳でも「1230z進行中」のまま）。
- **tier4x（4e10<e<=1e11・79軌道・sumE 5,515,833,968,106）の残り67軌道**
  （remE 4,902,586,791,030）。1445zセッションが12軌道を完走・出版
  （`circle-65-canon-slice-tier4x-1445z-20261217/output/tier4x-records.jsonl`）した後
  （最終push 15:38Z・commit 0fe738b7）、継続セッションなし。

稼働中レーン（18:06Z時点の進捗pushで確認）: 1600z=band4lo（1e10-4e10・74/208）・
1645z=whale rep 19+269410・1720z=whale 269412+269414・1545z=tier5（1e11-1e12・3/95・
最終push 17:22Z）。**いずれの稼働レーンとも帯が重ならない**。whale 269416は
1720z READMEの「次の未主張whale候補」のまま本セッションでは着手しない。

## 着手時点の再構築（他レーンと同一手順・すべて公刊blobから・検証済み）

- エンジン: `grind65_precompute.js`（0635z kit・72,487B）1-1421行
  + `canon_section.js`（0830z kit・42,378B）→ `canon65.js` 113,635B
  sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
  （1430z/1500z/1530z/1445z/1600z/1645z/1720z公刊値と完全一致）。
- census65on65再生成: 565,278行・sha256
  `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`（K2564公刊値一致）。
- canon-plan65再生成: 71,571軌道・sha256
  `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`・
  sumRepE 2,109,423,046,364,023・sizeHist {1:14, 2:52, 4:1720, 8:69785}
  （K2565公刊値完全一致）。
- 公刊record取得: band3 67件（13,440B）・tier4x 12件（2,672B）。
  全record complete=true・帯内rep・重複なしを機械確認済み。

## 検証ゲート（grind起動前に実施・PASS）

**rep 273223（k=2・h=1・e=1,221,596,464）**: `canon-slice65 --thresh 1e8` 完走
（121 done slices・553 records・10.6秒）→ 1215z kit spot65t3.json 公刊recordと
**leaves/closed/closedMultSum/cyclic 全フィールド完全一致**
（leaves=129,174,020・closed=1,492,808・closedMultSum=1,492,808・cyclic=0）。
nodes は slice record 総和 434,850,343 vs 公刊 canon-run65 値 434,851,087
（差744=0.00017%・slice-mode と run-mode のノード会計差・1445z/1600z記載どおり。
証明値への影響なし）。2回実行がbyte-identical
（sha256 `8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b`・
1720z公刊gate-273223.jsonlと同一SHA）。要約は `output/gate-273223-summary.json`。
本ゲートは k=2・h=1 プロファイル（band3残り58軌道中h1k2=31・tier4x残り67軌道中h1k2=28と
最多プロファイルが一致）。

## ワークロード（plan65から機械抽出・`scripts/make_worklists.sh`）

- band3残り58軌道: h1k2=31・h1k3=8・h1k4=11・h2k3=6・h2k4=2・
  eは6,570,190,632〜8,701,351,295・remE 4.383e11。
- tier4x残り67軌道: h1k2=28・h1k3=18・h1k4=9・h2k3=6・h2k2=2・h2k4=2・h4k3=1・h8k3=1・
  eは51,103,938,232〜94,830,384,284・remE 4.903e12。
- 2レーン分割: band3残り（e昇順）→tier4x残り（e昇順）を連結しインデックス奇偶で
  laneA.reps（63軌道）/ laneB.reps（62軌道）に分割。各レーンはband3分を先に消化する。

## 実行構成

- 2コア環境で2レーン並列（控えめな並列度）。`drive_lane.sh`（1600z band4lo kitと
  同一構造）が各レーンのworklistを処理し、`canon-slice65 --thresh 1e9 --budget-ms 300000` を
  complete=true まで自動resume（slice recordは `slice-lane{A,B}.jsonl` に追記）。
  完了軌道ごとに `collect_lane.js` がgrind record形式を `records-lane{A,B}.jsonl` に追記。
- 進捗pushごとに `merge_records.sh` で公刊基線（1230z 67件・1445z 12件）とレーンrecordを
  統合し `output/band3-records.jsonl`（125軌道完走時）・
  `output/tier4x-records.jsonl`（79軌道完走時）を出版する。
  `band_summary.js` が帯内rep検査・重複rep検査・集計を自動実行する。
- 未完了軌道の生スライスrecordはkit外（1445z/1600z規約に同じ。最大損失=1軌道ぶんのやり直し）。
- `progress65.js`（1500z/1600z kit・verbatim）で未完了軌道の正確な残作業・不変式
  （doneC+pendC==e）を検査する。

## 進捗（このセクションはprogress pushごとに更新）

- 第1回push（claim・18:16Z・commit 0ea4a386）: grind起動直前。完了軌道なし。
- 第2回push（18:26Z）: **band3 77/125軌道完了・全cyclic 0**
  （公刊基線67 + 本セッション新規10。sumLeaves=40,842,968,246・sumClosed=486,108,949・
  sumClosedMultSum=528,299,799・sumNodes=139,323,070,988・byH h1=66/h2=9/h4=1/h8=1・
  byK k2=51/k3=19/k4=7）。実測約0.9軌道/分（2レーン）。
  `output/band3-records.jsonl`（77件・merge_records.shで公刊基線と統合・重複0・帯外0・
  不変式全PASS）を出版。tier4xは未着手（12/79のまま）。
- **same-eクラスタDP分割木交叉検証（`scripts/xcheck_same_e.js`・中間）**:
  workload内のsame-eクラスタ（size>1）は25個（h/size混合クラスタを含む。
  例: b3 e=7,540,495,916は{k3h1s8, k3h2s4}×2の混成・t4x e=93,627,716,840は
  h∈{1,2,4}の3値混合）。完了10軌道時点で3クラスタ・17ペア・
  **共通split 7,241节点すべてc0/c1完全一致（不一致0）**。done sliceのleavesは
  軌道固有（共通1,586 done slice中 非ゼロ一致は30件のみ・c=0の両側ゼロ一致282件は
  自明）。1720z観察（2クラスタ・4軌道・895 split）の大規模拡張として整合。
- 第3回push（18:46Z）: **band3 100/125軌道完了・全cyclic 0**
  （新規33。sumLeaves=55,131,472,327・sumClosed=654,368,347・
  sumClosedMultSum=713,149,717・sumNodes=188,365,271,363・byH h1=85/h2=13/h4=1/h8=1・
  byK k2=58/k3=25/k4=17）。実測約1.1軌道/分（2レーン）・残り25軌道。
  same-eクラスタ交叉検証: **9クラスタ・54ペア・共通split 23,003节点すべてc0/c1完全一致
  （不一致0）**・leavesは軌道固有（共通7,526 done slice中 非ゼロ一致201件・
  両側ゼロは自明一致）。h/size混合クラスタ（b3 e=7,540,495,916・7,540,495,944など）でも
  split木完全一致を確認（1720z観察の拡張）。
- 第4回push（19:15Z・環境リセット越えの復旧）: **~19:10Z頃に実行環境リセット**
  （本日7回目）でローカル作業域全喪失（slice record・22軌道ぶんの未push完了record・
  進行中3軌道ぶんの窓）。**push 3時点の100軌道分のrecordは出版済みのため証明値の
  損失ゼロ**（「完成次第ただちにpush」教訓の再実証・損失はやり直しのみ）。
  公刊blobから全再構築（canon65 sha256 451556e1…・census 8df102ba…・plan65 08ae539a…
  すべて公刊値一致）し、`make_worklists.sh` が公刊band3-records.jsonl（100件）を
  除外した残り25軌道+tier4x残り67軌道のlane{A,B}.reps（46+46）を生成、
  19:14Zに2レーンgrindを再開。same-eクラスタ検証のslice recordも喪失したため
  帯完走時に再生成して出版する（決定的エンジンなので再実行で同一結果）。
- 第5回push（19:40Z）: **band3完走・125/125軌道・全軌道 cyclic 0（帯閉鎖）**。
  復旧後の残り25軌道を19:14-19:39Zに完走（公刊基線100 + 新規25）。
  帯全体集計: sumLeaves=71,899,452,792・sumClosed=855,333,000・
  sumClosedMultSum=922,196,645・sumNodes=246,280,678,886・
  byH h1=108/h2=15/h4=1/h8=1・byK k2=79/k3=29/k4=17。
  `output/band3-records.jsonl`（125件）を出版。不変式（重複0・帯外0・不全0）全PASS。
  **5e9<e<=1e10帯の全125軌道でcyclic 0**（円循環割当なし）が確定した。
  same-eクラスタ検証（復旧後25軌道のslice recordから再生成・
  `output/xcheck-same-e-band3.json`）: 4クラスタ・130ペア・
  **共通split 55,388节点すべてc0/c1完全一致（不一致0）**（16軌道クラスタ
  e=7,789,253,228だけで120ペア）。done sliceのleavesは軌道固有
  （共通18,971中 非ゼロ一致575件・両側ゼロ2,621件は自明）。
  プレリセット分（55軌道・9クラスタ・23,003 split一致）と合わせ、
  same-e ⟹ 同一DP分割木の有限観察は計78クラスタペア超・split 7万超で不一致0。
  tier4x grindは継続中（両レーンが96946/96948に移行）。
- 第6回push（20:00Z）: **tier4x 16/79軌道完了・全cyclic 0**
  （公刊基線12 + 本セッション新規4: 96946・96948・270081・270082。
  sumLeaves=46,809,661,945・sumClosed=561,896,022・sumClosedMultSum=818,345,788・
  sumNodes=165,859,542,284・byH h1=6/h2=10・byK k2=13/k3=3）。
  `output/tier4x-records.jsonl`（16件）を出版。実測レート: h1軌道（e≈5.1e10）は
  約10分/軌道（300秒窓2本）・h2軌道は約6-9分/軌道（2レーンで約0.16軌道/分）。
  残り63軌道は複数セッション継続型（次セッションは本kitのrecordsに含まれない
  repをe昇順に処理すればよい）。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本キットは
  証明基盤の grind 進捗記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のスライスレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を
  証明値として扱う。
- 環境リセットでローカルの slice-lane*.jsonl を喪失した場合は公刊recordから再構築し、
  未完了軌道はやり直す（1430z/1445z/1600zと同一手順）。
