---
id: K2239
title: "b1 (10⁹,3×10⁹] 延伸で新規 moment-survivor 2盤を発見（20番目 k=1,663,807,492・21番目 k=2,389,840,764）し、両盤とも hybrid kill を確定: k=1,663,807,492 は q=2 生存（偶奇平衡分布 (k/2,k/2) で (10⁹,10¹⁰] 窓初の q2 survivor）だが q=3 で KILLED（R_B 整数根なし・2素数一致）、k=2,389,840,764 は q=2 で KILLED。CRT 完全モーメント候補走査（D の小素因数の S²≡−N(2A)⁻¹ 解集合≤2個/因数のCRT合成）が両盤の候補リスト {±S} の完全性を独立確認"
kind: proposition
status: proved
date: 2026-12-13
updated: 2026-12-13 (sweep completion + chain extension appended)
experiment: research/experiments/parabola-b1ext-3e9-0600z-20261213/
topics: [geometry, maximal-safe, counting-bounds, number-theory, parabola]
aliases:
- 20th and 21st moment-survivors found in the (1e9,3e9] b1 extension sweep (published pin b1fast_scan_bigint.mjs sha256 4813109f..), both hybrid-killed: k=1663807492 survives q=2 with the parity-balanced distribution (c_even,c_odd)=(k/2,k/2) like k=115965452, then KILLED at q=3; k=2389840764 KILLED at q=2
- q=3 verdicts by the K2237 b-resultant elimination pipeline through the published third-party xcheck_k2237.py (sha256 c08bc2b6.., S1-S4 ALL_OK): for both boards and both S-candidates, R_B has NO integer roots in [0,k] (complete mod-scan, primes 1000003 and 1000033 agree), no degenerate p2=0 point (k mod 3 = 1, 0), hence q3-feasible = 0
- complete independent moment-candidate scan by CRT over small prime factors of D: board1 D=2^2*43*977*788621*20888863 gives M=33130756831 > 2*Smax (<=8 exact checks), board2 D=2^2*193*7398107338506347 steps by 193; both boards have exactly 2 candidates (+-S, same Q), confirming the recorded candidate lists complete
- driver calibrated: fast closed-form qmin/qmax vs published O(k) loop (119 cases), and full reproduction of the k=115965452 calibration board (scan match, KILLED, degenerate a0=38655150 handled)
- SWEEP COMPLETION (post-reset re-run of the published pin, both chunks): (1e9,2e9] and (2e9,3e9] each scanned 750,000,000 budget-1 boards (250,000,000 budget-0 skipped), kills 749,999,999 each with identical histograms {no_inrange_root: 642,857,142, g_not_div_N: 107,142,857}, exactly 1 survivor each (both records byte-identical to the published discovery); Theorem D (K2238) EXACT at full window: g_not_div_N = #{k=6 mod 7, k not=1 mod 4} = 107,142,857 on BOTH chunks (verify_chunks_3e9.py total failures 0, V1 board accounting / V2 hist sums / V4 survivor three-way match / V5 completion+continuity)
- CHAIN EXTENSION (chain_assembly_3e9.py total failures 0): with the completed kill ledger, "n >= n_b(s-1) => s(n) >= s" is gapless for every s = 13..3e9+1; final anchor n >= 2,249,999,997,750,000,001,999,999,999 => s >= 3,000,000,001; n_b monotonicity analytic (numerator step >= C(k,2) >= 6, floor absorbs <= 1) + full loop 4..1e5 + 10,042 sampled/boundary points
- Theorem B+ (K2238) cross-check: both k = 0 mod 4, k mod 7 in {4,3} => g=4, machine gcd(2A,D)=4
relations:
- type: extends
  target: K2236
  note: "K2236 の (10⁸,10⁹] 掃引を (10⁹,3×10⁹] に延伸中の発見。既知19盤に続き (10⁹,10¹⁰] 窓初の q2 survivor が現れたが、既知19盤と同じく q=3 で kill され、hybrid kill の連鎖は維持"
- type: extends
  target: K2237
  note: "K2237 の q=3 b-結果式消去法（第三者検証実装 xcheck_k2237.py・S1-S4 パラメトリック検証済み）を k>10⁹ の盤に初適用し、較正盤 k=115,965,452 の完全再現付きで両新盤を kill"
- type: related
  target: K2238
  note: "両新盤で Theorem B+ の g=4 を機械検証。D 因数分解: D1=2²·43·977·788621·20888863（20888863 素）、D2=2²·193·7398107338506347。survivor の g ∈ {2,4} 傾向を維持"
artifacts:
- path: research/experiments/parabola-b1ext-3e9-0600z-20261213/README.md
  role: proof
  note: "§1 2盤の全レコード・D 因数分解・Theorem B+ 照合、§2 q=2 再実行（出版 pin）、§3 q=3 判定（較正 C1/C2・CRT 完全走査・パイプライン・結果）、§4 所有権宣言、§5 リセット喪失の記録、§6 エピステミクス"
- path: research/experiments/parabola-b1ext-3e9-0600z-20261213/scripts/q3_verdict_driver.py
  role: verifier
  note: "新規ドライバ。出版 xcheck_k2237.py（sha256 c08bc2b6..）をモジュール使用。CRT 完全モーメント走査・qmin/qmax 閉形式・退化点処理・2素数 modscan。wall 78.0s・ALL_OK"
- path: research/experiments/parabola-b1ext-3e9-0600z-20261213/output/q3_verdict_summary.json
  role: evidence
  note: "両盤の記録フィールド照合（n/D/Smax/g/候補/モーメント条件すべて True）・q3 verdict KILLED×2・較正 C1/C2 OK"
- path: research/experiments/parabola-b1ext-3e9-0600z-20261213/output/q3_verdict_run.log
  role: evidence
  note: "全段階の実行ログ（フィルタ解集合・CRT 係数・根の素数ごとの一致・可行分布数）"
- path: research/experiments/parabola-b1ext-3e9-0600z-20261213/output/q2_k1663807492.log
  role: evidence
  note: "出版 pin hybrid_q2_cubic.mjs（sha256 39989c33..）再実行: survives q=2 (1 feasible, c=[831903746,831903746])"
- path: research/experiments/parabola-b1ext-3e9-0600z-20261213/output/q2_k2389840764.log
  role: evidence
  note: "出版 pin 再実行: KILLED at q=2 (0 feasible)"
epistemics: "counting-feasible は存在主張ではない。11×11 空盤は UNKNOWN。K 番号は仮番号。(3×10⁹,10¹⁰] の7チャンクは未掃引（次回以降）。"
