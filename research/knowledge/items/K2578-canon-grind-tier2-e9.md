---
id: K2578
title: "m=65-on-65 正準grind tier-2（1e8<e≤1e9）完走: 全1,212軌道代表で閉包が非円循環（cyclic 0・ΣclosedMultSum 512,429,868・tier-2にzero-closed軌道なしの1,212/1,212 nonzero）。0930z resume証書の最初の実働消費（tier-1再計算なし・再構築doneでattempted=0確認後に残506軌道を8窓275秒で完了）。新規検証電池 canon-spot65t2（e階層12ケース・リプレイ12/12・直接対正準3/3）と決定性スポット3/3、拡張compact表36,740行+donerows=70,541のresume証書更新、tier-3+ 1,030軌道のe分布表（1e9-2e9:246・2e9-5e9:231・5e9-1e10:125・1e10-1e11:287・1e11-1e12:95・whale 46・最大e=1.0298e15）"
kind: computation
status: computed
topics:
- symmetry-reduction
- curve-size-census
- counting-bound
- implementation
- verification
aliases:
- canon grind tier-2 complete: all 1,212 orbits with 1e8<e<=1e9 processed by runCaseCanon, sumClosed=489,117,417 / sumClosedMultSum=512,429,868 / cyclic=0 / sumLeaves=43,652,058,292; byK k2=680 k3=329 k4=203; byH h1=1114 h2=93 h4=4 h8=1; every tier-2 orbit has closed>0 (no zero-closed orbit in tier 2)
- done 70,541 of 71,571 orbits (tier-1 69,329 + tier-2 1,212); snapshot totals sumClosed=623,673,145 / sumClosedMultSum=651,560,467 / cyclic=0; done set verified to be exactly the first 70,541 plan rows (sorted rep sets cmp-identical)
- first working consumption of the 0930z resume certificate: rebuilt done file (70,035 rows from published compact) gave attempted=0 at emax 1e8 with tier-1 published totals reproduced exactly, then the remaining 506 tier-2 orbits ground in 8 foreground windows of 275s (~37 min, faster than the 0930z estimate of ~55 min)
- new verification battery canon-spot65t2: 12 stratified cases over tier-2 e decades (1e8-2e8 / 2e8-5e8 / 5e8-8e8 / 8e8-1e9, 3 each + tier-2 max rep 992 e=954,783,218), replay match 12/12 (all fields incl. leaves), direct runCasePruned agreement 3/3 (e<=2e8)
- determinism spot: 3 tier-2 reps (101233 / 274355 / 992) x 2 runs byte-identical and matching stored records
- updated resume certificate: grindcompact2-part-00..03 (36,740 closed>0 rows, supersedes 0930z 36,234-row compact) + doneRows=70,541; rebuild test: attempted=0 at emax 1e9 with totals identical
- tier-3+ structure table: remaining 1,030 orbits by e decade 1e9-2e9:246 / 2e9-5e9:231 / 5e9-1e10:125 / 1e10-1e11:287 / 1e11-1e12:95 / whale>1e12:46, sumE=2,108,888,113,053,920, max orbit rep 269329 (k2, h8, e=1,029,816,560,841,112); consistent with 0930z (tier-3 984 + whale 46)
relations:
- type: extends
  target: K2574
  note: 0930z resume証書（compact+doneRows+rebuild_done.js）を最初に実働消費し、K2574のtier-2部分進捗（先頭706/1,212）を完走させた
- type: extends
  target: K2571
  note: canon-run65正準grind道具群のtier-2適用完了。e<=1e9の全軌道が完了
- type: related
  target: K2564
  note: grind入力はK2564の全565,278割当センサス（census sha256 8df102ba...再生成一致）
- type: related
  target: K2565
  note: D4軌道分解71,571軌道（plan再生成・sumRepE公刊値一致）のうち70,541軌道決着
artifacts:
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/README.md
  role: documentation
  note: 再現手順（公刊物のみから再生可能）・主結果・検証7項・compact意味論（leaves/nodesの既知欠損の開示）・集計表
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/output/run65-snapshot-summary.json
  role: data
  note: 出版時点snapshotの集計権威（tier-1/tier-2/全体・tier-3+分布・resume手順）
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/output/spot65t2.json
  role: data
  note: canon-spot65t2新規検証電池12ケース（リプレイ一致・直接対正準一致・allPass true）
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/output/grindcompact2-part-00
  role: data
  note: 拡張compact表part 0/4（closed>0全36,740行の{ i,c,m,l }・0930z compactを置換）
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/output/grindcompact2-part-01
  role: data
  note: compact表part 1/4
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/output/grindcompact2-part-02
  role: data
  note: compact表part 2/4
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/output/grindcompact2-part-03
  role: data
  note: compact表part 3/4
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/output/rebuild-test.json
  role: data
  note: resume再構築テスト（donerows=70,541でattempted=0・集計完全一致・pass true）
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/output/prefix-check.json
  role: data
  note: done集合=plan先頭70,541行の機械検証
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/output/determinism-spot-tier2.json
  role: data
  note: 決定性スポット3 rep×2回byte-identical
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/scripts/spot2_section.js
  role: implementation
  note: canon-spot65t2モード（tier-2階層スポット電池・0930z compactのleaves欠損ケースを明示的に区別）
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/scripts/det_section.js
  role: implementation
  note: canon-det65t2モード（決定性スポット）
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/scripts/make_compact2.js
  role: implementation
  note: run65-out.jsonlからcompact表を生成するスクリプト
- path: research/experiments/circle-65-canon-grind-tier2-1130z-20261217/REGENERABLE-sha256
  role: data
  note: run65-out.jsonl（70,541行・sha256 0ab75057...）ほかkit外再生成ファイルのsha256参照
- path: research/experiments/circle-65-canon-grind-tier2-xcheck-1100z-20261217/README.md
  role: documentation
  note: 並走1100zセッションによる第三者交叉検証kit（run65-out.jsonl sha256一致・compact2全行同一36,740/36,740・独立選択スポット12/12・別rep決定性3/3・MANIFEST-sha256付き・scripts 2・output 7）
scope: 標準65×65整数格子盤のm=65-on-65 direction-pinned閉包ワークロードのうちXR2計数e≤1e9の割当（D4軌道代表で70,541/71,571軌道）。tier-3+（e>1e9・1,030軌道・whale 46軌道含む）は未着手。maxCircle(65)<=64 は open、11×11空盤は UNKNOWN 不変
evidence: deterministic_resume_from_published_certificate_with_prefix_check_12_case_stratified_spot_battery_direct_vs_canonical_agreement_and_byte_identical_determinism_spots
---

# m=65-on-65 正準grind tier-2（1e8<e≤1e9）完走

## 主結果

0930zセッションが確立したresume証書（compact表 + doneRows + rebuild_done.js）を
最初に実働消費し、m=65-on-65 grind（maxCircle(65)≤64 証明基盤）の tier-2 を完走した。

- **全1,212 tier-2軌道で cyclic 0**（閉包集合に円循環なし）
- tier-2: sumClosed=489,117,417・sumClosedMultSum=512,429,868・sumLeaves=43,652,058,292
- **tier-2の全1,212軌道が closed>0**（zero-closed軌道はtier-2に存在しない。
  tier-1は69,329軌道中35,528軌道がclosed>0だったのと対照的）
- done 70,541/71,571軌道（98.57%）・snapshot合計 sumClosed=623,673,145・
  sumClosedMultSum=651,560,467・cyclic 0
- done集合がplan先頭70,541行の連続prefixであることをsort+cmpで機械検証

残506軌道は8窓（275秒/窓・約37分・foreground）で完了。0930zログの見積り
（約55分・12窓）より早く、e昇順処理のため残り軌道の平均コストが見積りを下回った。

## 検証

1. エンジン再構築sha256一致（451556e1...）・census再生成sha256一致（8df102ba...・K2564）・
   plan再生成一致（71,571軌道・sumRepE 2,109,423,046,364,023・K2565）。
2. resume再構築: 0930z compact + donerows=70,035 → `canon-run65 --emax 1e8` が
   attempted=0・tier-1公刊値と完全一致（resume証書の再実働検証）。
3. tier-2完走の機械検証: 完走後 `--emax 1e9` で attempted=0・budgetStop=false。
4. **canon-spot65t2（新規）**: tier-2をe階層4分割し各3件+tier-2最大の12ケースで
   (a) grind記録とのリプレイ完全一致（leaves含む全フィールド）12/12
   (b) 直接runCasePrunedとの一致（closed==closedMultSum・cyclic一致）3/3（e≤2e8）。
5. 決定性スポット: tier-2小・中・最大3 rep（101233/274355/992）×2回がbyte-identical・
   格納recordと完全一致。
6. prefix性: done 70,541 recordのrep集合 == plan先頭70,541行のrep集合（cmp完全一致）。

## 既知の情報欠損（開示）

compact表はclosed>0行のみを収録するため、そこから再構築したレコードのうち
zero-closed軌道は leaves=0（真値は0930z以前の実行時にのみ存在・非復元）。
tier-2のうち0930z実行分706軌道は nodes=0（compactにnodesなし）。本セッションで
新規実行した506軌道のnodes合計は93,947,082,983。leaves/nodesは性能指標であり、
証明値（closed/closedMultSum/cyclic）には影響しない。集計の権威は
snapshot summary（tier-1のleaves/nodesは0915z公刊値を権威として明記）。

## 残作業

tier-3+（e>1e9・1,030軌道・sumE 2.109e15）は未着手。e分布は
1e9-2e9: 246 / 2e9-5e9: 231 / 5e9-1e10: 125 / 1e10-1e11: 287 / 1e11-1e12: 95 /
whale>1e12: 46。低域（1e9-2e9）は275秒窓で継続可能（次frontier rep 1000・
e=1,042,012,900）。高域・whaleはcanon-slice65（DP計数駆動適応スライス）または
構造的改善が先決（sumE比でtier-1の約2万倍）。
**11×11空盤は UNKNOWN 不変**。maxCircle(65)≤64 は open。

## 第三者交叉検証（1100zセッション・並走）

1100z長期レーンセッションが同じ0930z公刊resume証書から独立にgrindを再開し、
tier-2残り506軌道を8窓（275秒・attempted 99/91/75/65/55/50/50/21・ABORT 0）で
完走した結果、本item（1130z）と完全に一致した。1130zのresume証書・compact2が
正本であり、1100zの成果は第三者交叉検証として位置づける（0315z慣例。
1100zが採番しかけた新規K item草案は破棄）。

1. **run65-out.jsonl（70,541行）がbyte-identical**: sha256
   `0ab7505716524c5329ed4390b58b1591404d53d516e805b99f91b78091893a83` が
   REGENERABLE-sha256記載値と一致。506軌道の新規レコード（leaves・nodes含む
   全フィールド）が両実行で同一。
2. **compact表全行同一**: 公刊grindcompact2（36,740行）と「0930z compact
   36,234行 + 1100z delta 506行」のunionが36,740/36,740行で {i,c,m,l}
   完全一致（allIdentical true・valueDiffs 0）。集計一致
   （sumClosed 623,673,145・sumClosedMultSum 651,560,467・cyclic 0）。
3. **直接対正準スポット12/12**: 選択基準は本itemのcanon-spot65t2（e階層
   ストローク）と独立（tier-2 e最小10件 + LCG無作為2件）。direct
   runCasePruned の closed が正準 closedMultSum と厳密一致・cyclic一致。
4. **決定性スポット3/3 byte-identical**: 1100zは rep 275362/274136/273495
   （本itemは 101233/274355/992 で別rep）。独立再実行でrecord全フィールド一致。

検証キット: research/experiments/circle-65-canon-grind-tier2-xcheck-1100z-20261217/
（README・MANIFEST-sha256・scripts 2・output 7）。回帰ゲートも独立に再確認
（canon-validate66on65 1009/1009・sumClosedMultSum 10,994,600・census再生成
sha256一致・plan再生成71,571軌道一致・resume再構築 attempted=0）。
11×11空盤は UNKNOWN 不変。maxCircle(65)≤64 は open。
