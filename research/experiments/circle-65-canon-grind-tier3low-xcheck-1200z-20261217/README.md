# circle-65-canon-grind-tier3low-xcheck-1200z-20261217 — tier-3 low 完走の第三者交叉検証（並走1215z K2581）

1200z長期レーンセッションによる m=65-on-65 canon grind tier-3 low（1e9<e≤2e9・246軌道）
の第三者交叉検証キット。本セッションは1130z公刊resume証書（compact2 + donerows=70,541）
から独立にgrindを開始し（12:02Z）、tier-3 lowを12:47Zに完走した後、**13:03Zの環境
リセットでローカル全状態を喪失**。出版前の最新main再取得で並走1215zセッションが
同一のtier-3 low完走をK2581・kit circle-65-canon-grind-tier3low-1215z-20261217として
出版済み（13:12Z・HEAD 09fb6a63）と判明したため、0315z/1100z慣例に従い本セッションの
成果は**第三者交叉検証**として位置づける（新規K item草案は破棄・採番取り消し）。

## 交叉検証の結果（すべて一致）

1. **run65-out.jsonl byte-identical**: 本セッションの再実行ファイル（70,787行・
   再構築70,541行 + tier-3 low 246軌道の新規record）のsha256
   `7a261ffa972c300630485e0e928a3abd122884013414114272c871b0d211665b` が
   1215z kit REGENERABLE-sha256記載値と完全一致。246軌道の新規レコード
   （leaves・nodes含む全フィールド）が両実行で同一。
2. **compact3表全行同一**: 公刊grindcompact3-part-00..03（36,986行）と本セッション
   recordの {i,c,m,l} が36,986/36,986行で完全一致（valueDiffs 0・missing 0・
   extraClosedNotInPub 0・`output/xcheck-compact3.json`）。
3. **集計三方一致**: tier-3 low 246軌道 sumClosed=386,683,887・
   sumClosedMultSum=400,762,310・cyclic=0・sumLeaves=33,902,015,291・
   sumNodes=114,131,338,230・byK{2:138,3:79,4:29}・byH{1:228,2:16,4:1,8:1}・
   zeroClosed=0 が (a)リセット前第一実行（12:47Z・集計は喪失前に記録）
   (b)リセット後再実行（13:40Z・全再構築から） (c)K2581公刊値 の3者で完全一致
   （`output/aggregate-compare.json`）。snapshot合計 sumClosed=1,010,357,032・
   sumClosedMultSum=1,052,322,777・cyclic 0・done 70,787/71,571軌道。
4. **独立選択スポット10/10**: 本セッションのcanon-spot65t3xは1215zの
   canon-spot65t3（e階層ストローク12ケース）と**選択基準が独立**
   （band両端 + h>1軌道 strata + k4両端 + LCG無作為4件）。grind記録との
   リプレイがleaves・nodes含む全フィールドで10/10一致・直接runCasePrunedとの
   一致（closed==closedMultSum・cyclic一致）5/5（e≤1.3e9）
   （`output/spot65t3x.json`・allPass true）。
5. **決定性スポット3/3 byte-identical**: 本セッションは rep 1000/98822/272591
   （bandFirst・h8軌道・bandLast。1215zは 1000/98300/272591 と別選択）×2回で
   record全フィールド一致（`output/det65t3x.json`・allIdentical true）。

## 環境リセット越えの再現性（本キットの固有価値）

13:03Zの実行環境リセットで `/home/user/work` 全喪失（第一実行の生record・
2e9-5e9バンド先頭39軌道分の未記録進捗・エンジン・ログ）。公刊blobのみから
再構築（grind65_precompute.js 00b602e5… + canon_section.js 44dbb5fa… →
canon65.js 451556e1…一致・census 8df102ba…一致170秒・plan 08ae539a…一致）し、
resume証書から**独立に再実行**した結果、第一実行と公刊値の全集合計が一致。
2つの実行は窓境界も異なる（第一実行 33/27/27/26/27/32軌道… vs 再実行
38/32/32/31/30/27/23/21/12軌道）ため、**窓分割に依存しない決定的再現性**が
実証された（0435zのbyte-identical再構築と同型の事実・集計レベル）。

## セッション内の回帰・resume検証

1. 回帰ゲート: canon-validate66on65 1009/1009・sumClosedMultSum 10,994,600・
   allMatch true（`output/validate66on65.json`）。
2. resume冪等性: compact2 + donerows=70,541 → `--emax 1e9` attempted=0
   （第一実行時）。公刊compact3 + donerows=70,787 → 再構築70,787行 →
   `--emax 2e9` attempted=0・budgetStop=false・集計完全一致
   （`output/rebuild-test-t3x.json`・1215z resume証書の第三者実働検証）。
3. prefix性: done 70,787 recordのrep集合 == plan先頭70,787行のrep集合
   （sort+cmp完全一致）。

## 開示

- 本セッション（1200z）は1215z正本と完全一致したため、K2581への追記セクション
  ＋本キット＋session logのみを出版する（AGENTS.md: 既存K番号は変更しない）。
- リセットで喪失した2e9-5e9バンド先頭39軌道分は集計を記録する前に失われた
  ため証拠価値なし（再実行対象・損失として記録）。
- grindはforegroundの窓実行（第一実行275秒窓×10+α・再実行280秒窓×9）。
  maxNodesは1e10に引き上げて実行（tier-3 lowの最大軌道 e=1.99e9 は
  nodes≈4e9で完了・ABORT 0。デフォルト2.5e9では上位軌道がABORTする可能性が
  あるための処置で、完了recordの証明値には影響しない）。
- 11×11空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。本キットは証明基盤の
  grind進捗の交叉検証記録であり、勝敗の断定要素を含まない。verdicts 不消費。

## 再現手順

```sh
# エンジン（0830z kit手順）
head -1421 grind65_precompute.js > canon65.js && cat canon_section.js >> canon65.js
node --check canon65.js   # sha256 451556e1...
# 前段
node canon65.js census65on65 --out census65on65-full.jsonl   # 8df102ba... (約170秒)
node canon65.js canon-plan65 --census census65on65-full.jsonl --out plan65.jsonl  # 08ae539a...
# resume（1215z kitの公刊snapshotから）
node rebuild_done.js --plan plan65.jsonl \
  --compact grindcompact3-part-00,grindcompact3-part-01,grindcompact3-part-02,grindcompact3-part-03 \
  --donerows 70787 --out run65-out.jsonl
# → --emax 2000000000 で attempted=0 を確認後、次バンドへ:
node canon65.js canon-run65 --plan plan65.jsonl --out run65-out.jsonl \
  --emax 5000000000 --budget-ms 275000 --maxnodes 10000000000
# 交叉検証電池（本キット）
cp canon65.js canon65x.js && cat scripts/xcheck_section.js >> canon65x.js
node canon65x.js canon-spot65t3x --plan plan65.jsonl --run run65-out.jsonl --direct-emax 1300000000
node canon65x.js canon-det65t3x --plan plan65.jsonl
```
