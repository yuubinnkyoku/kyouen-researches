# W(3,5) 2-ovoid classes - independent orbit computation (2026-12-01)

Independent reimplementation: board, 2-ovoid verification, invariant computation, exact Sp(4,5) setwise stabilisers, and full orbit BFS under explicit symplectic generators.  No repo module imported.

Total wall time: 366.67 s.

## Board

- 156 points (1-spaces of F_5^4), 156 lines (totally isotropic 2-spaces), 6 points per line, 6 lines per point.
- 2340 point pairs, each on exactly one line (True); 2340 isotropic point pairs = 156*15.

## Examples verified as 2-ovoids

| example | source | |O| | line histogram | |O cap stored| |
|---|---|---|---|---|
| stored | cis-constant-intersection-20261201/output/w35_ovoid.json | 52 | {2: 156} | 52 |
| new1 | w35-2ovoid-20261201/independent_struct/stage_second.json (found[0], recorded in result.json as new 2-ovoid #1) | 52 | {2: 156} | 26 |
| new2 | w35-2ovoid-20261201/independent_struct/stage_second.json (found[1], recorded in result.json as new 2-ovoid #2) | 52 | {2: 156} | 22 |
| new3 | w35-2ovoid-20261201/independent_struct/stage_second.json (found[2], recorded in result.json as new 2-ovoid #3) | 52 | {2: 156} | 26 |
| new4 | w35-2ovoid-20261201/independent_struct/stage_second.json (found[3], recorded in result.json as new 2-ovoid #4) | 52 | {2: 156} | 28 |
| new5 | w35-2ovoid-20261201/independent_struct/stage_second.json (found[4], recorded in result.json as new 2-ovoid #5) | 52 | {2: 156} | 28 |

## Invariants (induced collinearity graph: 52 vertices, one edge per line)

| example | common-neighbour hist | 4-cycles | |Aut(Gamma)| | Stab_Sp | Stab_PSp | orbit (Sp = PSp) |
|---|---|---|---|---|---|---|
| stored | {0: 684, 1: 504, 2: 138} | 69 | 8 | 8 | 4 | 1,170,000 |
| new1 | {0: 684, 1: 504, 2: 138} | 69 | 8 | 8 | 4 | 1,170,000 |
| new2 | {0: 720, 1: 432, 2: 174} | 87 | 12 | 12 | 6 | 780,000 |
| new3 | {0: 684, 1: 504, 2: 138} | 69 | 12 | 12 | 6 | 780,000 |
| new4 | {0: 684, 1: 504, 2: 138} | 69 | 12 | 12 | 6 | 780,000 |
| new5 | {0: 684, 1: 504, 2: 138} | 69 | 12 | 12 | 6 | 780,000 |

## Classes

- class 1: members ['stored', 'new1']; common-neighbour hist {0: 684, 1: 504, 2: 138}; 4-cycles 69; |Aut(Gamma)| = 8; |Stab_Sp| = 8, |Stab_PSp| = 4; orbit size 1,170,000 (Sp and PSp).
- class 2: members ['new2']; common-neighbour hist {0: 720, 1: 432, 2: 174}; 4-cycles 87; |Aut(Gamma)| = 12; |Stab_Sp| = 12, |Stab_PSp| = 6; orbit size 780,000 (Sp and PSp).
- class 3: members ['new3', 'new4', 'new5']; common-neighbour hist {0: 684, 1: 504, 2: 138}; 4-cycles 69; |Aut(Gamma)| = 12; |Stab_Sp| = 12, |Stab_PSp| = 6; orbit size 780,000 (Sp and PSp).

Stored class: ['stored', 'new1'].

- separation vs ['new2']: histograms {0: 684, 1: 504, 2: 138} vs {0: 720, 1: 432, 2: 174} -> separated: True.
- separation vs ['new3', 'new4', 'new5']: histograms {0: 684, 1: 504, 2: 138} vs {0: 684, 1: 504, 2: 138} -> separated: False.

## Orbits

- all five 'new' examples lie in one orbit: **False** (orbit ids [0, 1, 2])
- orbit 0: size 1,170,000, members ['stored', 'new1']; sample of 120 orbit members re-verified as 2-ovoids: 0 failures.
- orbit 1: size 780,000, members ['new2']; sample of 120 orbit members re-verified as 2-ovoids: 0 failures.
- orbit 2: size 780,000, members ['new3', 'new4', 'new5']; sample of 120 orbit members re-verified as 2-ovoids: 0 failures.

## Orbit-stabiliser consistency

- ['stored', 'new1']: BFS orbit 1,170,000 vs 9,360,000/|Stab_Sp| = 1,170,000 -> match; |Stab_Sp| from BFS = 8, |Stab_PSp| from BFS = 4.
- ['new2']: BFS orbit 780,000 vs 9,360,000/|Stab_Sp| = 780,000 -> match; |Stab_Sp| from BFS = 12, |Stab_PSp| from BFS = 6.
- ['new3', 'new4', 'new5']: BFS orbit 780,000 vs 9,360,000/|Stab_Sp| = 780,000 -> match; |Stab_Sp| from BFS = 12, |Stab_PSp| from BFS = 6.

