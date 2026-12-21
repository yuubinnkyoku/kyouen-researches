---
id: K2632
title: "case D チャネルの完全センサス m ≤ 10⁹（174 クラス・w2 脅威はちょうど 2 個ともに族A）+ 族B の無脅威性（w2 はすべて gap ≥ 8）+ 族B の新純実現 2 クラス m=638084225/753166265（W = 8k・gap = 4・W ≡ 0）+ 族A 拡張（k ≤ 11180・75 クラス CE 3、k∈{9,19,35} の m ≤ 10¹⁴ 新規 25 クラス CE 0）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- Complete census of the case-D channel up to m = 10^9 (machine, decisive, finite). Completeness reduction (elementary): family A (w > 4k) has m > 8k^2 so m <= 10^9 forces k <= 11180 (famAcensus k <= 3000: 64 classes + famAkext 3000 < k <= 11180: 11 classes cover all odd k); family B (w < 4k) has m > 2kw > w^2/2 so m <= 10^9 forces w <= 44721, and famBwscan enumerates each odd w completely via the squarefree split w^2+4 = a2^2 s and ALL negative-Pell solutions (2k)^2 - s y^2 = -1
- Census result: 174 case-D classes with m <= 10^9 (family A: 38, family B: 136). Exactly 2 w2 threats (gap <= 6 with W = 2 mod 4), both family A (m = 7125677, 114432865). The revised conjecture (gap >= 4) is consistent with every class in the channel. Family B produces NO threat at all: all 71 w2 family-B classes have gap >= 8 (minimum gap = 8 at m = 425 and m = 1105), in contrast with family A's 3 counterexamples
- Two NEW family-B pure realizations (machine, decisive, finite, triple-verified by famBpure.js): m = 638084225 (k = 1687959, w = 189, W = 8k = 13503672, D = 8k+4, gap = 4, W = 0 mod 4) and m = 753166265 (k = 1911491, w = 197, W = 15291928, D = 15291932, gap = 4, W = 0 mod 4). Both outside the 10^6 census and outside w2 scope (no refutation). Triple verification: (1) case-D config EXISTS (nested pair rung p = 638084172 with h_p = 260071 resp. p = 753162384 with h_p = 2417863; the 5-point config {(c,+-H),(p,+-h_p),(c-4,-b)} achieves span = 8k, span_rot = 8k+4, all points on the circle by BigInt); (2) pruned exhaustive 5-subset enumeration (independent of WDfast): no subset with span < 8k nor span_rot < 8k+4 (scan counts 56302/6928 resp. 5120/9034); (3) WDfast agreement
- Config-existence caveat (finite observation): the theoretical span8k field does NOT imply the case-D config exists. m = 425 and m = 1105 (family-B w2, gap = 8) have rung(c) = H and rung(c-4) = b but NO nested rung p with |p-c| + h_p <= H, so the case-D 5-point config cannot be assembled (their W = 206, 274 far above 8k = 152). Threat classification in the scans is based only on directly computed W/D, so census results are unaffected; but "W = 8k achieved iff case-D config" is NOT a theorem — for the 2 new pure classes config existence was verified separately
- Family A extensions (machine, decisive, finite): famAkext (3000 < k <= 11180, m <= 10^12) adds 11 classes, 0 CE (only 1 enters m <= 10^9: m = 784198805, W = 0 mod 4); family A totals k <= 11180: 75 classes, 3 CE. famAext (k in {9, 19, 35}, m <= 10^14): 28 classes including re-verification of the 3 known CEs; 25 new classes, 0 CE; the 4 new classes with 10^12 < m <= 10^14 (m = 4531884749705, 11864628307825, 15493885664465, 81321372213485) all have W = 0 mod 4; even the deep k = 19 Pell column yields no further counterexample to m = 10^14 beyond the 2nd and 3rd solutions
- Family B additional scans (machine, decisive, finite): k-scan (k <= 3000, m <= 10^12): 31 classes, 0 threats, 2 pure (m = 5, 1325); small-w scan (w <= 99, m <= 10^12, complete): 82 classes, 0 threats, 2 pure
- New open items: (g) completing family B to m <= 10^12 requires a w-scan with w <= 1.41e6 (factorization cost of each w^2+4 is the bottleneck); (h) universal proof that family B never threatens w2 (possibly gap >= 8 always) — observational basis: 136 classes to 10^9 (all 71 w2 with gap >= 8) and 82 small-w classes to 10^12
relations:
- type: extends
  target: K2631
  note: 反例キットの addendum-7。族A センサスを k ≤ 11180 に拡張し、族B 側を w-scan で完全化、case D チャネルの m ≤ 10⁹ 完全センサスを確定
- type: depends_on
  target: K2630
  note: case D チャネルの定義（§10.3・§10.5 (D)）と補題 W2y・E2
- type: depends_on
  target: K2629
  note: 10⁶ 完全センサス（族B 純実現 m=5, 1325 は既知・新 2 クラスは 10⁶ 超過）
artifacts:
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/proof.md
  role: proof
  note: §7 追補（完全性帰着・完全センサス結果表・新純実現の 3 重検証・構成存在の注意・追加スキャン・open (g)(h)）
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/scripts/famBwscan.js
  role: enumeration
  note: 族B w-scan（m ≤ 10⁹ 完全・136 クラス・脅威 0・純 4）
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/scripts/famBpure.js
  role: verification
  note: 新純実現 2 クラスの 3 重独立検証（構成存在・枝刈り全列挙・WDfast）
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/scripts/famAkext.js
  role: enumeration
  note: 族A k 拡張（3000 < k ≤ 11180・11 クラス・CE 0）
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/scripts/famAext.js
  role: enumeration
  note: 族A 深掘り（k∈{9,19,35}・m ≤ 10¹⁴・28 クラス・新規 CE 0）
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/outputs/famBw_results.jsonl
  role: data
  note: 族B w-scan 完全列挙（136 クラス・脅威 0・純 4・w2 はすべて gap ≥ 8）
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/outputs/pure-verify-famB.json
  role: data
  note: 新純実現 2 クラスの 3 重検証記録（CONFIRMED_PURE）
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/outputs/famAkext_results.jsonl
  role: data
  note: 族A k 拡張 11 クラスの W/D 全記録
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/outputs/famAext_results.jsonl
  role: data
  note: 族A 深掘り 28 クラスの W/D 全記録
- path: research/log/2026-12-18-coset-t1-gap-mechanism-1530z.md
  role: log
  note: 追補 7 のセッション記録
