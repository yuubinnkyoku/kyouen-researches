---
id: K2630
title: "補題 W2y（w2 in-zone 構成の y 支配・全称・初等）+ 補題 E2（edge 構成 deep シングルの δ = |s_x−c| 公式・全称・初等）+ edge チャネル脅威の 4 Diophantine 条件への完全帰着 + m=1325（W ≡ 0 mod 4・gap=4）による w2 仮定の本質性確定"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- Lemma W2y (universal, elementary, hand proof): in a W = 2 mod 4 class, every in-zone 5-subset (span <= W+6) has span = range_y strictly > range_x and range_y = 2 mod 4. Proof: span in {W, W+2, W+4, W+6} is 2 mod 4, while range_x = 0 mod 4 (all points of B have x = 0 mod 4, K2623 Lemma 0), so span = max(rx, ry) forces ry > rx and span = ry. Machine: 160/160 in-zone w2 edge configs (20k) + all-type 2840 configs
- Lemma E2 (universal, elementary, hand proof): an edge config (two vertical mirror pairs at rungs p, q with heights hp, hq, plus one single (sx, sy)) whose rung u/v intervals [x-h, x+h] NEST (containing rung (c, H), H = max height, |p-c| + h <= H) with a DEEP single (b = |sy| > H) and span = range_y (automatic in w2 in-zone by W2y) satisfies span_rot = b + H + |sx - c| and delta = |sx - c|. Proof by 3-case analysis on a = sx - c vs (H-b, b-H); y-mirror normalization sy < 0 (swaps u/v, preserves span_rot). Corollary E2': in w2 in-zone, delta = |sx-c| = 0 mod 4, delta != 0 (sx = c would make the single coincide with a pair point), so delta >= 8 iff the single is NOT on the rung adjacent to the container; the only delta <= 6 possibility is |sx - c| = 4 with span = b + H in {W, W+2}
- Complete case parametrization of the edge channel (hand-derived, machine-verified formulas): with shallow single (b <= H), range_y = 2H and (in w2) span = 2H: case S0 (box-inside: c-H <= sx-sy, sx+sy <= c+H, diamond |sx-c| + b <= H) gives span_rot = 2H, delta = 0, threat iff 2H in {W, W+4} (2H = W is a failure config); case S+ (box-outside) gives span_rot = |sx-c| + b + H, delta = |sx-c| + b - H, threat iff |sx-c| + b in (H, H+6] and 2H <= W+6; case X (CROSS, no nesting) has span_rot >= |p-q| + hp + hq (pair-only lower bound, from both rungs). Hence in w2 classes the edge channel threatens iff one of 4 explicit Diophantine conditions holds: (D) |sx-c| = 4 and b+H in {W, W+2}; (S0) 2H in {W, W+4}; (S+) |sx-c| + b in (H, H+6] and 2H in {W, W+2, W+4}; (X) |p-q| + hp + hq <= W+6
- Machine verification (a4_edge_e2_verify.py -> a4-edge-e2.json): (A) all 160 in-zone edge configs of w2 classes m <= 20000 are case D (nested, deep, box-outside) with span = range_y 160/160 and delta = |sx-c| exact 160/160 (min delta 8 at m=425); (B) seeded sample beyond 20k (40 classes in (20k, 200k], 20 in (200k, 10^6]): 8/8 case D, formulas exact; (C) wide zone span <= W+40 at 20k: X 264 configs min margin 8 (m=29, delta=24), S0 8 configs (all m=425, margin 32), S+ ZERO; no case enters the in-zone margin <= 6; (D) W = 0 mod 4 contrast m <= 2000: in-zone delta <= 6 edge configs exist in exactly 2 classes: m=5 (W=8, case X, delta=4, span=W+2) and m=1325 (W=728, case D, |sx-c| = 4, delta=4, span=W); (E) all-class formula check m <= 2000 zone W+40: X bound 644/644 (tight 96), S+ span_rot 52/52, S0 span_rot = 2H 24/24, D delta 180/180 (all with span = range_y), D-adjacent 8/8 delta = 4
- m=1325 (W = 0 mod 4) SHARP INSTANCE: config {(-1320,+-115), (-1276,+-357), (-1272,-371)} has span = W = 728 (W-achiever), span_rot = 732 = D, gap = 4: the case-D threat condition (|sx - c| = 4, single on the rung adjacent to the containing rung) is REALIZED in-zone in a W = 0 mod 4 class, while absent from all w2 classes to 10^6. This proves the W = 2 mod 4 hypothesis is essential for the edge channel specifically (complementing m=5 X-type and the m=65 out-of-zone delta=0 instance), and sharpens the universal delta >= 8 counterexample list (previously m=65 edge delta=0 out-of-zone, m=5 top delta=6, m=85 other delta=4)
- Remaining open for universal edge-channel closure in w2: exclude the 4 Diophantine conditions under W = 2 mod 4. (D) reduces to b^2 - H^2 = 8(|c| - 2) (adjacent deep rung) with b + H = 2v, uv = 2(|c|-2), v odd, u = 4 mod 8; the conflict with the class minimum W is open. All four are supported by finite censuses (0 threats to 10^6; wide-zone margins X >= 8, S0 >= 32, S+ absent at 20k)
relations:
- type: extends
  target: K2629
  note: 追補 4 の「非隣接シングル edge 構成は存在するが δ ≥ 8 で無害」観察を補題 E2 で全称定理化し、脅威条件を 4 Diophantine 条件に完全帰着
- type: depends_on
  target: K2623
  note: 補題 0（x ≡ 0 mod 4・y 奇）が W2y・E2 の全称証明の基盤
- type: depends_on
  target: K2615
  note: span ≤ span_rot・脅威条件 span_rot ≤ W+6 の定式化（補題 1）
- type: related
  target: K2622
  note: m=1325 は W ≡ 0 mod 4 クラスの gap=4 実例として §9.7 の反例リストを拡充
artifacts:
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/proof.md
  role: proof
  note: §10 追補 5（補題 W2y・E2・S0/S+/X 公式・機械検証・m=1325・残る open）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/a4_edge_e2_verify.py
  role: verification
  note: 5 部構成 (A) 20k 全数 (B) 10⁶ サンプル (C) 広域ゾーン (D) W≡0 対照 (E) 全クラス公式検証
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/a4-edge-e2.json
  role: data
  note: 検証結果の全記録（違反 0）
- path: research/log/2026-12-18-coset-t1-gap-mechanism-1530z.md
  role: log
  note: 追補 5 のセッション記録
