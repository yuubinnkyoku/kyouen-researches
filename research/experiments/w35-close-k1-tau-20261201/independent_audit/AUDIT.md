# K1472–K1476 independent audit

- Generated: 2026-12-01T07:10:22.175333+09:00
- Scope: `research/knowledge/items/K1472` … `K1476` (five items)
- Method: read-only; YAML checked against `SCHEMA.md` + `VOCABULARY.yaml`; numeric claims compared with the four named experiment directories; independent recomputation under this directory (`a09_recompute.py`, `a10_nearmiss.py`, `a11_controls.py`, `a13_smallboards.py`).
- All quotes below are verbatim from the snapshot and were machine-checked (`quote_verified`).

## 1. Snapshot (SHA-256)

| item | bytes | SHA-256 start | SHA-256 end | stable |
|---|---:|---|---|---|
| K1472 | 11900 | `064305B16F74AC7E37431675FF0E77B13ABAB2829DA113120D304100272EE38F` | `064305B16F74AC7E37431675FF0E77B13ABAB2829DA113120D304100272EE38F` | yes |
| K1473 | 16239 | `537915D7053A564B59C196DEF64CAD6EA46A44A459F3D631FA5CFCF64137B5B4` | `537915D7053A564B59C196DEF64CAD6EA46A44A459F3D631FA5CFCF64137B5B4` | yes |
| K1474 | 7711 | `9C48B390CDDDFAFE0D9322D1F98CA12D25193DE02EE0B03C57CAB5CEFDB4D085` | `9C48B390CDDDFAFE0D9322D1F98CA12D25193DE02EE0B03C57CAB5CEFDB4D085` | yes |
| K1475 | 5519 | `AA2621F86801365B0D87E4B21A26E2567269AAAA162D2F7F94988C4DF376A7A7` | `AA2621F86801365B0D87E4B21A26E2567269AAAA162D2F7F94988C4DF376A7A7` | yes |
| K1476 | 5311 | `F79DC15D4D85979B6371227EA41C8D5B3CF630506705D057220B1992A2EED8ED` | `F79DC15D4D85979B6371227EA41C8D5B3CF630506705D057220B1992A2EED8ED` | yes |

All five hashes are unchanged between the start snapshot (2026-12-01T06:40:11+09:00) and the end snapshot. Quote verification: 0 failure(s).

## 2. Verdict

- Claims checked: **131** — MATCH 126, MISMATCH 3, UNVERIFIABLE 2.
- Overall: **PASS WITH FINDINGS**.

Item verdicts:

| item | kind/status | verdict | findings |
|---|---|---|---|
| K1472 | proposition/computed | PASS (1 scope) | '19 盤 ... 確定' overstates the partial W(3,7) row |
| K1473 | computation/computed | PASS (1 stale) | L234 says the m=3 total is 未計算, contradicted by L231/K1476 |
| K1474 | computation/computed | PASS (1 numeric) | 3-flip minimum is 64 globally, not 72 |
| K1475 | computation/computed | PASS | table pipes render broken; title typo 筛 |
| K1476 | computation/computed | PASS | none |

## 3. Claims vs artifacts

### K1472 — 定値交差スペクトル（CIS）— 2-設計は天井に届かない：中間の天井達成は 2-設計でない盤に限る

| id | line | verdict | claim | artifact / actual |
|---|---:|---|---|---|
| K1472-01 | 131 | **MATCH** | The measurement table has 19 board rows. | research/experiments/cis-constant-intersection-20261201/output/cis_small_boards.json; output/cis_ranks.json; independent_gq/result.json; independent_misc/result.json; w35-2ovoid-20261201/independent_w34/result.json; independent_w37/result.json — 19 data rows (18 fully determined + W(3,7) labelled '(部分)') |
| K1472-02 | 153 | **MATCH** | 13 trivial-CIS boards are 2-designs; the 6 non-trivial ones are not. | same table artifacts — 13 = 11 (PG/AG/Witt/M) + M(3),M(5); 6 = doily,W(3,3),W(3,4),rook,cube,W(3,7); 13+6=19 |
| K1472-03 | 146 | **MATCH** | Doily: v=b=15, k=3, rank 10, corank 5, CIS {0,1,2,3}, counts 1/6/6/1. | independent_gq/result.json (rank_A 10, corank 5, counts 1/6/6/1); independent recomputation — rank 10, corank 5, counts 1/6/6/1 |
| K1472-04 | 147 | **MATCH** | W(3,3): v=b=40, k=4, rank 25, corank 15, CIS {0,2,4}, counts 1/432/1. | independent_gq/result.json (rank_A 25, corank 15, counts 1/432/1) — rank 25, corank 15, counts 1/432/1 |
| K1472-05 | 148 | **MATCH** | 3x3 rook: v=9,b=6,k=3, rank 5, corank 4, CIS {0,1,2,3}, counts 1/6/6/1. | output/cis_ranks.json; independent_misc/result.json — rank 5, corank 4, counts 1/6/6/1 |
| K1472-06 | 149 | **MATCH** | Cube: v=8,b=12,k=4, rank 7, corank 1, CIS {0,2,4}, counts 1/2/1. | independent_misc/result.json (rank_A 7, counts 1/2/1) — rank 7, corank 1, counts 1/2/1 |
| K1472-07 | 150 | **MATCH** | W(3,4): v=b=85,k=5, rank 51, corank 34, CIS 0..5, counts 1/120/28800/28800/120/1. | w35-2ovoid-20261201/independent_w34/result.json (rank_A 51, corank 34, per_m counts) — rank 51, corank 34, counts match |
| K1472-08 | 151 | **MATCH** | W(3,7): v=b=400,k=8, rank 225, corank 175, CIS contains {0,2,4,6,8}; m=2,4 built. | w35-2ovoid-20261201/independent_w37/result.json (rank 225, corank 175, m=4 200 pts); w35-2ovoid-class-20261201/independent_w37_m2/result.json (m=2 100 pts, 93/128) — rank 225, corank 175; m=4 and m=2 explicit |
| K1472-09 | 133 | **MATCH** | Ranks 7/13/4/9 for PG(2,2), PG(2,3), AG(2,2), AG(2,3). | independent recomputation (a13_smallboards.py); no direct artifact records these four ranks — 7, 13, 4, 9 (full rank) |
| K1472-10 | 139 | **MATCH** | W_11/W_12/AG(3,2)/AG(4,2) rows: ranks 11/12/8/16 and trivial CIS. | independent_small_designs/result.json — W_11 rank 11, W_12 rank 12, AG(3,2) rank 8, AG(4,2) rank 16; counts {0,k}:1 |
| K1472-11 | 141 | **MATCH** | W_22/W_23/W_24 rows: ranks 22/23/24 and trivial CIS. | independent_w2223/result.json; independent_w24/result.json — W_22 rank 22, W_23 rank 23, W_24 rank 24; counts {0,k}:1 |
| K1472-12 | 144 | **MATCH** | M(3)/M(5) rows: ranks 10/26 and trivial CIS. | independent_misc/result.json — M(3) rank 10, M(5) rank 26; counts {0,k}:1 |
| K1472-13 | 125 | **MATCH** | W_24 moment j=2 yields 66t = 528 (t = 8). | independent_w24/result.json (lambda 77, lambda_3 21); recomputed — 77*C(3t,2)=759*C(t,2) => 66t=528; t=8 |
| K1472-14 | 125 | **MATCH** | W_24 moment j=3 yields 32t^2-285t+232=0; only t=0,8. | recomputed algebra — quadratic roots 8 and 29/32; the pre-division equation also has t=0, so integer solutions are {0,8} |
| K1472-15 | 127 | **MATCH** | W_22 t=3 is excluded by j=2: 231 != 275. | independent_w2223/result.json (lambda 5, r 21); recomputed — 77*3=231, 5*55=275 |
| K1472-16 | 126 | **MATCH** | W_22: j=1 (size integrality) excludes t=1,2,4,5. | independent_w2223/result.json (per_t excluded_by ['moment1'], \|S\|=11t/3 non-integral) — t b/r = 11t/3 non-integral for t=1,2,4,5 |
| K1472-17 | 176 | **MATCH** | GQ rank/nullity closed forms. | independent_gq/result.json and independent_w34/w37 results — q=2:10/5, q=3:25/15, q=4:51/34, q=5:91/65, q=7:225/175; v=rank+nullity |
| K1472-18 | 177 | **MATCH** | Doily spectrum 6,1^9,(-3)^5 and nullity 5. | independent_gq/result.json spectrum — 6^1, 1^9, (-3)^5; multiplicity of -3 is 5 |
| K1472-19 | 178 | **MATCH** | W(3,3) spectrum 12,2^24,(-4)^15 and nullity 15. | independent_gq/result.json spectrum — 12^1, 2^24, (-4)^15 |
| K1472-20 | 155 | **MATCH** | Cube has exactly 2 t=2 sets, the inscribed tetrahedra. | independent_misc/result.json (count 2; t2_solutions_are_the_two_inscribed_tetrahedra) — count 2; the two tetrahedra |
| K1472-21 | 156 | **MATCH** | Adding the 2 non-coplanar AG(3,2) planes raises rank 7->8 and removes the 2 t=2 sets. | independent_misc/result.json (AG(3,2) rank 8, counts {0:1,4:1}) — rank 8; t=2 count 0 |
| K1472-22 | 185 | **MATCH** | W(3,5) CIS = {0,2,3,4,6}. | independent_gq/result.json (t=1,5 zero); K1473 certificate — t=1 and t=5 exact 0; t=2,3,4 have solutions |
| K1472-23 | 184 | **MISMATCH** | The item determined all 19 boards by computation. | the item's own table: W(3,7) is '(部分)' with CIS only a superset — 18 boards determined; W(3,7) partial |

### K1473 — W(3,5) に 2-ovoid（52 点、全 156 直線とちょうど 2 点で交わる）を構成 — CIS(W(3,5)) = {0,2,3,4,6}

| id | line | verdict | claim | artifact / actual |
|---|---:|---|---|---|
| K1473-01 | 57 | **MATCH** | The set has 52 = 2(q^2+1) points. | cis.../output/w35_ovoid.json (size 52); recomputation — 52 points |
| K1473-02 | 58 | **MATCH** | Every one of the 156 lines meets S in exactly 2 points. | cis.../output/w35_ovoid.json (histogram {2:156}); recomputation — {2:156} |
| K1473-03 | 62 | **MATCH** | t=1 search: 1,253 nodes, 0 solutions. | w35-2ovoid-20261201/independent_audit/dfs_replication.json (t1 nodes 1253, solutions 0); independent_gq/result.json (t=1, 0 exact) — 1253 nodes, 0 solutions |
| K1473-04 | 60 | **MATCH** | t=2 search: 375,389 nodes, about 114 s, 1 solution. | independent_audit/dfs_replication.json (t2 nodes 375389, seconds 117.28, stop_after 1) — 375,389 nodes; 117.28 s recorded; 1 solution |
| K1473-05 | 66 | **MATCH** | CIS(W(3,5)) = {0,2,3,4,6}. | independent_gq/result.json; independent_q5/result.json (t=3 exists) — {0,2,3,4,6}; t=1,5 empty |
| K1473-06 | 74 | **MATCH** | Plane intersections are 7 on 52 planes and 12 on 104 planes. | w35-2ovoid-20261201/output/w35_2ovoid_characterisation.json; recomputation — {7:52, 12:104} |
| K1473-07 | 75 | **MATCH** | 52*31 = 1612 = 52*7 + 104*12. | recomputed arithmetic — 52*31 = 1612; 364 + 1248 = 1612 |
| K1473-08 | 78 | **MATCH** | k1 = 1+(q+1)(m-1) = 7 and k2 = m(q+1) = 12 at q=5,m=2. | recomputation — k1=7, k2=12 |
| K1473-09 | 79 | **MATCH** | For q=3,m=2 the same formulas give {5,8}. | recomputation; K1471 — k1=1+4=5; k2=2*4=8 |
| K1473-10 | 84 | **MATCH** | Induced graph: 52 vertices, 156 edges, 6-regular, triangle-free. | w35-2ovoid-20261201/output/w35_2ovoid_characterisation.json — vertices 52, edges 156, degrees 6, triangles 0 |
| K1473-11 | 86 | **MATCH** | Non-edge common-neighbour counts 528/504/138. | independent_count2/result.json; independent_partition/result.json (hist {0:684,1:504,2:138} incl. 156 collinear) — 684-156=528, 504, 138 |
| K1473-12 | 87 | **MATCH** | n2 = 138 (4-cycles 69 under the standard convention). | independent_count/result.json (four_cycles_standard_subgraph_count 69) — 138; 69 |
| K1473-13 | 89 | **MATCH** | Stored 2-ovoid stabiliser 4 in PSp (8 in Sp), orbit 1,170,000. | independent_orbits/result.json (stabiliser Sp 8 / PSp 4; orbit 1,170,000) — 8/4; 1,170,000 |
| K1473-14 | 91 | **MATCH** | Class-B 2-ovoid stabiliser 12, orbit 780,000. | independent_orbits/result.json (new2 and new3-5: Sp 12 / PSp 6; 780,000) — 12 (Sp) / 6 (PSp); 780,000 |
| K1473-15 | 118 | **MATCH** | \|Sp(4,5)\| = 9,360,000; \|PSp\| = 4,680,000. | independent_orbits/result.json (order_Sp45 9360000, order_PSp45 4680000) — 9,360,000 and 4,680,000 |
| K1473-16 | 120 | **MATCH** | Fixing 5 points gives 2,420 completions. | w35-2ovoid-20261201/independent_struct/result.json (completions 2420, search_complete true) — 2420 completions |
| K1473-17 | 121 | **MATCH** | Of 5 new 2-ovoids, 1 is in the stored orbit and 4 are not. | independent_struct/result.json (indices_in_same_orbit [0], other [1,2,3,4]) — 1 in, 4 out |
| K1473-18 | 122 | **MATCH** | A non-equivalent example has stabiliser 12 and orbit 780,000. | independent_struct/result.json (new_2ovoid_other_orbit 12; 780,000) — 12; 780,000 |
| K1473-19 | 131 | **MATCH** | W(3,5) has exactly 300 spreads. | w35-2ovoid-class-20261201/output/w35_spreads.json (spreads 300) — 300 |
| K1473-20 | 133 | **MATCH** | W(3,5) has no GQ(2,4) subquadrangle (MILP infeasible); (4,2) infeasible; (5,5) feasible. | w35-2ovoid-20261201/independent_struct/SUMMARY.md (HiGHS status 2 for (2,4) and (4,2); (5,5) feasible) — infeasible/infeasible/feasible |
| K1473-21 | 135 | **MATCH** | There are 806 2-spaces, 156 isotropic and 650 non-isotropic. | independent recomputation (a09_recompute.py) — 806; 156; 650 |
| K1473-22 | 136 | **MATCH** | Non-isotropic 2-space intersections: 88/168/138/168/88. | independent recomputation — {0:88, 1:168, 2:138, 3:168, 4:88} (sum 650) |
| K1473-23 | 146 | **MATCH** | The 3-split has S1,S2 with hist 684/504/138 and S3 with 780/312/234. | independent_partition/result.json — S1,S2 {0:684,1:504,2:138}; S3 {0:780,1:312,2:234} |
| K1473-24 | 148 | **MATCH** | S1 has exactly 4 disjoint 2-ovoids; a class-B 2-ovoid has 54. | independent_partition/complete_count.json (4); complete_count_from_classB.json (54) — 4; 54 |
| K1473-25 | 149 | **MATCH** | Both (A,A,B) and (B,B,B) partitions exist. | independent_partition/examples.json; complete_count_from_classB.json (B,B pairs count 28) — AAB example; BBB found |
| K1473-26 | 151 | **MATCH** | 520 collinear 3-subsets of S. | independent recomputation over all 806 PG(3,5) 2-spaces; K1475 closed form — 520 |
| K1473-27 | 153 | **MATCH** | Sum of C(\|S cap pi\|,3) over planes is 24,700. | independent recomputation — 24,700 |
| K1473-28 | 154 | **MATCH** | 21,580 non-collinear triples + 6*520 collinear = 24,700. | recomputed arithmetic (C(52,3)=22100; 24700-22100=2600=5*520; 22100-520=21580) — 21,580 + 3,120 = 24,700 |
| K1473-29 | 159 | **MATCH** | Full 1-point count used 10,880,977 nodes and 98 s. | w35-2ovoid-class-20261201/independent_count/result.json (nodes 10880977, seconds 98.062) — 10,880,977 nodes; 98.062 s |
| K1473-30 | 159 | **MATCH** | Total = 3 * 1,650,000 = 4,950,000. | independent_count/result.json (total_count 1650000, implied 4950000) — 4,950,000 |
| K1473-31 | 161 | **MATCH** | Python reproduction: 200 slices, 17,930 sets, p=1 rerun 1,650,000. | independent_count/result.json (n_starts 200, c/python 17930, solution_sets_equal; second_fixed_point 1650000) — 17,930; 1,650,000 |
| K1473-32 | 169 | **MATCH** | Five invariant classes with through-p and total counts. | independent_count/result.json invariant_histogram — 130k/650k/390k/390k/90k through p; 390k/1.95M/1.17M/1.17M/270k total |
| K1473-33 | 174 | **MATCH** | Stored class total 1,950,000 = 1,170,000 + 780,000. | independent_count/result.json (class_details); independent_orbits/result.json — 1,170,000 + 780,000 = 1,950,000 |
| K1473-34 | 201 | **MATCH** | The 684-distribution total splits as 1,170,000+780,000. | independent_orbits/result.json (orbit 0 1,170,000; orbit 2 780,000) — 1,170,000 + 780,000 |
| K1473-35 | 202 | **MATCH** | The 720-distribution total 1,170,000 splits 780,000+390,000. | independent_count/result.json (class 720 total 1,170,000); orbit 1 780,000 leaves 390,000 — 780,000 + 390,000 |
| K1473-36 | 203 | **MATCH** | At least 5 orbits of sizes 1,170,000/780,000/780,000/390,000/... | independent_orbits/result.json (3 orbits); independent_count/result.json (5 invariant classes) — 3 explicit orbits; at least 5 by class refinement |
| K1473-37 | 212 | **MATCH** | Through-point count N*52/156 = 1,650,000. | recomputed arithmetic — 4,950,000/3 = 1,650,000 |
| K1473-38 | 213 | **MATCH** | Through-collinear-pair count = 330,000. | recomputed arithmetic (156 lines * C(6,2)=2340) — 4,950,000/15 = 330,000 |
| K1473-39 | 214 | **MATCH** | Through-noncollinear-pair count = 594,000. | recomputed arithmetic (C(156,2)-2340=9750; 52*6/2=156 collinear, 1170 non-collinear) — 4,950,000*0.12 = 594,000 |
| K1473-40 | 218 | **MATCH** | Counting only the 2 known orbits gives lower bounds 130,000 and 234,000. | independent_count2/result.json (case_collinear 130000; case_noncollinear 234000; conditional on two orbits) — 130,000; 234,000 |
| K1473-41 | 226 | **MATCH** | W(3,7) 2-ovoid: 93/128 seeds, median 105,641 steps. | w35-2ovoid-class-20261201/independent_w37_m2/runs_m2_plain.json (93/128; median 105641) — 93/128; 105,641 |
| K1473-42 | 227 | **MATCH** | W(3,7) 2-ovoid plane intersections 9/16 sum to 5,700. | recomputed arithmetic — 900 + 4800 = 5700 |
| K1473-43 | 231 | **MATCH** | The m=3 total is 605,800,000. | m-ovoid.../independent_w35_m3/result.json (total 605800000, through-p 302900000) — 605,800,000 = 2*302,900,000 |
| K1473-44 | 232 | **MATCH** | The m=2 orbit decomposition is incomplete. | independent_orbits/result.json (3 of >=5 orbits); independent_count — 3 explicit orbits out of >=5 |
| K1473-45 | 233 | **MATCH** | The 3 known orbits cover 2,730,000 of the 4,950,000. | recomputed: 1,170,000+780,000+780,000 — 2,730,000 |
| K1473-46 | 234 | **MISMATCH** | The 3-ovoid total and its orbit decomposition are uncomputed; K1476 fixed only the total. | same item L231 (total determined); K1476; independent_w35_m3 result (complete true, total 605800000) — the total IS determined (605,800,000); only the orbit decomposition is uncomputed |
| K1473-47 | 147 | **MATCH** | There are at least 2 Sp(4,5) orbits (classes A, B). | independent_partition/result.json (S1,S2,S3 not all isomorphic) — at least 2 (actually 3) orbits |
| K1473-48 | 158 | **MATCH** | m=2 through-point starting configurations = 5^6. | recomputed: one choice from the 5 remaining points on each of the 6 lines through p — 5^6 = 15,625 |
| K1473-49 | 220 | **MATCH** | Pair-count DPLL hit a 30M-node cap per case. | independent_count2/result.json (dpll_status.node_cap_tested_per_case 30000000) — 30,000,000 |
| K1473-50 | 133 | **MATCH** | A GQ(2,4) subquadrangle would need 27 points and 45 3-point lines. | recomputed from GQ(s,t) parameters: (s+1)(st+1)=3*9=27; (t+1)(st+1)=5*9=45 — 27; 45 |

### K1474 — W(3,7) の 3-ovoid は見つからない — F = 32 の局所極小とスペクトル恒等式 F = (16/25)(|S|−150)² + 56‖w₆‖²

| id | line | verdict | claim | artifact / actual |
|---|---:|---|---|---|
| K1474-01 | 59 | **MATCH** | Penalty F = sum over lines of (line sum - (2m-8))^2. | recomputed: F = 4*sum(c_L-3)^2 for m=3 on saved configs — matches the saved fval 32 |
| K1474-02 | 67 | **MATCH** | 272 seeds/851,004,608 steps (m=3) + 64 seeds/134,120,704 (m=5) = 985,125,312; all F=32; zero F=0. | independent_w37_m3/phase1_seeds.txt (208), phase2_seeds.txt (64), m5_seeds.txt (64), result.json — actual per-seed sums: 851,004,608 + 134,120,704 = 985,125,312; F set {32}; seeds_solved 0 |
| K1474-03 | 69 | **MATCH** | Control: m=2 93/128, m=4 8/8. | independent_w37_m2/result.json (93/128); runs_m4_sanity.json (8/8) — 93/128; 8/8 |
| K1474-04 | 74 | **MATCH** | 392 lines correct, 8 bad lines concurrent at p. | independent_w37_m3/result.json; recomputed from bestz_m3_*.bin (282/282) — 392 correct, 8 concurrent bad lines |
| K1474-05 | 75 | **MATCH** | 256 near-misses have \|S\|=151 and 8 lines with 4 points. | recomputed from bestz_m3_*.bin: \|S\|=151 count 256 — 256 |
| K1474-06 | 76 | **MATCH** | 26 near-misses have \|S\|=149 and 8 lines with 2 points. | recomputed from bestz_m3_*.bin: \|S\|=149 count 26 — 26 |
| K1474-07 | 77 | **MISMATCH** | Minimum flip deltas: single +24, two +48, three +72. | recomputed exhaustively on all 282 m=3 near-misses (a10, a11) — single +24 (all 282); two +48 (all 282); three +64 GLOBALLY (in-pencil minimum 72) |
| K1474-08 | 78 | **UNVERIFIABLE** | +52 is the value of a greedy two-consecutive-flip move. | no artifact records this — not reproduced / not recorded |
| K1474-09 | 79 | **MATCH** | In-pencil flips satisfy Delta F = 24r + 28a >= 0. | recomputed: in-pencil 3-flip minimum is 72; structural argument in item — in-pencil min 72; global min 64 (with an outside point) |
| K1474-10 | 80 | **MATCH** | The 343 planes not through p have correct values 17 or 24. | recomputed on seed 0 and seed 1 — seed 0: {17:140,24:203}; seed 1: {17:119,24:224}; all through-p planes wrong |
| K1474-11 | 83 | **UNVERIFIABLE** | Near-misses cannot be repaired inside the pencil; any 3-ovoid differs by >=15 points. | no machine-readable record; part is structural argument — in-pencil repair impossible (confirmed by min 72 in-pencil); the >=15-point bound not machine-checked |
| K1474-12 | 91 | **MATCH** | Spectral identity with coefficients 16/25 and 56. | independent_w37_m3/result.json spectral_identity; consistency check — at \|S\|=151 F=32 => 16/25 + 56*(14/25) = 32 |
| K1474-13 | 95 | **MATCH** | Near-misses have \|\|w6\|\|^2 = 14/25. | recomputed from F=32 and \|S\| in {149,151}: 56\|\|w6\|\|^2 = 32 - 16/25 = 784/25 — \|\|w6\|\|^2 = (784/25)/56 = 14/25 |
| K1474-14 | 96 | **MATCH** | A hypothetical 3-ovoid would have planes {17:150, 24:250}, sum 8550. | independent_w37_m3/result.json hypothetical_plane_histogram — {17:150, 24:250}; 150*57=8550 |
| K1474-15 | 102 | **MATCH** | W(3,9) m=3: 768,000,000 steps, no F=0, best F=80 on 6 seeds. | m-ovoid.../independent_w39/result.json — 768,000,000; seeds_solved 0; penalty 80:6 |
| K1474-16 | 103 | **MATCH** | W(3,9) controls: m=5 8/8, m=4 8/8, m=1 F=576. | independent_w39/result.json controls — m5 8/8; m4 8/8; m1 best penalties all 576 |
| K1474-17 | 106 | **MATCH** | W(3,9) best near-miss: 800 lines with 3, 20 with 4. | independent_w39/result.json best_near_miss — line_histogram {3:800, 4:20}; wrong_lines 20 |
| K1474-18 | 107 | **MATCH** | The 20 bad lines are two pencils with centres 130 and 519. | independent_w39/result.json (pencil_centers [130,519], concurrent false, cover true) — [130,519] |
| K1474-19 | 108 | **MATCH** | W(3,9) best near-miss is a strict local minimum with min single flip +24. | independent_w39/result.json (min_unit_flip_delta 24, improving 0) — 24 |
| K1474-20 | 109 | **MATCH** | Three independent near-misses have the same shape. | independent_w39/result.json top_near_misses (3) — 3 seeds with the same structure |
| K1474-21 | 117 | **MATCH** | Exact DFS hit the 7.5M-node/60 s cap. | independent_w37_m3/result.json secondary_strategy (m3_nodes_explored 7471104, m3_seconds 60.0) — 7,471,104 nodes / 60.0 s |

### K1475 — m-ovoid の平面交差モーメント筛（j ≤ 4）は何も排除しない — 非存在の障害はモーメントの外にある

| id | line | verdict | claim | artifact / actual |
|---|---:|---|---|---|
| K1475-01 | 35 | **MATCH** | m-ovoid size m(q^2+1). | m-ovoid.../output/moment_sieve.json (rows: v=10,40,50,...); K1472/K1473 — matches all 40 rows |
| K1475-02 | 37 | **MATCH** | Plane intersections k1 and k2. | moment_sieve.json rows (k1,k2) — k1=1+(q+1)(m-1), k2=m(q+1) in all 40 rows |
| K1475-03 | 49 | **MATCH** | t3 formula and bounds. | recomputed from the definition for (5,2) and (7,3); moment_sieve rows — (5,2): 520; (7,3): 8,100 |
| K1475-04 | 56 | **MATCH** | t3(7,3)=8,100. | moment_sieve.json row (7,3); closed form; definition — 8,100 |
| K1475-05 | 57 | **MATCH** | t3(9,3)=22,960; t3(11,3)=52,460. | moment_sieve.json rows; closed form — 22,960; 52,460 |
| K1475-06 | 64 | **MATCH** | Closed form for t3. | recomputed against the definition for q=3..30, m=0..q (0 mismatches) and all 40 artifact rows — equal |
| K1475-07 | 65 | **MATCH** | The closed form is integral for q<=60, all m. | recomputed: 1,943 (q,m) pairs, q=3..60, m=0..q+1 — 0 non-integral values |
| K1475-08 | 69 | **MATCH** | W(3,3), m=3: t3=220, C4=8,730, all sieve conditions pass. | moment_sieve.json row (3,3) (t3 220, M4 8730, flags []) — 220; 8,730; flags [] |
| K1475-09 | 60 | **MATCH** | No (q,m) is excluded by moments j<=4. | moment_sieve.json flagged [] and all 40 rows flags [] — 0 flagged rows |
| K1475-10 | 71 | **MATCH** | W(3,7) rank over Q and GF(2) is 225. | m-ovoid.../independent_lp/result.json (gf2_rank 225; rank_over_Q 225; rank mod 2 = 225) — 225 both |
| K1475-11 | 73 | **MATCH** | GF(2) affine dimension 175. | independent_lp/result.json (gf2_affine_dimension 175) — 175 |
| K1475-12 | 73 | **MATCH** | The LP has x=(3/8)1 as a strictly interior point. | independent_lp/result.json (lp_status; certificate C4) — N*1=8*1 => N*(3/8)1=3*1; 0<3/8<1 |
| K1475-13 | 74 | **MATCH** | Mod-k CG cuts from single lines, stars, and line pairs do not separate x*. | independent_lp/result.json extra.cutting_planes; probe_log.json (cg_cuts_tested 420, violated 0) — 420 tested, 0 violated |
| K1475-14 | 67 | **MATCH** | The j=1,2 moment identities hold for any point set (no information). | mathematical identity; recomputed — j=1: sum pi \|S\| = \|S\|(q^2+q+1); j=2: C(\|S\|,2)(q+1) |
| K1475-15 | 78 | **MATCH** | W(3,3) has no 3-ovoid. | independent_gq/result.json (t=3, 0 solutions, exact) — 0 solutions |

### K1476 — W(3,5) の m-ovoid 完全国勢 — m=2 が 4,950,000 個、m=3 が 605,800,000 個（文献の 8192 は極一部）

| id | line | verdict | claim | artifact / actual |
|---|---:|---|---|---|
| K1476-01 | 40 | **MATCH** | m=2 count 4,950,000 = 3 * 1,650,000. | w35-2ovoid-class-20261201/independent_count/result.json (total_count 1650000, implied 4950000) — 4,950,000 |
| K1476-02 | 41 | **MATCH** | m=3 count 605,800,000 = 2 * 302,900,000. | m-ovoid.../independent_w35_m3/result.json (total_through_p 302900000, implied_total 605800000) — 605,800,000 |
| K1476-03 | 42 | **MATCH** | m=4 count 4,950,000 (complement of m=2). | complement symmetry; independent w35_m3 does not count m=4 — N_4 = N_2 = 4,950,000 |
| K1476-04 | 39 | **MATCH** | m=1 count 0 (no ovoid for odd q). | independent_gq/result.json (t=1, 0 exact); independent_cisfacts (MILP infeasible) — 0 |
| K1476-05 | 43 | **MATCH** | m=5 count 0 (complement of m=1). | independent_gq/result.json (t=5, 0 exact) — 0 |
| K1476-06 | 58 | **MATCH** | P_5 and P_5(1). | recomputed from the census — coefficients match; sum 615,700,002 |
| K1476-07 | 55 | **MATCH** | P_2 = 1+6x+6x^2+x^3, P_2(1)=14. | independent_gq doily counts 1/6/6/1 — 14 |
| K1476-08 | 56 | **MATCH** | P_3 = 1+432x^2+x^4, P_3(1)=434. | independent_gq W(3,3) counts 1/0/432/0/1 — 434 |
| K1476-09 | 57 | **MATCH** | P_4 and P_4(1). | w35-2ovoid-20261201/independent_w34/result.json per_m counts — 57,842 |
| K1476-10 | 65 | **MATCH** | There are 10^6 starting configurations through a point for m=3. | m-ovoid.../independent_w35_m3/result.json (configs 1000000) — 1,000,000 |
| K1476-11 | 67 | **MATCH** | The stabiliser action has 228 orbits. | independent_w35_m3/result.json (orbits 228) — 228 |
| K1476-12 | 29 | **MATCH** | Point stabiliser order 30,000. | independent_w35_m3/result.json (group order 30000 = 4,680,000/156) — 30,000 |
| K1476-13 | 69 | **MATCH** | 128 s CPU, 35.8 s wall with 12 processes. | independent_w35_m3/result.json (seconds 128.36; seconds_wall_breakdown full count 35.8) — 128.36 s; 35.8 s |
| K1476-14 | 69 | **MATCH** | Python cross-check reproduces 0 and 210 on two configurations. | independent_w35_m3/py_crosscheck.json ('0': count 0; '5': count 210) — 0 and 210 |
| K1476-15 | 74 | **MATCH** | Every 3-ovoid has 468 collinear pairs and is 12-regular. | independent_w35_m3/result.json observations — 78*12/2 = 468 |
| K1476-16 | 76 | **MATCH** | 35 four-cycle values (1596-1980) and 70 CN classes. | independent_w35_m3/result.json (distinct_classes_4cycles 35; by_4cycles keys 1596..1980; 70 classes) — 35; 1596..1980; 70 |
| K1476-17 | 78 | **MATCH** | 36 distinct per-config counts including 0, 35 nonzero, 170-700, mean 302.9. | independent_w35_m3/result.json per_config_count_distribution (36 keys incl 0; min 170, max 700); total 302,900,000 / 1,000,000 = 302.9 — 36; 35; 170-700; 302.9 |
| K1476-18 | 28 | **MATCH** | BLP Thm 6.1 gives 2^13 = 8192 3-ovoids. | independent_w35_m3/result.json literature_8192_check; independent_lit/LIT.md — 8192 |
| K1476-19 | 83 | **MATCH** | 605,800,000 / 8192 is about 73,950. | recomputed: 73,950.1953125 — 73,950.195... |
| K1476-20 | 84 | **MATCH** | 8192 is 0.00135% of the total. | recomputed: 0.00135226% — 0.0013523% |
| K1476-21 | 89 | **MATCH** | At 3 ms per object, full classification takes about 21 days (10.5 days through a point). | recomputed: 605,800,000*3 ms = 1,817,400 s = 21.03 days; 302,900,000*3 ms = 10.52 days — 21.03 days; 10.52 days |
| K1476-22 | 50 | **MATCH** | The earlier m=4 = 605,800,000 was an error; the correct value is 4,950,000. | complement symmetry N_m = N_{6-m}; independent_count — N_4 = N_2 = 4,950,000 |

## 4. Internal consistency

### K1472

| check | value | holds |
|---|---|---|
| table row count | 19 data rows | yes |
| trivial/non-trivial partition | 13 + 6 = 19 | yes |
| rank + nullity = v on every row | all 19 rows | yes |
| W_24 j=2 coefficient | 66t = 528 | yes |
| W_24 j=3 polynomial | 32t^2-285t+232 | yes |
| W_22 j=2 exclusion | 231 != 275 | yes |

### K1473

| check | value | holds |
|---|---|---|
| 5-class through-p totals | 130k+650k+390k+390k+90k = 1,650,000 | yes |
| stored-class split | 1,950,000 = 1,170,000 + 780,000 | yes |
| 720-class split | 1,170,000 = 780,000 + 390,000 | yes |
| known 3 orbits | 1,170,000+780,000+780,000 = 2,730,000 | yes |
| lines/points partitioning | 156 + 1,170 = 1,326 = C(52,2) | yes |
| ambient pair totals | 2,340 + 9,750 = 12,090 = C(156,2) | yes |
| plane moment | 52*C(7,3) + 104*C(12,3) = 24,700 | yes |
| triple decomposition | 21,580 + 6*520 = 24,700 | yes |
| plane intersection total | 52*7 + 104*12 = 1,612 = 52*31 | yes |
| W(3,7) plane total | 100*9 + 300*16 = 5,700 = 100*57 | yes |
| t=3 total from K1476 | 605,800,000 = 2 * 302,900,000 | yes |

### K1474

| check | value | holds |
|---|---|---|
| m=3 step total | 506,991,808 + 344,012,800 = 851,004,608 | yes |
| grand step total | 851,004,608 + 134,120,704 = 985,125,312 | yes |
| seed counts | 208 + 64 = 272 (m=3); 64 (m=5) | yes |
| spectral identity at near-misses | 16/25 + 56*(14/25) = 32 | yes |
| hypothetical plane total | 150*17 + 250*24 = 8,550 = 150*57 | yes |
| W(3,9) steps | 128 * 6,000,000 = 768,000,000 | yes |
| flip minima | single 24, two 48, three 64 (global) | **NO** |

### K1475

| check | value | holds |
|---|---|---|
| closed form vs definition | (5,2)=520; (7,3)=8,100 | yes |
| integrality q<=60 | 1,943 pairs, 0 failures | yes |
| W(3,3) m=3 | t3=220, C4=8,730 | yes |
| moment_sieve rows | 40 rows, flagged [] | yes |
| rank in two characteristics | rank_Q = rank_GF(2) = 225 | yes |

### K1476

| check | value | holds |
|---|---|---|
| census sum | 1+0+4,950,000+605,800,000+4,950,000+0+1 = 615,700,002 | yes |
| P_2(1), P_3(1), P_4(1) | 14, 434, 57,842 | yes |
| complement symmetry | N_2=N_4, N_1=N_5, N_3 self | yes |
| through-point x multiplier | 4,950,000 = 3*1,650,000; 605,800,000 = 2*302,900,000 | yes |
| ratio | 605,800,000/8192 = 73,950.1953125 | yes |
| 21 days | 605,800,000*3 ms = 21.03 d; 302,900,000*3 ms = 10.52 d | yes |
| 36 types incl 0 / 35 nonzero | 36 keys, 0 plus 35 nonzero, 170-700 | yes |

## 5. Stale / contradictory statements

- **K1472 L184** (scope overstatement, LOW): "（本項は 19 盤の計算で確定させた）" — W(3,7) is explicitly '(部分)' and its CIS is only a superset {0,2,4,6,8}; 18 boards are determined, not 19.
- **K1472 L126** (cross-item terminology, LOW): "`j=1` が t=1,2,4,5 を落とし" — The j=1 identity is vacuous; it is the integrality of |S|=tb/r=11t/3 that excludes these t. K1475 says j=1 carries no information.
- **K1473 L234** (stale/contradictory statement, MEDIUM): "3-ovoid（78 点）の全数 605,800,000 とその軌道分解は未計算（K1476 で全数のみ確定）。" — The sentence says the total is 未計算, while L231 of the same item and K1476 determine it as 605,800,000. Only the orbit decomposition is uncomputed.
- **K1473 L147** (terminology, LOW): "よって 2-ovoid は少なくとも 2 個の `Sp(4,5)` 軌道（クラス A, B）を持つ。" — Labels invariant classes A/B as orbits. The later orbit section shows 3 orbits and states that the common-neighbour histogram is coarser than orbits.
- **K1474 L77** (numeric scope error, MEDIUM): "3-flip で `+72`" — Global 3-flip minimum is 64 (seed 0, points {0,10,61}, F 32->96). 72 is exactly the in-pencil minimum, so the qualifier is missing.
- **K1475 L47** (markdown formatting, LOW): "`|S|(q²+q+1)` と一致（恒等）" — Unescaped '|' inside table cells (`|S|`, `|S∩π|`) splits the Markdown table into extra columns.

## 6. Independent recomputations

| object | result |
|---|---|
| doily GQ(2,2) rank | 10 (corank 5) |
| doily CIS counts t=0..3 | {'0': 1, '1': 6, '2': 6, '3': 1} |
| W(3,5) points/lines | 156 / 156 |
| W(3,5) incidence rank over Q | 91 (corank 65) |
| W(3,5) certificate lines | {'2': 156} |
| W(3,5) certificate planes | {'7': 52, '12': 104} |
| sum C(|S∩π|,3) | 24700 |
| t3 over ALL PG(3,5) lines | 520 |
| t3(5,2) closed form / definition | 520 / 520 |
| t3(7,3) closed form / definition | 8100 / 8100 |
| t3 integrality q=3..60 | 1943 pairs, 0 failures |
| 605,800,000 / 8192 | 73950.1953125 = 9465625/128 |
| 8192 as % of total | 0.0013523% |
| 3 ms census / through-point | 21.03 d / 10.52 d |
| K1476 36 types / 35 nonzero | 36 / 35 |

Near-miss flip minima (all 282 saved m=3 configs, `a10_nearmiss.py`):

- single-flip minimum: **24** (all configs); two-flip minimum: **48** (all configs).
- global three-flip minimum: **64** (seed 0, points {0,10,61}, F 32→96); in-pencil three-flip minimum: **72**.
- artifact `independent_w37_m3` says the two-flip minimum is **52**; this is an artifact defect.

## 7. YAML audit

- Items with errors: none.
- Items with warnings: none.
- Required fields present in all five; `kind`/`status` legal for the kind (`proposition/computed`, four `computation/computed`).
- All relation targets exist (K1470, K1471, K1365, K1466, K1472, K1473, K1474, K1475, K1476). No self loops, no cyclic depends_on.
- All artifact paths are repo-relative existing files; roles and topics are in the controlled vocabulary.
- No unquoted `key: value: value` colon-space in the front matter; PyYAML parses all five.
- No dangling relation/artifact fragments; the only dangling text is the K1473 L234 contradiction above.

## 8. Defects and exact quotes

- **K1472 L184** — "一般的な判定法は与えていない（本項は 19 盤の計算で確定させた）。"
  - The item determined all 19 boards by computation. → 18 boards determined; W(3,7) partial. scope overstatement: W(3,7) is explicitly partial, so '19 盤 ... 確定' is not true.
- **K1473 L234** — "3-ovoid（78 点）の全数 605,800,000 とその軌道分解は未計算（K1476 で全数のみ確定）。"
  - The 3-ovoid total and its orbit decomposition are uncomputed; K1476 fixed only the total. → the total IS determined (605,800,000); only the orbit decomposition is uncomputed. stale/ambiguous sentence: says the total is 未計算 while the same item's L231 and K1476 say it is determined.
- **K1474 L77** — "単一 flip の最小増分 `+24`、2-flip の最小 `+48`、3-flip で `+72`"
  - Minimum flip deltas: single +24, two +48, three +72. → single +24 (all 282); two +48 (all 282); three +64 GLOBALLY (in-pencil minimum 72). the three-flip global minimum is 64, e.g. points {0,10,61} on seed 0: F 32->96. 72 is exactly the in-pencil minimum.
- **K1474 (artifact defect (item correct))** — "minimum increase 52": The artifact's exhaustive two-point-flip minimum is 52. Independent exhaustive recomputation over all 282 saved m=3 near-misses gives 48 (e.g. points {0,10} on seed 0, F 32->80). The K1474 item states +48 and is correct; the artifact is wrong.
- **K1475/K1476 (typography)** — "モーメント筛": Uses 筛 (Chinese form) instead of 篩 (Japanese) in both items. Cosmetic.
- **K1476 (wording)** — "完全国勢": '国勢' means 'national census'; the intended sense is a complete census of m-ovoids ('完全な数え上げ'). Understandable but non-standard.

## 9. Limitations

- Artifact defect finding (2-flip 52 vs 48) is based on exhaustive recomputation of all 282 saved near-misses; the 3-flip global counterexample is one explicit configuration and was checked by direct F recomputation.
- The '>=15 points' claim of K1474 has no machine-readable certificate and is left UNVERIFIABLE.
- Literature attributions (BLP 2009, CCE-M 2008, De Finis 1986) were not re-read; only the numeric 8192 figure was checked against the repo's literature notes.
- K1472's four small-board ranks have no direct artifact; they are recomputed here from F_q models.

