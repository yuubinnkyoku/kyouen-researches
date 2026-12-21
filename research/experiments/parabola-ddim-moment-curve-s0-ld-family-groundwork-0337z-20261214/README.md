# LD(a,c,s,t) left-drift family groundwork + symbolic proof
(s0, 0337z/0410z); group B of the 25 no-V 4-block census chains
unified; constructive grammar + exact inc identity + window
biconditional + UNIVERSAL symbolic sufficiency proof; 29 cap-20
window states (18 census + 11 new); 20,352-point box replay

Kit date: 2026-12-14 (fast lane, s0 parabola moment curve),
continuation of the 0324z session (K2304 Theorem RS, group A).
K2304's declared next target -- the family-ization of group B
(left-drift 1/2 grammar, 6 chains, sorted signature
[0,0,0,1/2,1/2,1/2,1/2,4]) -- is the subject of this kit.  Main at
session start: 27c1d322 (unchanged at publish time of parts 1-3);
the symbolic proof (parts 4-5, ld_symbolic.py) was added at main
6bf02eae with no intervening commits.

## What this kit establishes

1. **The LD family form (unification)**.  All 6 census group-B
   chains (nov-canon.json "B": 20 members, 18 unique states) are
   members of ONE four-parameter family

     LD(a,c,s,t)(m) = {-(a+1)} u [-c,-c+s] u [s,s+t] u [4+s+t,4m],
     domain a > c >= 2, s in {0,1}, t >= 0,
     relation  s=0: m = a +   c + 7 + 3t
               s=1: m = a + 2c + 9 + 3t

   (the relation is the reachability budget: the middle-block
   remnant of the close vanishes exactly at equality; the s=1
   variant walks the B3 seed {0} left with c-1 extra (2,3) steps
   until it merges into B2, widening it to width 2).  The domain
   a > c is forced: at a = c the (1,2)^c walker merges into B1
   (verified: LD(2,2,0,1)@14 is unreachable in the census BFS).

2. **Constructive grammar (S3/S6, and now PROVED universally,
   see 2b)**.  Every LD state is reached from W(m) by the single
   template

     (0,0), (0,1)^a, (1,1), (1,2)^c, (2,2), (2,3),
     [s=1: (2,3)^(c-1), (2,2), (2,3)], [(3,3),(3,4)]^t

   machine-verified with the published byte-exact sym_apply on:
   all 29 cap-20 window states (final state byte-exact, path inc
   == BFS inc), all 20,352 domain points of the concrete box
   a<=40, c<=25, t<=15, m<=250, and 6 far spots (a up to 99,
   m up to 358).

2b. **Universal symbolic sufficiency proof (ld_symbolic.py,
   PROVED)**.  The grammar of 2. holds for EVERY domain point
   (a > c >= 2, s in {0,1}, t >= 0), by exact symbolic
   verification: every state form along the grammar is affine in
   (a,c,t,u) (u = loop index) after substituting the relation
   m(a,c,t), so every legality / merge / non-merge / emptiness
   decision is an exact affine comparison.  The prover
   (_min_sub) computes the EXACT infimum by sequential exact
   minimization (u at its affine bound, then a at c+1, c at 2,
   t at 0; a negative coefficient of an unbounded variable
   returns "unbounded" and the proof FAILS loudly -- no unsound
   lower-bound substitution is ever performed).  Every merge is
   proved by exact affine equality (merge-lo/merge-hi) or
   strict separation (below/above); undecidable relations raise
   an error demanding a case split.  The only case splits the
   grammar needs are t = 0 vs t >= 1 (the P5/C2 remainder
   emptiness flips exactly at t = 0; the t >= 1 branch
   reparametrizes t := T+1 with T >= 0, keeping the prover's
   t-minimum exact).  NO c case split: the s=1 extras loop runs
   u in [0, c-3] (vacuous when c = 2) with the last extra at
   u = c-2, where the walking seed merges into B2 identically.
   Phases: P0 seed (0,0) from W(m), P1 (0,1)^a, P2 (1,1),
   P3 (1,2)^c, P4 (2,2), P5 (2,3), s=0 rounds [(3,3),(3,4)]^t /
   s=1 extras + close (2,2),(2,3) + rounds; each loop verified
   as entry form + generic-step preservation + explicit last
   step.  Every step proves y-x >= 1, no add-add collision
   (x != y+2), inc = 2(y-x)+2 >= 4, so r(LD) = inc(LD) by the
   groundwork inc identity.  1,729 checks, 2 runs byte-identical;
   8 concrete domain spots (a up to 40, c up to 39, t up to 12 /
   a up to 30, c up to 25, t up to 9) replayed with the PUBLISHED
   sym_apply match the symbolic final form exactly.

3. **inc identity + closed form (S4, PROVED, exact algebra)**.
   The step inc 2(y-x)+2 is exactly the increment of the squared
   ordinate sum on the parabola, so for ANY state

     inc = sum(state) - sum(W(m)),  sum(W(m)) = sum_{k=0}^{4m}k^2 - m^2

   (path independence for free).  On the relation subvariety,
   Faulhaber simplification gives the closed form

     s=0:  inc = m^2 + (a+1)^2 + c^2 - 3t^2 - 12t - 14
     s=1:  inc = m^2 + (a+1)^2 + c^2 + (c-1)^2 - 3t^2 - 18t - 29

   Fraction-exact against the identity on all 29 window states and
   a 1,710-point relation grid (a<16, t<10, m<=60), and against the
   box replay (S6) on all 20,352+6 points.  Restricted to a
   census line the closed form is a quadratic in m with leading
   1/2 (as for W/V/RS): the two fitted published inc_forms
   (nov-chains idx 7, 8) match the line fits EXACTLY
   (m^2/2 + 2m + 243/2 and m^2/2 + 2m + 150); the four unfitted
   census B chains are computed by the closed form:
   chain 2: m^2/2+2m+96, chain 3: m^2/2+3m+124,
   chain 4: m^2/2+6m+70, chain 5: m^2/2+3m+120
   (linear coefficients 2, 2, 2, 3, 6, 3).

4. **Window biconditional (S1, computed on [3,22], cap 20m)**.
   Complete (a,c,s,t) scan: 29 predicted cap-20 LD states.  At
   every m: every predicted state is reachable in the published
   census BFS with inc == closed form, and every BFS state that
   structurally solves the LD parametrization is among the
   predictions (bidirectional equality; 1,960 reachable 4-block
   states scanned, 1,931 not of LD form).  The 29 = the 18 unique
   census states + 11 new: (3,2,0,0)@12, (4,2,0,0)@13,
   (4,3,0,0)@14, (3,2,0,1)@15, (5,3,0,0)@15, (3,2,1,0)@16,
   (4,3,0,1)@17, (4,2,1,0)@17, (6,4,0,0)@17, (3,2,1,1)@19,
   (4,3,1,0)@19.

5. **Census reconciliation (S2, byte-exact)**.  All 20 census
   members parameterize; state byte-exact; inc == closed form;
   census canon == grammar template byte-exact.  The census chains
   are lattice lines: chains 0,1,2,3,5 are type I lines
   ((A=a+t, c, s) constant, m steps +2), chain 4 is a type II line
   ((a, s) constant).  THE LINES INTERSECT: chains 3 and 4 share
   the m=18 state LD(5,3,0,1), chains 1 and 4 share the m=20
   state LD(5,2,0,2) -- the census B section has 20 members but 18
   unique states (schema grouping, not a partition, exactly as for
   the RS slice).

6. **Lattice geometry (S5, computed)**.  Type I walk
   (a,t)->(a-1,t+1) sends m -> m+2; type II walk
   (c,t)->(c-1,t+1) sends m -> m+2 (s=0) but m -> m+1 (s=1) -- an
   asymmetry of the s=1 subfamily.  The 29 window states form 9
   walk-components (sizes 1,1,1,2,2,4,4,6,8).  Visibility in the
   25 published no-V chains: 23 of the 29 visible, 6
   census-invisible (all six in the s=1 subfamily or its s=0
   small-m fringe: (3,2,0,1)@15, (3,2,1,0)@16, (4,3,0,1)@17,
   (4,2,1,0)@17, (4,3,1,0)@19, (3,2,1,1)@19); 10 published
   chains contain LD states (idx 7,8,15,17,18,19,20,21,22,24).

## Provenance disclosure

Dependency pins are the published artifacts, verified byte-exact
against the 0324z kit's MANIFEST-sha256 before use and copied into
this kit's scripts/: q20_extract.py (de8329e2...), nov-canon.json
(8108c724...), nov-chains.json (d7460aa6...).  No drift; no repo
checkout was made (connector access only).  ld_groundwork.py was
executed twice with byte-identical output logs (sha256 00674165...).
ld_symbolic.py was executed three times with byte-identical output
logs (sha256 3c37a826...); its concrete cross-check replays the
published sym_apply (q20_extract.py pin) at 8 domain points.

## Epistemic status

inc identity + closed form: PROVED (exact algebra, machine-checked
on the grid + box).  Grammar sufficiency (reachability of
LD(a,c,s,t)(m) from W(m) for EVERY a > c >= 2, s in {0,1}, t >= 0,
with r(LD) = inc(LD)): PROVED (symbolic, exact affine decisions,
ld_symbolic.py; the 29-state + 20,352-point + 6-spot replay of
ld_groundwork.py is now corroboration, not the proof).  Window
biconditional: computed (finite complete enumeration on [3,22],
cap 20m, machine-verified).  NOT proved: the NECESSITY direction
-- that every reachable LD-shape state satisfies the relation and
lies in the family -- remains window-computed only (ld_groundwork
S1), as does LD-exhaustiveness among reachable 4-block states
beyond the window (the group-B analogue of the rs_family.py Part E
biconditional).  11x11 empty board: UNKNOWN, untouched; verdicts
not consumed; n11 lane not touched; generated regions not touched;
check.py/build.py not run (no repo checkout, fast-lane convention,
disclosed); user's computer unreachable (scheduled task).

## Files

- scripts/ld_groundwork.py -- the groundwork verifier (parts
  S1-S6), LD_GROUNDWORK_OK on success; 63,072 checks.
- scripts/ld_symbolic.py -- the universal symbolic sufficiency
  proof (Theorem LD, sufficiency direction), LD_SYMBOLIC_OK on
  success; 1,729 checks; exact-affine prover with loud failure
  on any undecidable decision.
- scripts/q20_extract.py -- published pin (BFS, sym_apply,
  W_blocks, canon_of).
- scripts/nov-canon.json, scripts/nov-chains.json -- published
  pins (census B section with canon paths; 25 no-V chains).
- output/ld-groundwork-log.json -- all 68 machine-check summary
  lines (checks: 63072).
- output/ld-symbolic-log.json -- all 1,730 check lines of the
  symbolic proof (checks: 1729).

## Reproduce

    cd scripts && python3 ld_groundwork.py
    # expect: LD_GROUNDWORK_OK checks=63072 (about 11 seconds),
    # twice, byte-identical output/ld-groundwork-log.json
    python3 ld_symbolic.py
    # expect: LD_SYMBOLIC_OK checks=1729 (under 1 second), twice,
    # byte-identical output/ld-symbolic-log.json

## Next steps (declared)

- Necessity of the relation + LD-exhaustiveness in the window
  biconditional style (Part E analogue) -- the remaining half of
  Theorem LD.
- The 11 individual-grammar chains of the 25 no-V chains
  (K2303/K2304 residual).
- inc_form cross-check of the closed form against the census
  inc_form labels on the 6 census chains (the B-section chains
  carry inc_form; the s=1 subfamily's m+1 type-II walk explains
  any half-integer slope labels).
