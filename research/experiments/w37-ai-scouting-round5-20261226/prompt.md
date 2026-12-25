# Research scouting request (Round 5): W(3,7) line-side covers

You are a mathematical research scout. **Answer directly from this message. Do NOT call any tools, run code, read files, search the web, or delegate. No tools are needed and using tools may stall your run.** This is a pure reasoning task; all context you need is below. Give concrete, checkable finite computations, not slogans.

## Object and notation

- Let W(3,7) be the symplectic generalized quadrangle of order 7 over F_7. It has 400 points and 400 isotropic lines; each point lies on 8 lines and each line contains 8 points. Its automorphism group is Aut(W(3,7)) = PGSp(4,7) (prime field, so no field automorphisms), of order 276,595,200 = 2^9 * 3^2 * 5^2 * 7^4.
- Model the geometry by its 400 x 400 point-line incidence matrix A over Z (rows points, columns lines). A **line-side m-cover** is a 0/1 vector x on the 400 lines with A x = m * 1_400. Since every line has 8 points, |x| = 50 m. Thus m=4 covers have 200 lines (hemisystem-like objects, 4 selected lines through every point); m=2 covers have 100 lines (2-ovoids of the dual Q(4,7), 2 selected lines through every point). Complement maps an m-cover to an (8-m)-cover.
- Two m=2 covers H1, H2 with H1 + H2 = S (disjoint union) are a **splitting** of an m=4 cover S.

## Established frontier (trust these; do not re-propose them as new)

1. **Explicit symmetric m=4 catalogue.** An order-5 collineation `p5_02` is fixed. The m=4 covers invariant under `p5_02` were exhaustively enumerated by two independent solvers: exactly **872 distinct 200-line covers** (436 complementary pairs). They fall into exactly 36 skew-common-neighbour graph profiles / coarse spectra. Three profiles (12 covers total) are Singer-like; the other 860 covers form **33 non-Singer profiles**, hence at least 33 new PGSp(4,7)-orbits of m=4 covers. Every cover in the 872 meets the fixed reference 2-cover Y0 in 29 through 71 lines (every integer in that range occurs). All 872 are **unsplittable**: for each S, the system A h = 2*1 with 0 <= h <= S (equivalently choose 100 of S's lines, exactly 2 through each point) is infeasible/UNSAT in both HiGHS and CaDiCaL. Among all pairs inside the 872, pointwise intersection loads are never constant; only complementary pairs have constant load 0.
2. **Larger closed symmetric m=4 catalogue.** Partial enumerations under two order-3 classes gave 2,683 and 10,583 covers; long MILP searches found 10 closed pseudo-involution covers and 12 closed outer-involution covers; zero-fixed pseudo-involution-invariant parents (8 fixed lines forced to 0) gave a new profile, unsplittable even under the swapped-halves ansatz. In total 27,426 distinct closed symmetric m=4 covers were exhaustively checked: **none splits into two m=2 covers**, and across all 376,079,025 unordered pairs the pointwise intersection is either nonconstant or constant only for complement pairs (load r=0). No pair gives constant intersection r=1,2,3. Hence unions, differences, intersections, or symmetric differences of **two** covers from this closed catalogue yield no new constant-load 1,2,3 cover. (Combinations of 3 or more covers, nonconstant trades, and anything asymmetric are NOT covered by this scan.) Several symmetry-invariant enumeration cells (interior involution classes, a fourth involution class, some outer cells) remain only partially enumerated or timed out.
3. **m=2 covers exist.** K2903 found by cardinality SAT an explicit 100-line 2-cover Y0; its line-intersection graph (lines adjacent when they meet) is 8-regular and non-bipartite, so it is not a union of two disjoint spreads. Pseudo-involution-invariant 2-covers also exist (at least 1,428 found). Odd-prime-order automorphisms (orders 3,5,7) fix no 2-cover. Thus symmetric m=2 covers exist in some classes; they are not all absent.
4. **Y0 extension / disjointness is open.** A fixed-Y0 m=4 extension is exactly a 2-cover Z disjoint from Y0, with S = Y0 union Z a 200-line m=4 cover. (No overlap is allowed because loads must add.) This is doubly constrained: S is m=4 and Z is m=2. No such Z is known. It is proved conditionally that **any** 2-cover Z disjoint from Y0 must have trivial stabilizer in PGSp(4,7): for all 14 conjugacy-class representatives of prime order (four involution classes, two order-3, one order-5, six order-7 classes), forcing to 0 every g-line-orbit meeting Y0 and solving the orbit-quotient 0/1 system A* x = 2*1 gives either root capacity contradiction or HiGHS infeasible / C enumerator exhausted with 0 solutions. A hypothetical disjoint Z would therefore have an Aut-orbit of size 276,595,200.
5. **Known failures / dead ends (do not merely repackage).** All symmetry-invariant orbit-quotient ansatze for a disjoint 2-cover fail by point 4. The order-96 group FMX96 has no invariant m=2 or m=4 cover, and mixed combinations of its subgroups fail. Many bounded local searches from best overlap-2 seeds failed: no Y0-disjoint 2-cover within edit/Hamming distance <=40 of the best seed. Splitting each of the 27,426 closed symmetric m=4 covers failed. Known literature already establishes existence of point-side hemisystems/m=4 covers non-constructively relative to this catalogue; "apply a known hemisystem theorem" without explicit coordinates is not a new computation.

## What I want from you

Given the abundance of the 872 explicit `p5_02`-invariant m=4 covers and the closed symmetric catalogue, propose **genuinely novel concrete finite computations** that could yield either:

(a) an **asymmetric 2-cover** (trivial stabilizer) or a demonstrably new Aut-orbit of 2-covers; or
(b) a **fixed-Y0 extension** (a 200-line m=4 S containing Y0) / a 2-cover Z disjoint from Y0.

You may (and should) consider algebraic/kernel trades between explicit covers, LP/spectral/MILP/SDP decompositions, seeded CP-SAT or large-neighborhood local search exploiting the m=4 catalogue, finite-geometry and coherent-configuration constructions, coding/design transformations, or combinations. But avoid the dead ends listed above. A direction is only interesting if it does something the failed experiments did NOT do.

## Required output format

Answer with about 1,500-2,500 words, tightly technical. Use this structure:

1. **Verdict (one short paragraph):** which 1-3 directions actually deserve compute, and which popular-sounding ideas are dead on arrival.
2. **Ranked ideas, at most 6.** For each give:
   - **Name and target:** (a), (b), or both.
   - **Exact first experiment:** precise inputs from the 872 covers (or geometry), variables/constraints/objective or algorithm steps, instance dimensions (vars, rows, clauses, memory), solver or pure-Python/NumPy routine, expected runtime, and how a positive result would be independently certified (loads, disjointness, stabilizer check, canonical form/orbit size). If there is a cheap diagnostic first (rank, spectral gap, LP value, SAT precheck), give it and its expected numbers.
   - **Why it is new / not already closed:** explicitly connect to the frontier facts above and state which prior scan does not cover it.
   - **Compute cost:** rough CPU-hours/RAM, smallest useful pilot (minutes), and scale-up.
   - **Main weakness / likely failure mode:** be blunt; what will probably break and why.
   - **Honest odds** of producing a new object or resolving the target within a stated budget (e.g. 24 CPU-hours): a percentage, and what that percentage means. Do not inflate.
   - **Falsification / kill criterion:** what finite outcome would close the branch or show the idea is vacuous.
3. **Algebraic sanity check:** For kernel-trade proposals, state what is actually known/claimed about ker_Z(A) or derived trades; do not assert a dimension or code property you have not justified. If you rely on a theorem, name it and give the exact finite matrix computation needed to instantiate it. Flag any claim that is a heuristic rather than a proof.
4. **Rejected slogans:** a bulleted kill list of attractive but weak ideas (including any from the prompt's direction list that you judge unusable), each with a one-sentence reason.
5. **Final recommendation:** if only ~2 hours of CPU are available, exactly which experiment to run first and what output file/JSON fields should be recorded.

Be original and concrete. A modest idea with a sharp, falsifiable first experiment and honest odds is worth more than an ambitious vague programme. If you believe no genuinely new computational direction exists beyond the dead ends, say so and defend it; do not manufacture optimism. Do not mention that you are a model or refer to this prompt meta-text in the answer.
