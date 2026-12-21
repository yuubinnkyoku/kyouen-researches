id: K2265
title: "μ₆/μ₇ 完全決定（機械確定・d=2..50 構造 2597 レジッド・閉形式なし）+ region III family-min 予測モデル（K2264 の3族+既知族の候補集合の最小6個が μ₂..μ₇ を再現: d=2..50 で 1272 レジッド完全一致・amendment 2 後は J/H/I/R+既知族+sporadic(m) の完全候補集合で一般分支全域（region III+遷移帯+右端）全 2162 レジッド完全一致・例外なし）。μ₇ の deep-core 値: m=8: 42 (I1)・m=9: 54 (6m=J3)・m=10,11: 8m−16 (I2)・m≥12: 6m (J3)"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- mu6/mu7 complete determination (machine-established; NOT universal): full residue table d=2..50 (2597 residues, mu2..mu7 per residue, TSV) computed by the layered BFS (layers/mus_from_layers, depth 6), which is EXACT for mu7 by the containment hierarchy theorem K2258 (mu7 witnesses lie in P_1 u ... u P_6); cross-checked against the independent full-window spectrum enumeration (all_sets_norm_le, margin 250) for d=2..5, 32 residues, mu6 and mu7 ALL MATCH; extends K2262 (mu6, d<=30, 928 residues) to d<=50 and K2263 (mu7, d<=20, 418 residues) to d<=50; no closed form for the full residue table (transition bands + sporadics), consistent with K2262/K2263
- WHOLE-general-branch family-min prediction model (amendment 2, machine-verified d=2..50, 2162 general-branch residues 4<=m<=d-1, NO region restriction): mu2..mu7 = the 6 smallest distinct values of the COMPLETE candidate set {2jm : 1<=j<=m-1} u {2(a+1)(m-a) : m>=2a+2} u {2(b+2)(m-b) : m>=2b+3} u {4d-2m, 4d+2, 8d-4m-4} u {4d+8 if m=4} u {40 if m=6} (the J/H/I/R families of K2264 plus the known b-family, P1 third element, and BOTH sporadic families); verification: EXACT on ALL 2162 residues, other=0 — this covers region III (1350 residues), the transition band (2d < 3m), and the right edge (m = d-u) in one uniform statement, subsumes the structural part of the K2258 mu4 closed form and the K2259 mu5 closed form (including the (5,4) exception via R u=1 = 4d), and extends them to mu6/mu7 on the whole branch; amendment history: initial publication = region III only with 2 cataloged exceptions (1272 exact); amendment 1 = both exceptions explained (m=4/m=6 sporadic families), region III 1350/1350 exact; amendment 2 = Lemma R added, whole general branch 2162/2162 exact, amendment 3 (1045z) = data-only branches (m<=3, k=0, k=d) resolved by the all-register model of K2267
- deep-core mu7 values (region III, general branch): m=5: 40 (J4), m=6: 40 (sporadic m=6 family), m=7: 40 (I2), m=8: 42 (I1 = 6m-6), m=9: 54 (6m = J3), m=10: 56 (8m-16 = I2), m=11: 64 (I2), m>=12: 6m (J3); deep-core mu6 values (stable for d >= 2m-1): m=5: 30 (J3), m=6: 36 (J3), m=7: 36 (I1), m=8: 40 (H3 = 8m-24), m=9: 48 (I1 = H3 tie), m>=10: 6m-6 (I1) — reproducing and extending the K2262 observations to d<=50
- inside region III the b-family value 4d-2m still enters the 6 smallest when small, and the model covers these cases too since 4d-2m is a candidate: e.g. m=5: mu6 = 24 (d=8, I1) / 26 (d=9, 4d-2m) / 30 (d>=10, 4d-2m and J3 coincide at d=10, J3 for d>10); m=6: mu6 = 30 (d=10, I1) / 32 (d=11, 4d-2m) / 36 (d>=12, J3); the band 2d < 3m (outside region III) is data-only (full table in mu67_spectrum.tsv), not model-covered
- verification runs (amendment 2): F4 prediction check d=2..50 whole general branch (layered exact values vs complete-candidate model incl. Lemma R, 2162 residues: exact=2162, other=0); F7 Lemma R constructions 1081 checks ALL PASS; F5b m=4 sporadic family 47 checks ALL PASS; F6 spectrum cross-check d=2..5 (32 residues) mu6/mu7 ALL MATCH; single-process run mu_family_check.py 50, ALL PASS 0 errors
- promotion gap (to universal): (a) prove that on the general branch no witness family other than {J, H, I, R, b-family, 4d+2, sporadic(m=4), sporadic(m=6)} produces values below the 6th smallest (the K2264 families are existence theorems; exhaustiveness is open — machine-verified d<=50 only), (b) RESOLVED: the (8,4) sporadic is the m=4 family value 4d+8, (c) transition band RESOLVED by amendment 2 (Lemma R covers it; the model is uniform on the whole branch); (d) RESOLVED (1045z session, K2266/K2267): small-m branches (m<=3) and k=0/k=d branches are covered by the all-register model Ê∪F (K2267, exact on all 5037 registers d=2..70, extending this table to d=70), the single-exchange part Ê being classified exhaustively and universally by the taxonomy K2266; the remaining promotion gap is universality beyond the machine-verified range (d<=70)
relations:
- type: extends
  target: K2262
  note: "μ₆ データを d≤30 から d≤50 へ拡張（928→2597 レジッド・μ₂..μ₇ 全列）。K2262 の観察値と全点整合"
- type: extends
  target: K2263
  note: "μ₇ データを d≤20 から d≤50 へ拡張。0915z レーンの shallow containment（j=7 は深さ5で十分）とも整合（本データは深さ6で計算・過剰包含側）"
- type: depends-on
  target: K2264
  note: "予測モデルの候補集合は K2264 の3族（J/H/I）+ m=6 固有族 + 既知族（4d−2m・4d+2）"
- type: depends-on
  target: K2258
  note: "包含階層定理（全称）により層別 BFS は μ₇ に対して厳密（witness ∈ P_1∪…∪P_6）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/mu67_spectrum.tsv
  description: "μ₂..μ₇ 全レジッド表（d=2..50・2597 行・TSV）"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu_family_check.py
  description: "F4 予測検証（1350 レジッド・例外カタログつき）+ F6 スペクトル交叉を含む検証器"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/mu_family_check.log
  description: "F1–F6 ALL PASS"
