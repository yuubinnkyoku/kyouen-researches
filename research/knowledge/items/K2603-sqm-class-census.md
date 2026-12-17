---
id: K2603
title: "平方M類センサス（全残差類・q0∈[1,200]・M≤2.5e9・オープン4|Q 7分母はM≤4e10）: sqMin(q0) 完全表・平等集合 {7,8,17,30,31,40,49,120}・オープン7分母への初認証上界（168≤337…200≤1816）・loophole 定量（164 gap 220・184 は平方M類ゼロ）・K2573 軸センサスの完全再現（3,608/140/21）"
kind: computation
status: computed
topics:
- first-appearance
- minM
- loophole
- census
- number-theory
- square-M
- axis-classes
aliases:
- square-M class census over ALL residue classes w0 in [0,q0)^2, q0 in [1,200], m<=50000 (M<=2.5e9), deep extension m<=200000 (M<=4e10) for the 7 open 4|Q targets; 447,632 primitive >=5 classes enumerated; sqMin(q0) = min ncut5 over square-M classes determined for 200 denominators
- equality set {7,8,17,30,31,40,49,120}: sqMin(q0)=first(q0) exactly, i.e. first is achieved within the square-M subfamily; 30/120 were known (published witnesses are square-M), 7,8,17,31,40,49 are NEW (m=65,65,325,1025,1769,2501; all size-5 axis classes, single D4 orbit)
- first certified UPPER BOUNDS for the 7 open 4|Q targets: first(168)<=337 (m=31705, M=1,005,207,025), first(176)<=353 (M=1,318,053,025), first(180)<=811, first(188)<=1223, first(192)<=917, first(196)<=1391, first(200)<=1816 (m=195857, w0=(185,32), first NON-axis winner observed); hence minM(168)<=1,005,207,025 and minM(176)<=1,318,053,025, both inside the 1945z slab (4e8,2e9], and NO square-M class in (4e8,1e9] for 168/176
- 25 denominators get their first published first(q0) upper bound (18 odd q0 in [101,199] plus the 7 open targets), e.g. first(113)<=259, first(119)<=247, first(127)<=259, first(161)<=327, first(167)<=343, first(199)<=403
- loophole quantification: 120 gap 0 (square-M optimal), 164 gap 220 (first=191 needs non-square M; best square-M is 411 at m=34465), 184 has NO square-M primitive >=5 class at all with M<=2.5e9; 21 denominators {87,95,128,134,136,138,140,146,148,150,152,156,162,166,172,174,178,184,186,190,194} have known first but zero square-M classes below 2.5e9
- K2573 full third-party cross-check: restricting this census to axis classes, q0 odd 3..99, m<=3162 reproduces the published strict_two_sqhunt.js census EXACTLY (3,608 classes, 140 failures, 21 roots, all root rows field-identical); 2i orbit mechanism confirmed (failure (q0,m,w0)->(q0,2m,2i*w0) preserves n=d+1; every failure chains to a unique odd-m root)
- sqMin>=first holds for every known-first q0 (zero violations); type-c mirror lemma proved (class point sets are x-symmetric); axis winners observed as 1 axis rep + 2 conjugate pairs with rep x-legs = q0*j
relations:
- type: extends
  target: K2573
  note: 平方M軸類センサスを全残差類・q0∈[1,200]へ拡張。軸・奇数域の制限で出版センサス（3,608類/140失敗/21ルート）を独立実装で完全再現
- type: related
  target: K2597
  note: 120 loophole の平方M最適性（gap 0）と 164 の gap 定量（220）。loophole 3 本の平方M側の完全な定量
- type: related
  target: K2599
  note: オープンターゲット 168/176 への初認証上界（minM(168)≤1,005,207,025・minM(176)≤1,318,053,025・(4e8,1e9] に平方M類ゼロ）。1945z スラブ走査の次ヒット候補
- type: related
  target: K2600
  note: 4|q0 センサス [20,164] 完了項目への補完: 残るオープン 7 分母 {168,176,180,188,192,196,200} の first 上界を供給
- type: related
  target: K2572
  note: strict-two off-by-one 反例構造の平方M全残差類での定量
- type: related
  target: K2575
  note: q0≡2 mod 4 帯 [102,198] の sqMin 比較データ（全 25 分母）
artifacts:
- path: research/experiments/sqm-class-census-2355z-20261217/README.md
  role: proof
  note: 主結果 7 件・type-c 鏡映補題・手法・検証電池・own-bug 4 件開示・エピステミック状態
- path: research/experiments/sqm-class-census-2355z-20261217/scripts/sqm_census.js
  role: verifier
  note: メインセンサス（ガウス因数分解 reps・r2 assert・出版 minWindow5・K2573 クロスチェック内蔵）
- path: research/experiments/sqm-class-census-2355z-20261217/scripts/verify_winners.py
  role: verifier
  note: 独立 Python オラクル（円直接掃引・brute C(k,5) span・x-scan reps・JS とコード共有ゼロ・failedChecks=0）
- path: research/experiments/sqm-class-census-2355z-20261217/scripts/dump_classes.js
  role: verifier
  note: 標本 (q0,m) 対の類表ダンプ（Python 検証器の入力）
- path: research/experiments/sqm-class-census-2355z-20261217/scripts/gen_pairs.py
  role: verifier
  note: 標本対生成（seed 20261217・決定的・勝利 153+ランダム 300+ゼロヒット 39,998）
- path: research/experiments/sqm-class-census-2355z-20261217/scripts/mutation_battery.sh
  role: verifier
  note: 変異電池 4 種（原始性フィルタ除去・span+1 オフバイワン・JS 負剰余・reps 半生成）4/4 KILL
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/census.json
  role: data
  note: 主出力（200 分母の勝利類全点列・K2573 クロスチェック・整合性検査・M 帯別ヒット数）
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/sqmin-table.json
  role: data
  note: 200 分母の sqMin/first/equality 表（認証 M 範囲付き）
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/analysis.json
  role: data
  note: 平等 8・上界 25・loophole 定量・軸勝者 j 構造・並走レーン接続
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/class-dump.jsonl.0.part
  role: data
  note: 標本 40,449 対の類表（3 分割 0/3・cat で復元・sha256 e5ff46dc…）
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/class-dump.jsonl.1.part
  role: data
  note: 3 分割 1/3
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/class-dump.jsonl.2.part
  role: data
  note: 3 分割 2/3
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/pairs.json
  role: data
  note: 標本対リスト（543,663B）
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/verify-output.txt
  role: verification
  note: 独立 Python 検証ログ（A1 707 勝利・A2 906 類・A3 ゼロヒット独立確認・B アンカー・C 21 ルート・failedChecks=0）
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/determinism.txt
  role: verification
  note: 2 回実行の census.json が elapsedMs 以外 byte-identical（sha256 一致）
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/mut-battery-output.txt
  role: verification
  note: 変異電池 4/4 KILL・無変異対照合格
- path: research/experiments/sqm-class-census-2355z-20261217/outputs/run-summary.txt
  role: data
  note: 本番実行サマリー（3 回目実行・内容は 1・2 回目と同一）
- path: research/experiments/sqm-class-census-2355z-20261217/MANIFEST-sha256
  role: manifest
  note: 全 18 ファイルの SHA-256 + 復元指示
scope: sqMin(q0) の各値は明示 M 篃囲（2.5e9・オープン 7 分母のみ 4e10）での完全有限列挙による確定値。first(q0) の下界は本項目では主張しない（上界のみ）。平等集合・loophole 定量・ゼロ平方M類の言明はすべて上記 M 範囲内。j 構造・D4 軌道は有限観察。type-c 鏡映補題は証明済み（3 行）。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: square_M_class_census_all_residue_classes_q0_1_200_m_le_50000_deep_200000_open_targets_447632_primitive_classes_sqMin_table_200_denominators_sqMin_ge_first_zero_violations_equality_set_7_8_17_30_31_40_49_120_six_new_first_certified_upper_bounds_168_337_176_353_180_811_188_1223_192_917_196_1391_200_1816_minM_168_le_1005207025_minM_176_le_1318053025_no_square_M_class_in_4e8_1e9_for_168_176_25_first_published_upper_bounds_18_odd_101_199_loophole_quantified_120_gap_0_164_gap_220_184_zero_square_M_classes_below_2p5e9_21_denominators_known_first_zero_square_M_K2573_cross_check_3608_classes_140_failures_21_roots_field_identical_independent_implementation_2i_orbit_failure_preservation_confirmed_anchors_q120_19729_pts_match_q30_901_pts_match_q3_205_root_match_independent_python_oracle_circle_direct_scan_brute_C_k_5_span_707_winners_906_sample_classes_1956_zerohit_classes_all_match_zerohit_independently_confirmed_q0_168_176_m_le_20000_determinism_two_runs_sha256_identical_mutation_battery_4_over_4_KILL_primfilter_offbyone_jsnegmod_halfreps
---

# 平方M類センサス — sqMin(q0) 表・平等集合・オープンターゲット上界（2355z）

## 主結果

1. **sqMin(q0) 完全表（200 分母）**: 平方M類（M=m²）の全残差類 w0 ∈ [0,q0)²
   を q0 ∈ [1,200]・m ≤ 50000（M ≤ 2.5e9）で完全列挙（447,632 原始 ≥5 類）。
   オープン 4|Q 7 分母 {168,176,180,188,192,196,200} は m ≤ 200000
   （M ≤ 4e10）まで延長。全既知 first に対し **sqMin ≥ first（違反ゼロ）**。
2. **平等集合 {7,8,17,30,31,40,49,120}**: first が平方M部分族だけで達成可能な
   分母。30・120 は既知、**7,8,17,31,40,49 が新規**（m=65,65,325,1025,1769,2501・
   すべて size-5 軸類・D4 軌道 1 本）。
3. **オープン 7 分母への初の認証済み first 上界**: 168≤337・176≤353・180≤811・
   188≤1223・192≤917・196≤1391・200≤1816（witness 付き・独立検証済み）。
   **minM(168) ≤ 1,005,207,025・minM(176) ≤ 1,318,053,025**（1945z スラブ
   (4e8,2e9] 内・(4e8,1e9] に平方M類ゼロ → スラブ走査の次ヒット候補）。
   q0=200 の勝者 w0=(185,32) は**非軸**（初観察）。
4. **25 分母への初の first 上界**（奇数 101..199 の 18 分母を含む）。
5. **loophole 定量**: 120 gap 0・164 gap 220（平方M最小 411 @ m=34465）・
   184 は M ≤ 2.5e9 で平方M類ゼロ。さらに 21 分母で「first 既知・
   M ≤ 2.5e9 に平方M類ゼロ」を認証。
6. **K2573 完全再現**: 軸類・奇数 q0∈[3,99]・m≤3162 制限で出版センサスと
   3,608 類・140 失敗・21 ルート完全一致（独立実装）。2i 軌道機構
   （(q0,m,w0)→(q0,2m,2i·w0) が n=d+1 を保存・全失敗は奇数 m ルートへ帰着）
   を全失敗について確認。

## 検証

アンカー 3 種（q120: 出版 witness 点列+shift(0,−164) 集合一致・q30: 出版
q30-s60 config+shift(0,−30) 一致・q3: K2573 ルート表一致）・K2573 クロスチェック
完全一致・独立 Python オラクル（円直接掃引+brute span・JS とコード共有ゼロ）:
707 勝利類全検証・標本 906 類全一致・ゼロヒット（168/176・M≤4e8）独立確認・
21 ルート再導出・failedChecks=0。決定性（2 回実行 sha256 一致）・変異電池
4/4 KILL（原始性フィルタ除去・span+1・JS 負剰余・reps 半生成）。

## エピステミック状態

sqMin 値は明示 M 範囲の完全有限列挫による確定。first 下界は主張外。
type-c 鏡映補題（w0=(0,b) 類の点集合は x 鏡映対称）は証明済み。j 構造・
D4 軌道は有限観察。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）。
