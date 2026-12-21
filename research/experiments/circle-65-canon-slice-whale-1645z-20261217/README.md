# circle-65-canon-slice-whale-1645z-20261217 — whale攻略第四レーン（rep 19 + 269410・2コア並列）・進捗push

1645z長期レーンセッション。16:48Z時点の最新main（HEAD 3bbb73d6）で主張状況を確認し、
**だれも未着手の固有whale rep 19（k=4・size=8・h=1・e=1,360,598,180,264）と
rep 269410（k=2・size=8・h=1・e=1,961,960,668,680）を本セッションが取得する**。
両repはe昇順リスト（1430z kit whales.tsv）で96603（1430zレーンB）の直後・
269412/269414/269416の前で、1430z（96597・96603・269443 park・完了後は269445以降）・
1500z（96599・269442）・1530z（269466・269468）のいずれのレーンとも重ならない。
2コア環境のため2プロセス並列grind（控えめな並列度）。

## 着手時点の再構築（1430z/1500z/1530z/1600zと同一手順・すべて公刊blobから・検証済み）

- エンジン: `grind65_precompute.js`（0635z kit・git blob `e697ced8aa79fca4e6556707cf3ecf9b27f62aca`
  一致・72,487B）1-1421行 + `canon_section.js`（0830z kit・blob `dbfad7a85ed45fc842130fd7b22ba4806c723a14`
  一致・42,378B）→ `canon65.js`
  sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`（公刊値完全一致）。
- census65on65再生成: 565,278行・sha256
  `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`（K2564公刊値一致・5ページ分割実行）。
- canon-plan65再生成: 71,571軌道・sumRepE 2,109,423,046,364,023・
  sizeHist {1:14, 2:52, 4:1720, 8:69785}（K2565公刊値完全一致）。
- whale帯抽出: 46軌道・sumE 2,065,395,675,857,104（1430z公刊値完全一致）。

## 検証ゲート（whale実行前に実施・PASS）

**rep 273223（k=2・h=1・e=1,221,596,464）**: `canon-slice65 --thresh 1e8` 完走
（121 slices・432 splits・complete=true・10.6秒）→ 1215z kit spot65t3.json 公刊recordと
**leaves/closed/closedMultSum/cyclic 全フィールド完全一致**
（leaves=129,174,020・closed=1,492,808・closedMultSum=1,492,808・cyclic=0）。
再実行がbyte-identical（決定性確認・output/gate-273223-summary.json）。
rep 19（k=4 h=1）は1215z spot65t3 rep 1000/914（k=4 h=1）と同一プロファイル、
rep 269410（k=2 h=1）はゲートrep 273223と同一プロファイル。

## 実行構成

- 2コア環境で2プロセス並列（各whaleに1プロセス）。`grind_driver.sh`（1530z kitと同一構造・
  budget-ms 270000）が `canon-slice65 --thresh 1e10` をcomplete=trueまで自動resume
  （slice recordは `whale-<rep>.jsonl` に追記）。
- 進捗pushごとに `progress65.js`（1500z/1530z kit・verbatim）で正確な残作業・
  不変式（doneC+pendC==e）を検査し、recordファイルを出版する。
- 未完了軌道の生スライスrecordはkit外（1430z/1530z規約に同じ。最大損失=1窓ぶんのやり直し）。

## 進捗（このセクションはprogress pushごとに更新）

- 第1回push（claim・16:55Z）: grind起動直後。rep 19 doneCfrac 0.61%
  （1 slice・leaves=405,356,539・closed=6,959,055・cyclic 0・不変式OK）・
  rep 269410 0 slice（初回窓のDP計数とDFS進行中）。
- 第2回push（17:10Z）: **rep 19 doneCfrac 6.03%**（12 slices・leaves=5,396,999,236・
  closed=81,026,837・closedMultSum=81,026,837・**cyclic 0**・不変式OK）・
  **rep 269410 doneCfrac 4.72%**（15 slices・leaves=5,692,221,504・closed=92,479,845・
  closedMultSum=92,479,845・**cyclic 0**・不変式OK）。
  実測レート（開始から平均）: rep 19約8.2e7 c/s・rep 269410約9.2e7 c/s
  （1プロセスずつ・2コア）。完走見積り: rep 19約21:25Z・rep 269410約22:45Z。

- 第3回push（18:05Z）: 17:43Z環境リセット（work dir消失）→公刊blob・公刊recordから
  全復元（engine git blob 2件・canon65 sha256・census 8df102ba・plan65 08ae539a・
  whale record 2件とも公刊blob SHA一致）して17:46Zにgrind再開。損失は17:10Z push時点まで
  約33分ぶん（証明値の損失ゼロ）。再開後: **rep 19 doneCfrac 10.91%**
  （closed=136,322,135・**cyclic 0**・不変式OK）・**rep 269410 9.92%**
  （closed=173,044,325・**cyclic 0**・不変式OK）。以後の進捗push間隔を15〜20分に短縮。

- 第4回push（18:21Z）: **rep 19 doneCfrac 16.74%**（closed=202,712,678・**cyclic 0**・
  不変式OK）・**rep 269410 15.40%**（closed=254,080,725・**cyclic 0**・不変式OK）。
  リセット前の水準（16.74%/15.40%・18:39Z時点の値と同一スライス到達）を回復。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本キットは
  証明基盤の grind 進捗記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を
  証明値として扱う。
- resume記録（whale-*.jsonl）は生のままでpushする（1530z規約・compact化は
  progress65.jsのsplitMap会計と非互換のため不採用）。
