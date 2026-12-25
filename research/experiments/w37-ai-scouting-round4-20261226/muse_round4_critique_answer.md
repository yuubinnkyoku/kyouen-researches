Critique

The spectral constraint is correct only as a veto. Distinct lines meet in 0 or 1 point, so M^T M=A+8I is PSD and eigenvalues are >=-8. A +-1 split implies eigenvalue -8, but -8 does not imply a +-1 kernel vector. Scout minima -7.98..-7.89 are close, not singular. Also “only involutions can hide halves” is unjustified: tau(H1) need be neither H1 nor H2, so swapped-pair necessity and the odd-order exclusion were asserted, not proved by the permutation argument alone. K3290 is only a qualitative discount.

1. Swapped search. Phase 0 infeasibility kills only zero-fixed-line tau-invariant parents; Phase 1 UNSAT kills only swapped pairs, not mixed or invariant halves. A_inner’s 0.01s infeasibility kills that representative’s zero-fixed subclass; class transfer needs conjugacy, not merely same line-orbit type. Scout B/C/D Phase 0 hit the 20s limit and Phase 1 timed out at 90s, refuting the 6–9s “minutes” analogy. Phase 1b also unnecessarily forbids tau(Y0) if only H disjoint from Y0 is wanted.

2. Seed-repair. The Boolean-combination route is dead: all 2^16 functions of the four C’s fail, and the 20-bit MILP is infeasible. Intersection defects 192–228 are huge; defect 192 needs at least 24 flips since one flip moves 8 point loads. R<=96 repair is essentially global search. A stage-(a) optimum is structural only if optimality is certified, not from an incumbent or timeout.

3. Trade+split. The joint encoding is formally right for a specified ordered pair (S,T), a, but UNSAT/timeout would speak only to that pair/direction/a. The grid-trade characterization was asserted without proof. Large translate differences, e.g. trade sizes 174–220 from intersections 90–113, do not imply an a=8 subtrade exists.

4. B census. Completion under a 200k/2h cap is unsupported: 1428 was a partial 240s count, one B-invariant m2 took 14.76s, and A invariant m2 hit a 15s limit; enumeration with no-good cuts usually explodes. The core of an incomplete census is a superset of the true core. No disjoint pair in a complete census kills only invariant–invariant B pairs. B-invariant Y0-disjoint extension is already 0, conditional on the cited proof.

5. Flag normalization is fatal as stated. In PG(3,7) a point lies on 57 lines, not 8; 8 is points on a line. The point stabilizer acts as PGL(3,7) on PG(2,7), 2-transitive, not 3-transitive. Given L0,L1 in H1 through p0, an H2 line is either on their joining line (6 choices) or off it (49 choices). Fixing one triple pre-selects that case and can falsely UNSAT the other. Valid fixes: prescribe only the ordered H1 pair, or run both collinearity cases. The smaller Phase 1 SAT already timed out at 90s, so the 800-var free pair is likely inconclusive.

Globally, the percentages and solver-time extrapolations in (A) were uncalibrated guesses; scout limits/timeouts make B/C/D Phase 0, Phase 1, and A-invariant-m2 unknown, not killed.

Revised ranking/odds

Idea 6 below and Idea 1 are the cheap first routes: Idea 6 extension 2–5%; Idea 1 new-orbit 3–6% across B/C/D, structural ~40% if Phase 0 decides. Idea 3: 3–5% new-orbit, ~40% structural conditional on an a=8 probe. Idea 2: 3–6% any nearby exact cover, <2% Y0-disjoint, Boolean route 0%. Idea 4: disjoint pair 2–4%, direct B extension 0%. Idea 5 corrected: pair 2–4%, usable extension ~1%, structural ~15%. Spread-free is plausible from the MILP but remains a scratch probe, not a certificate; it kills XOR-of-translates and 1+3 splits if trusted.

New Idea 6 — involution-invariant Y0-disjoint cover, non-B reps
Thesis: An extension need not be a swapped pair; a tau-invariant H disjoint from Y0 gives Y0 union H as an m4 immediately.
First computation: For A_inner, C_outer, D_class4, use orbit vars z_O on tau-line-orbits; force z_O=0 if the orbit meets Y0; impose sum_O a_{pO} z_O=2 on point-orbit representatives only, about 372M? No: about 200–220 equations, valid since invariant loads agree at p and tau(p). HiGHS feasibility, 60s per rep. Verify expanded loads are {2:400} and disjointness.
Expected outcome: SAT gives an explicit extension, outside Y0’s orbit by K3290. UNSAT kills that rep’s invariant-extension route.
Pitfalls: Y0 may kill most orbits; A invariant m2 already hit a 15s limit, so timeouts are inconclusive; class transfer needs conjugacy.
Odds: Extension 2–5% across reps; structural per-rep decision ~60% if solved before cap.

Top 3 kill-tests
1. Phase 0 reduced: B/C/D pair-orbit vars 196/195/175, fixed lines excluded, point-orbit load-4 equations, HiGHS 120s each, about 6 min total. Decides only zero-fixed swapped parents per rep; A representative already infeasible in 0.01s.
2. Idea 6 MILP: A/C/D Y0-free orbit vars, after counting surviving orbits, point-orbit load-2 equations, HiGHS 60s each, about 3 min total. SAT is an extension; UNSAT kills that rep’s invariant route.
3. Pure a=8 trade probe: C_p3_01 versus C_p5_02, intersection 113, exclusives 87+87 vars, sum X=sum Y=8, 400 point-balance equations, CP-SAT 180s cap, enumerate at most 20 trades; for each found trade compute lambda_min(A+8I) before any split test.