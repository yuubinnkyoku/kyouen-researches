---
id: K2258
title: "包含階層定理（全称・全 d≥2・全 s₀∈ℤ・完全証明）: P_0={W₁}・P_{i+1}=pred(P_i)∖(P_0∪…∪P_i)（各層の新規 landing）と定義するとき、μ_j witness はすべて P_1∪…∪P_{j−1} に属する（j≥2）。証明: μ_j witness X の内向き交換の着地 Y は norm(Y)∈{μ₁,…,μ_{j−1}}・Y=W₁ なら X∈P₁・そうでなければ帰納法で Y∈P_1∪…∪P_{j−2} かつ pred(P_m)⊆(∪_{m'≤m}P_{m'})∪P_{m+1}（層構成の定義）より X∈P_1∪…∪P_{j−1}。帰結: μ_j = min{norm(X): X∈P_1∪…∪P_{j−1}, norm>μ_{j−1}} が有限構造計算（層別 BFS・窓列挙なし）で完全決定できる。μ₄ 完全決定（機械確定・d=2..30 構造+d=2..8 スペクトル）: k=0: 8d・m=1: 12(d=2)/8d−8(d≥3)・m=2: 16(d=2,k=d)/12(d=3)/4d+2(d≥4)・m=3: 4d+2(d=3,k=d)/12(d=4)/4d−6(d≥5)・k=d(d≥4): 4d・4≤m≤d−1: 4m(3m≤2d または 3m=2d+2)/4d−2m(3m=2d+1)/4m−4(3m>2d+2)。P_1/P_2 由来の導出は K2257 の証明済み経路表から・残る昇格課題は P_3 が min(P_1∪P_2 の >μ₃ 最小) を厳密に下回らないことの全称化（d=2..30 で反例ゼロ・0/928）。μ₅ も深さ4層で μ₂..μ₅ すべてスペクトル一致（d=2..6・40 レジッド）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- containment hierarchy theorem (universal, fully proved): with P_0={W1} and P_{i+1} = pred(P_i) minus all earlier layers (new landings per level), every mu_j witness (j>=2) lies in P_1 u ... u P_{j-1}; proof by induction on j using K2255 corollary 1 (every non-W1 set has a norm-decreasing exchange), K2250 (W1 unique), and the layer identity pred(P_m) subseteq (union of layers up to m) u P_{m+1}; corollary: mu_j = min{ norm(X) in P_1 u ... u P_{j-1} with norm > mu_{j-1} }, a finite structural computation (layered BFS, no windowed enumeration)
- mu4 complete determination (machine-established: structural d=2..30, 928 residues; spectrum d=2..8, 70 residues; closed form verified in range): mu4 - mu1 = k=0: 8d; m=1: 12 (d=2) / 8d-8 (d>=3); m=2: 16 (d=2, k=d) / 12 (d=3) / 4d+2 (d>=4); m=3: 4d+2 (d=3, k=d) / 12 (d=4) / 4d-6 (d>=5); k=d (d>=4): 4d; 4<=m<=d-1: 4m if 3m<=2d or 3m=2d+2, 4d-2m if 3m=2d+1, 4m-4 if 3m>2d+2 (m = min(k,2d-k); mirror-symmetric)
- mu4 derivation status: the P_1 part (values 2k, 2(2d-k), 2(2d+1)) and the P_2 part (all landing increments of A/B/C routes) follow from K2257's proved route tables; the remaining gap for universal promotion is the conjecture that P_3 never lies strictly below min over P_1 u P_2 above mu3 — verified d=2..30 with zero counterexamples (0/928 residues); P_3 elements only ever TIE the mu4 value (e.g. d=3 k=0 and k=d cases add P_3 witnesses at the same value)
- mu4 witness statistics (d=2..30): layer-1-only residues 123, layer-2-only 741, ties across layers 64; witness count 1: 809, 2: 114, 3: 4, 4: 1 residues; at 3m=2d the two sources 4m (A-route landing (0,k-1)) and 4d-2m (=b, P_1) coincide, giving 2 witnesses
- mu5 confirmation: depth-4 layered BFS reproduces mu2..mu5 for d=2..12 structurally (154 residues) and matches full spectrum enumeration for d=2..6 (40 residues, margin 200) — the layered BFS is a complete low-spectrum algorithm for the fixed-sum family
- boundary structure of the general branch (4<=m<=d-1): mu3 = min(4d-2m, 4m-4) switches at 3m = 2d+2; mu4 = 4m while E1-route (4m-4) is the mu3 witness (3m <= 2d), then b = 4d-2m takes over in the sliver 3m in {2d, 2d+1} (at 3m=2d it ties 4m), then 4m-4 once b becomes the mu3 witness (3m > 2d+2); at 3m = 2d+2 exactly, 4m-4 = b = mu3 so mu4 = 4m
- verification: H1+H2 layered mu2/mu3 vs K2251/K2257 closed forms (d=2..15, 238) ALL PASS; H3 spectrum mu2..mu4 vs layers (d=2..8, 70, margin 170) ALL PASS; C1 mu4 closed form vs layered BFS (d=2..30, 928) ALL PASS; C2 P3-never-strictly-below (d=2..30) 0 counterexamples; C3 spectrum mu2..mu4 (d=2..8, 70) ALL PASS; mu5 structural (d=2..12, 154) + spectrum (d=2..6, 40) ALL PASS; mu4_table closed-form integration d=2..15 ALL PASS
- independent_check (0915z fastlane session, second independent derivation system): this session derived the same mu4 closed form independently (explicit P1 member-shape block formulas + two-step value lists, A/B/C/D comparison) BEFORE reading K2258; post-publication cross-check: K2258 formula (transcribed verbatim) == independent generator == simplified piecewise for d=2..200 (40198 residues) fails=0; P_3-never-strictly-below containment extended from d=2..30 to d=2..100 (10098 residues, 0 counterexamples) — mu4 now machine-established for d<=100; closed form vs complete outward-closure BFS extended to d=2..30 (d=21..30, 510 residues, plus d=2..20 in-kit); mu3 masking theorem independently confirmed: independent value-list mu3 == pre-erratum published formula min(P1_2, R_old) for d=2..60 (3658 residues) fails=0, so the erratum masked regions never affected R/mu3; artifacts: research/experiments/parabola-ddim-moment-curve-s0-mu4-xcheck-0915z-20261213/
relations:
- type: extends
  target: K2255
  note: "帰結1（W₁ 以外は減少交換を持つ）の帰納による多段化。μ₃ 包含（P₁∪P₂）の一般化"
- type: extends
  target: K2257
  note: "μ₃ 決定の次の段。μ₄ の P_1/P_2 部分は K2257 の証明済み経路表（A/B/C の交換全列挙）から導出"
- type: related
  target: K2251
  note: "μ₂（j=2 の基底ケース）は K2251 と同一の包含であった"
- type: related
  target: K2249
  note: "s₀=0 の第4値以降との接続: k=d 列（d≥4: μ₄−μ₁=4d）は K2249 の第4値と突合可能（次課題）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu4_hierarchy_check.py
  role: verifier
  note: "H1–H3（層別 μ₂/μ₃/μ₄ vs 閉形式・スペクトル）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu4_closed_check.py
  role: verifier
  note: "C1–C3（μ₄ 閉形式・P_3 非厳密下回り・スペクトル）ALL PASS・mu4_gap 閉形式関数"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu5_check.py
  role: verifier
  note: "μ₅（深さ4層）構造 d=2..12 + スペクトル d=2..6 ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/mu4_table.py
  role: verifier
  note: "μ₄ 表生成器（d=2..15・閉形式整合 ALL PASS）"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/mu4_table.tsv
  role: output
  note: "全レジッド μ₄ 表（238 行・層帰属・witness 数つき）"
- path: research/experiments/parabola-ddim-moment-curve-s0-mu4-xcheck-0915z-20261213/
  role: verifier
  note: "独立第2系統クロスチェックキット: X-A/B 閉形式一致 d=2..200・包含拡張 d=2..100・フルBFS d<=30・μ₃マスキング確認 d=2..60、すべて ALL PASS（mu4_xcheck_k2258.py・mu4_final_check.py・mu4_table.py・mu4_scan.py）"
