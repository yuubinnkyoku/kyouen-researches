# circle-65-canon-grind-tier3low-1215z-20261217 — m=65-on-65 canon grind tier-3 low (1e9<e≤2e9) 完走

1130z セッション（K2578: tier-2 完走 + resume証書更新）のresume手順から再開し、
tier-3 低域（1e9<e≤2e9・246軌道）を10窓（275秒/窓・foreground・約45分）で処理、
**tier-3 low 全246軌道を完走**した。

- **tier-3 low (1e9<e≤2e9・246軌道) 完走**: sumClosed=386,683,887・
  sumClosedMultSum=400,762,310・**cyclic=0**（全軌道で閉鎖集合に円循環なし）。
  全246軌道が closed>0（zero-closed軌道はtier-3 lowにも存在しない。
  tier-1のみ33,801軌道のzero-closedが存在）。
  byK: k2=138・k3=79・k4=29 / byH: h1=228・h2=16・h4=1・h8=1。
- **done 70,787/71,571軌道**（tier-1 69,329 + tier-2 1,212 + tier-3 low 246）。
  snapshot合計 sumClosed=1,010,357,032・sumClosedMultSum=1,052,322,777・cyclic=0。
  done集合がplan先頭70,787行の連続prefixであることをsort+cmpで機械検証
  （`output/prefix-check-t3.json`）。
- **resume証書の更新**: compact表を36,986行（closed>0全行）に拡張し
  `grindcompact3-part-00..03` として出版。1130z compact2（36,740行）を置換。
  donerows=70,787 での再構築→`canon-run65 --emax 2e9` が attempted=0・
  集計完全一致を再検証（`output/rebuild-test-t3.json`）。
- **tier-4+ 構造表**: 残784軌道のe分布は 2e9-5e9: 231 / 5e9-1e10: 125 /
  1e10-1e11: 287 / 1e11-1e12: 95 / whale>1e12: 46・sumE=2,108,532,110,700,560・
  最大軌道 rep 269329 (e=1.0298e15)。1130zのtier-3+表（1,030軌道・
  sumE 2,108,888,113,053,920）からtier-3 low分（246軌道・
  sumE 356,002,353,360）を除いた残と一致。
  次のfrontierは rep 98118 (k3, h2, e=2,091,459,040)。

## セッション内の検証

1. **エンジン再構築**: 公刊 `grind65_precompute.js` + `canon_section.js` から
   `canon65.js` をビルド。sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
   が 0830z/0930z/1130z 記載値と一致。
2. **census/plan 再生成**: census65on65 565,278行・sha256 `8df102ba...` がK2564公刊値
   と一致（約170秒）。canon-plan65 71,571軌道・sumRepE 2,109,423,046,364,023 が
   K2565公刊値と一致。
3. **resume再構築**: 1130z compact2 4 part + donerows=70,541 から done 70,541行を
   再構築し、`canon-run65 --emax 1e9` が attempted=0・tier-1+tier-2公刊値
   （sumClosed=623,673,145・sumClosedMultSum=651,560,467）と完全一致することを
   確認してから tier-3 low を開始（1130z resume証書の再実働検証）。
4. **tier-3 low完走の機械検証**: 完走後の `canon-run65 --emax 2e9` が attempted=0・
   budgetStop=false（範囲内に未処理軌道なし）。
5. **canon-spot65t3（新規・12ケース）**: tier-3 low をe階層4分割
   （1e9-1.25e9/1.25e9-1.5e9/1.5e9-1.75e9/1.75e9-2e9 各3件）で
   (a) grind記録とのリプレイ完全一致12/12（leaves・nodes含む全フィールド。
   tier-3 lowは全記録が本セッションで新規実行のためleaves/nodes完全）
   (b) 直接 runCasePruned との一致（closed==closedMultSum・cyclic一致）3/3
   （e≤1.25e9の3件）。
6. **決定性スポット**: tier-3 low 小・中・最大3 rep（1000/98300/272591）×2回実行が
   byte-identical・格納recordとも完全一致（`output/det65t3.json`）。
7. **prefix性**: done 70,787 record の rep 集合が plan 先頭 70,787 行の rep 集合と
   sort後 cmp で完全一致（`output/prefix-check-t3.json`）。

## 実行コマンド（再現）

```sh
# ビルド（0830z kit 手順）
head -1421 grind65_precompute.js > canon65.js && cat canon_section.js >> canon65.js
node --check canon65.js   # sha256 451556e1... を確認

# 前段（census→plan・各170秒/数秒）
node canon65.js census65on65 --out census65on65-full.jsonl
node canon65.js canon-plan65 --census census65on65-full.jsonl --out plan65.jsonl

# resume（本キットの公刊snapshotから）
node scripts/rebuild_done.js --plan plan65.jsonl \
  --compact output/grindcompact3-part-00,output/grindcompact3-part-01,output/grindcompact3-part-02,output/grindcompact3-part-03 \
  --donerows 70787 --out run65-out.jsonl

# grind継続（tier-3 mid band 2e9-5e9・231軌道。budgetStop=true の間繰り返す）
node canon65.js canon-run65 --plan plan65.jsonl --out run65-out.jsonl \
  --emax 5000000000 --budget-ms 275000
```

## compact表の意味論（1130z と同一・拡張）

`output/grindcompact3-part-00..03` は done 70,787 軌道のうち `closed>0` の軌道のみを
`{"i":rep,"c":closed,"m":closedMultSum,"l":leaves}` 形式で収録する（36,986行・4 part）。
compact に現れない done 内軌道は `closed=closedMultSum=0`（tier-1 の zero-closed 軌道
33,801件のみ。tier-2・tier-3 low は全軌道 closed>0）。`cyclic` は全 done 軌道で 0。
**既知の情報欠損**: tier-1 zero-closed 軌道のレコードは `leaves=0`（真値非復元）・
tier-1 全体と tier-2 のうち0930z実行分706軌道は `nodes=0`（compact に nodes なし）。
tier-2 の1130z実行分506軌道と **tier-3 low 全246軌道は真の leaves・nodes を持つ**
（tier-3 low: sumLeaves=33,902,015,291・sumNodes=114,131,338,230）。
leaves/nodes は性能指標であり証明値（closed/closedMultSum/cyclic）には影響しない。
集計の権威は `output/run65-snapshot-summary-t3low.json`。

## 集計（出版時点）

| 範囲 | 軌道数 | sumClosed | sumClosedMultSum | sumCyclic |
|---|---|---|---|---|
| tier-1 (e≤1e8) | 69,329 | 134,555,728 | 139,130,599 | 0 |
| tier-2 (1e8<e≤1e9) | 1,212 | 489,117,417 | 512,429,868 | 0 |
| tier-3 low (1e9<e≤2e9) | 246 | 386,683,887 | 400,762,310 | 0 |
| 計 (doneRows=70,787) | 70,787 | 1,010,357,032 | 1,052,322,777 | 0 |

tier-4+（e>2e9）784軌道（うち whale 46軌道）は未処理。
次のfrontierは rep 98118 (e=2,091,459,040)。

## 開示

- 本セッション（1215z長期レーン）は 1130z resume証書（compact2+donerows=70,541）を
  消費した2回目の実働例。tier-1/tier-2 再計算なし（再構築done 70,541行は
  `--emax 1e9` で attempted=0 を確認）。
- tier-3 low 246軌道は10窓275秒（約45分）で完了。窓の試行順に
  37/31/30/30/31/30/26/23/20/16軌道（e昇順でコスト増大・最終窓は
  budgetStop=falseで範囲完了）。うち1窓はbash 300秒上限で中断されたが
  （完了2軌道分は出力に反映済み）、resume機構で次窓から正しく継続した
  （中断を含む試行は10回・実行完了窓9回+中断1回）。
- grind は foreground の275秒窓で実行（バックグラウンドプロセスは本環境で
  生存しないという 0930z/1130z の環境事実を踏襲）。
- spot電池の計測: e=1.04e9でcanon 4.4s/direct 3.7s・e=1.99e9でcanon 15.3s。
  直接runCasePrunedは正準runCaseCanonよりこの帯域ではむしろ数%速い
  （正準化の価値はD4軌道圧縮による計算量1/8であって単発速度ではない）。
- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。本キットは
  証明基盤の grind 進捗記録であり、勝敗の断定要素を含まない。verdicts 不消費。
