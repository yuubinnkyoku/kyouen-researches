---
id: K2263
title: "浅い包含階層（shallow containment・j=4..7 有限機械検証・全称は予想）: K2258の包含階層定理は μ_j witness ∈ P₁∪…∪P_{j−1}（深さ≤j−1）を保証するが、実際の μ_j witness は j≥4 では一貫して**1層浅い** P₁∪…∪P_{j−2} にいる。検証: j=4 は d≤100（10098レジッド・μ₄未満の深さ3集合なし・C3/X5）・j=5 は d≤30（928レジッド・witness深さ≤3）・j=6 は d≤30（928レジッド・witness深さ≤4）・j=7 は d≤20（418レジッド・第7Distinct値が深さ5と深さ6で完全一致・shallow-fails=0）。j=2,3 は上限どおり（μ₃は深さ2=j−1が必要なレジッドあり）。全称予想: すべての j≥4・d≥2・s₀ で P_{j−1} は μ_j を厳密に下回る値を持たない。証明の見立て: μ_j witness (j≥4) は常に μ_{j−1} 未満に着地する内向き交換を持つことを示せば K2258 の帰納法から1層強まる。帰結: μ_j の完全計算が深さ j−2 のBFSで済む。あわせて μ₇ 完全決定（機械確定・d=2..20・418レジッド・深さ6 capつきBFS+自己検証・0845z層別実装と d=2..12・154レジッドで交叉一致・閉形式なし）"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-mu7-shallow-0915z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- shallow containment hierarchy (machine-verified for j=4..7; universal status: conjecture): the K2258 containment bound (mu_j witness in P_1 u ... u P_{j-1}, depth <= j-1) is systematically loose by one layer for j >= 4: verified j=4 for d<=100 (10098 residues, no depth-3 set below mu4, C3/X5 checks), j=5 for d<=30 (928 residues, mu5 witnesses at depth <= 3), j=6 for d<=30 (928 residues, mu6 witnesses at depth <= 4), j=7 for d<=20 (418 residues, 7th distinct value identical at maxdepth 5 and 6, shallow-fails 0); j=2 and j=3 genuinely need the full bound (mu3 witnesses at depth 2 = j-1 exist); conjecture: for all j>=4, d>=2, s0, the layer P_{j-1} never strictly penetrates below mu_j; proof sketch: show every mu_j witness (j>=4) has an inward exchange landing strictly below mu_{j-1}, then the K2258 induction strengthens by one layer; practical consequence: mu_j exact computation needs only depth j-2 BFS (one layer less state)
- mu7 complete determination (machine-established; NO closed form yet): all mu7 - mu1 values computed exactly for d=2..20 (418 residues) by depth-6 capped BFS (the K2258 bound, exact by the monotone-chain argument) with per-residue self-verification at cap=mu7 (fails=0); cross-validated against the 0845z layered implementation (fetched verbatim, depth-6 layers, run unmodified) for d=2..12 (154 residues, fails=0); structural observations (empirical): m=0: 12d-6 (d>=4); m=1: 8d+2 (d>=4); m=2: 8d-8 (d>=6); m=3: 4d+10 (d>=7); m=4: 4d+2 (d>=9); m=5,6,7: 40; m=8: 42; m=9..11: 54/56/60 with d-dependent transitions; closed form remains open
- promotion gap: (a) universal proof of the shallow containment (the inward-exchange-below-mu_{j-1} lemma); (b) mu7 closed form (family analysis); (c) mu8 and beyond (each +1 depth roughly triples BFS state; the shallow conjecture, if proved, saves one layer per j)
- j=8 extension (same session, addendum): the shallow check extends to j=8 — 8th distinct value identical at maxdepth 6 and 7 for d=2..15 (238 residues, shallow-fails=0, per-residue self-verification fails=0); mu8 complete determination (machine-established, NO closed form): all mu8 - mu1 values for d=2..15 (238 residues) by depth-7 capped BFS with cap=mu8 self-verification; structural observations empirical: m=0: 12d (d>=6: 72,84,96,108,120,132,144,156,168,180 = 12d), m=1: 8d+4 (d>=6), m=2: 8d-4 (d>=6), small-m and transition bands in mu8_table.tsv; artifacts: mu8_scan.py + mu8_table.tsv in the same kit
- j=8 range extension AMEND (1235z session, K2274): the j=8 shallow check is extended from d<=15 to d=2..100 — depth-6 and depth-7 7th-smallest increments identical on ALL 10098 registers (shallow-fails=0, per-residue self-verification fails=0, published-cap cross-check capdiff=0 for d<=20, published d<=15 table reproduced 238/238); moreover mu8 is now FULLY determined d=2..100 with a complete value model (Ehat u F_pub u F_W2 u F_W3 u 2 sporadics, 7th smallest, 10098/10098) and branch closed forms m=0..4 — the "NO closed form" status of the d<=15 addendum is superseded by K2274 (closed forms m=0..4 exact; m>=5 by triangle merge M8; transition-band region description with tau7 staircase)
relations:
- type: extends
  target: K2258
  note: "包含階層定理の実測での1層強化（j≥4）。全称は予想・証明課題"
- type: extends
  target: K2262
  note: "μ₆決定で観測した「1層浅い」現象の j=7 への拡張検証と μ₇ 決定"
- type: related
  target: K2257
  note: "μ₃（j=3）は深さ2=j−1 が本当に必要で、shallow パターンは j≥4 から始まる"
- type: related
  target: K2274
  note: "j=8 shallow の d≤100 拡張と μ₈ 完全決定（本項のaddendumを大幅に拡張）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-mu7-shallow-0915z-20261213/scripts/mu7_scan.py
  role: verifier
  note: "深さ6 capつきBFS+自己検証+深さ5とのshallow比較（d=2..20・418レジッド）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-mu7-shallow-0915z-20261213/scripts/mu7_xcheck_parallel.py
  role: verifier
  note: "0845z層別実装（深さ6）との交叉（d=2..12・154レジッド）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-mu7-shallow-0915z-20261213/output/mu7_table.tsv
  role: output
  note: "全レジッド μ₇ ギャップ表（418行・深さ5値+shallowフラグつき）"
