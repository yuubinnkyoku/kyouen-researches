# Round 7 DeepSeek: fresh finite attacks on W(3,7) 2-covers and the Y0 extension

You are a finite geometer, coding theorist, and optimization designer. Work ONLY from this prompt: no tools, no files, no web. Answer directly, **<=700 words, no long derivations**. Give exactly **3 genuinely fresh, concrete finite computations**, ranked by expected value per compute cost. Do not pad with generic advice.

## Setting

W(3,7) is the symplectic polar space of rank 2 over F7: 400 points, 400 totally isotropic lines, 8 points per line, 8 lines per point. A line-side m-cover S has every point on exactly m lines of S, so |S| = 50m: m=2 is 100 lines (2-cover), m=4 is 200 lines (4-cover). Y0 is one fixed known 2-cover. Disjoint means line-disjoint from Y0. An m4 cover C contains Y0 iff Z = C\Y0 is a 2-cover disjoint from Y0. C is splittable iff its 200 lines partition into two disjoint 2-covers. Aut(W(3,7)) = PGSp(4,7), |Sp(4,7)| = 276,595,200. Any Y0-disjoint 2-cover must have trivial stabilizer.

## Verified frontier (use, do not re-derive)

**2-covers.** All known valid 2-covers have only three nonadjacent-common-neighbour histograms: H_A, H_B, and Y0-type. A logged census of 1428 2-covers fixed by a pseudo-involution splits 586/428/414 across these profiles. Round-6 local search produced 60 new valid covers, all in these profiles and none with Y0-overlap <= 1. Explicit overlap-2 witnesses (H_B and Y0-type) are proven Sp-transports of the logged pseudo-involution covers (matched at random-transvection iterations 832 and 37,716), hence known-orbit covers with order-2 stabilizer. Exact CP-SAT: any Y0-disjoint 2-cover is at Hamming distance >= 82 from an overlap-2 witness and also from the best overlap-0 non-cover residual S0 (loads {1:8, 2:384, 3:8}; t=8..40 infeasible, t>=41 unknown). The GSp orbit of Y0 has minimum overlap 2 with Y0 and no disjoint pair.

**m4 covers and trades.** Unfixed swap local search for m=4 (2.35 billion SA proposals plus tabu/ILS) found no new exact cover; it is trapped near I=2412 states with loads {3:12, 4:376, 5:12}, and exact m4 covers are at Hamming distance >= 34/42/42 from sampled traps. All tested 27,426 closed symmetric m4 covers are unsplit; pairwise intersections have no constant r=1,2,3. All 1176 spreads of W(3,7) were exhaustively enumerated: zero disjoint pairs. Explicit indecomposable a=25 incidence trades (from p5 cover differences) only permute the p5 orbit. Trades a=3..7 are impossible; a=8..24 remain open only as anchored trades. There is no invariant m2/m4 cover under FMX order 96; PSL2(7) gives 32 maximal-side hemisystems but no Q-point invariant m2/m4.

**Already running, so NOT fresh:** direct coupled two-colour CP-SAT/local search for a disjoint pair X,Y; anchored small trades a=8..24; longer involution-fixed 2-cover census.

## What we need

Fresh, unconventional, cheap high-upside routes to (a) any new/asymmetric 2-cover outside the logged pseudo-involution orbit, (b) any 2-cover disjoint from Y0, (c) any asymmetric splittable m4, or (d) a genuine exact proof or classification step. Do NOT rehash: more swap/tabu/SA/ILS tuning or warm halves of m4 covers; target/anti-profile energies; GSp/Singer/pseudo-involution invariant orbit counts; a=25 trades or their recombinations; pairwise-disjoint spreads; plain unions/differences of catalogued covers; or generic CP-SAT/MaxSAT without a structurally new model.

Think broadly: algebraic/coding/design constructions from the 1176 ovoids/spreads, new m4 graphs, incidence-kernel lattices or p-ary codes; subquadrangles/hemisystems/scattered linear sets (check odd characteristic assumptions); random low-degree varieties or character-sum predicates on lines; exact-cover canonical augmentation, orderly classification, or SAT proof strategies; spectral/association-scheme constraints. A speculative construction is welcome if its exact finite checking computation is stated.

For each ranked proposal give compactly: (1) title/core idea; (2) why it escapes failed basins or what it proves; (3) exact finite computation: inputs, model/algorithm, positive certificate or negative verdict, rough cost; (4) success criterion/failure interpretation; (5) explicitly label unverified speculation. End at <=700 words.
