# circle-65-canon-slice-band4lo-1600z-20261217 — 未主張帯 1e10<e<=4e10（208軌道）の攻略取得・進捗push

1600z長期レーンセッション。1530z進捗push 2時点（15:59Z・commit 652c500f）の
帯別台帳で**未主張**だった 1e10<e<=4e10 帯（208軌道・sumRepE 4.056e12）を本セッションが取得する。
1445z READMEの明記（「1e10-4e10の208軌道は通常窓レーンに残す」）に従い、
tier-4x（4e10-1e11・1445z）・t3hi残り（5e9-1e10・1230z）・whale帯（e>1e12・1430z/1500z/1530z）
のいずれの並走レーンとも重ならない。

## 着手時点の再構築（1530z/1445zと同一手順・すべて公刊blobから・検証済み）

- エンジン: `grind65_precompute.js`（0635z kit・72,487B）1-1421行
  + `canon_section.js`（0830z kit・42,378B）→ `canon65.js`
  sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
  （1430z/1500z/1530z/1445z公刊値と完全一致）。
- census65on65再生成: 565,278行・sha256
  `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`（K2564公刊値一致・172秒）。
- canon-plan65再生成: 71,571軌道・sumRepE 2,109,423,046,364,023・
  sizeHist {1:14, 2:52, 4:1720, 8:69785}（K2565公刊値完全一致）。
- 帯抽出: 1e10<e<=4e10 は**208軌道・sumRepE 4,056,176,715,569**（1530z台帳 4.06e12 と一致）。
  プロファイル: h1k2=104・h1k3=44・h1k4=22・h2k2=13・h2k3=14・h2k4=9・h4k4=1・h8k4=1。
  e昇順（plan65.jsonlの順序）でインデックス奇偶2分割→laneA.reps/laneB.reps（各104軌道）。

## 検証ゲート（grind起動前に実施・PASS）

**rep 273223（k=2・h=1・e=1,221,596,464）**: `canon-slice65 --thresh 1e8` 完走
（121 slices・complete=true・10.6秒）→ 1215z kit spot65t3.json 公刊recordと
**leaves/closed/closedMultSum/cyclic/slices 全フィールド完全一致**
（leaves=129,174,020・closed=1,492,808・closedMultSum=1,492,808・cyclic=0）。
nodes は slice record 総和 434,850,343 vs 公刊 canon-run65 値 434,851,087
（差744・0.00017%・1445z記載のとおり slice-mode と run-mode のノード会計差。
証明値 leaves/closed/closedMultSum/cyclic への影響なし）。
本ゲートは k=2・h=1 プロファイル（本帯104軌道と同一）で 1530zゲートと同一rep・同一結果。

## 実行構成

- 2コア環境で2レーン並列（控えめな並列度）。`drive_lane.sh` が各レーンのworklistを
  e昇順に処理し、`canon-slice65 --thresh 1e9 --budget-ms 300000` を
  complete=true まで自動resume（slice recordは `slice-lane{A,B}.jsonl` に追記）。
  完了軌道ごとに `collect_lane.js` がgrind record形式（1445z tier4x-recordsと同一フィールド+slices）
  を `records-lane{A,B}.jsonl` に追記。
- 進捗pushごとに完了recordを `output/band4lo-records.jsonl` に統合して出版する。
  未完了軌道の生スライスrecordはkit外（1445z規約に同じ。最大損失=1軌道ぶんのやり直し）。
- `progress65.js`（1500z kit・verbatim）で未完了軌道の正確な残作業・不変式
  （doneC+pendC==e）を検査する。

## 進捗（このセクションはprogress pushごとに更新）

- 第1回push（claim・16:16Z）: grind起動直後。完了軌道なし。
- 第2回push（16:33Z）: **13/208軌道完了・全軌道 cyclic 0**（rep 270893〜270916・
  すべてk=2・h1=10/h2=3）。sumLeaves=10,397,598,291・sumClosed=122,286,854・
  sumClosedMultSum=138,136,837・sumNodes=35,701,617,581。
  実測約3.6e7 nodes/s（2レーン合計）・約0.79軌道/分（帯先頭のe最小域）。
  帯全体の完了見積り約9〜11時間/2レーン（本マシン）→ 複数セッション継続型。
  未完了軌道の生スライスrecordはkit外（1445z規約）。
- 第3回push（16:45Z）: **1545zセッションからの帯譲渡と14軌道recordの寄与をmerge**。
  1545zは本セッションのclaim（16:16Z）より前に同帯（tier4lowと呼称）のgrindを開始し、
  e=1.016e10クラスタ14軌道を完走済みだったが、claim検出後に帯を1600zへ譲渡し
  recordを寄与（kit `circle-65-canon-slice-tier4low-1545z-20261217`・1545zは1e11-1e12帯〔tier5〕を新たに取得）。
  **交叉検証: 重複13軌道で leaves/closed/closedMultSum/cyclic/nodes/slices/h/k
  全フィールド完全一致（13/13・`output/xcheck-1545z.json`）**。
  異なるセッション・異なるworker構成（1545zは4 worker round-robin・本セッションは2レーン）で
  同一エンジンbyte（sha256 451556e1…）の集計が完全一致 → resume/slice機構の集計非依存性の
  追加実証（1445z V2/V5と整合）。merge後 **15/208軌道完了・全cyclic 0**
  （sumClosed=138,127,208・sumClosedMultSum=159,304,043・sumLeaves=1.179e10・sumNodes=4.046e10）。
  以後の同帯grindは本セッション（1600z）が行う。
- 第4回push（16:50Z）: **29/208軌道完了・全cyclic 0**（sumClosed=262,128,327・
  sumClosedMultSum=329,378,803・sumLeaves=2.219e10・sumNodes=7.616e10・
  byK k2=20/k3=8/k4=1・byH h1=18/h2=11）。交叉検証は重複14/14全フィールド一致のまま。
- **own-bug開示（運用・1600z）**: resume worklistスクリプトの動作確認を稼働中の
  `laneB.reps` に対してin-placeで実行したところ、truncate直後の一瞬の空ファイル状態に
  lane BのreadループがEOFを拾い、12軌道完了時点で誤ALLDONE終了した
  （recordの喪失・重複なし・処理済み12軌道はexpectedリスト1-12行と完全一致）。
  lane Bは残92軌道を `laneB2.reps` として16:44Zに再起動（lane Aは無影響・
  expectedリスト1-13行と完全一致）。**教訓: 稼働中のworklistファイルをin-placeに
  書き換えない。resumeスクリプトは別ファイル名（lane*-resume.reps）に書き出すよう修正済み**
  （`scripts/make_worklists_resume.sh`）。
- 第5回push（17:04Z）: **39/208軌道完了・全cyclic 0**（sumClosed=373,864,879・
  sumClosedMultSum=461,049,335・sumLeaves=3.134e10・sumNodes=1.076e11・
  byK k2=25/k3=11/k4=3・byH h1=25/h2=14）。交叉検証14/14一致維持。
  実測レート約0.8軌道/分・3.7e7 nodes/s（2レーン）。
  次回セッションへの引き継ぎ: 公刊 `output/band4lo-records.jsonl` の完了repを
  `scripts/make_worklists_resume.sh` で除外して `lane*-resume.reps` から
  `drive_lane.sh` を再起動すればよい（エンジン・census・planの再構築手順は上記のとおり）。
- 第6回push（17:14Z・環境リセット越え復旧）: 17:05Z頃に実行環境リセットで
  ローカル作業域全喪失（エンジン・スライスrecord・作業ファイル）。**完了39軌道分のrecordは
  直前の進捗push 4（commit b65ea773・17:04Z）で出版済みだったため証明値の損失ゼロ**
  （「完成次第ただちにpush」教訓の再有効性の再実証）。公刊blobから全再構築
  （canon65.js sha256 451556e1…・census 8df102ba…・plan65 08ae539a…すべて公刊値一致・
  census再生成172秒）し、`scripts/make_worklists_resume.sh`で完了39軌道を除外した
  lane{A,B}-resume.reps（85+84=169軌道）から2レーンgrindを再起動（17:11Z・
  リセット時進行中だった270773/270774から再開）。実損失=両レーンの進行中軌道ぶん
  （各1-2窓・やり直しのみ）。
- 第7回push（17:30Z）: **49/208軌道完了・全cyclic 0**（sumClosed=490,324,217・
  sumClosedMultSum=590,431,422・sumLeaves=4.085e10・sumNodes=1.402e11・
  byK k2=31/k3=15/k4=3・byH h1=33/h2=16）。復旧後の会計修正:
  `merge_records.sh`/`band_summary.js` はリセット越えで公刊record（39軌道）を
  入力に含めるよう修正（`records-published.jsonl` をmerge基線に追加・dedupはrep単位）。
  交叉検証14/14一致維持。
- 第8回push（17:44Z）: **60/208軌道完了・全cyclic 0**（sumClosed=612,667,866・
  sumClosedMultSum=731,990,245・sumLeaves=5.085e10・sumNodes=1.746e11・
  byK k2=39/k3=17/k4=4・byH h1=41/h2=19）。session logに続報1-3
  （1545z譲渡・own-bug・リセット復旧）を追記。
- 第9回push（18:04Z）: **74/208軌道完了・全cyclic 0**（sumClosed=785,362,164・
  sumClosedMultSum=904,684,543・sumLeaves=6.552e10・sumNodes=2.250e11・
  byK k2=43/k3=17/k4=14・byH h1=55/h2=19）。k=4帯域に到達
  （h4/h8特殊軌道 rep 260/233 は e=2.18e10 域で近傍）。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本キットは
  証明基盤の grind 進捗記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のスライスレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を
  証明値として扱う。
- 環境リセットでローカルの slice-lane*.jsonl を喪失した場合は公刊recordから再構築し、
  未完了軌道はやり直す（1430z/1445zと同一手順）。
