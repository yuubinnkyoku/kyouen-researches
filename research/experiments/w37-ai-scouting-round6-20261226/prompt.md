# Round 6: fresh finite attacks on W(3,7) line-side 2-covers and 4-covers

You are a finite geometer and combinatorial-optimization designer. Work ONLY from this prompt: no tools, no files, no web. **Answer brief, <=1200 words, no long derivations; 4 highest-upside concrete computations only.**

## Setting

W(3,7) is the symplectic polar space of rank 2 over F7: 400 points, 400 totally isotropic lines, each line has 8 points, each point is on 8 lines. A line-side m-cover is a set S of lines with every point on exactly m lines, so |S|=50m. m=2 means 100 lines (a 2-ovoid of Q(4,7)); m=4 means 200 lines. Y0 is one fixed 2-cover. "Disjoint" means line-disjoint from Y0. A 4-cover C contains Y0 iff Z=C\Y0 is a 2-cover disjoint from Y0. C is splittable iff its 200 lines partition into two disjoint 2-covers.

## Verified state (use these facts; do not re-derive)

**2-covers / Y0.** The known nonadjacent-common-neighbor graph profiles are
H_A={0:2356,1:1664,2:456,3:72,4:2}, H_B={0:2296,1:1744,2:476,3:32,4:2}, and Y0-type={0:2422,1:1592,2:416,3:104,4:16}. Any 2-cover disjoint from Y0 must have trivial stabilizer in Aut(W(3,7))=PGSp(4,7); all 14 prime-order symmetry classes with Y0-intersecting orbits forced to 0 are infeasible. Existence would give an orbit of size 276,595,200. No disjoint Z is known.

Pseudo-involution-invariant line-side 2-covers exist: 1428 were logged in a 240 s enumeration and their profiles split H_A 586, H_B 428, Y0-type 414. Round-5 incremental tabu/SA/ILS produced 14 valid 2-covers, all only H_A/H_B; the first two probands were proven to be random Sp images of the logged 1428 masks, so they are old-orbit transports with nontrivial order-2 stabilizer, not new covers. Random Sp sampling of 2.65M images gives explicit 2-covers with |Z cap Y0|=5 (19 hits), none with overlap <=4; adaptive hill-climbing stuck at 5. The best overlap-0 state outside Y0 is not a cover: 100 lines, loads {1:8,2:384,3:8}, I=408. The GSp orbit of Y0 has minimum overlap 2 with Y0 and no disjoint pair; the overlap-2 seed's <=40-edit neighbourhood was excluded by DRAT.

**Symmetric m4 covers and trades.** No prime-order invariant 4-cover contains Y0 (all 14 classes), so a container of Y0 cannot be symmetric. Symmetric 4-covers exist: the p5_02-invariant family is exactly 872 covers in 36 graph profiles (3 Singer-type classes = 12 covers, plus 33 new non-Singer profiles); p3_00/p3_01 partial enumerations found 2683/10583 covers; B-pseudo closed10 and C-outer closed12 gave new profiles; a zero-fixed pseudo-involution parent gave another new profile. All tested 27,426 closed covers are unsplit (HiGHS + direct CaDiCaL), including the zero-fixed parent's ordinary and involution-swapped halves. Pairwise pointwise intersections inside that closed catalogue are nonconstant except complements (constant r=0); constant r=1,2,3 never occurs. A-inner and D invariant cells remain open (solver timeouts).

FMX order-96 group: no invariant Q-point m2 or m4. Lansdown-Niemeyer PSL2(7) construction gives 32 maximal-side hemisystems but no Q-point invariant m2/m4. Unfixed global search has not found any m4; the tested Boolean combinations of known symmetric covers gave no new 2-cover.

Incidence trades A<->R satisfy |A|=|R| and equal point-incidence. Sizes a=3..7 are UNSAT. From differences of p5 covers (maximum pair intersection 175) there are three explicit indecomposable a=25 trades: each side is 25 pairwise-disjoint lines covering the same 200 points once; the bipartite incidence graph is one connected 8-regular component on 25+25 vertices. These trades only permute the p5 872 family; they apply to 0 covers among the other tested symmetric families. Sizes a=8..24 are open and no asymmetric trade is known.

## What we need

Genuinely new structure, not more sampling of the known families: (a) an asymmetric/trivial-stabilizer 2-cover outside the pseudo orbit, preferably a fourth graph profile; (b) a 2-cover disjoint from Y0; or (c) an asymmetric splittable 4-cover, whose two halves would be disjoint 2-covers.

Give exactly 4 ranked, concrete finite computations or constructions. For each state: the core idea; the precise algorithm/energy/model or explicit algebraic recipe; why it could escape symmetric basins or the known obstructions; rough cost and what outcome would count as evidence; and label any unverified speculation. Unusual but implementable routes are welcome, for example:
- local search on energy E=sum_p(load_p-m)^2 or I(S)=#intersecting selected pairs (fixed size: m=2 has E=2(I-400), m=4 has E=2(I-2400)), with move sets, penalties, or state variables designed to escape symmetric basins;
- exact-cover / SAT / CDCL / ILP / CP-SAT / MaxSAT hybrids or structural local moves;
- algebraic, coding-theoretic, design-theoretic, or group-orbit constructions on W(3,7)/Q(4,7) (ovoids, hemisystems, spreads, switching, exceptional groups); if naming a literature construction, give an explicit recipe and flag that it is unverified;
- spectral or canonical orbit census, graph-profile-targeted search, or using the 872 p5 covers and a=25 trades to build asymmetric containers.

Do NOT propose repeats of the dead ends listed above (plain GSp orbit sampling, prime-order invariant quotients, known invariant m2/m4 enumerations, a<=7 trades, simple Boolean unions/differences of catalogued m4 covers, ordinary orbit-count/LP relaxations). No tools. End at <=1200 words.
