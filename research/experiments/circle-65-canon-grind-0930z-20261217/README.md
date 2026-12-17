# circle-65-canon-grind-0930z-20261217 — m=65-on-65 canon grind tier-1 完走 + tier-2 部分進捗

K2571（D4部分集合正準列挙・circle-65-canon-enum-0830z-20261217 kit）の道具群を使い、
0830z セッションで喪失した m=65-on-65 grind の成果を再構築・拡張した。

- **tier-1 (e≤1e8・69,329軌道) 完走**: `sumClosedMultSum = 139,130,599`・`cyclic = 0`。
  0830z ログ記載の旧実績（69,329軌道・closedMultSum 139,130,599・cyclic 0）と完全一致。
- **tier-2 (1e8<e≤1e9・全1,212軌道) の先頭706軌道完了**（本セッション出版時点・resume可能）。
  frontier rep 275,361 (e=357,619,796)。残り506軌道。
- 環リセットで失われた 0830z のローカルgrind記録に代わり、**公刊可能なresume証書**
  （compact表 + doneRows + 再構築スクリプト）を確立した。以降のセッションは
  tier-1 を再計算せず resume できる。

## セッション内の検証

1. **エンジン再構築**: 公刊 `grind65_precompute.js` (blob e697ced8aa79fca4e6556707cf3ecf9b27f62aca)
   と `canon_section.js` (blob dbfad7a85ed45fc842130fd7b22ba4806c723a14) から
   `canon65.js` をビルド。sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
   が 0830z kit README 記載値と一致。
   （注意: 0830z README の「113,420 bytes」は誤りで、正しくは 113,635 bytes。sha256が権威。）
2. **回帰**: `canon-validate66on65` 1009/1009・sumClosedMultSum 10,994,600 厳密一致
   （`output/validate66on65.json`）。
3. **census 再生成**: `census65on65` 565,278行・sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
   が公刊 K2564 値と一致（16MB・kit外REGENERABLE）。
4. **plan 再生成**: `canon-plan65` 71,571軌道・sizeHist {1:14,2:52,4:1720,8:69785}・
   sumRepE 2,109,423,046,364,023 が公刊 K2565 値と一致（11MB・kit外REGENERABLE）。
5. **決定性スポット**: 3 rep 再実行で record 全フィールド一致（`output/determinism-spot.md`）。
6. **done集合のprefix性**: snapshot 70,035 record の rep 集合が plan 先頭 70,035 行の
   rep 集合と sort 後 `cmp` で完全一致（連続prefixであることの機械検証）。
7. **resume再構築テスト**: compact 4 part + `--donerows 69329` から `rebuild_done.js` で
   done ファイルを再構築し、`canon-run65 --emax 1e8` が attempted=0（全件skip）・
   totalClosed/totalClosedMultSum が tier-1 公刊値と完全一致することを確認
   （`output/rebuild-test.json`）。

## 実行コマンド（再現）

```sh
# ビルド（0830z kit 手順）
head -1421 grind65_precompute.js > canon65.js && cat canon_section.js >> canon65.js
node --check canon65.js

# 前段（census→plan・各170秒/数秒）
node canon65.js census65on65 --out census65on65-full.jsonl
node canon65.js canon-plan65 --census census65on65-full.jsonl --out plan65.jsonl

# resume（公刊snapshotから）
node scripts/rebuild_done.js --plan plan65.jsonl \
  --compact output/grindcompact-part-00,output/grindcompact-part-01,output/grindcompact-part-02,output/grindcompact-part-03 \
  --donerows 70035 --out run65-out.jsonl

# grind継続（budgetStop=true の間繰り返す）
node canon65.js canon-run65 --plan plan65.jsonl --out run65-out.jsonl \
  --emax 1000000000 --budget-ms 275000
```

## compact表の意味論

`output/grindcompact-part-00..03` は done 測のうち `closed>0` の軌道のみを
`{"i":rep,"c":closed,"m":closedMultSum,"l":leaves}` 形式で収録する（36,234行・1,336,566 bytes）。
compact 表に現れない done 内の軌道は `closed=closedMultSum=0`。
`cyclic` は全 done 軌道で 0（cyclic>0 が見つかった場合は即時に別記録が必要）。
compact の `l`（leaves）は closed>0 の軌道のみの合計であり、done 全体の
sumLeaves（27,759,720,883）とは一致しない（zero-closed 軌道の leaves は compact に無い）。
集計の権威は `output/run65-snapshot-summary.json`。

## 集計（出版時点）

| 範囲 | 軌道数 | sumClosed | sumClosedMultSum | sumCyclic |
|---|---|---|---|---|
| tier-1 (e≤1e8) | 69,329 | 134,555,728 | 139,130,599 | 0 |
| tier-2 部分先頭706 | 706 | 167,704,261 | 174,117,406 | 0 |
| 計 (doneRows=70,035) | 70,035 | 302,259,989 | 313,248,005 | 0 |

tier-2 残り 506 軌道、tier-3 (1e9<e≤1e12) 984 軌道、whale (e>1e12) 46 軌道は未処理。

## 開示

- 0830z セッションはローカルの run65-out.jsonl（69,329軌道分）を環境リセットで喪失した。
  本キットは (a) その再現（数値完全一致）(b) resume 証書の公刊 (c) tier-2 の前進、
  の3点を成果とする。tier-1 の再現に要した計算は 6窓（240-275秒/窓）約25分。
- バックグラウンドプロセス（nohup起動）は本実行環境では bash 呼び出しをまたいで
  生存しない（数分後にkillを確認・7 record で停止）。grind は foreground の
  240-275秒窓で回すのが確実。この環境事実は運用上重要。
- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。本キットは
  証明基盤の grind 進捗記録であり、勝敗の断定要素を含まない。verdicts 不消費。
