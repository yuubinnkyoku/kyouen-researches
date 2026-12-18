---
id: K2633
title: "族A Pell 軌道の完全延伸 m ≤ 10²¹（15 カラム・180 クラス・W=2w はちょうど4）+ 第4反例 m=26185229299460965=85·F(71)（W=2w・D=W+4・gap=4）+ 初の gap-0 クラス m=72361670123381105=5·F(79)（w0・対称弧）+ 構造補題 XR/H/M0/M1・三分割定理・A1 の全チャネル化（手証明）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- Full extension of the family-A Pell census along the ORBITS to m <= 10^21 (machine, decisive, finite): all 15 columns (1815z's 12 + NEW k = 6119, 11691, 109801 from the s=5/s=13 negative-Pell chains beyond k <= 11180), every class decided (180 total: 64 published re-verified with 0 mismatch + 116 new). Exactly 4 classes with W = 2w (the 3 published counterexamples + 1 NEW), all with gap exactly 4; every other class has W != 2w
- FOURTH counterexample (machine, decisive, finite, brute-force verified with witnesses): m = 26185229299460965 = 85*F(71) (k = 19 column, w = L(71) = 688846502588399, W = 2w = 1377693005176798 = 2 mod 4, D = W+4, gap = 4). Resolves 1815z open item (a) positively: additional counterexamples DO exist beyond m <= 10^14, first at m ~ 2.6e16. In the k=19 column the counterexamples sit at Fibonacci indices n = 31, 41, 71 (m = 85*F(n), w = L(n)); all other indices n <= 91 (odd, 3 not dividing n) are non-threats; the k=1 and k=341 columns of the same s=5 chain have none. Infinitude and index prediction: open
- First gap-0 class (machine, decisive, finite, brute-force verified): m = 72361670123381105 = 5*F(79) (k = 1 column, w0 class) has W = D = 10324212807412336, gap = 0. The optimal config is a y-symmetric bottom-arc 5-set {(0,-m), (+-a,-y1), (+-b,-y2)} with span = range_x = 2a and span_rot = 2a (delta = 0, rotation does not help at all). Lemma S (proved): if a-b >= |y1-y2| and 2a >= m-y1 then span_rot = span = 2a. Corollary S' (conditional on W2y, proved in 1530z): such symmetric-arc configs can never be in-zone in w2 classes (span = range_x contradicts W2y), so the gap-0 mechanism is w0-only and the revised conjecture (w2 scope) is unaffected; the example delimits the w2 hypothesis of the trichotomy as essential
- Structural lemmas (universal, hand proofs in kit proof.md): R0 span_rot >= span pointwise; XR (all-channel): span = range_y implies delta >= |x(P+)-x(P-)| (machine-checked on all 2832 in-zone w2 configs up to w = 20000, 0 violations; generalizes 1530z E2 beyond the edge channel); H (half-plane band): 5 points all in one open half-plane cannot have y-extremes on adjacent rungs (band contains at most 4 upper B-points; generalizes 1530z Theorem Q from quadrant to half-plane); M0: every rung height h = +-m (mod 8); M1: opposite-sign adjacent-rung extremes in a w2 in-zone config have same-sign parity heights
- Threat trichotomy theorem (universal, hand proof, W2y cited from 1530z proof.md 10.1): in a w2 class every in-zone threat config (span_rot <= W+6) has y-extremes either (i) on the SAME rung (vertical pair, span = 2h(r) in {W, W+4}, family V) or (ii) on ADJACENT rungs with OPPOSITE signs (span = h(a)+h(b), family A). The arc/other/top channels carry NO additional threat space beyond the two shapes (1815z's edge case analysis extended to all channels). A1 (family-A parametrization, channel-independent, proved): c = h(x+), d = h(x-), c = d (mod 8), k = (c-d)/8 odd, x+- = sigma(k*span +- 2), 4m^2 = (4k^2+1)(span^2+16) — recovers 1815z FA3's Pell surface m^2 = (4k^2+1)(w^2+4) with span = W = 2w without any channel assumption
- Reduction of the revised conjecture (f'): for w2 classes, gap <= 2 implies [family V with 2h(r) = W] OR [family A with W = 2w and D <= 2w+2]. The second disjunct is empty in the whole 180-class census and in the m <= 10^6 full scan (famV-scan-1000000: 348665 gap classes, 0 family-V candidates with 2h in {W, W+4}, 0 w2 family-A margin-0 pairs; w0 contrast: margin-0 at m = 5, 1325). Hence within the census the revised conjecture is equivalent to "no family-V realization with 2h = W in w2 classes"; universal emptiness of the second disjunct (W = 2w implies D >= 2w+4) is open
- Exact gap census (machine, decisive, finite): 151 of the 180 classes have exact W/D. All w2 classes: gap >= 4 (minimum 4 exactly at the 4 counterexamples, next 224 at m = 19805). w0 classes: minimum gap 0 (the new class), then 12, 16, 84, ... The 29 decision-only classes (|B| > 810): 1 lt-side class has gap >= 5 (arithmetic from decisions), 28 ge-side classes have D >= 2w+5 (gap lower bound 0; trichotomy would exclude gap <= 2 for w2)
- Cross-validation with 1815z addendum-7 (independent Node.js implementations): 29 overlapping classes agree 29/29 on exact W/D (crosscheck-1815z-addendum.json). famA_extend.py calibrate reproduces all 64 published census sides and CE flags with 0 mismatch
artifacts:
- path: research/experiments/gap8-4th-ce-orbits-1e21-1840z-20261218/proof.md
  role: proof
  note: 手証明メモ（R0・XR・H-band/H・M0/M1・三分割定理・A1・(f')帰着とスコープ・Lemma S/系 S'・検証プロトコル）
- path: research/experiments/gap8-4th-ce-orbits-1e21-1840z-20261218/scripts/famA_extend.py
  role: enumeration
  note: 15 カラム Pell 軌道の完全決定（calibrate/extend/exact/exactall・チェックポイント・決定的 Pollard/Cornacchia）
- path: research/experiments/gap8-4th-ce-orbits-1e21-1840z-20261218/scripts/verify_ce.py
  role: verification
  note: 反例4+gap-0 の独立総当たり検証（witness 列挙・min_span 非依存・window ≤ 40 点）
- path: research/experiments/gap8-4th-ce-orbits-1e21-1840z-20261218/scripts/xr_census.py
  role: verification
  note: XR・三分割の機械検証（w2 ≤ 20000・in-zone 2840 構成・違反 0）
- path: research/experiments/gap8-4th-ce-orbits-1e21-1840z-20261218/scripts/famv_scan_1m.py
  role: enumeration
  note: m ≤ 10⁶ 全クラス Family V / 族A margin-0 スキャン（w2 候補 0）
- path: research/experiments/gap8-4th-ce-orbits-1e21-1840z-20261218/outputs/famA-extend.jsonl
  role: data
  note: 180 クラスの決定記録（W/D side・CE・threat box・新カラム k=6119/11691/109801）
- path: research/experiments/gap8-4th-ce-orbits-1e21-1840z-20261218/outputs/famA-extend-exact.jsonl
  role: data
  note: 147 クラスの厳密 W/D/gap（w2 はすべて gap ≥ 4・最小 w0 gap = 0）
- path: research/experiments/gap8-4th-ce-orbits-1e21-1840z-20261218/outputs/verify-ce-bruteforce.txt
  role: data
  note: 反例4+gap-0 の総当たり検証・witness 座標（第4反例・対称弧の明示構成）
- path: research/experiments/gap8-4th-ce-orbits-1e21-1840z-20261218/outputs/crosscheck-1815z-addendum.json
  role: data
  note: 1815z addendum-7 との交差検証 29/29 一致
- path: research/log/2026-12-18-famA-orbit-extension-4th-ce-1840z.md
  role: log
  note: セッション記録（s11 高速レーン・並走 1815z addendum-7 との重複回避と拡張の位置づけ）
