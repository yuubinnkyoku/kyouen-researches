---
id: K2582
title: "canon-slice65（DP計数駆動適応スライス）の第三レーン本格実働検証と tier-4x帯（4e10<e<=1e11・79軌道）攻略開始: h×k全層7 repで公刊recordと全フィールド完全一致（leaves/closed/closedMultSum/cyclic・多重度h=8で8×closed含む）・resume 10中断窓完走・決定性byte-identicalは環境リセット越えでも再現（sha256 c02cbf8f…）・変異3/3 KILL（root DP count検査・prefix bit反転集計0・tailDom crash）・thresh 3値非依存。tier-4x帯12/79軌道閉鎖・全軌道cyclic 0・h=1軌道（nodes 1.5e10・単窓完了不能）を複数窓resumeで初閉鎖"
kind: computation
status: computed
topics:
- symmetry-reduction
- curve-size-census
- implementation
- verification
aliases:
- canon-slice65 third-lane validation: 7 strata reps (97554 h1k3 / 271597 h8k2 / 271598 h1k2 / 271602 h2k2 / 271624 h4k2 / 488 h2k4 / 490 h1k4, thresh=2e8) aggregate EXACTLY matches the fresh 1230z band3-records ground truth on all four fields (leaves/closed/closedMultSum/cyclic); multiplicity bookkeeping through slices is exact (h=8: multSum=8x closed, h=4: 4x, h=2: 2x)
- multi-window resume: rep 271598 ground in 10 interrupted 4s-budget windows + 1 completion window; aggregate identical to the published record (window-boundary independent)
- determinism: rep 271602 slice-record file byte-identical across 2 fresh runs AND across an environment reset (sha256 c02cbf8f... reproduced pre- and post-reset) — cross-reset determinism demonstrated for the slice machinery
- mutation battery 3/3 KILL: (A) dpCount need off-by-one -> root DP count check fires (root DP count 0 != plan e); (B) slice prefix bit-reversal -> aggregate leaves=0 vs true 292,557,445 (detected by record comparison); (C) tailDom off-by-one -> undefined domain entry crash
- thresh independence: rep 271602 at thresh 5e7/2e8/1e9 (385/192/138 slices) gives identical aggregates
- tier-4x band (4e10<e<=1e11, 79 orbits) production: 12 orbits closed, all cyclic 0; sumClosed=410,440,343 / sumClosedMultSum=616,394,331 / sumLeaves=34,271,998,153 / sumNodes=121,375,342,957; byH h1=4 h2=8, byK k2=11 k3=1
- h=1 orbits (270045/270049/270106/270113, nodes 1.46e10-1.52e10 ~ 340-355s at 4.3e7 nodes/s) are beyond any single 275s window and 6x beyond the canon-run65 default maxNodes 2.5e9: closed via canon-slice65 multi-window resume (267 slices at thresh=1e9, 2 windows each) — first orbits closed that plain canon-run65 windows cannot reach
- measured node rate ~4.3e7/s in slice mode (h=1); per-slice overhead below 0.07s average (267 slices in ~200s incl. buildCaseTables + prefix re-application): slicing has near-zero pure loss
relations:
- type: extends
  target: K2571
  note: 0830z実装canon-slice65の本格実働検証（K2571は設計とsplit不変式の機械検証までで実働7 rep検証は未実施だった）と高域帯への初適用
- type: extends
  target: K2581
  note: K2581残作業の先決事項「高域はcanon-slice65または構造的改善が先決」を実行。tier-4+構造表のうち4e10-1e11帯（79軌道）を攻略開始
- type: related
  target: K2565
  note: D4軌道圧縮71,571軌道のうち、単窓完了不能域（4e10<e<=1e11）の閉鎖手段を確立。whale帯（46軌道）は並走1430z/1500z/1530zがcanon-slice65で攻略中
- type: related
  target: K2564
  note: 全スライス実行でroot DP count検査 c('')==plan e が自動発火しcensus/K2564・plan/K2565との接続を機械検証
artifacts:
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/README.md
  role: documentation
  note: 帯分割（並走1200z/1230z/1430z/1500z/1530zと衝突なし）・検証電池V1-V5・進捗・再現手順・開示（環境リセット越え再構築）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/output/slice-val-7rep.json
  role: data
  note: V1層別電池7ケース（公刊band3-recordとの全フィールド比較・allMatch true）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/output/slice-resume.json
  role: data
  note: V2 resume 10中断窓+完了窓（allMatch true）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/output/slice-det.json
  role: data
  note: V3決定性（byteIdentical true・crossResetIdentical true・sha256 c02cbf8f…）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/output/slice-mut.json
  role: data
  note: V4変異電池3ケース（allKilled true）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/output/slice-thresh.json
  role: data
  note: V5 thresh掃引3値（allIdentical true）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/output/tier4x-records.jsonl
  role: data
  note: tier-4x帯完了軌道12件のgrind形式record（slice集計値・nodesはdone slice record総和・slices付き）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/output/tier4x-summary.json
  role: data
  note: 12軌道の集計（sumClosed/sumClosedMultSum/sumCyclic 0/byH/byK）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/scripts/drive_rep.sh
  role: implementation
  note: 1軌道を複数窓でresume駆動する本番ドライバ（270s壁・budget 200s・thresh 1e9）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/scripts/collect_rep.js
  role: implementation
  note: 完了軌道のgrind record生成（slice done recordからの集計）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/scripts/val_v1.sh
  role: implementation
  note: V1層別検証電池（7 rep・公刊record比較）
- path: research/experiments/circle-65-canon-slice-tier4x-20261217/scripts/val_v2v3.sh
  role: implementation
  note: V2 resume電池+V3決定性電池（cross-reset sha256比較込み）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/scripts/mut_battery.sh
  role: implementation
  note: V4変異電池（3単行変異の構築とKILL観察）
- path: research/experiments/circle-65-canon-slice-tier4x-1445z-20261217/REGENERABLE-sha256
  role: data
  note: census/plan/スライスrecord各ファイルのsha256（kit外・決定性で再生成可能）
scope: 標準65×65整数格子盤のm=65-on-65 direction-pinned閉包ワークロード（D4軌道代表71,571軌道）のうち4e10<e<=1e11の79軌道（tier-4x帯）とcanon-slice65検証。12/79軌道決着・残67軌道と1e10-4e10の208軌道・1e11-1e12の95軌道・whale46軌道は未着手。maxCircle(65)<=64 は open、11×11空盤は UNKNOWN 不変
evidence: seven_stratum_exact_aggregate_match_against_fresh_published_records_multi_window_resume_completion_cross_reset_byte_identical_determinism_three_mutation_kills_and_thresh_independence_with_production_records
---

# canon-slice65 第三レーン検証と tier-4x帯攻略開始

## 主結果

0830zセッション（K2571）が実装したcanon-slice65（DP計数駆動適応スライス）は、
設計とsplit不変式の機械検証までで本格実働検証が未実施だった。1430z（rep 1000）・
1500z（rep 1000+98822）に続く第三レーンとして、h×k全層を網羅する7 repでの
検証電池を完走し、並行してtier-4x帯（4e10<e<=1e11・79軌道）の攻略を開始した。

1. **V1（全フィールド一致7/7）**: 1230z進捗push直後のband3-records（tier-3 hi・
   全フィールド付きの新鮮なground truth）から7 repを選びスライス完走。
   leaves/closed/closedMultSum/cyclicが公刊recordと完全一致。多重度は
   h=8でmultSum=8×closed・h=4で4×closed・h=2で2×closedと、スライス越えの
   |H|/|stab|計上も完全。
2. **V2（resume）**: budget 4秒の10中断窓+完了窓で1軌道を完走。集計はrecord
   と完全一致（窓境界非依存・done/split recordのresume機構の実働検証）。
3. **V3（決定性+cross-reset）**: 同一repのスライスrecordファイルが2回実行で
   byte-identical。さらに**環境リセット（15:41Z・プロジェクト史上5回目）を挟んで
   同一sha256（c02cbf8f…）が再現**した。
4. **V4（変異3/3 KILL）**: dpCount need off-by-oneはroot DP count検査が即発火
   （census/K2564との接続が機械検証として機能）。slice prefix bit反転は集計
   leaves=0でrecord比較が検出。tailDom off-by-oneは未定義域で即crash。
5. **V5（thresh非依存）**: thresh 5e7/2e8/1e9で385/192/138 slices・集計完全同一。
6. **tier-4x帯12/79軌道閉鎖・全軌道cyclic 0**: h=1軌道はnodes 1.46e10〜1.52e10
   （約340-355秒）で275秒窓でもcanon-run65既定maxNodes 2.5e9の6倍でも単発
   完了不能。canon-slice65の複数窓resumeで閉鎖した（1軌道267 slices・窓2本）。
   **単窓完了不能域の軌道を閉じた初の事例**で、1e11-1e12帯・whale帯への
   道が開けた。

## 帯の分割と並走

1200z=2e9-5e9 / 1230z=5e9-1e10 / 1430z+1500z+1530z=whale（e>1e12）/
本セッション=4e10-1e11。1e10-4e10の208軌道は通常窓で処理可能なため
本セッションでは着手していない。

## 性能

- 実測ノードレート約4.3e7/s（slice実行・h=1）。
- per-sliceオーバーヘッド: 267 slices/約200秒で平均0.07秒以下
  （buildCaseTables・prefix再適用込み）。スライス化の純損失はほぼゼロ。
- tier-4x帯の全79軌道の推定コストは約9.6時間/1コア（h別nodes/e比
  0.31/0.16/0.08/0.04で推定）。

## 開示

- 15:41Zの環境リセットで/tmp作業域を喪失。12軌道分のrecordは直前の進捗push
  （commit 0fe738b7）で出版済みで証拠喪失なし。検証電池はリセット後に全再構築・
  再実行して全PASS（V3はcross-reset決定性として昇格）。
- rep 96948のスライス途中レコードはリセットで喪失（未完了・証明状態への影響なし）。
- 本番スライスrecord（slice-band.jsonl）はkit外。resume証書は完了軌道単位の
  tier4x-records.jsonlで十分（未完了軌道のやり直し損失は最大約355秒）。

## 残作業

- tier-4x残67軌道（推定約8.5時間/1コア）。drive_rep.sh+collect_rep.jsで
  e昇順に継続。
- 1e10-4e10の208軌道は通常窓レーン（canon-run65 --maxnodes引き上げ）。
- 1e11-1e12の95軌道はcanon-slice65で（本電池で確立した手法の直接適用）。
- whale 46軌道は並走1430z/1500z/1530zが攻略中。
- **11×11空盤はUNKNOWN不変**。maxCircle(65)<=64はopen。verdicts不消費。
