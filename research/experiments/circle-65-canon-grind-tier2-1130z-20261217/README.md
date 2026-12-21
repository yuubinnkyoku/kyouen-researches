# circle-65-canon-grind-tier2-1130z-20261217 — m=65-on-65 canon grind tier-2 (1e8<e≤1e9) 完走

0930z セッション（K2574: tier-1 完走 + tier-2 先頭706/1,212軌道 + resume証書）の
resume手順から再開し、tier-2 残り506軌道を8窓（275秒/窓・約37分）で処理、
**tier-2 全1,212軌道を完走**した。

- **tier-2 (1e8<e≤1e9・1,212軌道) 完走**: sumClosed=489,117,417・
  sumClosedMultSum=512,429,868・**cyclic=0**（全軌道で閉鎖集合に円循環なし）。
  全1,212軌道が closed>0（tier-2 に zero-closed 軌道は存在しない）。
  byK: k2=680・k3=329・k4=203 / byH: h1=1114・h2=93・h4=4・h8=1。
- **done 70,541/71,571軌道**（tier-1 69,329 + tier-2 1,212）。snapshot合計
  sumClosed=623,673,145・sumClosedMultSum=651,560,467・cyclic=0。
  done集合がplan先頭70,541行の連続prefixであることをsort+cmpで機械検証
  （`output/prefix-check.json`）。
- **resume証書の更新**: compact表を36,740行（closed>0全行）に拡張し
  `grindcompact2-part-00..03` として出版。0930z compact（36,234行）を置換。
  donerows=70,541 での再構築→`canon-run65 --emax 1e9` が attempted=0・
  集計完全一致を再検証（`output/rebuild-test.json`）。
- **tier-3+ 構造表**（本セッションの計測）: 残1,030軌道のe分布は
  1e9-2e9: 246 / 2e9-5e9: 231 / 5e9-1e10: 125 / 1e10-1e11: 287 / 1e11-1e12: 95 /
  whale>1e12: 46・sumE=2,108,888,113,053,920・最大軌道 rep 269329 (e=1.0298e15)。
  0930z READMEの「tier-3 984軌道・whale 46軌道」と一致（984=246+231+125+287+95）。

## セッション内の検証

1. **エンジン再構築**: 公刊 `grind65_precompute.js` (blob e697ced8...) +
   `canon_section.js` (blob dbfad7a8...) から `canon65.js` をビルド。
   sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
   が 0830z/0930z 記載値と一致。
2. **census/plan 再生成**: census65on65 565,278行・sha256 `8df102ba...` がK2564公刊値
   と一致（170秒）。canon-plan65 71,571軌道・sumRepE 2,109,423,046,364,023 が
   K2565公刊値と一致。
3. **resume再構築**: 0930z compact 4 part + donerows=70,035 から done 70,035行を
   再構築し、`canon-run65 --emax 1e8` が attempted=0・tier-1公刊値
   （sumClosed=134,555,728・sumClosedMultSum=139,130,599）と完全一致することを
   確認してから tier-2 を継続（0930z resume証書の再実働検証）。
4. **tier-2完走の機械検証**: 完走後の `canon-run65 --emax 1e9` が attempted=0・
   budgetStop=false（範囲内に未処理軌道なし）。
5. **canon-spot65t2（新規・12ケース）**: tier-2 をe階層4分割
   （1e8-2e8/2e8-5e8/5e8-8e8/8e8-1e9 各3件+tier-2最大 rep 992）で
   (a) grind記録とのリプレイ完全一致12/12 (b) 直接 runCasePruned との一致
   （closed==closedMultSum・cyclic一致）3/3（e≤2e8の3件）。
   0930z compact由来レコードの leaves 欠損ケース（closed=0∧leaves=0）は
   本電池では現れず、全12ケースで leaves 含む全フィールド一致。
6. **決定性スポット**: tier-2 小中最大3 rep（101233/274355/992）×2回実行が
   byte-identical・格納recordとも完全一致（`output/determinism-spot-tier2.json`）。
7. **prefix性**: done 70,541 record の rep 集合が plan 先頭 70,541 行の rep 集合と
   sort後 cmp で完全一致。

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
  --compact output/grindcompact2-part-00,output/grindcompact2-part-01,output/grindcompact2-part-02,output/grindcompact2-part-03 \
  --donerows 70541 --out run65-out.jsonl

# grind継続（tier-3 低域。budgetStop=true の間繰り返す）
node canon65.js canon-run65 --plan plan65.jsonl --out run65-out.jsonl \
  --emax 2000000000 --budget-ms 275000
```

## compact表の意味論（0930z と同一・拡張）

`output/grindcompact2-part-00..03` は done 70,541 軌道のうち `closed>0` の軌道のみを
`{"i":rep,"c":closed,"m":closedMultSum,"l":leaves}` 形式で収録する（36,740行・4 part）。
compact に現れない done 内軌道は `closed=closedMultSum=0`（tier-1 の zero-closed 軌道
33,801件。tier-2 は全軌道 closed>0）。`cyclic` は全 done 軌道で 0。
**既知の情報欠損**: 0930z compact から再構築した tier-1 zero-closed 軌道のレコードは
`leaves=0`（真値はcompactに収録されていない）・`nodes=0`。tier-2 のうち0930z実行分
706軌道も `nodes=0`（compact に nodes なし）。本セッションで新規実行した506軌道は
真の nodes を持ち、その合計は 93,947,082,983。
leaves/nodes は性能指標であり証明値（closed/closedMultSum/cyclic）には影響しない。
集計の権威は `output/run65-snapshot-summary.json`。

## 集計（出版時点）

| 範囲 | 軌道数 | sumClosed | sumClosedMultSum | sumCyclic |
|---|---|---|---|---|
| tier-1 (e≤1e8) | 69,329 | 134,555,728 | 139,130,599 | 0 |
| tier-2 (1e8<e≤1e9) | 1,212 | 489,117,417 | 512,429,868 | 0 |
| 計 (doneRows=70,541) | 70,541 | 623,673,145 | 651,560,467 | 0 |

tier-3+ 1,030軌道（うち whale 46軌道）は未処理。次のfrontierは rep 1000 (e=1,042,012,900)。

## 開示

- 本セッション（1130z長期レーン）は 0930z resume証書を最初に消費した実働例。
  tier-1 再計算なし（再構築done 70,035行は `--emax 1e8` で attempted=0 を確認）。
  tier-2 残506軌道は8窓275秒（約37分）で完了。0930zログの見積り（約55分・12窓）より
  早かった（e昇順処理のため残り軌道の平均コストが見積りを下回った）。
- grind は foreground の275秒窓で実行（バックグラウンドプロセスは本環境で
  生存しないという 0930z の環境事実を再確認・踏襲）。
- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。本キットは
  証明基盤の grind 進捗記録であり、勝敗の断定要素を含まない。verdicts 不消費。
