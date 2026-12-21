# circle-65-canon-slice-tier4x-1445z-20261217 — canon-slice65 第三レーン検証電池 + tier-4x帯(4e10<e<=1e11) grind

長期レーン 1445z セッション（実働 14:29Z〜・開始時刻は進捗から逆算した推定。
同一時間帯の並走 1430z/1500z/1530z と区別するため 1445z ラベル）。
m=65-on-65 canon grind（maxCircle(65)<=64 証明基盤）について、

1. 0830z実装の **canon-slice65（DP計数駆動適応スライス）の本格実働検証**（第三レーン。
   1430z rep1000 / 1500z rep1000+98822 に続き、h×k全層を網羅する7 repで実施）、
2. **tier-4x帯（4e10<e<=1e11・79軌道）の攻略開始**（単一275秒窓でも
   canon-run65既定maxNodesでも完了不能な帯域の初の閉鎖）、
3. 環境リセット（15:41Z・プロジェクト史上5回目）越えの全再構築と
   **cross-reset決定性の実証**（slice recordファイルがリセット前とbyte-identical）

を行った。

## 帯の分割（並走との衝突なし）

| レーン | 帯 | 状態 |
|---|---|---|
| 1200z | 2e9-5e9 (231軌道) | 進捗push済み |
| 1230z | 5e9-1e10 (125軌道) | 進捗push済み |
| **1445z（本キット）** | **4e10-1e11 (79軌道)** | **12/79完了・cyclic 0** |
| 1430z/1500z/1530z | whale e>1e12 (46軌道) | 進行中 |

1e10-4e10の208軌道は通常窓（canon-run65・maxnodes引き上げ）で処理可能なため
本セッションでは着手していない（将来の通常窓レーンに残す）。

## 検証電池（canon-slice65・全PASS）

- **V1 全フィールド一致 7/7**（`output/slice-val-7rep.json`）: 1230z進捗pushの
  band3-records（tier-3 hi・新鮮なground truth）から h∈{1,2,4,8}×k∈{2,3,4}
  全層7 rep（97554 h1k3 / 271597 h8k2 / 271598 h1k2 / 271602 h2k2 /
  271624 h4k2 / 488 h2k4 / 490 h1k4）を thresh=2e8 でスライス完走し、
  leaves/closed/closedMultSum/cyclic が公刊recordと完全一致
  （h=8でmultSum=8×closed・h=4で4×closed・h=2で2×closedの多重度も完全）。
- **V2 resume 10窓**（`output/slice-resume.json`）: rep 271598 を budget-ms 4000 の
  10中断窓+完了窓（計11窓）で完走、集計はrecordと完全一致（窓境界非依存）。
- **V3 決定性+cross-reset**（`output/slice-det.json`）: rep 271602 を別ファイルに
  2回実行してbyte-identical（sha256 c02cbf8f…）。**リセット前実行（15:0xZ）と
  リセット後再実行（15:5xZ）が同一sha256**（環境リセット越えの決定性実証）。
- **V4 変異 3/3 KILL**（`output/slice-mut.json`・`scripts/mut_battery.sh`）:
  (A) dpCount need off-by-one → root DP count検査発火
  (B) slice prefix bit反転 → 集計leaves=0（真値292,557,445）でrecord比較が検出
  (C) tailDom off-by-one → 未定義域エントリで即crash
- **V5 thresh非依存**（`output/slice-thresh.json`）: rep 271602 を thresh
  5e7/2e8/1e9 の3値で完走（385/192/138 slices）、集計完全同一。
- root DP count検査（c('')==plan e）は全rep・全スライス実行で自動発火
  （census K2564・plan K2565との接続の機械検証）。

## tier-4x帯 進捗（`output/tier4x-records.jsonl`・`output/tier4x-summary.json`）

12/79軌道完了・**全軌道 cyclic 0**・sumClosed=410,440,343・
sumClosedMultSum=616,394,331・sumLeaves=34,271,998,153・sumNodes=121,375,342,957。
byH: h1=4・h2=8 / byK: k2=11・k3=1。

- h=1軌道（270045/270049/270106/270113）は nodes 1.46e10〜1.52e10
  （約340-355秒・4.3e7 nodes/s実測）で、275秒窓でも canon-run65 既定
  maxNodes=2.5e9 の6倍でも単発完了不能。**canon-slice65の複数窓resumeで閉鎖**
  （1軌道=267 slices・thresh=1e9・窓2本）。
- h=2軌道は nodes 7.2e9〜8.0e9（約170-190秒）で1窓で閉鎖。
- 実測ノードレート約4.3e7/s（slice実行・h=1）。per-sliceオーバーヘッドは
  267 slices/約200秒で平均0.07秒以下（buildCaseTables・prefix再適用込み）で
  スライス化の純損失はほぼゼロ。
- record形式はcanon-run65のgrind recordと同一フィールド
  （rep/k/extras/h/e/prefix=""/leaves/closed/closedMultSum/cyclic/nodes/complete）
  にslices（スライス数）を追加。nodesはdone slice recordの総和。

## 再現手順

```sh
# エンジン（0830z kit手順・sha256 451556e1…）
head -1421 grind65_precompute.js > canon65.js && cat canon_section.js >> canon65.js
node --check canon65.js
# 前段（census 170秒・plan数秒）
node canon65.js census65on65 --out census65on65-full.jsonl   # sha256 8df102ba…
node canon65.js canon-plan65 --census census65on65-full.jsonl --out plan65.jsonl
# 検証電池
bash scripts/val_v1.sh          # V1（7 rep・約6分）
bash scripts/val_v2v3.sh        # V2+V3（約4分）
bash scripts/mut_battery.sh     # V4（約2分）
# V5: thresh掃引（val_v1.shのthreshを5e7/1e9に変えて再実行・集計同一で確認）
# tier-4x grind継続（plan上の4e10<e<=1e11の79 repをe昇順で）
./scripts/drive_rep.sh 96948 && node scripts/collect_rep.js 96948
```

band3-records.jsonl（V1のground truth）は1230z進捗push
（commit 48a3bd44/4c1dbd25・circle-65-canon-grind-tier3hi-1230z-20261217）から取得。

## 開示

- 15:41Zに実行環境リセットで/tmp作業域を喪失（プロジェクト史上5回目）。
  12軌道分のrecordは直前の進捗push 2（commit 0fe738b7・15:38Z）で出版済みだったため
  証拠の喪失なし。**「完成次第ただちにpush」教訓の再有効性を実証**。
  検証電池はリセット後に全再構築・再実行して全PASS（V3はリセット前後で
  byte-identical・cross-reset決定性として記録）。
- rep 96948のスライス途中レコードはリセットで喪失（未完了・recordなしなので
  証明状態への影響なし。再実行でやり直すだけ）。
- tier-4xの12軌道は本セッションの新規閉鎖（公刊resume証書のdone 70,787軌道と
  重複なし・plan上 e>2e9 帯のうち 4e10-1e11 の先頭12軌道）。
- slice-band.jsonl（本番スライスrecord・12軌道分 約3,200行）はkit外。
  resume証書としては tier4x-records.jsonl（完了軌道単位）で十分
  （未完了軌道はやり直し・最大損失約355秒）。sha256はREGENERABLE-sha256参照。
- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本キットは証明基盤の
  grind進捗記録であり、勝敗の断定要素を含まない。verdicts 不消費。
