---
id: K2600
title: "first(160)=251・minM(160)=513,931,301（両側全称確定・非 loophole・M\*(160)=minM）で 4|q0 センサス [20,164] 完全完了（37 点）+ 倍加対 (80,160) の像遮断機構（K2598 第 10 ペア: 8 勝者類の 16 像すべて原始・2+3 分裂・すべて 5 点未満・first(2k)>first(k) 11/11）+ 2e9 スラブ走査の確立（corn 589MB 延長・visitedF=141,337,578）+ 4|q0 完全センサス growth fit β=0.7328・R²=0.8101 + 4|q0 センサス [20,176] 40 点拡張 growth fit β=0.7439・R²=0.8282（0120z アドエンダム）"
kind: proposition
status: proved
topics:
- first-appearance
- minM
- loophole
- doubling
- growth-fit
- number-theory
- census-completion
aliases:
- first(160)=251 determined both-sides by the established two-step method extended with a (4e8,2e9] slab scan (FIRSTHIT scan [1,4e8] with nPrimGe5=0, then corn cache extension to 2e9 and slab scan finding minM=513,931,301 with witness span 250; one-run chunked enumeration at s=250 with minSpan5=250, explicit bracket s=249 NO_CONFIG, boundary-exact)
- minM(160)=513,931,301=13*17^2*29*53*89 (all prime factors 1 mod 4, odd, FIRSTHIT family); non-loophole with ncut5min(minM)=251=first, so the first witness M equals minM and M*(160)=513,931,301 (no smaller M has any primitive >=5 class)
- 4|q0 census [20,164] is now COMPLETE (37 points): the last two gaps 116 (K2597 addendum, 150) and 160 (this item, 251) are filled; the complete-census growth fit is beta=0.7328, R2=0.8101 (heuristic, not a theorem), slightly tighter than the 35-point provisional fit
- doubling pair (80,160) extends K2598's image-blocking mechanism to the 10th pair: all 8 winner classes of first(80)=147 at M=37,922,053 have both (1+i)-image residues primitive mod 160, point counts split 2+3 by (x-y) parity, all 16 images below 5 points; first(160)>first(80) holds (dichotomy 11/11, k=60..80), ratio 251/147=1.707 near the low end of the 9-pair range [1.54,3.85]
- 4|q0 census extended to [20,176] (40 points, COMPLETE: 168/176 by K2604, 172 by K2599; loopholes only at 120 and 164): the 40-point complete-census fit is beta=0.7439, R2=0.8282 (0120z addendum, growth_fit_update3.py, deterministic; the [20,164] 37-point subset exactly reproduces the published beta=0.7328, R2=0.8101); first(168)=279 is the new family maximum and a strong upward outlier (164:191, 172:220, 176:230), short-range [160,176] fit collapses to R2=0.0014 (in-family oscillation dominates)
- the (4e8,2e9] slab scan is established for 4|Q members with minM>4e8: segmented corn cache append (38,442,053 new primes, 589,315,920 bytes total), slab visitedF=141,337,578 (target-independent DFS anchor for parallel slab scans), no gap against the [1,4e8] scan (mlo=400000001 continuous with mhi=400000000, both parities covered)
relations:
- type: extends
  target: K2597
  note: 4|Q 帯 first 表の最後の未確定メンバー 160 を確定しセンサス [20,164] を完了。116 は K2597 アドエンダム（1950z）で埋まり済み
- type: extends
  target: K2575
  note: first 表の 4|Q 帯拡張の完了。4|Q 帯 [20,164] は 37 全メンバー確定（loophole は 120・164 の 2 本のみ）
- type: related
  target: K2598
  note: 像遮断機構（k≡0 mod 4 の 2+3 分裂）の第 10 ペア (80,160) 拡張。16/16 像原始・すべて 5 点未満・first(2k)>first(k) は 11/11 に強化
- type: depends_on
  target: K2560
  note: minM の F 所属（FIRSTHIT + スケーリング補題）と 1 回確定補題（D4 対称化）は K2588/K2589/K2597/K2599 と同一の依存構造
- type: extends
  target: K2561
  note: M\* 表の q0>64 側追加データ: M\*(160)=513,931,301（witness=minM による大域最小性確定）
- type: related
  target: K2599
  note: 168/176 と同型の minM>4e8 メンバー（160 も [1,4e8] で nPrimGe5=0）を 2e9 スラブ走査で解決。visitedF=141,337,578 は並走 1945z レーンの 7 ターゲットスラブ走査の相互アンカー
- type: related
  target: K2588
  note: 156 で確立したスラブ走査手法（(4e8,5.18e8]）の 2e9 帯への拡張。corn_build_seg.js（1945z）の append モードを初めて本番使用し [5,4e8] 再構築が出版値と完全一致
- type: related
  target: K2604
  note: 168/176 の first 確定（+172 は K2599）で 4|q0 センサスは [20,176] 40 点まで拡張・完全。40 点 growth fit は 0120z kit で決定的再現
artifacts:
- path: research/experiments/first-4q-160-2037z-20261217/README.md
  role: proof
  note: 主結果 3 件・手法（2e9 スラブ）・検証電池・own-bug 開示・エピステミック状態
- path: research/experiments/first-4q-160-2037z-20261217/scripts/scan4q.js
  role: verifier
  note: FIRSTHIT 族走査（出版 script と byte-identical・sha256 88a2d108）
- path: research/experiments/first-4q-160-2037z-20261217/scripts/config_enum_chunk.js
  role: verifier
  note: チャンク構成列挙（byte-identical・sha256 f230c4a9）
- path: research/experiments/first-4q-160-2037z-20261217/scripts/merge_chunks.js
  role: verifier
  note: チャンク merge（byte-identical・sha256 8ec56628）
- path: research/experiments/first-4q-160-2037z-20261217/scripts/corn_build_seg.js
  role: verifier
  note: セグメント化 corn キャッシュビルダ（1945z kit と同一・[5,1e7] で scan4q.js 内蔵ビルドと sha256 一致を再検証）
- path: research/experiments/first-4q-160-2037z-20261217/scripts/verify_configs.py
  role: verifier
  note: 独立 Python config 再検証（出版と byte-identical・sha256 9eb610b1・16 config 全 OK）
- path: research/experiments/first-4q-160-2037z-20261217/scripts/loophole_check.py
  role: verifier
  note: 独立 Python 類解析（byte-identical・sha256 a47e0d8a・ncut5min=251=first → 非 loophole）
- path: research/experiments/first-4q-160-2037z-20261217/scripts/analyze_doubling_80_160.py
  role: verifier
  note: (80,160) 倍加像解析（analyze_doubling2.py の第 10 ペア版・16 像 2+3 分裂の全レコード）
- path: research/experiments/first-4q-160-2037z-20261217/scripts/growth_fit_update2.py
  role: verifier
  note: 37 点完全センサス growth fit（決定的再現・ヒューリスティック）
- path: research/experiments/first-4q-160-2037z-20261217/outputs/scan-6t-4e8.json
  role: data
  note: 6 ターゲット FIRSTHIT 走査 [1,4e8]（visitedF=29,390,799 出版アンカー一致・アンカー 78/82/112/164 全一致・160 は nPrimGe5=0・80 は minM=37,922,053/best=147）
- path: research/experiments/first-4q-160-2037z-20261217/outputs/scan-160-slab-4e8-2e9.json
  role: data
  note: スラブ走査 (4e8,2e9]（visitedF=141,337,578・minM=513,931,301・best ncut5=251・witness subset 付き）
- path: research/experiments/first-4q-160-2037z-20261217/outputs/merged-main-q160-s250.json
  role: data
  note: 主構成列挙 s=250（16 config・minSpan5=250・witness g=(-11390,19601)・CONFIG_FOUND）
- path: research/experiments/first-4q-160-2037z-20261217/outputs/merged-bracket-q160-s249.json
  role: data
  note: 括弧 s=249（NO_CONFIG・minSpan5OverCircles=250・境界ちょうど）
- path: research/experiments/first-4q-160-2037z-20261217/outputs/verify-q160.json
  role: verification
  note: 独立 Python config 再検証（主 16 config 全 OK・括弧は verdict 一致）
- path: research/experiments/first-4q-160-2037z-20261217/outputs/loophole-160.json
  role: verification
  note: minM 16 類の独立類解析（ncut5min=251・非 loophole）
- path: research/experiments/first-4q-160-2037z-20261217/outputs/anchor-q112-xcheck.json
  role: verification
  note: 列挙アンカー q112 s=141（出版 1830z アンカーと configs 配列まで完全一致）
- path: research/experiments/first-4q-160-2037z-20261217/outputs/doubling-80-160.json
  role: data
  note: (80,160) 倍加像の全レコード（8 勝者類・16 像・2+3 分裂・5 点未満）
- path: research/experiments/first-4q-160-2037z-20261217/outputs/growth-fit-update2.json
  role: data
  note: 37 点完全センサス growth fit（β=0.7328・R²=0.8101）
- path: research/experiments/minm-168-176-slab-0120z-20261218/outputs/growth-fit-update3.json
  role: data
  note: 40 点拡張センサス [20,176] growth fit（β=0.7439・R²=0.8282・0120z アドエンダム・[20,164] 部分集合は本項の 37 点フィットを厳密再現）
- path: research/experiments/first-4q-160-2037z-20261217/outputs/mut-m2-merged.json
  role: verification
  note: 変異 m2（span+1）KILL（configs 16→0・NO_CONFIG）
- path: research/experiments/first-4q-160-2037z-20261217/MANIFEST-sha256
  role: manifest
  note: 全 29 ファイルの SHA-256
scope: first(160)=251 は有限完全列挙（M 上界なし・1 回確定補題 + 明示括弧 s=249 NO_CONFIG + 独立 Python 再検証 + 出版アンカー q112 全配列一致 + 決定性 + 変異 2/2 KILL）で両側全称確定。minM(160)=513,931,301 は F 網羅走査 [1,2e9]（2 段・隙間なし・K2560+スケーリング補題）で確定。M\*(160)=513,931,301 は witness=minM から確定（それ未満の M は原始≥5類ゼロ）。loophole 判定（非）は独立類解析で確定。倍加 (80,160) の 2+3 分裂は有限観察（K2598 と同一機構の第 10 ペア）。growth fit はヒューリスティック。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: first_160_251_both_sides_finite_complete_enumeration_one_run_determination_lemma_explicit_bracket_s249_no_config_boundary_exact_minM_160_513931301_slab_scan_4e8_to_2e9_no_gap_nPrimGe5_zero_below_4e8_non_loophole_ncut5min_251_equals_first_witness_M_equals_minM_Mstar_160_determined_4q0_census_20_164_complete_37_points_growth_fit_beta_07328_R2_08101_doubling_pair_80_160_10th_pair_16_images_all_primitive_2_plus_3_split_all_below_5_points_dichotomy_11_over_11_scan_anchors_78_82_112_164_published_values_exact_visitedF_29390799_anchor_match_enumeration_anchor_q112_s141_configs_array_identical_to_published_1830z_independent_python_reverification_16_configs_all_ok_loophole_independent_class_analysis_determinism_chunk_rerun_byte_identical_mutations_2_over_2_KILL_m2_configs_16_to_0_m3_circles_4_to_93_corn_rebuild_entry_count_byte_size_published_match_no_prior_claims_first_160_minM_160_search_verified_4q0_census_20_176_40_points_growth_fit_beta_07439_R2_08282_0120z_addendum
---

# first(160)=251・minM(160)=513,931,301・4|q0 センサス完了（2037z）

## 主結果

1. **first(160)=251**（両側全称確定・括弧 s=249 NO_CONFIG・境界ちょうど）。
   **minM(160)=513,931,301**=13·17²·29·53·89（非 loophole・witness M=minM・
   ncut5min=first・M\*(160)=minM）。witness g=(-11390,19601)・span 250。
2. **4|q0 センサス [20,164] 完全完了（37 点）**: 116（1950z）と 160（本項）
   で埋まり、4|Q 族の first は [20,164] 全メンバーで確定
   （loophole は 120・164 の 2 本のみ）。完全センサス growth fit:
   β=0.7328・R²=0.8101（ヒューリスティック）。
3. **倍加対 (80,160)（K2598 第 10 ペア）**: first(80)=147 の勝者 M=
   37,922,053 の 8 勝者類の像は 16 候補すべて原始・2+3 分裂・
   すべて 5 点未満。first(160)>first(80)（二分法 11/11）。
   比率 1.707 は 9 ペア幅 [1.54,3.85] の下端近く。
4. **2e9 スラブ走査の確立**: 160 は [1,4e8] で nPrimGe5=0（168/176 と
   同型・K2599）→ corn 2e9 延長（append 38,442,053 素数・589MB）→
   スラブ走査 (4e8,2e9] で minM を確定。visitedF=141,337,578 は
   並走 1945z レーンのスラブ走査の相互アンカー。

## 検証

走査アンカー 4+1 種（78/82/112/164 出版値完全一致・80 は出版
first-table の witnessM 一致）・列挙アンカー q112 s=141（出版 1830z
アンカーと configs 配列まで完全一致）・独立 Python 16 config 全 OK・
loophole 独立類解析・決定性 byte-identical・変異 2/2 KILL
（m2: configs 16→0・m3: 円 4→93）・uvFails=0・dupConflicts=0・
coverageOK=true。own-bug 1 件（verify_configs.py 転写の 1 文字落ちを
sha256 比較で即検出・出版前修正・開示済み）。

## アドエンダム（0120z・40 点拡張）

- first(168)=279（K2604）・first(172)=220（K2599）・first(176)=230（K2604）
  が埋まり、**4|q0 センサスは [20,176] の 40 全メンバーで完全**
  （loophole は 120・164 の 2 本のみ・不変）。
- 40 点完全センサス growth fit: **β=0.7439・R²=0.8282**（37 点
  β=0.7328・R²=0.8101 から微増・ヒューリスティック）。[20,164] の
  37 点部分集合は本項の出版値を厳密再現（決定的スクリプット
  growth_fit_update3.py・0120z kit）。
- first(168)=279 は族の新最大で [20,164] フィットに対する強い上向き
  外れ値（164:191・172:220・176:230）。短距離 [160,176]（5 点）は
  R²=0.0014 で族内振動が支配。

## エピステミック状態

first(160)・minM(160)・M\*(160)・loophole 判定（非）は確定。倍加機構の
(80,160) 拡張と growth fit は有限観察・ヒューリスティック。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。
