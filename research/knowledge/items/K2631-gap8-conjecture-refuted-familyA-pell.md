---
id: K2631
title: "gap-8 予想の反例（K2623 open item 解決・偽）: 族A Pell パラメータ化による 3 決定的反例 m=7125677/114432865/14074311985（W ≡ 2 mod 4・D = W+4・gap = 4）+ case D の全称帰着（FA1–FA4）+ S0 隣接族の負 Pell 帰着（S0A）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- gap-8 conjecture (K2623 open: W = 2 mod 4 => D >= W+8) is FALSE. Three decisive machine counterexamples, all realizing the case-D Diophantine threat condition (K2630 section 10.5 (D)) in w2 classes: m = 7125677 (k=35, w=101785, W=203570=2w, D=203574=W+4), m = 114432865 (k=19, w=3010349, W=6020698, D=6020702), m = 14074311985 (k=19, w=370248451, W=740496902, D=740496906). All have W = 2 mod 4 and gap = 4 < 8. Smallest counterexample m = 7125677 > 10^6, consistent with the corrected complete census (K2629, 0 threats to 10^6)
- Threat config (edge channel, case D): {(c,+-H), (p,+-h_p), (s_x, -b)} with container rung (c, H), deep single on the inside-adjacent rung s_x = c-4, b > H, and exactly one B-rung beyond c (the nested pair rung p). span = b+H = 2w = W (range_y dominated), span_rot = W+4 (delta = |s_x-c| = 4, Lemma E2 formula). Exhibited explicitly for all three m
- Lemma FA1 (universal, elementary): a case-D deep single with |s_x - c| = 4 must be INSIDE-adjacent (s_x = c-4); s_x = c+4 gives b^2 - H^2 = -8(c+2) < 0, contradicting deep (b > H)
- Lemma FA2 (universal, elementary): in a w2 class every case-D threat has b = H mod 8 (family A) and span = b+H = W exactly. Proof: adjacent-rung equation (b-H)(b+H) = 8(c-2) with v_2(c-2) = 1 gives v_2(b-H) + v_2(b+H) = 4; w2 forces span = b+H = 2 mod 4 (Lemma W2y) hence v_2(b+H) = 1, v_2(b-H) = 3; span = W+2 would give W = 0 mod 4, excluded
- Theorem FA3 (universal, elementary, hand proof): family-A case-D structure lies on the Pell surface b-H = 8k (k odd), b+H = 2w (w odd), c = 2+2kw, H = w-4k, b = w+4k, s_x = 2kw-2, m^2 = (4k^2+1)(w^2+4); with 4k^2+1 = a^2 s (s squarefree, s = 5 mod 8 forced) the class satisfies the negative Pell equation w^2 - s e^2 = -4 with m = a s e (e odd). Conversely any solution with a nested rung p realizes span = 2w
- Corollary FA4 (universal): a w2 family-A class is case-D-threatened iff W = 2w (then D <= W+4, gap <= 4). W = 2w-2 is impossible (both = 2 mod 4)
- Complete family-A census (machine, decisive, finite, k <= 3000, m <= 10^12): 64 Pell classes enumerated (k=19 exhausts the odd-index Fibonacci family F_11..F_49, 14 classes); N_beyond histogram 0:49, 1:6, >=2:9; all 64 W/D computed exactly: exactly 3 counterexamples (the above), other w2 classes gap >= 224, no violations. The 3 remaining N_beyond=1 classes (m=77285, 2053414445, 661193074165) are killed by inner configurations (W < 2w)
- Lemma S0A (universal, elementary): an S0 threat (delta = 0, span_rot = 2H = W+4) with the single on the rung ADJACENT to the container reduces to the negative Pell equation u^2 - 13 n^2 = -1: outside-adjacent gives c = (3H-13)/2, b = H-6, m^2 = 13(u^2+1), m = 13n, u = (H-3)/2 = 2 mod 4 automatic; inside-adjacent is universally only m=5 (non-threat). Machine scan of the first 4 negative-Pell solutions (m = 65, 84305, 109427825, 142037232545 <= 1.5e11): all realize the S0 structure but all are killed (W = 0 mod 4, 2H != W+4), 0 threats
- Verification protocol for the 3 counterexamples: (i) WDfast window-search implementation cross-validated against full 5-subset enumeration on 26 feasible classes (exact match) and published values (m=425 W=206 D=214, m=1325 W=728 D=732, m=20905, m=85 failure etc.); (ii) pruned exhaustive 5-subset enumeration (independent algorithm): no subset with span < 2w nor span_rot < 2w+4; (iii) full Python reimplementation (independent language, native big ints): all three CONFIRMED with identical subset-scan counts (4612/1338, 36542/4148, 12804/2476); (iv) rung sets verified by 3 methods (Number Gaussian, BigInt Gaussian, direct x-scan with exact isqrt) — all identical (41 rungs each)
- Revised conjecture (open): W = 2 mod 4 => D >= W + 4 (gap >= 4). Consistent with the 10^6 census, the family-A complete census (gap = 4 exactly at the 3 classes), and the S0 scan. Open channels: family B with kills (W = b+H-2), S0 non-adjacent singles, S+/X channels, arc/other channels, family A beyond k > 3000 / m > 10^12 (k=19 Pell structure suggests further counterexamples exist)
relations:
- type: refutes
  target: K2623
  note: K2623 が open として記録した gap-8 予想（W ≡ 2 mod 4 ⟹ D ≥ W+8）を 3 反例で解決（偽）
- type: extends
  target: K2630
  note: K2630 §10.5 の 4 Diophantine 排除のうち (D) が w2 で実現することを示し、残る (S0)(S+)(X) は open のまま
- type: depends_on
  target: K2629
  note: 10⁶ 修正完全センサス（脅威 0）と整合（最小反例は m = 7125677 > 10⁶）
- type: depends_on
  target: K2615
  note: span ≤ span_rot・脅威条件 span_rot ≤ W+6 の定式化
artifacts:
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/proof.md
  role: proof
  note: §1 反例明示・§2 FA1–FA4 手証明・§3 Pell 列挙と完全センサス・§4 S0A・§5 検証プロトコル・§6 open
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/scripts/verify_ce.py
  role: verification
  note: Python 独立実装（rung 生成・枝刈り全列挙・脅威構成の直接計算・3 反例 CONFIRMED）
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/scripts/explore2.js
  role: enumeration
  note: 族A Pell 列挙（k ≤ 3000, m ≤ 10¹²・64 クラス・N_beyond 計算）
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/outputs/famA-census-wd.jsonl
  role: data
  note: 64 クラス完全 W/D センサス（反例ちょうど 3・他 w2 gap ≥ 224）
- path: research/experiments/gap8-refutation-familyA-1815z-20261218/outputs/counterexample-verification-python.json
  role: data
  note: Python 独立検証の全記録（3 反例 CONFIRMED・部分集合走査数 JS と一致）
- path: research/log/2026-12-18-coset-t1-gap-mechanism-1530z.md
  role: log
  note: 追補 6（1815z）のセッション記録
