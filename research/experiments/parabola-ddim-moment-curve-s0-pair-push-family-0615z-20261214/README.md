# s0 pair-push family P(r,d): one two-parameter family behind the 0610z U/V survey (universal proof + R3 coverage)

Session 0615z (2026-12-14), fast lane (s0).  Follows the 0610z
erratum survey (11 affine 3-block lines covering 858 of the 1,056
uncovered R3 states, designated "the next session's theorem
targets"): all eleven lines are slices of ONE two-parameter family,
now proved universally.

## Theorem PP (PROVED, universal)

For r >= 1, d >= 1, m >= r+2+(r+1)d:

    P(r,d)(m) = [-d, r-d] u [r+1, m-1-(r+1)d] u [m-(r+1)d+1, 4m]

is a valid state reachable from W(m) by the explicit monotone
grammar

    entry   (0,0),(1,1)     W -> P(1,1) = T_1         (m >= 5)
    r-loop  (1,1)           P(r',1) -> P(r'+1,1)     (m >= 2r'+5)
    d-loop  (0,1),(1,2)^r   P(r,d') -> P(r,d'+1)      (m >= 2r+3+(r+1)d)

(r-first composition; total (r+1)d steps, every intermediate a valid
state), with

    inc(P(r,d)) = (r+1)d(2m - r(d+1)).

Element accounting: the r+1 elements 0..r of W's first block are
each pushed DOWN by d (first block becomes [-d, r-d]); the top
(r+1)d elements of W's first block are each pushed UP by 1 (third
block grows to [m-(r+1)d+1, 4m]).  The d-loop intermediate I_D(s)
(4 blocks) is

    [-d-1, -d+s-2] u [-d+s, r-d] u [r+1, m-1-U-s] u [m+1-U-s, 4m],
    U = (r+1)d,

and the final step s=r drops the emptied remainder block [-d+r, r-d]
and merges the pushed singleton into the growing first block.

## Proof method (T1, machine)

The published sym_apply mirrored verbatim on MULTIVARIATE
polynomial endpoints (m, r, d, s) over Fractions; every comparison
decided by CORNER SUBSTITUTION: each comparison polynomial is
linear in m, so its extremum over m >= B(r,d[,s]) sits at m = B;
substituting B and then a fixed variable-shift chain
(r := s+k+X, s := lo+Y, d := lo+Z) maps the remaining domain to the
nonnegative orthant, where the coefficient expansion is checked
exactly.  Any comparison not decided this way aborts (ProofFail);
for this family every comparison of all five lemmas is decided
(sound and complete here).  Step-inc forms: entry 2m, 2m-4;
R1 2m-4r-4; d-loop 2m-2rd', then 2m-2rd'-4s (s=1..r).  All >= 4 on
the domains (T3), so every step is monotone and Theorem VIS (K2310)
gives r = inc.

T2: Faulhaber: norm(P(r,d)) - norm(W) == (r+1)d(2m-r(d+1)) as an
exact trivariate polynomial identity; entry/R-part and d-loop
telescopes verified as bivariate/trivariate identities.

## Visibility (PROVED via VIS)

At cap c*m the census-visible members are exactly {inc <= c*m}.
At c=20: the whole line is visible iff 2(r+1)d <= 20; otherwise the
window is m <= r(r+1)d(d+1)/(2(r+1)d-20) (windowed super-cap-slope
slices, the 3-block counterparts of the K2314 B_k/E_3 windowed
families).

## Correspondences (machine-verified)

- P(r,1) = T_r: the d=1 column is exactly the published T_t family
  (K2298 Theorem T); state forms and inc forms 2(t+1)(m-t) agree
  (t=1..12 against the template; classify(P(r,1)) == T_t at sample
  points).
- The eleven 0610z survey lines are slices:
  U1=P(1,2), U2=P(1,3), U3=P(2,2), U4=P(1,4), U5=P(3,2), U6=P(2,3),
  U7=P(1,5), U8=P(4,2), V1=P(5,2), V2=P(3,3), V3=P(2,4).
  The survey's two fitted subfamilies are exactly the r=1 column
  (pair-anchor ladder) and the d=2 row; V2/V3 are interior points.
  All 11 inc forms and windows match exactly (T6 asserts; per-line
  states: U1 104, U2 102, U3 101, U4 100, U5 98, U6 98, U7 98,
  U8 95, V1 27, V2 20, V3 15; total 858).
- NEW windowed census slices beyond the survey (predicted by the
  closed form, confirmed in the census): (1,6) window [15,21] 7
  states, (4,3) [21,24] 4, (6,2) [22,31] 10, (7,2) [25,28] 4 -- 25
  states.
- P is disjoint from the K2313 3-block ladder points (T6 asserts
  |P_vis and lad3| = 0), and the only published family matching any
  P slice is T_t (P_classified = {T_t: 1081}, the whole d=1 column).

## R3 coverage (COMPUTED on [1,110], cap 20m)

Recomputed 3-block residual census (published any-solver-hit
convention): |R3| = 2,529; K2313 3-block ladder covered 1,473;
uncovered 1,056 (all three match the 0610z erratum exactly).
P(r,d) census-visible states on [1,110]: 1,964, of which 883 in the
uncovered set (the survey's 11 lines: 858; the 4 new slices: 25).
Leftover: 173 states (the erratum's 198 minus the 25 new-slice
states).  Leftover profile: 49 at m < 12 (the same 49 as the
erratum's small-m set -- all outside P), 124 at m >= 12; canon
depth 1..17; top canon 3-prefixes: (0,0),(0,1),(0,1) with 101
states (58%), (0,0),(0,1),(1,1) with 40, (0,0),(1,1),(1,1) with 12
-- the direct input for the next family-ization pass (L3 on the
3-block side).

## Machine checks (T1-T7): 148,411 checks, two runs byte-identical, ~1 s

- T1 symbolic lemmas (entry / R1 / D_first / D_mid / D_last) with
  the corner-substitution oracle: PROVED universal.
- T2 Faulhaber + telescopes: exact polynomial identities.
- T3b T-column correspondence (template + classify).
- T4 concrete replay: 965 points (all (r,d) with domain <= 110 x
  m in [dom,dom+2], plus 36 beyond-the-window spots up to m=500);
  published byte-exact sym_apply; every intermediate valid;
  per-step incs match the symbolic forms; finals and totals match.
- T5 census biconditional: 14,492 (r,d,m) points on [1,110]:
  membership <=> inc <= 20m, BFS inc == closed form, 0 mismatches.
- T6 R3 coverage + survey verification + new slices (numbers above).
- T7 leftover analysis.

Reproduce: python3 scripts/pair_push_family.py (prints PAIR_PUSH_OK
checks=148411; writes output/pair-push-log.json).  run1.log and
run2.log: two runs, byte-identical stdout; the two JSON outputs
cmp-identical.

## Epistemic status

Theorem PP (family form, grammar reachability, step-inc forms,
monotonicity, inc closed form, visibility closed form): PROVED
universal (symbolic, exact arithmetic; independent of the concrete
replay).  Census checks T4/T5/T6/T7: COMPUTED on [1,110] (cap 20m)
and the stated beyond-window spots; no claim beyond that window.
The 11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
check.py/build.py not run (no repo checkout, fast-lane convention).
User's computer unreachable (scheduled task).
