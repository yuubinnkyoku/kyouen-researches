---
id: K2634
title: "定理 T（垂直ペア帰着: w2 で D ≤ W+2 ⟹ y 極値は同一 rung・高さ W/2）+ 系 T'（修正予想 ⟺ Family V 実現の不在・全称同値）+ 定理 D3（Pell 面に高さ w の rung は全称不在・mod 8 障害）+ 系 (f'')/f''-surface（W = 2w ⟹ D ≥ 2w+4・族B 含む全面・1840z open (f'') 解決）+ (a') 第5反例探索なし（72 新クラス・m ≤ 1.6e25）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- THEOREM T, vertical pair reduction (universal, elementary hand proof): in a w2 class (W = 2 mod 4), D <= W+2 forces the y-extremes of the D-witness 5-set onto the SAME rung r with 2h(r) = W, i.e. r^2 + (W/2)^2 = m^2. Proof chain: R0 gives span(S) <= span_rot(S) <= W+2 <= W+6, so W2y (K2630, 1530z 10.1) applies and span(S) = range_y(S) with range_y = 2 mod 4; W's minimality and the mod-4 grid force span(S) = W exactly (W+2 excluded); XR (K2633 1840z 1) then gives delta = span_rot - span <= 2 >= |x(P+) - x(P-)|, and the mod-4 coset (K2623 Lemma 0) forces |x(P+) - x(P-)| = 0, so P+ and P- lie on one rung and 2h(r) = range_y = W. Machine-checked: 0 implication violations in the m <= 20000 brute re-verification (6762 classes, 1207 w2) and 0 Family-V candidates in the 56 w2 exact census classes
- COROLLARY T' (universal reduction, closes the census-conditional gap in K2633 (f')): for every w2 class, gap <= 2 <=> the class realizes Family V (a 5-set containing (r, +-W/2) with span_rot <= W+2). K2633 (f')'s second disjunct (family A: W = 2w and D <= 2w+2) is universally EMPTY — Theorem T forces same-rung extremes, so adjacent-rung (family A) shapes have delta >= 4 from the start and only ever threaten gap = 4, not gap <= 2. The revised conjecture (w2 => gap >= 4) is now universally equivalent to "no w2 class realizes Family V with 2h = W"; the 1530z (S0) "2H = W" exclusion condition is thereby promoted from an edge-channel condition to an equivalent of the full conjecture across all channels
- LEMMA D (universal, elementary): the family-A Pell surface m^2 = (4k^2+1)(w^2+4) with k odd and w > 2k admits NO rung of height w (no integer r with r^2 + w^2 = m^2). Proof: r = 2n gives (n-kw)(n+kw) = 4k^2+1, and n-kw >= 1 forces 2kw < n+kw <= 4k^2+1, so w <= 2k — contradiction. Not even the mod-4 coset condition is needed (no integer solution at all). Machine-checked on all 252 census classes (1840z 180 + 1900z 72): 0 hits. SUPERSEDED WITHIN THE SESSION by THEOREM D3 (addendum-1, total mod-8 obstruction): the same conclusion holds for ALL odd w on the surface (no w > 2k, no family A/B split) — (n-kw)(n+kw) = 4k^2+1 = 5 (mod 8) forces the factor pair into (1,5),(5,1),(3,7),(7,3) (mod 8), so 2kw = +-4 (mod 8), so w is even (k odd), contradicting w odd (m odd forces w^2+4 odd). Machine-checked (verify_d3.py): all 45 surface classes with m <= 10^6 (family A 15, family B 30, found by an independent divisor scan of m^2) have no height-w rung; all 253 census records re-checked, 0 hits; cross-checked against the parallel 1915z session's case-D census (m <= 10^12, family A 79 + family B 655 = 734 classes, cased-census-1e12-1915z kit): surface membership 734/734, w odd 734/734, height-w rungs 0 — D3's finite verification range extends to m <= 10^12
- COROLLARY (f'') (universal; resolves 1840z open item (f'')): every family-A class with W = 2w has D >= 2w+4 = W+4, with no bound on k or m — infinitely many classes on the Pell surface satisfy the revised conjecture, and equality D = 2w+4 holds exactly when the family-A threat completes (the 4 known counterexamples re-verified 4/4). By Theorem D3 the corollary extends to the WHOLE Pell surface (f''-surface): ANY surface class — family A (w > 4k) or family B (w < 4k), any w — with W = 2w has D >= 2w+4; a Family V realization with 2h = W = 2w is universally absent from the surface, which resolves the family-B side of 1815z open (g)(h) as far as W = 2w classes are concerned
- (a') FIFTH counterexample search: NONE (machine, decisive, finite). 72 new classes, all CE = 0, W = 2w = 0, gap >= 4: (i) k=19 column Fibonacci indices n = 95..113 (7 classes, m = 85*F(n) up to 1.6e25; the 4 known counterexamples sit at n = 31, 41, 71); (ii) 10 NEW columns — the next negative-Pell solutions of (2k)^2 - s a^2 = -1 for s in {5,13,29,53,85,173,229,293,365,445}: k = 1970299 (a=1762289), 15174909 (8417525), 686105 (254813), 12057409, 108020871, 2794831741, 10000424565, 30579852059, 82699901011, 202650098049 — 36 classes up to 1e24, all ge-side; (iii) the 15 existing columns extended from 1e21 to 1e24 (29 classes). Addendum-2 (bigexact2, span_exact binary search) hardened ALL 72 classes with exact W/D: every gap >= 4 by direct computation (min gap 2706024412), 0 decision-flag inconsistencies, and the 18 classes with |B| <= 3000 cross-checked 18/18 against the independent min_span enumeration (span_exact total record vs min_span: 58/58)
- span_exact cross-validation: an integer binary search for exact span agrees 40/40 with the independent candidate-enumeration min_span on the 1840z exact census (two disjoint algorithms)
- verify_fp.py full verification (fpp-verify.json): Lemma D 252 classes 0 hits; rung-height-W/2 scan 0 in 56 w2 exact classes; m <= 20000 brute re-verification (independent of the family-A program) 0 Theorem-T violations; w0 contrast — 237 w0 classes with gap <= 2 all lack a height-W/2 rung (symmetric-arc mechanism, K2633 Lemma S / S'), confirming the w2 scope of Theorem T is essential
- ERRATUM for the 1840z kit README/log: "next column of the s=5 chain k=686105" is wrong — k=686105 is the s=29 chain (4k^2+1 = 29a^2); the s=5 chain's next column is k=1970299 (a=1762289) and the s=13 chain's next is k=15174909 (a=8417525). The 1900z NEW_COLUMNS list is authoritative (all 10 verified: 4k^2+1 = s a^2)
relations:
- type: depends_on
  target: K2630
  note: W2y（in-zone w2 構成は y 支配・span = range_y ≡ 2 mod 4）を定理 T の第1段として引用（1530z proof §10.1）
- type: depends_on
  target: K2633
  note: XR（span = range_y ⟹ δ ≥ |x(P+)−x(P−)|）を定理 T の第2段として引用（1840z proof §1）。R0（span_rot ≥ span）も同キット
- type: depends_on
  target: K2623
  note: 補題 0（B の点はすべて x ≡ 0 mod 4）を|x(P+)−x(P−)| ≡ 0 mod 4 の導出に引用
- type: generalizes
  target: K2633
  note: (f') 帰着の第2枝（族A: W=2w ∧ D≤2w+2）を全称的に空虚と確定し、センサス内同値を全称同値へ昇格（系 T'）
artifacts:
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/proof.md
  role: proof
  note: 手証明メモ（定理 T・系 T'・補題 D・系 (f'') と族B スコープ注意・補題 P1–P3・w0 対比・検証プロトコル）
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/scripts/famA_extend2.py
  role: enumeration
  note: 72 新クラス決定（k19/newcols/beyond/exact/bigexact/xcheck・決定的・チェックポイント付き）
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/scripts/verify_fp.py
  role: verification
  note: 定理 T・補題 D・系 (f'') の機械検証（A–D・m ≤ 20000 ブルート再検証を含む）
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/outputs/famA-extend2.jsonl
  role: data
  note: 72 新クラスの決定記録（side・CE・アラーム・fib_n・新カラム10本）
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/outputs/famA-extend2-exact.jsonl
  role: data
  note: 32 クラスの厳密 W/D/gap（bigexact・span_exact 二分探索）
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/outputs/census2-summary.json
  role: data
  note: 集計（sides {lt+le:18, ge:52, lt:2}・アラーム17・CE 0・W=2w 0・厳密45・min gap 2706024412・決定のみ27）
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/outputs/fpp-verify.json
  role: data
  note: verify_fp.py 全検証結果（補題 D 252 クラス 0 件・Family V 候補 0・ブルート違反 0・w0 対照 237）
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/scripts/verify_d3.py
  role: verification
  note: 定理 D3 の機械検証（addendum-1・独立約数走査による表面クラス特定・m ≤ 10⁶・決定的）
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/outputs/d3-verify.json
  role: data
  note: D3 検証結果（表面 45 クラス[族A 15・族B 30]・rung 0 件・センサス 253 記録 0 件・PASS）
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/outputs/xcheck2-bigexact2.json
  role: data
  note: addendum-2 の18クラス（|B| ≤ 3000）min_span 交差検証 18/18 一致（span_exact 累計 58/58）
- path: research/experiments/gap8-vertical-reduction-lemmaD-1900z-20261218/outputs/d3-verify-c1915.json
  role: data
  note: addendum-3: 1915z case D センサス（m ≤ 10¹²・734 クラス）に対する D3 交差検証（0 件・PASS）
- path: research/log/2026-12-18-vertical-reduction-5th-ce-1900z.md
  role: log
  note: セッション記録（s11 高速レーン・1840z open (f'')/(a') の解決・open items）
---

## 命題

1. **定理 T**（全称・手証明）: w2 クラスで D ≤ W+2 なら、ある rung r が
   h(r) = W/2 を満たし、D を達成する 5 点集合の y 極値は (r, ±W/2)。
2. **系 T'**（全称）: 修正予想「w2 ⟹ gap ≥ 4」⟺「w2 クラスに
   Family V 実現（2h = W・span_rot ≤ W+2）が存在しない」。
3. **補題 D → 定理 D3**（全称）: k 奇・m 奇・m² = (4k²+1)(w²+4) なら
   r² + w² = m² なる整数 r は存在しない（補題 D は w > 2k 仮定付き・
   addendum-1 の D3 は mod 8 論証で全奇数 w に拡大・族A/B 区別不要）。
4. **系 (f'')・(f''-surface)**（全称）: Pell 面のクラス（族A・族B とも）で
   W = 2w ⟹ D ≥ 2w+4。
5. **(a')**（有限・決定的）: 72 新クラス（k=19 列 n = 95..113・
   新カラム10本・既存15カラムの 1e21→1e24 延伸）に第5反例なし。

## 対象範囲

1–4 はすべての奇数 m の type c コセット B について全称（量化に上限なし）。
5 は列挙した有限範囲のみ（k=19 列 n ≤ 113・m ≤ 1.6e25、新カラム m ≤ 1e24、
延伸 1e21 < m ≤ 1e24）。s=293/365/445 の最初のクラス
（m ≈ 2.2e24/2.0e25/1.5e26）は範囲外。

## 現在の根拠

1–4 は proof.md の初等手証明（W2y・XR・補題 0 は既証を引用）。
機械検証（verify_fp.py・決定的）: 補題 D 252 クラス直接検査 0 件・
定理 T の含意違反 0（m ≤ 20000 全 6762 クラスの独立ブルート再計算）・
反例4クラスで W = 2w・D = W+4・gap = 4・補題 D の整合 4/4。
span_exact（整数二分探索）と min_span（候補全列挙）は独立アルゴリズムで
1840z 厳密センサス 40/40 一致。5 は famA_extend2.py の決定的列挙
（Miller-Rabin 基底固定・Pollard rho 固定 c）。

## 限界

- 26 ge 側決定のみクラスの gap ≥ 4 は addendum-2（bigexact2・厳密 W/D 計算）
  で解決済み。72 新クラスはすべて厳密値付きで gap ≥ 4 が直接証明される。
- 定理 T は w2 スコープ。w0 の gap ≤ 2（対称弧機構・237 クラス）は
  垂直 rung を持たず、系 S'（K2633）の対照例。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
