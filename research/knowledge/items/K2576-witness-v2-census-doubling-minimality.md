---
id: K2576
title: "witness v₂ 完全センサス（q0=1..99 + 偶数帯 Q=102..198・128 witness 行）+ minM 新規計算（runA 19 分母 + runB 12 偶数）+ 倍加最小性 minM(2k)=2·minM(k)（2||q0≤98 の minM 機械確定 21 分母中 20 で成立・唯一の例外 q0=30: minM(30)=811801=901² < 2·minM(15)=1143818）+ loophole 域外拡張: q0=78・82 が新 loophole（minM(78)=16492010=2·minM(39) < witness 18632450=2·9316225・minM(82)=7577410=2·minM(41) < witness 8238050=2·M*(41)）・66/74/94 は非 loophole 新規確定（94 は loophole 源 47 の minM 像が M*(47) 像に勝つ）・FIRSTHIT 128/128・ncut5min==first 128/128・4|q0 の 26 行は軸対称 7 行/非対称 19 行に完全二分・平方 witness は偶数分母 3/3 軸対称サイズ 5・v₂=1 の 49 行は全類対角対称（奇隅角中心）28 行/非対称 19 行/混合 2 行に三分"
kind: proposition
status: proved
topics:
- first-appearance
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
aliases:
- v2 census COMPLETE (q0=1..99 all denominators + even band Q=102..198 published winners, 128 witness rows, outputs/outC-census-part1+2.json): odd q0 -> witness M odd in 52/52 rows (50/50 denominators, consistent with corrected TWO/K2570/K2572); 4|q0 -> odd in 26/26 rows (24 denominators, q0=36 and 52 have two recorded witnesses); 2||q0 -> v2=1 in 49/50 rows, the single exception q0=30 (M=811801=901^2 odd, axis-symmetric, square — the genuine exception established at s=60 in K2575). This completes the 1015z v2 audit (which had 76/100 recorded) by computing witnesses/minM for the remaining 24 denominators. FIRSTHIT family (all prime factors of the odd part 1 mod 4): 128/128. For every witness M: min over ALL primitive >=5 classes of M of ncut5 == first(q0): 128/128 (K2575 V3 completeness probe extended). Correct empirical law: 3-way split (odd->0, 4|->0, 2||->1) + q0=30 exception; the general form "v2(denominator)=v2(witness)" is FALSE (K2575 addendum + erratum)
- minM newly machine-determined (outputs/outA-minM.json, outB-doubling.json): runA 19 denominators (3,4,5,6,7,8,10,11,12,13,14,16,17,18,19,22,26,34,62) + runB 12 even targets (30,38,42,46,50,54,58,66,74,78,82,94), all with ncut5(minM)==first (independent confirmation of K2561 "non-loophole => M*=minM"); odd-side minM direct verification 11/11 (23,27,29,31,33,35,37,39,45,47,49). Anchors vs K2561 published: 8/8 (1->5, 2->10, 9->27625, 11->27625, 15->571909, 21->929305, 25->1623449, 46->772850). Scans are exact (M=a^2+b^2 ascending, admissible = primitive class of size>=5), windowed for memory
- doubling minimality minM(2k)=2*minM(k) (k odd): among the 21 machine-determined minM for 2||q0<=98 {2,6,10,14,18,22,26,30,34,38,42,46,50,54,58,62,66,74,78,82,94} it holds EXACTLY in 20 (e.g. 6:650=2*325, 46:772850=2*386425, 78:16492010=2*8246005, 82:7577410=2*3788705, 94:11568050=2*5784025); the single exception is q0=30: minM(30)=811801 < 2*minM(15)=1143818 (an odd axis-symmetric SQUARE class beats every doubled class; same family as K2567/K2572 square classes). Status: conjecture with 20/21 support; general form unproven
- loophole extension beyond K2561's q0<=64 census: NEW loopholes q0=78 (minM=16492010=2*minM(39) does NOT achieve first(78)=94; winner 18632450=2*9316225 is the doubling image of a NON-OPTIMAL admissible class of source denominator 39 — the doubling image of the OPTIMAL class minM(39)=8246005 fails) and q0=82 (minM=7577410=2*minM(41) does NOT achieve first(82)=66; winner 8238050=2*M*(41)=2*4119025 is the doubling image of the loophole-optimal class of source 41 — loophole INHERITED through doubling). Non-loopholes newly established: 66 (4333810), 74 (4802330), 94 (11568050) with minM==witness. Notable: 94's source 47 is a loophole (M*(47)=7193425) yet 94's winner is the image of minM(47)=5784025, NOT the image of M*(47)=14386850 — the optimal-class image loses. Complete 2||q0<=98 classification (21/25 machine-determined): non-loophole witness==2*minM(k): 17 {2,6,10,14,18,22,26,34,38,42,50,54,58,62,66,74,94}; loophole: {46 (known, M*=791282>772850), 78, 82}; minM-level exception (non-loophole, witness != 2*minM(k)): {30}; PENDING 4 denominators {70,86,90,98} whose recorded witnesses equal 2*minM(k) (10277962, 8192210, 31195034, 12510002) but whose minM(q0) is not yet walked (90 needs CAP 31.2e6)
- symmetry type cross-tab (outputs/outC-census-part1+2.json achieverClasses, type conditions V:2w0x=0, H:2w0y=0, D:w0x=w0y, A:w0x+w0y=0 mod q0 on the center class; odd-q0 types coincide with K2569 c/d/b/a; even q0 admits half-integer axes, e.g. q0=4 M=325 center classes (2,1),(2,3) on x=1/2): (a) v2=0 & 4|q0, 26 rows: COMPLETE DICHOTOMY — 7 rows with ALL achiever classes axis-symmetric size 6 {4:325, 16:69745, 20:433381, 36:2586025, 84:58003465} plus square-M size-5 {8:4225=65^2, 40:3129361=1769^2}; 19 rows fully asymmetric size 5 non-square {12,24,28,32,36:2111525,44,48,52:6834085+7865645,56,60,64,68,72,76,80,88,92,96}. "odd M witness => axis-symmetric" is FALSE (19 counterexamples). (b) square-M witness => axis-symmetric size-5 holds 3/3 at even denominators {8,30,40}; odd-denominator square witnesses {7,17,31,49}. (c) v2=1, 49 rows: TRICHOTOMY — 28 rows with ALL achiever classes diagonal-symmetric (D centers (t,t), A centers (t,q0-t) mod q0, t odd, the 4 centers forming the odd-corner quadruple {(t,t),(t,-t),(-t,t),(-t,-t)}, sizes 5-6) {6,14,18,34,38,46,50,62,70,78,82,86,94,98,102,106,110,122,130,134,142,146,150,154,170,178,190,194} — ALL THREE loopholes {46,78,82} are in this family (78: t in {29,49}, 82: t in {1,81}, 46: t in {15,31}); 19 rows with zero A/D classes {10,26,42,54,58,66,74,90,114,118,126,138,158,162,166,174,182,186,198}; 2 mixed rows: q0=2 (all 4 types, center class (1,1) -> center (1/2,1/2), M=10) and q0=22 (8 asymmetric + 4 A/D classes)
- ADDENDUM (1030z second half, scripts/runF_completion.py, outputs/outF-completion-small.json + outF-completion-band.json): the 4 pending 2||q0 denominators {70,86,90,98} are ALL non-loopholes with minM == witness == 2*minM(k) and ncut5(minM)==first machine-verified (walk 64.9 s) — the 2||q0<=98 classification is now COMPLETE 25/25: non-loophole witness==2*minM(k) 21, loophole {46,78,82}, minM-level exception {30}; doubling minimality now 24/25 (exception 30 only). Even-band loophole determination for the 7 Q with winM <= 4.3e7 (walk 165.5 s): THREE NEW LOOPHOLES Q=102, 106, 122 (rate 3/7 vs 3/25 below 100) and 4 non-loopholes {110,114,118,134} (minM==winM==2*minM(k), image achieves first). Structure of all three: doubling minimality HOLDS (minM(Q)=2*minM(k)) but the doubling image class FAILS first(Q) and the winner is the image of a larger source class: 102 = 2*51 non-loophole source, winner 34198250 = 2*17099125 where 17099125 fails first(51)=146 at the source (all 4 classes ncut5=154) — SECOND instance of the 39->78 "failing source class image wins" pattern; 106 = 2*53 loophole source, winner 22952210 = 2*11476105, a THIRD source class (neither minM(53)=10414625 nor M*(53)=11153545; its 4 classes have ncut5=112 vs source first 107) — even a loophole source's M* image loses; 122 = 2*61 double-witness source, winner 35832770 = 2*witness2(61)=2*17916385 — the two source witnesses TIE at 61 (both achieve first(61)=123) but their images split at 122 (image of 17732065 gives 91 > 90, image of 17916385 achieves 90). Doubling minimality support strengthened 20/21 -> 31/32 (holds in all 11 newly walked denominators). Remaining 18 even-band targets (winM 5.7e7..4.9e8) undetermined
- verification battery (outputs/verification-battery.json, allPass): span routine vs brute force C(m,5) on 500 random point sets 0 mismatches; independent third-path minM (reps_of direct) 7/7 (q0 4,5,6,12,19,30,38); mutations 2/2 KILL (primitivity check removal -> 125 != 2873; class size >=4 -> 221 != 2873); determinism runC twice byte-identical, runB re-run identical walkedM 3,277,954; own-bugs disclosed: (a) span routine initially early-broke on a non-monotone y-window (over-estimate; caught by brute-force cross), (b) runA first version wrote output to a wrong path (JSON not saved; deterministic re-run identical), (c) runB EVEN input table had q0=46 "published witness" wrongly as 772850 (= minM(46) itself); the published first table records witnessM=None for 46 (loophole) and K2561's winner is M*(46)=791282 — caught by full-row cross-check against published tables, fixed, re-run (73.4 s, firstAdmissible unchanged, 46 now correctly witnessExceedsMinAdmissible=true); q0=38 was initially missing from the audit target list and completed in runB
relations:
- type: extends
  target: K2575
  note: 同項アドエンダムの v₂ 監査（witness 記録 76/100）を 24 分母の witness/minM 計算で完全化し 128 行センサスへ。同項構造的発見1「2 mod 4 分母は常に v₂=1」の誤り（q0=30 例外）に erratum セクションを追記
- type: related
  target: K2561
  note: 同項の loophole センサス（q0<=64）の域外拡張（78・82 が新 loophole・66/74/94 非loophole）。「非loophole は M*=minM」を全新規 minM で独立確認。アンカー 8/8 一致
- type: related
  target: K2563
  note: 倍加二分法・倍加像の最適性の更なるデータ。78 では源の最適類の像が敗れ非最適類の像が勝つ（像の非最適性の偶数側での新パターン）
- type: related
  target: K2560
  note: FIRSTHIT 族性 128/128（全 witness の奇数部素因数 1 mod 4）
- type: related
  target: K2569
  note: 対称タイプ分類の偶数分母拡張（V/H/D/A ≅ c/d/b/a・半整数軸・奇隅角対角中心）。loophole 3 分母はすべて全類対角対称族
- type: related
  target: K2567
  note: q0=30 の例外類 811801=901² は同項の「平方 M・軸対称」族。倍加最小性の唯一の破れも同族の類が原因
- type: related
  target: K2572
  note: 本項の確定は TWO/strict bound 不使用（走査+類解析で自己完結）。平方 witness の軸対称 3/3 は同項の反例類族と整合
artifacts:
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/README.md
  role: proof
  note: 手法・結果・交叉集計・検証電池・own-bug 3 件開示・エピステミック状態
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/scripts/wv2core.py
  role: verifier
  note: 類機構コア（reps_of・classes_of・class_points・_min_span5_exact・primitive・symmetry_types・v2）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/scripts/runA_minM.py
  role: verifier
  note: 19 分母の minM 計算 + アンカー検証（K2561 出版値 8/8）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/scripts/runB_doubling.py
  role: verifier
  note: 倍加最小性走査（12 偶数ターゲット・窓分割・q0=46 witness 入力修正版）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/scripts/runC_census.py
  role: verifier
  note: 128 行完全センサス（v2・FIRSTHIT・平方・対称タイプ交叉・ncut5min==first）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/scripts/verify_battery.py
  role: verifier
  note: 検証電池（span 総当たり一致・独立第3経路・変異 2 種 KILL）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/outputs/outA-minM.json
  role: data
  note: 19 分母 minM・アンカー 8/8
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/outputs/outB-doubling.json
  role: data
  note: 倍加走査（20/21 成立・loophole 46/78/82・奇数側 11/11）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/outputs/outC-census-part1.json
  role: data
  note: センサス前半 64 行（q0=1..61・出版サイズ上限のため分割）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/outputs/outC-census-part2.json
  role: data
  note: センサス後半 64 行（q0=61..198・偶数帯を含む。part1+part2 連結 = 元 128 行と完全一致を機械検証）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/outputs/outC-summary.json
  role: data
  note: 集計（3 分割 v2 分布・FIRSTHIT・平方・タイプ交叉表）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/outputs/v2-census-table.json
  role: data
  note: 蒸留 v2 表（分母→witness・v2・first・squares）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/outputs/verification-battery.json
  role: data
  note: 検証電池出力（allPass）
- path: research/experiments/witness-v2-doubling-census-1030z-20261217/MANIFEST-sha256
  role: manifest
  note: 全13ファイル SHA-256
scope: v2 センサス・minM 計算・loophole 判定は有限完全列挙（定義域: q0=1..99 全分母 + Q=102..198 出版勝者 128 行・minM 走査は各 cap 内で厳密・2||q0≤98 は 25/25 機械確定済み・偶数帯は 7/25 判定済みで残り 18 は保留）。倍加最小性は 20/21 支持の予想（一般形未証明）。対称タイプ交叉集計は有限観察。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: finite_complete_enumeration_windowed_minM_scan_exact_primitivity_size5_criteria_census_128_witness_rows_v2_3way_split_q30_genuine_exception_firsthit_128_128_ncut5min_equals_first_128_128_doubling_minimality_20_21_exception_q30_square_class_new_loopholes_78_82_doubling_image_of_nonoptimal_source_class_and_inherited_loophole_optimal_image_nonloophole_66_74_94_anchors_8_8_vs_published_independent_third_path_minM_7_7_span_bruteforce_500_sets_zero_mismatch_mutations_2_2_kill_determinism_byte_identical_rerun_own_bugs_3_disclosed_and_fixed
---

# witness v₂ 完全センサス・倍加最小性・loophole 拡張（1030z）

## 主結果

1. **v₂ 完全センサス（128 witness 行）**: 奇数 q0 → witness M 奇数
   52/52 行・4|q0 → 奇数 26/26 行・2||q0 → v₂=1 が 49/50 行
   （唯一の例外 q0=30: M=811801=901²・奇数・軸対称・平方）。
   K2575 アドエンダムの監査は witness 記録済み 76 分母のみだったが、
   残り 24 分母の witness/minM を計算して q0=1..99 + 偶数帯
   Q=102..198 の全 witness 行を対象に完全化した。
   FIRSTHIT 族性 128/128。「witness M の全原始類の ncut5 最小値 ==
   first(q0)」が 128/128 で成立。
2. **倍加最小性**: minM(2k) = 2·minM(k)（k 奇数）が 2||q0 ≤ 98 の
   minM 機械確定 21 分母のうち 20 で厳密成立。唯一の例外 q0=30:
   minM(30)=811801 < 2·minM(15)=1143818（奇数軸対称平方類が
   すべての倍加類を下回る）。予想として 20/21 支持。
3. **loophole 拡張**: q0=78・82（>64・K2561 の域外）が新 loophole。
   78 は源 39 の**非最適**類 M=9316225 の倍加像 18632450 が勝者
   （最適類 minM(39)=8246005 の像は first(78) 不達成）。
   82 は源 41（loophole）の最適類 M*(41)=4119025 の倍加像が勝者
   （loophole の倍加遺承）。66・74・94 は非 loophole と新規確定
   （94 は loophole 源 47 の minM 像が M*(47) 像に勝つ）。
   2||q0 ≤ 98 の分類: 21/25 機械確定
   （非 loophole witness==2·minM 17・loophole {46,78,82}・
   minM レベル例外 {30}）・残り 4 {70,86,90,98} は witness の
   記録値が 2·minM(k) と一致するが minM 未走査で保留。

## 対称タイプ交叉（有限観察・K2569 の偶数分母拡張）

- 4|q0 の v₂=0 26 行は完全二分: 全類軸対称 7 行
  （うち平方サイズ 5 が 8・40・他サイズ 6）と全類非対称サイズ 5
  非平方 19 行。「奇数 M witness ⟹ 軸対称」は偽。
- 平方 M witness ⟹ 軸対称・サイズ 5 は偶数分母で 3/3（8, 30, 40）。
- v₂=1 の 49 行は三分: 全類対角対称（中心は奇隅角 (t,t)/(t,−t)・
  t 奇数）28 行・A/D 類ゼロ 19 行・混合 2 行（q0=2・22）。
  3 loophole {46,78,82} はすべて全類対角対称族。

## 検証

span ルーチン総当たり一致 500/500・独立第 3 経路 minM 7/7・
変異 2/2 KILL・runC 2 回 byte-identical・runB 再実行 walkedM 同一。
own-bug 3 件開示（span の y-window early-break・runA 出力パス・
runB の q0=46 witness 入力誤り 772850→791282 は出版表との全行突合で
発見し修正再実行・結果不変）。アンカー 8/8（K2561 出版値）。

## エピステミック状態

有限完全列挙に基づく確定（定義域明記）と有限観察を区別する。
倍加最小性は予想。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）・
PC 到達不可（scheduled task）。

## アドエンダム（1030z 後半・runF）: 2||q0≤98 完全化 + 偶数帯 loophole

- 残り 4 分母 {70, 86, 90, 98} はすべて非 loophole（minM == witness
  == 2·minM(k)・ncut5(minM) == first）。2||q0 ≤ 98 の分類が
  25/25 機械確定: 非 loophole 21・loophole {46, 78, 82}・
  minM レベル例外 {30}。倍加最小性は 24/25。
- 偶数帯の予算内 7 本 {102, 106, 110, 114, 118, 122, 134} を判定:
  **新 loophole 3 本 {102, 106, 122}**（非 loophole 4 本
  {110, 114, 118, 134}）。loophole 率 3/7 は 2||q0 ≤ 98 の 3/25 より
  はるかに高い。
- 3 本の共通構造: minM(Q) = 2·minM(k) で倍加最小性は成立するが
  倍加像類が first(Q) 不達成で、より大きい源類の像が勝つ。
  - 102（源 51・非 loophole）: 勝者は源で first 不達成の類
    （ncut5=154 > 146）の像 — 39→78 型の第 2 例。
  - 106（源 53・loophole）: 勝者は minM(53) でも M*(53) でもない
    第 3 類（ncut5=112 > 107）の像 — loophole 源でも M* の像は
    勝たない。
  - 122（源 61・witness 2 個）: 源で同点の 2 witness（どちらも
    first(61)=123 達成）の像が 122 で優劣分離（91 > 90 vs 達成）。
- 倍加最小性の支持は 31/32 に強化（例外 30 のみ）。
- 残り 18 本（126..198・134 以外）は winM 5.7e7..4.9e8 で未走査。
