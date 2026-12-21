---
id: K2581
title: "m=65-on-65 正準grind tier-3 low（1e9<e≤2e9）完走: 全246軌道代表で閉包が非円循環（cyclic 0・ΣclosedMultSum 400,762,310・tier-3 lowにもzero-closed軌道なしの246/246 nonzero）。1130z resume証書の2回目の実働消費（tier-1/tier-2再計算なし・再構築doneでattempted=0確認後に246軌道を10窓275秒で完了）。新規検証電池 canon-spot65t3（e階層12ケース・リプレイ12/12・直接対正準3/3・leaves/nodes完全）と決定性スポット3/3、拡張compact表36,986行+donerows=70,787のresume証書更新、tier-4+ 784軌道のe分布表（2e9-5e9:231・5e9-1e10:125・1e10-1e11:287・1e11-1e12:95・whale 46・sumE 2.1085e15）"
kind: computation
status: computed
topics:
- symmetry-reduction
- curve-size-census
- counting-bound
- implementation
- verification
aliases:
- canon grind tier-3 low complete: all 246 orbits with 1e9<e<=2e9 processed by runCaseCanon, sumClosed=386,683,887 / sumClosedMultSum=400,762,310 / cyclic=0 / sumLeaves=33,902,015,291 / sumNodes=114,131,338,230; byK k2=138 k3=79 k4=29; byH h1=228 h2=16 h4=1 h8=1; every tier-3 low orbit has closed>0 (zero-closed orbits exist only in tier-1)
- done 70,787 of 71,571 orbits (tier-1 69,329 + tier-2 1,212 + tier-3 low 246, 98.91%); snapshot totals sumClosed=1,010,357,032 / sumClosedMultSum=1,052,322,777 / cyclic=0; done set verified to be exactly the first 70,787 plan rows (sorted rep sets cmp-identical)
- second working consumption of the resume certificate: rebuilt done file (70,541 rows from published compact2) gave attempted=0 at emax 1e9 with tier-1+tier-2 published totals reproduced exactly, then all 246 tier-3 low orbits ground in 10 foreground windows of 275s (~45 min; one window interrupted by the 300s bash cap, resume mechanism continued correctly)
- new verification battery canon-spot65t3: 12 stratified cases over tier-3 low e quarters (1e9-1.25e9 / 1.25e9-1.5e9 / 1.5e9-1.75e9 / 1.75e9-2e9, 3 each), replay match 12/12 (all fields incl. leaves AND nodes — all tier-3 low records ground fresh), direct runCasePruned agreement 3/3 (e<=1.25e9); measurement: direct is a few percent FASTER than canonical in this band (canonical's value is the 8x D4 orbit compression, not single-run speed)
- determinism spot: 3 tier-3 low reps (1000 / 98300 / 272591) x 2 runs byte-identical and matching stored records
- updated resume certificate: grindcompact3-part-00..03 (36,986 closed>0 rows, supersedes 1130z 36,740-row compact2) + doneRows=70,787; rebuild test: attempted=0 at emax 2e9 with totals identical
- tier-4+ structure table: remaining 784 orbits by e decade 2e9-5e9:231 / 5e9-1e10:125 / 1e10-1e11:287 / 1e11-1e12:95 / whale>1e12:46, sumE=2,108,532,110,700,560, max orbit rep 269329 (k2, h8, e=1,029,816,560,841,112); consistent with 1130z tier-3+ table (1,030 orbits minus the 246 now done); next frontier rep 98118 (k3, h2, e=2,091,459,040)
relations:
- type: extends
  target: K2578
  note: 1130z resume証書（compact2+doneRows=70,541+rebuild_done.js）を2回目の実働消費し、K2578が残したtier-3低域（1e9-2e9・246軌道）を完走させた
- type: extends
  target: K2571
  note: canon-run65正準grind道具群のtier-3低域適用完了。e<=2e9の全軌道が完了
- type: related
  target: K2564
  note: grind入力はK2564の全565,278割当センサス（census sha256 8df102ba...再生成一致）
- type: related
  target: K2565
  note: D4軌道分解71,571軌道（plan再生成・sumRepE公刊値一致）のうち70,787軌道決着
artifacts:
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/README.md
  role: documentation
  note: 再現手順（公刊物のみから再生可能）・主結果・検証7項・compact意味論（leaves/nodesの既知欠損の開示）・集計表
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/output/run65-snapshot-summary-t3low.json
  role: data
  note: 出版時点snapshotの集計権威（tier-1/tier-2/tier-3 low/全体・tier-4+分布・resume手順）
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/output/spot65t3.json
  role: data
  note: canon-spot65t3新規検証電池12ケース（リプレイ一致・直接対正準一致・allPass true）
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/output/grindcompact3-part-00
  role: data
  note: 拡張compact表part 0/4（closed>0全36,986行の{ i,c,m,l }・1130z compact2を置換）
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/output/grindcompact3-part-01
  role: data
  note: compact表part 1/4
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/output/grindcompact3-part-02
  role: data
  note: compact表part 2/4
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/output/grindcompact3-part-03
  role: data
  note: compact表part 3/4
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/output/rebuild-test-t3.json
  role: data
  note: resume再構築テスト（donerows=70,787でattempted=0・集計完全一致・pass true）
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/output/prefix-check-t3.json
  role: data
  note: done集合=plan先頭70,787行の機械検証
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/output/det65t3.json
  role: data
  note: 決定性スポット3 rep×2回byte-identical
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/scripts/spot3_section.js
  role: implementation
  note: canon-spot65t3モード（tier-3低域階層スポット電池・leaves/nodes完全の明示）
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/scripts/det3_section.js
  role: implementation
  note: canon-det65t3モード（決定性スポット）
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/scripts/make_summary_t3low.js
  role: implementation
  note: tier-3 low完走時点のsnapshot summary生成スクリプト
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/scripts/agg_t3low.js
  role: implementation
  note: tier-3低域バンド集計スクリプト
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/scripts/prefix3.js
  role: implementation
  note: done=plan prefix機械検証
- path: research/experiments/circle-65-canon-grind-tier3low-1215z-20261217/REGENERABLE-sha256
  role: data
  note: run65-out.jsonl（70,787行・sha256 7a261ffa...）ほかkit外再生成ファイルのsha256参照
scope: 標準65×65整数格子盤のm=65-on-65 direction-pinned閉包ワークロードのうちXR2計数e≤2e9の割当（D4軌道代表で70,787/71,571軌道）。tier-4+（e>2e9・784軌道・whale 46軌道含む）は未着手。maxCircle(65)<=64 は open、11×11空盤は UNKNOWN 不変
evidence: deterministic_resume_from_published_certificate_with_prefix_check_12_case_stratified_spot_battery_direct_vs_canonical_agreement_and_byte_identical_determinism_spots
---

# m=65-on-65 正準grind tier-3 low（1e9<e≤2e9）完走

## 主結果

1130zセッションが更新したresume証書（compact2表 + doneRows=70,541 +
rebuild_done.js）を2回目の実働消費し、m=65-on-65 grind（maxCircle(65)≤64
証明基盤）の tier-3 低域を完走した。

- **全246 tier-3 low軌道で cyclic 0**（閉包集合に円循環なし）
- tier-3 low: sumClosed=386,683,887・sumClosedMultSum=400,762,310・
  sumLeaves=33,902,015,291・sumNodes=114,131,338,230
- **tier-3 lowの全246軌道が closed>0**（zero-closed軌道はtier-3低域にも
  存在しない。zero-closedはtier-1のみ33,801軌道）
- done 70,787/71,571軌道（98.91%）・snapshot合計 sumClosed=1,010,357,032・
  sumClosedMultSum=1,052,322,777・cyclic 0
- done集合がplan先頭70,787行の連続prefixであることをsort+cmpで機械検証

246軌道は10窓（275秒/窓・約45分・foreground）で完了。うち1窓はbashの
300秒上限で中断されたが、resume機構（完了軌道のみ出力に追記）により
次窓から正しく継続した。窓の試行順は37/31/30/30/31/30/26/23/20/16軌道
（e昇順でコスト増大・最終窓はbudgetStop=falseで範囲完了）。

## 検証

1. エンジン再構築sha256一致（451556e1...）・census再生成sha256一致
   （8df102ba...・K2564）・plan再生成一致（71,571軌道・
   sumRepE 2,109,423,046,364,023・K2565）。
2. resume再構築: 1130z compact2 + donerows=70,541 → `canon-run65 --emax 1e9`
   が attempted=0・tier-1+tier-2公刊値と完全一致（resume証書の再実働検証）。
3. tier-3 low完走の機械検証: 完走後 `--emax 2e9` で attempted=0・budgetStop=false。
4. **canon-spot65t3（新規）**: tier-3 lowをe階層4分割し各3件の12ケースで
   (a) grind記録とのリプレイ完全一致（leaves・nodes含む全フィールド。
   tier-3 lowは全記録が本セッション新規実行のためleaves/nodesとも完全）12/12
   (b) 直接runCasePrunedとの一致（closed==closedMultSum・cyclic一致）3/3
   （e≤1.25e9）。
5. 決定性スポット: tier-3 low小・中・最大3 rep（1000/98300/272591）×2回が
   byte-identical・格納recordと完全一致。
6. prefix性: done 70,787 recordのrep集合 == plan先頭70,787行のrep集合
   （cmp完全一致）。

## 計測（性能メモ）

spot電池の実測: e=1.04e9でcanon 4.4s / direct 3.7s・e=1.99e9でcanon 15.3s。
この帯域では直接runCasePrunedが正準runCaseCanonより数%速い。正準化の価値は
単発速度ではなくD4軌道圧縮による計算量1/8（K2565）である点を確認的実測
として記録する。軌道あたりコストはeにほぼ比例（1130z観測の外挿どおり）。

## 既知の情報欠損（開示）

compact表はclosed>0行のみを収録するため、そこから再構築したレコードのうち
zero-closed軌道（tier-1の33,801件）は leaves=0（真値非復元）。tier-1全体と
tier-2のうち0930z実行分706軌道は nodes=0（compactにnodesなし）。
tier-2の1130z実行分506軌道と **tier-3 low全246軌道は真のleaves・nodesを持つ**。
leaves/nodesは性能指標であり証明値（closed/closedMultSum/cyclic）には影響しない。
集計の権威はsnapshot summary（tier-1のleaves/nodesは0915z公刊値を権威として明記）。

## 残作業

tier-4+（e>2e9・784軌道・sumE 2.1085e15）は未着手。e分布は
2e9-5e9: 231 / 5e9-1e10: 125 / 1e10-1e11: 287 / 1e11-1e12: 95 / whale>1e12: 46。
低域（2e9-5e9）は275秒窓で継続可能（次frontier rep 98118・e=2,091,459,040・
推定1軌道あたり20-40秒で約2時間）。高域・whaleはcanon-slice65
（DP計数駆動適応スライス）または構造的改善が先決。
**11×11空盤は UNKNOWN 不変**。maxCircle(65)≤64 は open。


## 第三者交叉検証（1200zセッション・並走・環境リセット越えの再現）

1200z長期レーンセッションが1130z公刊resume証書から独立にtier-3 lowを完走
（第一実行・12:47Z）した後、13:03Zの実行環境リセットでローカル全状態を喪失した。
公刊blobのみから全再構築して再実行（13:40Z完走）した結果と本item（1215z）の
出版値が完全一致したため、0315z/1100z慣例に従い第三者交叉検証として記録する
（kit: research/experiments/circle-65-canon-grind-tier3low-xcheck-1200z-20261217/
・README・MANIFEST-sha256・scripts 1・output 6）。

1. **run65-out.jsonl byte-identical**: 1200z再実行ファイル（70,787行）のsha256
   `7a261ffa972c300630485e0e928a3abd122884013414114272c871b0d211665b` が
   本itemのREGENERABLE-sha256記載値と完全一致。246軌道の新規record
   （leaves・nodes含む全フィールド）が両実行で同一。
2. **compact3表全行同一**: 36,986/36,986行で {i,c,m,l} 完全一致
   （valueDiffs 0・missing 0・extraClosedNotInPub 0）。
3. **集計三方一致**: tier-3 lowの全集計値（sumClosed=386,683,887・
   sumClosedMultSum=400,762,310・cyclic=0・sumLeaves=33,902,015,291・
   sumNodes=114,131,338,230・byK・byH・zeroClosed=0）が
   (a)リセット前第一実行（集計は喪失前に記録） (b)リセット後再実行
   (c)本item公刊値 の3者で完全一致。2実行は窓境界が異なるため
   （33/27/27/26/… vs 38/32/32/31/…）、窓分割に依存しない決定的再現性の実証。
4. **独立選択スポット10/10**: canon-spot65t3x（本itemのcanon-spot65t3と選択基準が
   独立: band両端 + h>1 strata + k4両端 + LCG4件）でリプレイ全フィールド一致10/10・
   直接runCasePruned一致5/5（e≤1.3e9）。
5. **決定性スポット3/3**: rep 1000/98822（h8軌道）/272591 ×2回がbyte-identical
   （本itemのdet選択 1000/98300/272591 と別repを含む）。
6. **resume証書の第三者実働検証**: 公刊compact3 + donerows=70,787 → 再構築
   70,787行 → `--emax 2e9` attempted=0・budgetStop=false・集計完全一致。
   回帰ゲート canon-validate66on65 1009/1009・allMatch true。

なお本itemの出版後、1200zセッションは2e9-5e9バンド（tier-3 mid）のgrindを
本addendum出版時点で継続中（次frontier rep 98118・e=2,091,459,040から）。
11×11空盤は UNKNOWN 不変。maxCircle(65)≤64 は open。verdicts 不消費。
