id: K2259
title: "μ₅ 完全決定（機械確定・d=2..50 構造 2597 レジッド + d=2..6 スペクトル 45 レジッド・閉形式つき）: μ₅−μ₁ は k=0: 8d+4・m=1: 14(d=2)/8d−4(d≥3)・m=2: 14(d=3)/20(d=4)/4d+8(d≥5)・m=3: 16(d=4)/4d+2(d≥5)・k=d: 20(d=2)/18(d=3)/4d+2(d≥4)・一般分支 4≤m≤d−1: min{4m, 4d−2m, fam(m), [4d if m=d−1]} のうち μ₄ 超過最小値・fam(m)=24(m=4,5)/30(m=6)/6m−12(m≥7)。fam 系 witness は明示構成（m≥7: window [−d−1,d] ホール {−d+2, m−d−3}・m=6: window [−d−2,d] ホール {−d−1,−d+1,−d+3}・m=5: ホール {−d−1,−d+1,−d+2}・m=4: window [−d−3,d] ホール {−d−2..−d+1} 4連続）で増分 6m−12 等を直接検証。唯一の例外ケース (d=5,m=4)→20 は右拡張系（window [−d,d+1]・ホール {d−m,d−1}・増分 4d・m=d−1 でのみ存在）が最小になることで説明"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- mu5 complete determination (machine-established; NOT yet universal): closed form for mu5 - mu1 verified against exact layered BFS (exact by the containment hierarchy theorem K2258, which is universally proved) for d=2..50, all 2597 residues, plus independent full-window spectrum enumeration d=2..6 (45 residues, margin 200); closed form: k=0: 8d+4; m=1: 14 (d=2) / 8d-4 (d>=3); m=2: 14 (d=3) / 20 (d=4) / 4d+8 (d>=5); m=3: 16 (d=4) / 4d+2 (d>=5); k=d: 20 (d=2) / 18 (d=3) / 4d+2 (d>=4); general branch 4<=m<=d-1: mu5 = min{ v in {4m, 4d-2m, fam(m)} with v > mu4, plus 4d when m=d-1 }, fam(m) = 24 (m=4,5) / 30 (m=6) / 6m-12 (m>=7); mu4 per K2258 closed form (4m-4 if 3m>2d+2, 4d-2m if 3m=2d+1, else 4m)
- fam-family explicit witnesses (verified as valid sets with the claimed increments, 1127 construction checks d=2..50): m>=7: window [-d-1, d] (2d+2 consecutive) minus holes {-d+2, m-d-3}, increment 6m-12 (holes ordered iff m>5; 6m-12 > 4m = mu4 iff m>6, so for m>=7 this is a genuine mu5 candidate); m=6: window [-d-2, d] minus holes {-d-1, -d+1, -d+3}, increment 30; m=5: window [-d-2, d] minus holes {-d-1, -d+1, -d+2}, increment 24; m=4: window [-d-3, d] minus holes {-d-2..-d+1} (4 consecutive), increment 24; the m=d-1 right-extension family window [-d, d+1] minus holes {d-m, d-1} (sum constraint forces m=d-1) has increment 4d and wins only at (d=5, m=4) -> 20, the single exception to the fam-based formula in the whole d=2..50 scan
- derivation logic (general branch): where mu4 = 4m-4 (E1 region, 3m>2d+2) or mu4 = 4d-2m (slit 3m=2d+1), the next value is the A-family 4m; where mu4 = 4m (3m<=2d or 3m=2d+2), the candidates above mu4 are the b-family 4d-2m (only when 2d>3m, i.e. 4d-2m>4m) and the fam-family; the boundary structure mirrors mu3/mu4: 4d-2m wins in the transition band just above 3m=2d (e.g. m=11: d=17,18 give 46,50 = 4d-2m; m=13: d=20..22 give 54,58,62), fam wins for larger d; at 4d-2m = fam both coincide (e.g. m=7 d=11: 30; m=9 d=15: 42; m=12 d=21: 60)
- small-m branches: m=1: 8d-4 (d>=3), m=2: 4d+8 (d>=5), m=3 and k=d: 4d+2 (d>=5 / d>=4), k=0: 8d+4 (all d>=2) — these involve deep-window families (the m<=3 and k=0/k=d witnesses sit in layers 1-4 with 4d-scale increments); small-d exceptions: (d=2,m=1): 14, (d=3,m=2): 14, (d=4,m=2): 20, (d=4,m=3): 16, (d=3,k=d): 18, (d=2,k=d): 20
- verification: C1 closed form vs layered BFS d=2..50 (2597 residues, run in 3 chunks 2..20 / 21..40 / 41..50) ALL MATCH; C2 closed form vs independent full-window spectrum enumeration d=2..6 (45 residues, margin 200) ALL MATCH; C3 fam-family and right-extension explicit constructions valid with claimed increments (1127 checks) ALL PASS; note the layered BFS is EXACT for mu5 by theorem G (K2258): mu5 witnesses lie in P_1 u ... u P_4, so C1 is a full determination computation, not a heuristic
- promotion gap (to universal): the closed form is machine-established for d<=50; universal promotion requires (a) the P_4-never-strictly-below analysis analogous to the P_3 gap in K2258, and (b) proofs that the fam/b/A families exhaust all layer values above mu4; the witness statistics and family constructions here are the raw material for that proof
relations:
- type: extends
  target: K2258
  note: "包含階層定理（全称）により層別 BFS は μ₅ に対して厳密（witness ∈ P_1∪…∪P_4）。μ₄ 完全決定の次の段"
- type: extends
  target: K2257
  note: "μ₃ の経路表（A/B/C 系）の μ₅ への多段化。b 系 4d−2m と A 系 4m は μ₃/μ₄ と同じ家族"
- type: related
  target: K2251
  note: "μ₂ のレジッド構造（m=min(k,2d−k)・鏡映対称）を引き継ぎ"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu5_closed_check.py
  description: "μ₅ 閉形式検証器（C1 層別 vs 閉形式 d=2..50・C2 スペクトル d=2..6・C3 fam 系明示構成）"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/mu5_closed_check.log
  description: "C1/C2/C3 ALL PASS（2597+45+1127 チェック）"
