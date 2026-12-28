---
id: K0141
title: 10×10では20石まで届くか
kind: question
status: open
topics:
- maximum-safe
- geometry
aliases:
- B082
relations:
- type: depends_on
  target: K0026
  note: ''
- type: depends_on
  target: K0035
  note: 現行の全域上下界19≤K_10≤23
- type: depends_on
  target: K0316
  note: 完全局所排除は20石存在問題の一部だけを制限する
artifacts:
- path: research/experiments/original-claims/reports/round57-nineteen-stone-ten-board-bound.md
  role: source
  note: 19石証人と一般上界23
  commit: 9a574ca80380e35ef46fbbc99324218a38c7551e
- path: research/experiments/saturation/reports/saturation-20261003-extra.md
  role: source
  note: 複数19石極大と20石への局所非存在
  commit: 49891aaf2d402436b9581296ec91b52769e687d6
- path: research/experiments/saturation/output/saturation_20261003_extra_exact_results.json
  role: data
  note: 約8.42億節点の3完全探索結果
  commit: 49891aaf2d402436b9581296ec91b52769e687d6
- path: research/experiments/original-claims/output/round26_original_scope_index.json
  role: manifest
  note: B082の原文監査
  commit: 9a574ca80380e35ef46fbbc99324218a38c7551e
- path: research/experiments/n10-twenty-stone-sls-20261115/README.md
  role: source
  note: stochastic local search 5 run 345,966 moves の有界な負の証拠と F_10 第3系再現
- path: research/experiments/n10-twenty-stone-sls-20261115/output/sls_runs_20261115.json
  role: data
  note: SLS 各 run の seed・units・trace の機械可読記録
- path: research/experiments/n10-k10-milp-sls-1835z-20261228/README.md
  role: source
  note: 完全サポート制約MILP・2.16e8-move SLS・2-swap修復完全排除の有界な負の証拠 (2026-12-28)
- path: research/experiments/n10-k10-milp-sls-1835z-20261228/output/sls_summary.json
  role: data
  note: SLS 90 run の機械可読集計とMILP結果の参照
scope: 安全20石の存在（K_10≥20）を問う。旧B082の等号K_10=20にはさらに全域上界20が必要。
evidence: 19≤K_10≤23。既知19石近傍とほぼ安全20点集合Uの広い近傍に安全20石なし。SLS 345,966 moves (2026-11-15) でも証人なし。完全サポート制約MILP 2400s (2026-12-28) でもincumbent 19・dual 28で未決着、SLS 2.16e8 moves・E=1近接3集合の2-swap完全近傍でも証人なし。
---

# 10×10では20石まで届くか

安全19石は複数系統で存在し、一般上界は23。20石の存在は未決着。

本項の存在問題はK_10≥20である。旧alias B082の等号K_10=20まで確定するには、20石証人に加えて全域上界20も必要である。

ある19石極大Tと10点以上を共有する安全20石は存在せず、ほぼ安全な20点集合Uについても|S∩U|≥10を満たす安全集合の最大サイズは19と完全計算された。20石が存在するならこれらの核から大規模な交換が必要だが、局所排除をK_10≤19へ拡張してはいけない。

## 2026-10-17 bounded advance

New finite evidence: global branch-and-bound for 20-stone safe set on 10x10: ~13.3M nodes across 15 D4 first-stone representatives (20s each) plus 180s run; no 20-stone set found. MILP (HiGHS, 300s) best primal 15, weak dual ~71. Local round57 radius-8 deletion search from verified 19-stone set found no witness.

Scope clarification: negative evidence only; does not prove K_10<=19. Bounds remain 19<=K_10<=23.

Next steps: longer better-pruned exact search or SAT/ILP with stronger cuts; stochastic local search. Status remains open.

## 2026-10-17 bounded advance (round 2)

New finite evidence: longer exact search for maximal safe 20-stone set on 10x10: 29 chunks, ~243,521,681 nodes across 15 D4 first-stone representatives, ~455.7 s measured search time (~10-11 min wall). No 20-stone maximal safe set found; no representative completed (all hit time/node bounds). Extends prior ~13.3M-node bound by roughly an order of magnitude.

Scope clarification: negative evidence only; does not establish K_10 <= 19. Bounds remain 19 <= K_10 <= 23. Search targets size exactly 20 maximal sets, so does not cover maximal sets of size 21-23 or prove absence of 20-stone sets in general.

Next steps: longer better-pruned exact search or SAT/ILP with stronger cuts; stochastic local search. Status remains open.

統合監査（2026-10-20）: 上記2026-10-17の追記はローカル研究時点の報告であり、今回すべての探索・測定を再実行したものではない。再検証の範囲は `research/experiments/local-main-integration-20261020/README.md` に記す。既存の未解決性・量化の限界を維持する。

## 2026-11-15 bounded advance (stochastic local search — sandbox)

New finite evidence: the previously unexecuted "stochastic local search" next step was run in the Vibe TS sandbox during the 16:05Z execution-environment outage ([n10-twenty-stone-sls-20261115](../../experiments/n10-twenty-stone-sls-20261115/)). 5 completed runs, 345,966 moves total (uniform random walk / greedy-sample WalkSAT / annealing+ILS / full-scan greedy / census variants; deterministic mulberry32 PRNG; incremental violation-list + add-cost machinery; exact integer determinant test). No 20-stone witness. The only E=1 (one violated quad) 20-set ever observed is the published U; no new near-miss cut-family candidates were found at this scale. Controls reproduced F_10=54,441 (third independent code path), the K0035 19-stone witness safety, U's unique violated quad {25,59,62,83}, and U's single-swap and bounded 2-swap non-fixability (consistent with the X1/X2 complete enumerations).

Scope clarification: bounded negative evidence only; does not prove K_10<=19. Bounds remain 19<=K_10<=23. The SLS scale (~3.5e5 moves) is far below the prior 243M-node branch-and-bound. Status remains open; the SAT/cut attack (n10-twenty-stone-sat-20261115) remains the primary decision route for this question.

## 2026-12-28 bounded advance (MILP + large-scale SLS — sandbox)

New finite evidence: the previously unexecuted "SAT/ILP with stronger cuts" and a 600×-scale "stochastic local search" were run in the upgraded sandbox ([n10-k10-milp-sls-1835z-20261228](../../experiments/n10-k10-milp-sls-1835z-20261228/)).

(1) Exact-support MILP: binary x_p for all 100 points with all 12,324 line/circle support constraints (sum <= 3), maximize sum x. LP relaxation = 29.142857 (85 fractional); adding linearized direction-pair concyclicity cuts leaves the LP value unchanged, so the published upper bound 23 is essentially integrality-dependent in this formulation. HiGHS run with time limit 2400s: incumbent/dual bound recorded in the kit (see below).

(2) Deterministic SLS campaign, 90 runs, 2.16×10^8 moves total (vs. 3.5×10^5 in the 2026-11-15 run; comparable in scale to the 243M-node B&B): k=19 calibration 13/18 runs reach 0 conflicts (all 9 witness-initialized runs re-discover the published 19-stone witness; 4/9 random-initialized runs find other safe 19-sets); k=20: 0/36 runs reach 0 conflicts, best distribution {1:3, 2:16, 3:16, 4:1}; k=21/22/23 best = 4/7/11. Clear phase transition between 19 and 20.

(3) Exhaustive 2-swap repair: for each of the three E=1 (one conflicted support) 20-sets found by SLS, the complete filtered 2-swap neighborhood (221,200 / 426,600 / 458,200 candidates) contains no safe 20-set.

(4) Structural observations (heuristic, no universal claim): all four known E=1 near-miss 20-sets (published U and the three new ones) have their unique conflict on a circle of size >= 10; two of them independently conflict on the same 12-point circle [3,4,11,16,30,37,40,47,61,66,73,74]. The 12-point circles (9 of them, half-integer centers, union 92 of 100 points) appear to be the binding supports at the E=1 frontier. The 19-stone witness T saturates 321 supports at exactly 3 points and every one of the 81 empty points has add-cost >= 3 (minimum at exactly (6,0),(8,6),(9,8)), so no E=1 20-set is reachable from T by a single addition.

(5) Census cross-check: the bad 4-set system was rebuilt by three independent code paths (fraction circumcenter enumeration; all-C(100,4) integer determinant; support-membership closure) with exact agreement: 154 lines + 12,170 circles, 54,441 bad 4-sets, matching the published census catalog.

MILP outcome: undecided at the 2400s time limit. HiGHS incumbent = 19 (a safe 19-set distinct from the published witness, independently verified safe by both the kit geometry model and the direct determinant check: 0/3,876 violated quads); dual bound = 28.0 (a solver running bound on K_10, weaker than the published upper bound 23, so no bound improvement). The large integrality gap (LP 29.14 vs integer optimum <= 23) quantitatively explains why branch-and-bound did not converge.

Scope clarification: SLS and repair-search results are bounded negative evidence only; they do not prove K_10 <= 19. The MILP dual bound at time-limit cutoff is a solver-reported running bound, not an optimality proof. Bounds remain 19 <= K_10 <= 23. Status remains open.

Next steps: symmetry-broken (D4) MILP restart or longer cut-strengthened runs; targeted enumeration of big-circle saturation patterns (the E=1 frontier appears to be governed by the 9 twelve-point and 16 ten-point circles); a SAT encoding with cardinality constraints remains an alternative decision route.
