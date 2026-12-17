---
id: K2599
title: "4|Q 帯の独自拡張と交叉検証: first(172)=220・minM(172)=369,072,125（両側全称確定・非 loophole）+ q0=168・176 は minM>4e8（走査域 [1,4e8] に原始≥5類ゼロ・first は open）+ 1845z 出版（K2597）の 9 本 120..152 を独立実行系から全フィールド検証（first・minM・witness g/M・nPoints・span・subset 点列・loophole 判定が 9/9 完全一致・120 witness は原点座標まで同一の x 対称平方 M 配置）+ 偶数源倍加像 2·witnessM(k) の原始≥5類ゼロ 0/8 は K2598 機構のターゲット側交叉データ + 4|q0 witness 奇数監査 26/26→36/36 + 偶数側倍加二分法 first(2k)>first(k) の 4|Q 拡張 10/10（k=60..86 偶数）"
kind: proposition
status: proved
topics:
- first-appearance
- minM
- loophole
- class-invariant
- doubling
- cross-validation
- number-theory
aliases:
- first(172)=220 determined both-sides by the established two-step method (FIRSTHIT scan B=4e8 over 12 targets, visitedF=29,390,799 identical to the published scans; one-run chunked enumeration at the witness span s=219 with explicit bracket s=218 NO_CONFIG, boundary-exact); minM(172)=369,072,125=5^3*17*29*53*113 (non-loophole, minM=witnessM, ncut5min=first); scan best ncut5 equals enumeration first (third independent confirmation of the method's internal cross-check)
- q0=168 and 176 have NO primitive >=5 class in [1,4e8] (nPrimGe5=0), so minM>4e8 and their first values remain open — first members of the 4|Q band requiring a slab scan beyond 4e8
- independent cross-validation of the 1845z publication (K2597): both sessions ran the same two-step method independently (separate scans, separate chunked enumerations, separate merges) and arrived at literally identical records for all nine targets 120..152 — first, minM, witness g, witness M, nPoints, span, subset point sets (same origin coordinates, e.g. the 120 witness [[0,0],[127,60],[-127,60],[146,240],[-146,240]] is x-symmetric in both), and the loophole determination (120 loophole gap 6, others non-loophole)
- doubling-image observation repositioned as target-side cross-data for K2598: for k=60,64,66,68,70,72,74,76 the doubled witness 2*witnessM(k) has ZERO primitive >=5 classes at Q=2k (0/8), consistent with the K2598 source-side mechanism (k≡0 mod 4 image splits 2+3, k≡2 mod 4 image all non-primitive v2=2)
- 4|q0 odd-witness audit extended 26/26 -> 36/36 (all ten new witnesses odd, all prime factors 1 mod 4; 172: 5^3*17*29*53*113)
- even-side doubling dichotomy first(2k)>first(k) holds 10/10 in the 4|Q band (k=60..86 even; the 120..152 firsts cross-validated against K2597, 172 newly determined here)
relations:
- type: extends
  target: K2589
  note: 同一コード（scripts byte-identical・sha256 照合）・同一手法で 4|Q 帯の残る open を確定。本項の独自確定分は 172（168・176 は minM>4e8 で open）
- type: related
  target: K2597
  note: 並走 1845z セッションが 120..152 の 9 本を先に出版。本項は同じ 9 本を独立実行系から全フィールド検証した交叉検証記録（9/9 完全一致・xcheck-1845z.json）。9 本の first/minM/witness の学術的優先権は K2597 に帰属
- type: related
  target: K2598
  note: 倍加像遮断機構（ソース側証明）のターゲット側交叉データ: 2·witnessM(k) の Q=2k における原始≥5類ゼロ 0/8
- type: extends
  target: K2575
  note: first 表の 4|Q 帯拡張。4|Q 帯は 92（K2577）・104・108・112（K2589）・156・164（K2588）+ 120..152（K2597・本項交叉検証済み）+ 172（本項）で 120..172 が確定済み（168・176 は minM>4e8 で open）
- type: related
  target: K2595
  note: 倍加計量双対（奇数源）の偶数源側対照データ。4|Q 帯の first witness はすべて奇数 M で倍加血統不在（0/8）は偶数側二分法の機構候補として K2598 に接続
- type: depends_on
  target: K2560
  note: minM の F 所属（FIRSTHIT + スケーリング補題）と 1 回確定補題（D4 対称化）は K2588/K2589/K2597 と同一の依存構造
artifacts:
- path: research/experiments/first-4q-120-172-1830z-20261217/README.md
  role: proof
  note: 並走位置づけ・172 主結果・168/176 minM>4e8・交叉検証表・手法・検証電池・構造的観察 5 件・エピステミック状態
- path: research/experiments/first-4q-120-172-1830z-20261217/scripts/scan4q.js
  role: verifier
  note: FIRSTHIT 族走査（1530z kit と byte-identical・sha256 88a2d108）
- path: research/experiments/first-4q-120-172-1830z-20261217/scripts/config_enum_chunk.js
  role: verifier
  note: チャンク構成列挙（byte-identical・sha256 f230c4a9）
- path: research/experiments/first-4q-120-172-1830z-20261217/scripts/merge_chunks.js
  role: verifier
  note: チャンク merge（byte-identical・sha256 8ec56628）
- path: research/experiments/first-4q-120-172-1830z-20261217/scripts/run_enum.sh
  role: verifier
  note: 幅 12 チャンク分割 + merge の再現スクリプト（chunks/ は REGENERABLE）
- path: research/experiments/first-4q-120-172-1830z-20261217/scripts/verify_4q.py
  role: verifier
  note: 独立 Python 類解析（V1 分母正好・V2 Fraction on-circle・V3 類 ncut5・V5 スパン・V6 minM loophole 判定・V7 witness 奇数 1mod4 監査）allPass 10/10
- path: research/experiments/first-4q-120-172-1830z-20261217/outputs/scan-12t.json
  role: data
  note: 12 ターゲット FIRSTHIT 走査（B=4e8・visitedF=29,390,799・548.6s・168/176 は nPrimGe5=0）
- path: research/experiments/first-4q-120-172-1830z-20261217/outputs/results-10t.json
  role: data
  note: 10 ターゲットの first・minM・witness g/M・subset・括弧の完全レコード
- path: research/experiments/first-4q-120-172-1830z-20261217/outputs/xcheck-1845z.json
  role: verification
  note: K2597 の 9 本との全フィールド交叉検証記録（9/9 一致）
- path: research/experiments/first-4q-120-172-1830z-20261217/outputs/verify-4q.json
  role: verification
  note: 独立類解析 10/10 allPass（loophole 判定つき）
- path: research/experiments/first-4q-120-172-1830z-20261217/outputs/doubling-image-check.json
  role: data
  note: 偶数源倍加像の原始≥5類不在 0/8 の全レコード（K2598 ターゲット側交叉データ）
- path: research/experiments/first-4q-120-172-1830z-20261217/MANIFEST-sha256
  role: manifest
  note: 全 34 ファイルの SHA-256
scope: first(172)=220 は有限完全列挙（M 上界なし・1 回確定補題 + 明示括弧 + 独立 Python 再検証 + 出版アンカー q112）で両側全称確定。168/176 の minM>4e8 は [1,4e8] F 網羅走査による有限全称主張（minM 値自体は open）。minM(172) は F 網羅走査（K2560 + スケーリング補題）で確定。交叉検証 9/9 は 2 独立実行系の一致記録で K2597 主張の追加検証（優先権は K2597）。loophole 判定（172 非・120 は K2597 と同一の gap 6）は独立類解析で確定。構造的観察（倍加像 0/8・偶数側二分法 10/10・witness 奇数 36/36・キャリア希薄性）は有限観察。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: first_172_220_both_sides_finite_complete_enumeration_one_run_determination_lemma_explicit_bracket_s218_no_config_boundary_exact_minM_172_369072125_non_loophole_168_176_minM_gt_4e8_nPrimGe5_zero_open_slab_scan_prerequisite_independent_cross_validation_K2597_nine_targets_9_over_9_all_fields_identical_first_minM_witness_g_M_nPoints_span_subset_same_origin_coordinates_120_loophole_gap6_square_witness_axis_center_identical_independent_python_reverification_10_10_allpass_anchor_q112_published_value_reproduced_scan_best_ncut5_equals_enumeration_first_10_10_determinism_chunks_byte_identical_visitedF_identical_29390799_doubling_image_zero_primitive_classes_0_over_8_K2598_target_side_cross_data_even_side_dichotomy_10_over_10_odd_witness_audit_26_to_36_mutations_inherited_from_K2588_same_code_objects_no_prior_claims_first_172_minM_168_176_unpublished_search_verified
---

# first(172)=220 + 168/176 minM>4e8 + K2597 9 本の独立交叉検証（1830z）

## 並走の位置づけ

本セッション（1830z）の実行中に並走 1845z 高速レーンが 120..152 の
9 本を出版した（K2597・K2598）。両セッションは同一手法を独立に実行
（別々の走査・列挙・merge）。本項は 0315z/1200z 慣例に従い
「独立交叉検証 + 独自成果」を主張する。9 本の優先権は K2597。

## 主結果

1. **first(172)=220**（両側全称確定・s=218 NO_CONFIG 括弧・境界ちょうど）。
   **minM(172)=369,072,125**=5³·17·29·53・113（非 loophole・
   minM=witnessM・ncut5min=first）。
2. **168・176 は minM>4e8**（[1,4e8] に原始≥5類ゼロ・nPrimGe5=0）。
   4|Q 帯で初めて minM が走査域を超えるメンバー。first は open
   （スラブ走査が sizing の前提）。
3. **K2597 の 9 本を全フィールド交叉検証（9/9 一致）**: first・minM・
   witness g/M・nPoints・span・subset 点列（原点座標まで同一）・
   loophole 判定。120 witness（M=19729²・g=(0,19729)・x 対称 5 点）は
   両 kit で文字通り同一。
4. **倍加像 0/8**（2·witnessM(k) の Q=2k で原始≥5類ゼロ・k=60..76 偶数）
   は K2598 ソース側機構のターゲット側交叉データ。
5. **4|q0 witness 奇数監査 26/26 → 36/36**・**偶数側倍加二分法
   first(2k)>first(k) 10/10**（k=60..86 偶数・4|Q 帯）。

## 4|Q 帯の集計

確定 16 本（92・104・108・112・120..152・156・164・172）うち
loophole 2 本（120・164）。168・176 は open（minM>4e8）。
180 以降は未着手。

## 検証

括弧 10 組（境界ちょうど）・出版アンカー q0=112 再現・独立 Python
類解析 10/10 allPass・走査 best ncut5 と列挙 first の 10/10 一致・
K2597 kit との全フィールド照合 9/9・決定性（チャンク再実行
byte-identical・visitedF は出版走査と完全同一）・変異電池は K2588 kit
と同一コードオブジェクトで 3/3 KILL 済み（sha256 照合）。

## エピステミック状態

first(172) は両側全称確定。168/176 の minM>4e8 は有限全称主張
（minM 値は open）。交叉検証 9/9 は一致記録（K2597 の追加検証）。
minM(172) は F 網羅走査で確定。loophole 判定は独立類解析で確定。
構造的観察 4・5 は有限観察。11×11 空盤は UNKNOWN 不変・verdicts
不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）・
PC 到達不可（scheduled task）。
