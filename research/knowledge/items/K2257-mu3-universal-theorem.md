---
id: K2257
title: "μ₃ 決定の全称化（定理昇格・全 d≥2・全 s₀∈ℤ・完全証明）: 真の経路表の有限場合分析により R(k) を完全決定。E1(k)〔A 経由〕: k=2: 4d+8・k=3: 12・k≥4: 4k−4（k=1 は経路なし）。E3(k)〔B 経由〕= E1(2d−k)（鏡映）。E2(k)〔C 経由・k=0 は E 経由〕: k=0: 8d−4・k∈{1,2d−1}: 8d−2・k∈{2,2d−2}: 4d+8・3≤k≤2d−3: min(4d+2k, 8d−2k)。エラッタ: K2256 の出版 E2 経路公式（k∈{1,2d−1}: 8d+2・3≤k≤2d−3: 4d+2+2min(k−1,2d−k+1)）はマスク領域で真値よりちょうど +4 過大（k∈{1,2d−1}: 真 8d−2・k≥d+1 側: 真 8d−2k）。マスキング定理: 偏差領域では常に min(E1,E3) < E2_true（k∈{1,2d−1}: E3 = 8d−8 < 8d−2・d+1≤k≤2d−3: E3 = 8d−4k−4 < 8d−2k・k=2d−3: E3 = 12 < 4d+6）⟹ R・μ₃・結合閉形式・witness 数への影響はゼロ。μ₃ − μ₁ = min(P1₂(k), R(k)) は全称定理として確定（K2250+K2251+K2254+K2255 の証明済み鎖＋本項の経路補題）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- universal mu3 theorem (all d>=2, all s0, fully proved): mu3 - mu1 = min(P1_2(k), R(k)); the promotion reduced (via K2255's proved containment) to the finite case analysis of the route table, completed here by hand with machine verification d=2..30 (928 residues) + spectrum d=2..8 (70 residues), ALL PASS
- witness normalization (translation invariance, K2252): m=0; W1 = [1,k] u [k+2,2d+1] (k>=1), [1,2d] (k=0); P1 witnesses (K2254, proved): k=0: E = {0} u [2,2d-1] u {2d+1} (inc 4d); k>=1: A = {0} u [2,k-1] u [k+1,2d+1] (inc 2k, k>=2 only), B = [1,k+1] u [k+3,2d] u {2d+2} (inc 2(2d-k), k<=2d-2 only), C = {0} u [2,k] u [k+2,2d] u {2d+2} (inc 2(2d+1))
- lemma E1 (complete enumeration of A's outward exchanges): k>=4: bottoms/tops {0,2,k+1}/{0,k-1,2d+1}, exactly 5 outward exchanges: (0,k-1) inc 2k [landing {-1} u [2,k-2] u [k,2d+1], NEW], (0,2d+1) inc 4d+4 [NEW], (2,k-1) inc 2k-4 [landing {0,1} u [3,k-2] u [k,2d+1], NEW], (2,2d+1) inc 4d [NEW], (k+1,2d+1) inc 2(2d-k+1) [landing = C, KNOWN, excluded]; min new = min(4k, 4k-4, 2k+4d, 2k+4d+4) = 4k-4 (since k < 2d+2). k=3: A = {0,2} u [4,2d+1]: 4 outward ((0,2) inc 6 [NEW], (0,2d+1), (2,2d+1), (4,2d+1) lands on C): min new = 2k+6 = 12. k=2: A = {0} u [3,2d+1]: 2 outward ((0,2d+1) inc 4d+4 [NEW], (3,2d+1) lands on C): min new = 4d+8
- lemma mirror: t -> -t (+ translation) maps A(k) <-> B(2d-k), C(k) <-> C(2d-k), W1(k) <-> W1(2d-k), preserving exchanges and increments; hence E3(k) = E1(2d-k)
- lemma E2 (complete enumeration of C's outward exchanges; no outward exchange of C lands on a known set): C\W1 = {0,2d+2}, W1\C = {1,2d+1} realized only by inward exchange (2d+2, 0); C\A = {k,2d+2}, A\C = {k+1,2d+1} realized only by inward (2d+2, k); C\B = {0,k+2}, B\C = {1,k+1} realized only by inward (k+2, 0) (k=2: also only inward (4,0)); hence all outward exchanges of C are NEW. 3<=k<=2d-3: bottoms/tops {0,2,k+2,2d+2}/{0,k,2d,2d+2}, 8 outward: (0,k) 4d+2k+4, (0,2d) 8d+4, (0,2d+2) 8d+8, (2,k) 4d+2k, (2,2d) 8d, (2,2d+2) 8d+4, (k+2,2d) 8d-2k, (k+2,2d+2) 8d-2k+4: min = min(4d+2k, 8d-2k). k=2: 7 outward (d>=3): min = min(4d+8, 8d-4) = 4d+8; d=2 (k=2=2d-2): 6 outward: min = 16 = 4d+8. k=1: C = {0} u [3,2d] u {2d+2}: 4 outward: (0,2d) 8d+4, (0,2d+2) 8d+8, (3,2d) 8d-2, (3,2d+2) 8d+2: min = 8d-2. k=0 (witness E): 4 outward: (0,2d-1) 8d, (0,2d+1) 8d+4, (2,2d-1) 8d-4, (2,2d+1) 8d: min = 8d-4. k in {2d-2, 2d-1}: mirror
- theorem assembly (universal): K2255 containment (mu3 witness in P1 u pred(P1), proved) + K2251 (mu2 witnesses all in P1, proved) + K2254 (P1 explicit with increase multiset, proved) + lemmas E1/mirror/E2 give R(k) universally; all pred(P1) elements have norm > mu2 and P1 elements > mu2 iff inc > mu2-mu1, hence mu3 - mu1 = min(P1_2(k), R(k)) for all d>=2, all s0; the combined closed form of K2256 is unchanged
- erratum vs K2256's published E2 route formula: published e2_route overestimates the true per-witness minimum by exactly +4 in two masked regions: k in {1, 2d-1} (published 8d+2, true 8d-2) and d+1 <= k <= 2d-3 (published 8d-2k+4, true 8d-2k); 436/899 residues for d=2..30; masking theorem (proved): in those regions min(E1,E3) < E2_true always, so R, mu3, the closed form, and witness counts are unaffected — consistent with V2'/V3'/V5' having passed in K2256
- machine verification (route_promotion_check.py): P1 per-route true minima vs hand formulas (d=2..30, 928 residues) ALL PASS; P2 R_direct = min of true routes ALL PASS; P3 published e1_route matches true E1 everywhere (no erratum) ALL PASS; P4 e2 deviation pattern exactly as predicted ALL PASS; P5 masking inequality in every deviation residue ALL PASS; P6 spectrum mu3 = min(P1_2, R) (d=2..8, 70 residues) ALL PASS
relations:
- type: extends
  target: K2256
  note: "μ₃ 決定の全称化（機械確定 → 定理）。K2256 の R・μ₃・閉形式・witness 数は不変"
- type: corrects
  target: K2256
  note: "K2256 の E2 経路公式は k∈{1,2d−1}（出版 8d+2 → 真 8d−2）と d+1≤k≤2d−3（出版 8d−2k+4 → 真 8d−2k）で +4 過大。マスキング定理により μ₃ 値への影響なし"
- type: related
  target: K2254
  note: "P1 の明示公式（証明済み）が witness 構造 A/B/C/E の基盤"
- type: related
  target: K2255
  note: "μ₃ 包含系（証明済み）が昇格を有限場合分析に帰着させる鍵"
- type: related
  target: K2251
  note: "μ₂ witness の完全決定（証明済み）が包含の証明に必須"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/route_promotion_check.py
  role: verifier
  note: "P1–P6（真経路表・R・E1 出版式整合・E2 偏差パターン・マスキング・スペクトル）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/route_promotion_check.log
  role: output
  note: "d=2..30・928 レジッド + スペクトル 70 の全ログ"
