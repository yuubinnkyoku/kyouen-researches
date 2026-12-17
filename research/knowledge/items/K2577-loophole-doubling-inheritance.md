---
id: K2577
title: "loophole 倍加遺承の完成: minM(126)=90702170=2·minM(63)（126 は新 loophole・勝者は源 63 の非最適類 57101725 の倍加像・M* 像も敗北 158>124・倍加最小性支持 31/32→32/33）+ minM(92)=25456925（92 は非 loophole・2·minM(46)=1545700 と 2·M*(46)=1582564 は 4|M 補題で mod 92 に原始類ゼロ→倍加チェーンは長さ 2 で遮断・勝者は新規奇数類）+ loophole 倍加遺承の勝者類型分類（8 確定ケース: minM 像 4・M* 像 1〔41→82 のみ遺承〕・第3類像 2〔53→106・63→126〕・像なし 1〔46→92〕・遺承則「2L が loophole ⟺ minM(L) 像が first(2L) 不達成」は有限観察）+ 並走 1030z アドエンダム（PENDING-4・106）の独立交叉検証（Python+Node 2 実装で全値完全一致・achiever 類数含む）"
kind: proposition
status: proved
topics:
- first-appearance
- loophole
- doubling
- class-invariant
- number-theory
aliases:
- loophole doubling inheritance COMPLETE for all loopholes with published first(2L): winner-type classification over 8 determined cases {9->18, 21->42, 25->50, 41->82, 46->92, 47->94, 53->106, 63->126}: minM image wins 4 (2L non-loophole), M* image wins 1 (41->82, loophole INHERITED), third-class image wins 2 (53->106 winner 22952210=2*11476105 with source class ncut5min 112 > first(53)=107; 63->126 winner 114203450=2*57101725 with source class ncut5min 214 > first(63)=190; both 2L NEW loopholes), no admissible image 1 (46->92: 2*minM(46)=1545700=4*386425 and 2*M*(46)=1582564=4*396391 are 0 mod 4 => all reps even => no primitive class mod 92 by the K2560 4|M non-primitivity lemma => doubling chains from odd sources terminate at length 2 (v2: 0 -> 1 -> 2 dead), 92's winner 25456925 is a fresh odd class). Open: 78->156, 82->164 (first(156)/first(164) undetermined, 4|Q band)
- minM(126)=90702170=2*minM(63)=2*45351085 NEW machine determination (walked to 114203450=published winner, exact): ncut5min(90702170)=150 > first(126)=124 => 126 IS A LOOPHOLE (4th in the even band Q=102..198 after {102,106,122} of the 1030z addendum; band census now 8/25). M*(63)=51642565 image 103285130 also fails (ncut5min 158 > 124). Doubling minimality support 31/32 -> 32/33 (sole exception q0=30)
- minM(92)=25456925 NEW (== published witness, non-loophole, ncut5min=110=first(92)): first 4|q0-band minM machine determination beyond K2576's 2||q0 scope; explains mechanically why 46->92 inheritance is blocked and (for doubling-chain members) why 4|q0 winners are odd (K2576 26/26 observation)
- minM(53)=10414625 and minM(63)=45351085 independently re-derived on the same walk, matching the published minq table (K2561 lineage) exactly; 7 published-minM anchors {21,25,41,46,47,78,82} + 6 {15,23,35,43,45,49} re-derived in scan1, all matching
- independent cross-validation of the parallel 1030z addendum (commit 79ae9dd0, runF_completion.py): PENDING-4 {70,86,90,98} all non-loophole with minM==witness==2*minM(k), ncut5min==first, achiever-class counts 4/4/8/4 — IDENTICAL from this session's fully independent Python+Node dual implementation (scan_pending4.py + xcheck_node.js, different codebase, 6 anchors on the same pass); 106 row identical too (minM 20829250, ncut5min 84 > first 83, winner 22952210, source third-class ncut5 112, 4 classes)
relations:
- type: extends
  target: K2576
  note: 引き継ぎ候補④（loophole 倍加遺承の系統的分類）を出版 witness が存在する全ケースで完走。同項アドエンダム（1030z runF・PENDING-4 と偶数帯 7/25）を独立交叉検証（全値完全一致）し、126（同アドエンダムの未走査帯で最小 winM）と 92（4|q0 帯・同項の機械確定 21 分母の枠外）を新規確定。倍加最小性支持を 31/32 から 32/33 へ
- type: related
  target: K2561
  note: loophole センサス（q0≤64）の源側 minM 値（53・63）を独立再導出で確認。loophole の域外集合は {78, 82, 102, 106, 122, 126} に拡大（>64）
- type: related
  target: K2560
  note: 4|M 非原始性補題の 46→92 への適用を明示化（倍加チェーン長 2 で遮断）。FIRSTHIT 族性・v₂≤1 と整合
- type: related
  target: K2575
  note: 偶数帯 Q=102..198 の出版 winM を cap として使用（126 の winM=114203450・92 の witness=25456925）
- type: related
  target: K2563
  note: 倍加二分法の偶数側データ。第3類像の勝利（53→106・63→126）は 39→78（K2576）・51→102・61→122（1030z アドエンダム）と同型で、非最適類の像が勝つパターンの家族が拡大
artifacts:
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/README.md
  role: proof
  note: 手法・結果・勝者類型分類表・検証電池・own-bug 2 件開示（92 の事前演繹の誤りを機械が捕捉）・エピステミック状態
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/scripts/scan_pending4.py
  role: verifier
  note: 第1走査（PENDING-4 + アンカー6・窓分割 minM 走査）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/scripts/scan2_loophole_doubling.py
  role: verifier
  note: 第2走査（loophole 源・像・アンカー7・--from/--to 再開可能）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/scripts/xcheck_node.js
  role: verifier
  note: Node.js 独立第2実装（全象限列挙・第1走査 10/10 一致）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/scripts/xcheck2_node.js
  role: verifier
  note: Node.js 独立第2実装（第2走査 12/12 一致）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/scripts/verify_battery.py
  role: verifier
  note: 検証電池1（brute-force span 72 類・倍加像構成・変異 4/4・first 表照合）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/scripts/verify2_battery.py
  role: verifier
  note: 検証電池2（brute-force span 96 類・46→92 負の結果・勝者/源類 ncut5・変異 2/2）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/outputs/out-scan.json
  role: data
  note: 第1走査結果（10 分母・minM・ncut5min・類構造）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/outputs/out-scan2.json
  role: data
  note: 第2走査結果（12 分母・2 パート再開実行）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/outputs/out-xcheck-node.json
  role: data
  note: Node 第2実装1（10/10 一致・walkedM 5,966,230）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/outputs/out-xcheck2-node.json
  role: data
  note: Node 第2実装2（12/12 一致・walkedM 16,789,906）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/outputs/out-verify.json
  role: data
  note: 検証電池1 出力（allPass）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/outputs/out-verify2.json
  role: data
  note: 検証電池2 出力（allPass）
- path: research/experiments/loophole-doubling-inheritance-1115z-20261217/MANIFEST-sha256
  role: manifest
  note: 全14ファイル SHA-256
scope: minM(92)/minM(106)/minM(126) と loophole 判定は有限完全列挙（走査上限 = 出版 witness で完全性保証・2 実装 + brute-force + 変異 + 決定性で検証）。minM(53)/minM(63) は出版値の独立再導出。勝者類型分類・遺承則は有限観察（8 ケース・全称形は未証明）。倍加最小性は予想（32/33 支持）。4|M 補題は K2560 既存の初等事実の適用明示化。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: finite_complete_enumeration_windowed_minM_walk_to_published_witness_caps_exact_dual_implementation_python_node_full_quadrant_vs_triangle_walkedM_agreement_bruteforce_span_168_classes_zero_mismatch_doubling_image_explicit_constructions_53to106_63to126_negative_result_46to92_no_admissible_class_mutations_6_kill_determinism_byte_identical_both_scans_anchors_13_reproduced_parallel_addendum_cross_validated_value_exact_including_achiever_class_counts_own_bug_reasoning_error_caught_by_machine_disclosed
---

# loophole 倍加遺承の完成と minM 新規確定（1115z）

## 主結果

1. **minM(126) = 90702170 = 2·minM(63)（新 loophole）**: ncut5min = 150 >
   first(126) = 124。勝者 114203450 = 2·57101725 は源 63 の非最適類
   （ncut5min = 214 > 190）の像。M*(63) の像 103285130 も敗北（158 > 124）。
   倍加最小性は成立し、支持は 32/33（例外 30）。偶数帯 loophole 判定は
   8/25 に進捗。
2. **minM(92) = 25456925（非 loophole・4|92 帯初の minM 機械確定）**:
   witness と一致。2·minM(46) = 1545700 と 2·M*(46) = 1582564 は 4|M で
   mod 92 に原始類ゼロ（K2560 の 4|M 非原始性）→ 46→92 の倍加チェーンは
   遮断され、勝者は新規奇数類。奇数源の倍加チェーンは長さ 2 で終わる
   （v₂: 0 → 1 → 2 = 不成立）。
3. **勝者類型分類（8 確定ケース）**: minM 像 4・M* 像 1（41→82 のみ
   遺承）・第3類像 2（53→106・63→126）・像なし 1（46→92）。
   遺承則の有限観察: 2L が loophole ⟺ minM(L) の像が first(2L) 不達成。
   78→156・82→164 は first 未確定で open。
4. **並走 1030z アドエンダムの独立交叉検証**: PENDING-4（4/4）と 106
   （minM・ncut5min・勝者・源類 ncut5・類数まで）が独立 2 実装で完全一致。

## 検証

Node.js 独立第2実装 10/10 + 12/12 一致（walkedM 一致）・brute-force span
168 類不一致 0・倍加像の明示構成（正例 2・負例 1・勝者像 3・M* 像 2・
源類 2）・変異 6/6 KILL・決定性 byte-identical・アンカー 13 再現。
own-bug 2 件開示（92 の事前演繹の誤りは走査が捕捉・出版 first 値の
転記誤りは実行前の全突合で修正）。

## エピステミック状態

有限完全列挙（cap = 出版 witness で完全性保証）による確定と有限観察を
区別する。遺承則・倍加最小性は予想。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）・
PC 到達不可（scheduled task）。
