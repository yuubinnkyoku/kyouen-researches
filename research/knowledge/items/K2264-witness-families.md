id: K2264
title: "普遍 witness 族定理（J/H/I）: 3 つの 2-exchange 族が μ₂..μ₇ の既知値列を生成する。補題J（ext-j 統合族）: window [−d−j, d] からホール {−d, −d−1, …, −d−j+1}（j 個）∪ {m−d−j} を除去、増分 2jm・有効 m≥j+1。補題H（ext-1 ペア族）: window [−d−1, d] からホール {−d+a, m−d−a−1} を除去、増分 2(a+1)(m−a)・有効 m≥2a+2。補題I（ext-2 トリプル族）: window [−d−2, d] からホール {−d−1, −d+b, m−d−b−2} を除去、増分 2(b+2)(m−b)・有効 m≥2b+3。いずれも全 d≥2・全レジッド（k=m 分支・鏡映で全レジッド）で成立する存在定理（純代数証明・機械検証 41502 構成・amendment 2 で補題R 右拡張族を追加）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- universal witness families (J/H/I): three explicit 2-exchange families of witnesses, valid for ALL d>=2 and ALL residues, with closed-form increments; each family member is obtained from the mu1 witness W1 = [-d,d] minus {m-d} by removing 2 elements and adding 2 elements (sum and cardinality preserved, so each is a valid s0-residue witness), and the norm increment is a pure algebraic computation in which the mean x̄ = s0/(2d) cancels
- Lemma J (ext-j unified family): window [-d-j, d] minus holes {-d, -d-1, ..., -d-j+1} (j holes) u {m-d-j}; equivalently W1 minus {-d, m-d-j} plus {-d-j, m-d}; increment 2jm, valid iff m >= j+1 (and m <= 2d+j); j=1 gives 2m (the mu2 witness family, K2251), j=2 gives 4m (mu4 general branch, K2258), j=3 gives 6m (mu7 deep core for m>=12)
- Lemma H (ext-1 pair family): window [-d-1, d] minus holes {-d+a, m-d-a-1}; equivalently W1 minus {-d+a, m-d-a-1} plus {-d-1, m-d}; increment 2(a+1)(m-a), valid iff m >= 2a+2; a=1 gives 4m-4 (mu3 E1 family, K2257), a=2 gives 6m-12 (mu5 fam(m>=7), K2259), a=3 gives 8m-24 (mu6 for m=8, mu5/mu6 boundary values)
- Lemma I (ext-2 triple family): window [-d-2, d] minus holes {-d-1, -d+b, m-d-b-2}; equivalently W1 minus {-d+b, m-d-b-2} plus {-d-2, m-d}; increment 2(b+2)(m-b), valid iff m >= 2b+3; b=1 gives 6m-6 (mu6 deep core for m>=10 — the "deep-core" value observed in K2262; also fam(m=5)=24 and fam(m=6)=30 of K2259), b=2 gives 8m-16 (mu7 for m=10,11)
- unification: the deep-core (region III, m large) values mu2..mu7 = 2m, 4m-4, 4m, 6m-12, 6m-6, 6m arise as J1, H1, J2, H2, I1, J3 — the known fam constructions of K2259 (fam(4)=J3, fam(5)=I1, fam(6)=I1, fam(m>=7)=H2) are all special cases; the K2262 mu6 observations (m=5: 30, m=6: 36, m=7: 36, m=8: 40, m=9: 48, m>=10: 6m-6) are all family values (J3, J3, I1, H3, I1=H3 tie, I1)
- sporadic m=6 family: window [-d-3, d] minus holes {-d-2, -d-1, -d+1, -d+2} = W1 minus {-d+1, -d+2} plus {-d-3, 6-d}; the sum constraint forces m=6 exactly (window sum -3(d+2), holes sum -4d, so witness sum = d-6); increment exactly 40 (constant in d, again x̄ cancels); valid d>=7; this is the mu7 witness for all m=6 residues in region III (76 residues d=12..50 in the K2265 scan)
- sporadic m=4 family (amendment, same session): window [-d-1, d+1] minus holes {-d+1, -d+3, d} = W1 minus {-d+1, -d+3, d} plus {-d-1, m-d, d+1} (a 3-exchange); the sum constraint forces m=4 exactly (holes sum = 4-d = m-d); increment exactly 4d+8 (x-bar cancels), valid d>=4; machine-verified 47 constructions d=4..50 (F5b); this family wins only at d=8, where 4d-2m = 24 = J3(m=4) duplicates and collapse the candidate set so 4d+8 = 40 enters as the 6th smallest — the (8,4) mu7=40 exception of the K2265 scan is thereby EXPLAINED (identified directly from the depth-1 witness (-9,-8,-6,-4,-3,-2,-1,0,1,2,3,4,5,6,7,9) = W1 minus {-7,-5,8} plus {-9,-4,9})
- Lemma R (right-extension family, amendment 2): window [-d, d+1] minus holes {2-u, d-1} where u = d-m; equivalently W1 minus {2-u, d-1} plus {-u, d+1} (2-exchange, sum preserved: (2-u)+(d-1) = (-u)+(d+1)); increment exactly 8d-4m-4 = 4d+4u-4 (x-bar cancels), valid for all u >= 1 (m <= d-1); u=1 (m=d-1) is exactly the K2259 right-extension family (increment 4d, the (5,4) exception); u=2 gives 4d+4 (the mu7 value for m=d-2 residues, e.g. (13,11): 56, (15,13): 64, (6,4): 28), u=3 gives 4d+8 (e.g. (20,17): 88); machine-verified 1081 constructions (F7, all 4<=m<=d-1, d=2..50); the witnesses sit at depth 1 (e.g. (13,11): window [-13,14] minus {0, 12})
- explicit 4d+2 construction (P1 third element of K2254, previously only a value): window [-d-1, d+1] minus holes {-d, m-d, d} = W1 minus {-d, d} plus {-d-1, d+1}; increment exactly 4d+2 for every 1<=m<=2d-1 (any residue), x̄ cancels; machine-verified for all 4<=m<=d-1, d=2..50 (1081 checks)
- proof method (all families): X = W1 \ R + A with |R|=|A|=2 and sum(R)=sum(A), so X is a valid witness of the same residue with the same mean x̄; increment = sum over pairs [(a - x̄)^2 - (r - x̄)^2] = sum of (a-r)(a+r-2x̄) over the pairing, and in each family the x̄ terms cancel identically, leaving a closed-form product (J: j(2d+j+2x̄) + j(2(m-d)-j-2x̄) = 2jm, etc.); the computation is 2-3 lines per family and is reproduced by machine verification of 41502 explicit constructions (F1: J 20825, F2: H 9500, F3: I 8924, F4p: 4d+2 1081, F5: m=6 sporadic 44, F5b: m=4 sporadic 47, F7: R 1081; all sets distinct 2d elements, sum = s0, increment = claimed formula), d=2..50 all residues
- epistemic status: the families are EXISTENCE theorems (proved universally): mu_j <= each family value in the valid range; the converse (that these families exhaust the small values, i.e. the family-min prediction) is a machine-verified computation for d<=50 (K2265), not yet a universal theorem
relations:
- type: extends
  target: K2251
  note: "μ₂ witness（増分 2m）は補題J の j=1 のケースとして統一"
- type: extends
  target: K2257
  note: "μ₃ の E1 系（4m−4）は補題H の a=1 のケースとして統一"
- type: extends
  target: K2258
  note: "μ₄ 一般分支（4m）は補題J の j=2 のケースとして統一"
- type: extends
  target: K2259
  note: "fam 系明示構成（fam(4)=J3・fam(5)=fam(6)=I1・fam(m≥7)=H2）を3族に統一"
- type: answers
  target: K2262
  note: "K2262 が昇格課題 (a) として挙げた family 解析への回答: μ₆ 観察値（m=5: 30・m=6: 36・m=7: 36・m=8: 40・m=9: 48・m≥10: 6m−6）は全て族値（4d−2m・J3・I1・H3・I1=H3・I1）"
- type: related
  target: K2263
  note: "0915z レーンの μ₇ d≤20・μ₈ d≤15 データと整合（μ₇ の m≥12 領域は 6m = J3）"
- type: extends
  target: K2254
  note: "P1 第3要素 4d+2 の明示 witness 構成（値のみから構成へ）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu_family_check.py
  description: "F1–F6 検証器（3族+m=6固有族+4d+2 の明示構成 40374 チェック・region III 予測・スペクトル交叉）"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/mu_family_check.log
  description: "F1–F6 ALL PASS（40374 構成・1350 レジッド予測・32 レジッド交叉）"
