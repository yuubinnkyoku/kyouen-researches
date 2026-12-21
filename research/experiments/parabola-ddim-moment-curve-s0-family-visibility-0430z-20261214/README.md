# Theorem VIS: census visibility of all ten boundary families is
the inc sublevel set (unified census-level argument)
(s0, 0430z); the K2306 Addendum-10 declared next step -- "the same
argument applies verbatim to W/V/RS/LD" -- delivered in unified
form for ALL TEN published families (L_k, T_t, G_s, G~_s, W, V,
RS, LD, XR, HD): census(m,C) == {X : r(X) <= C} with r the
MINIMAX PATH THRESHOLD; r == inc on every family state (the
monotone grammars), and on [1,110] on EVERY census state
(independent minimax Dijkstra, re-deriving K2296 Theorem U4);
full-range biconditional with all published per-family visible
counts reproduced; the L_k degenerate extension reconciles the
published K2297 count 108 exactly; FINDING: the HD shape's k=1
line is census-reachable (new micro-family outside the published
HD domain, 6 visible members, monotone grammar, the K2307 inc
closed form extends verbatim)

Kit date: 2026-12-14 (fast lane, s0 parabola moment curve),
continuation of the 0402z/0414z sessions (K2306 Theorem XR,
K2307 Theorem HD).  K2306 Addendum 10 (0455z erratum) established
that the census cap is an INC cap and declared the W/V/RS/LD
extension of the E2 ellipse argument as the next step; the
parallel 0414z session delivered the HD instance (K2307 Part E2)
and this kit delivers the unified, family-independent form, plus
the full-range machine verification of all ten families at once.

## The theorem

Let census(m, C) be the published BFS state set (admission rule:
cumulative PATH inc <= cap; the census semantics keep DOWN-steps
y < x as well, so path incs are NOT monotone along arbitrary
paths -- 125,812 of the 251,624 census edges on [1,110] are
down-steps, part U3).  Let

    r(X) = min over W(m)->X paths of (max prefix cumulative inc)

(minimax path threshold; r = +inf if unreachable).  Then:

  (i)   census(m, C) = { X : r(X) <= C } for all m >= 1, C >= 0
        (definitional: the BFS explores every state and every
        admitted edge, so it discovers exactly the states
        reachable along a path whose every prefix stays <= C).
  (ii)  r(X) >= inc(X) for every reachable X: the LAST prefix of
        any path is the path's total inc, which by path
        independence equals inc(X) = sum(X) - sum(W(m)).
  (iii) r(X) <= inc(X) for every FAMILY state X: the published
        family grammars (K2297..K2307) are MONOTONE (every step
        inc = 2(y-x)+2 >= 4 on the domain), so along the grammar
        path every prefix has cumulative inc <= inc(X).  Part M
        replays 94 concrete grammar instances with the byte-exact
        published sym_apply (all ten families, every step >= 4,
        cumulative == closed form == norm, final state == family
        form).
  Hence r(X) = inc(X) for every family state (ALL m, ALL caps --
  not window-limited), and therefore:
  (iv)  for every family F and every cap c*m, the census-visible
        members of F are EXACTLY {domain points : inc_F <= c*m} --
        the closed-form visibility regions of part R.  This is
        the universal form of the K2306 E2 ellipse argument.
  (v)   On [1,110] the equality r = inc extends to EVERY census
        state (not just family states): re-derived here with an
        independent minimax Dijkstra (part U5: r[v] relaxed with
        max(r[u], inc[v]) using the path-independent inc values;
        26,954 states, 0 exceptions), reproducing K2296 Theorem
        U4 on the same graphs.

L1 (coefficient-exact, part U1): one exchange step
x -> x-1, y -> y+1 changes the squared-ordinate norm by exactly
2(y-x)+2 for ALL x, y (up- and down-steps alike); cumulative inc
telescopes to inc(final state) on every path (path independence).
Part U3 re-verifies L1/telescoping pointwise on EVERY census
state and EVERY census edge of the full published range
m in [1,110] at cap 20m (26,954 states, 251,624 edges, admission
closure + cross-path inc equality).

## Why minimax r (the down-step discovery)

The first formulation of this theorem used path MONOTONICITY
("every legal step has y - x >= 1, so step inc >= 4").  That is
FALSE for the census: the published BFS admits down-steps (y < x,
negative step inc; e.g. m=1 admits ((-1,-1),(2,3),(5,5)) via a
step with inc -4), so cumulative path inc is NOT monotone along
arbitrary census paths.  Monotonicity is a property of the
family GRAMMARS (proved in each family kit, replayed in part M),
not of the census.  The theorem was therefore reformulated with
the minimax threshold r, which needs no monotonicity: (i) is
definitional, (ii) is the last-prefix argument, (iii) uses the
grammars.  Part U3 counts the down-steps (125,812) and the
sub-4 non-negative steps (0) on [1,110] for the record.

## Results (all machine-checked, 2,459,296 checks, two runs
byte-identical)

Per-family cap-20m visible census totals on the proper block
domains, m in [1,110] (part E; published values in parentheses --
every one reproduced):

    L_k   80   (the published K2298-era coverage count is 72 on
                the h>=3 convention (B2 with >= 2 points); the 8
                h=2 states (B2 a single point, still a proper
                3-block state) bring the proper-domain count to
                80; the published K2297 full parametric domain
                k=0..9, h>=1 INCLUDING the degenerations counts
                108 -- part E2 reconciles exactly: 108 = 80
                proper + 19 (k=0, B1/B2 merged) + 9 (h=1, B2
                empty), all 2-block states, inc formula and
                biconditional verified on every point)
    T_t   1189 (no published full-range count; window-free)
    G_s   40   (published 40)
    G~_s  27   (published 27)
    W     93   (published 93)
    V     244  (published 244)
    RS    50   (published window count 50; NO visibility beyond
                m=22, so the full-range count IS 50)
    LD    29   (published 29)
    XR    6    (published 6)
    HD    10   (published 10, K2307)

At every domain point of every family: census membership
<==> inc <= 20m (part E, complete enumeration of the domain
boxes: L_k 2,862 / T_t 2,970 / G_s 1,378 / G~_s 1,326 / W 46,852
/ V 325,738 / RS 1,149,260 / LD 46,460 / XR 1,890 / HD 2,916
points), and the inc closed form == norm (checked at every point
with m <= 30, and coefficient-exact symbolically in part R).
Template solver scan: every census state that structurally solves
a family template satisfies the family relation and domain --
EXCEPT the 6 HD-template findings, which are the k=1 line (part F,
below); no other violations.  Solver-structured census counts ==
visible prediction counts for all ten families.  Template
overlap: 101 census states solve >= 2 templates (G~_s subset W
subset V; the K2307 overlap lines HD(a,2)=RS(a,0,1) and
HD(a,3)=XR(a,0)).

Part R re-derives all twelve inc closed forms (L_k, T_t, G_s,
G~_s, W, V (28 monomials), RS w=0, RS w>=1, LD s=0, LD s=1, XR,
HD) from the block forms by Faulhaber in a multivariate exact
polynomial ring, coefficient-exact against the published forms,
and verifies the ten cap-c visibility region identities (R1,
T intervals, H1 even/odd, W2, V4, the RS/LD assembled polynomials,
the K2306 and K2307 ellipses).  The RS and LD cap-c region
polynomials are assembled here from the published inc forms
(explicit c=20 expansions in the log).

Part S (cap sweep): for 141 sampled family states at caps far
from 20m, the per-state admission threshold is exactly inc(X)
(checked at C = inc(X) and C = inc(X)-1) -- the VIS biconditional
at state level.

## FINDING (part F): the HD shape extends below its published
domain -- the k=1 line

The part-E solver scan found 6 census states matching the HD
template SHAPE with the relation satisfied but the domain k >= 2
violated: they are exactly

    HD(a,1)(m) = {-(a+1)} u {1} u [3,4m-1] u {4m+1},  m = a+2,

for a = 0..5 (m = 2..7; inc = m^2+8m+(a+1)^2-3 = 2m^2+6m-2,
which exceeds 20m from m = 8, so exactly 6 members are
cap-20m-visible).  Machine-checked:

  - monotone grammar (0,1) [a=0] / (0,0),(0,1)^(a-1),(0,2) [a>=1]:
    replayed with the byte-exact sym_apply for a in [0,40]:
    every step inc >= 4, cumulative == the K2307 closed form,
    which extends VERBATIM to k=1, final state == HD(a,1)(m);
    the states along the grammar are affine in (a,t);
  - full-range biconditional (m in [1,110]): inc formula == norm
    and census membership <==> inc <= 20m at every a, visible
    exactly at a = 0..5;
  - r == inc on the visible members (part U5).

Epistemic status: grammar + biconditional machine-checked (finite,
a <= 40 for the grammar); the universal-a reachability claim is a
CONJECTURE pending a K2307-style symbolic proof (declared next
step).  Note the k=1 line is NOT any published family: B2 = {1}
is above RS's B2 lo = w >= 0 line only at w=1 (but RS B1 is a
2-point block [-(g+1),-g] there, not a singleton), and above
XR's B2 = [-1, r-1]; it is also outside L/T/G/G~/W/V/LD by block
structure.  The published HD domain boundary k >= 2 is thus NOT
the reachability boundary of the HD shape.

## Residual census (family-ization targets for the next kits)

Census states on [1,110] solving NO family template, by block
count: 159 two-block, 2,529 three-block, 12,980 four-block,
8,863 five-block, 784 six-block, 1 seven-block (total 25,316;
1,638 distinct structured states vs 1,758 with multiplicity).
The unique seven-block state: m=21, {−5,−3,−1,1,3,5} u [7,84],
inc = 420 = 20m exactly (a cap-frontier state).  The full
12,980-state four-block residual list (m + block form) is
dumped in output/family-visibility-log.json as the direct input
for the next family-ization passes (the K2305/K2306/K2307
one-off chains were exactly such residuals at the window scale).

## Reproduction

    python3 scripts/family_visibility.py

(34 s; prints FAMILY_VISIBILITY_OK checks=2459296; writes
family-visibility-log.json; run twice, byte-identical output
verified -- run1.log/run2.log in output/).  Requires only
q20_extract.py (published pin, sha256 de8329e2..., byte-exact
from the K2306 XR kit MANIFEST).  No repo checkout needed
(fast-lane convention).

## Epistemic status summary

- Theorem VIS: PROVED ((i) definitional, (ii) last-prefix,
  (iii) the published monotone grammars; L1 coefficient-exact;
  U3/U5/M mechanical on [1,110]).
- Family inc closed forms: PROVED (Faulhaber identities, part R,
  independent re-derivations).
- Part E/E2/S: computed (finite complete enumeration of the
  domain boxes on [1,110] / sampled caps).
- Part F: grammar + biconditional machine-checked (finite);
  universal-a reachability CONJECTURE.
- Reachability of family states is NOT reproved here (published
  kits); part E verifies the BFS side.
- 11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
  check.py/build.py: not run (no repo checkout; fast-lane
  convention, disclosed).
