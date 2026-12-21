# FINDING: the residual census is organized as an anchor-push web
-- two infinite ladder systems (a 2-parameter web + five 1-parameter
3-block-side ladders) that account for EVERY line of the complete
<=2-step shell (s0, 0540z)

The K2312 one-step residual line X(m) is not an isolated rung: it
is S(0,0) of a two-parameter family of 4-block states, the
anchor-push web

    S(a,b)(m) = {-(a+1)} u [1, h-1] u [h+1, 4m-1] u {4m+b+1},
    h = m + b - a,   a,b >= 0,  m >= 2,  2 <= h <= 4m-2,

reached from W(m) by the grammar

    G(a,b) = (0,1) on W, then b pushes (2,3) and a pushes (0,1)

in ANY order that keeps the intermediate h inside the band
[2, 4m-2] (the greedy word -- rights while h < 4m-2, then lefts --
works for every domain point; every intermediate state is itself a
web point S(i,j), so the push lemmas chain along the word), with
the exact closed form

    inc(S(a,b)) = (2a+6b+8)m + 2ab + 2a + 2b + 2.

S(0,0) = X(m) (K2312 verbatim); the diagonal S(k-1,k-1) = X_k
(the both-anchor ladder); S(j,0) = L_j (left ladder); S(0,j) = R_j
(right ladder).  Every step inc >= 2m+2 >= 4, so every grammar is
MONOTONE and Theorem VIS (K2310) gives r = inc: the census-visible
members of the web at cap c*m are EXACTLY the closed-form region
{inc <= c*m}.

## Theorem T3: five 3-block-side ladders

Each grown from a one-step rung by a single repeated push, each
with an explicit grammar, domain, and closed-form inc:

    TL_j  = {-(j+2)} u [1,m-j-3] u [m-j-1,4m]       inc (2j+4)m
            dom m >= j+4        (from the T_0 rung of the published T_t)
    TR_j  = [-1,0] u [2,m+j-2] u [m+j,4m-1] u {4m+j+1}
            inc (6j+10)m + 4j   dom m >= 4, j <= 3m-3
    BJ_j  = [0,m+j] u [m+j+2,4m-1] u {4m+j+1}
            inc 6m(j+1)         dom j <= 3m-4
    BJp_j = [0,m+j] u [m+j+2,4m-1-j] u [4m-j+1,4m+1]
            inc 6m(j+1) - 2j(j+1)   dom 2j <= 3m-5
    BL_j  = {-(j+1)} u [1,m-j] u [m-j+2,4m-2] u [4m,4m+1]
            inc (2j+14)m + 4j   dom m >= j+2

TL/TR grow from the T_0 rung of the published T_t family; BJ/BJp/
BL from the 3-block one-step line B(m) = [0,m] u [m+2,4m-1] u
{4m+1} (ONE step (1,1) from W, inc 6m).  All five are monotone
(every step inc >= 4), so Theorem VIS again gives r = inc and the
cap-c*m visible members are exactly {inc <= c*m}.

## The complete <=2-step shell is fully accounted for (H1)

All 2-step grammars on W: 23 stabilize with >= 40 states on
[2,60] and affine-extend to [61,110], collapsing to 16 distinct
state lines, and EVERY line is accounted for:

  - 2 published T_t family members: the T_0 rung itself (grammar
    (0,1)+(3,1)) and one further T_t member (grammar (0,0)+(1,1));
  - W itself, via the zero-inc return grammars ((0,0)+(2,0),
    (0,1)+(3,0), (1,1)+(2,0));
  - 12 ladder-rung lines, carrying 13 rung names (the BJ_0 = BJp_0
    line carries both): S(0,0), S(1,0), S(0,1), S(1,1), TL_0,
    TR_0, TR_1, BJ_0=BJp_0, BJ_1, BJp_1, BL_0, BL_1;
  - ONE new residual line, the rim line

        Y(m) = [-1,0] u [2,m-1] u [m+1,4m-2] u [4m,4m+1]

    (grammar (0,1) then (1,2)), with inc(Y(m)) = 16m (symbolic
    Faulhaber identity) <= 20m for every m >= 1: the WHOLE line is
    cap-20m visible, universally.

So the <=2-step shell contains no stray lines: every shallow
residual is a web member, a T_t member, or Y.

## Machine checks (89 checks, two runs byte-identical, ~2 s)

  P1  symbolic (exact linear polytope sign analysis, Fractions):
      every comparison of the published sym_apply mirrored on
      affine endpoints is DEFINITE on the domain polytope for the
      base lemma, both S push lemmas, and all 10 T3 base+push
      lemmas; any indefinite comparison aborts (ProofFail).
  P2  Faulhaber: norm(family) - norm(W) == the closed-form inc as
      an exact multivariate polynomial identity (S web, five T3
      ladders, Y).
  P3  monotonicity: every step inc >= 4 on its domain (linear,
      asserted inside each lemma driver) -> r = inc via VIS.
  P4  concrete replay: the published byte-exact sym_apply
      reproduces every closed form on the grid m in [2,110],
      a,b <= 12 (18,003 points), beyond-the-window spots m <= 300,
      a,b <= 20 (12,348), and all T3 ladder points in range
      (8,620); the greedy word stays ON the web at every prefix
      (each intermediate equals S(ai,bi) exactly).
  P5  census biconditional on [2,110]: ladder point in
      census(20m) <==> inc <= 20m, all 24,803 points (3,082
      visible), exact.
  P6  visible rungs at cap 20m match the closed-form regions:
      S: (0,0),(1,0),(2,0),(3,0),(4,0),(5,0),(0,1),(1,1),(2,1);
      TL j <= 8, TR j <= 1, BJ j <= 2, BJp j <= 3, BL j <= 2.
  P7  residual cross-check: every visible 4-block ladder point is
      in the published K2310 four-block residual dump (1,500 of
      the 12,978 dump states covered); every visible 3-block
      ladder point is in the recomputed 3-block residual census
      (1,582 ladder-point memberships = 1,473 unique states, the
      BJ_0 = BJp_0 line counted under both names; one-way
      membership, the remaining 1,056 unique R3 states are not
      visible ladder points).
  H1  the complete <=2-step shell census above (16 lines fully
      classified).
  H2  depth census of the published 12,978-state dump (depth
      distribution 1..18, {1:109, 2:868, ..., 18:1}); the
      depth<=2 census residuals are EXACTLY the shell lines'
      visible states: 4-block equality over all m >= 2 (9
      residual lines), 3-block equality over m >= 4 (4 residual
      lines), with the 10 degenerate merge states at m in {2,3}
      and the 5 m=1 degenerate states listed explicitly.
  H3  consistency remarks: the 6 dump states that classify as HD
      under the any-domain convention are exactly {L_j(j+2):
      j=0..5} = the HD-k line n L-ladder intersection
      {L_{k-1}(k+1)}, visible iff k <= 6 (closed form 2j^2-6j-22
      <= 0); the m=1 dump is a single state; the zero-inc return
      grammars; (1,0) is always skipped (x = m+1 = y+2 identity).
  Y   the rim line: inc = 16m symbolic; census membership on
      [2,110] is part of H2's depth<=2 equality.

## Reproduction

    python3 scripts/anchor_ladders.py

(prints ANCHOR_LADDERS_OK checks=89; writes
output/anchor-ladders-log.json; run twice, byte-identical output
verified -- run1.log/run2.log in output/).  Requires q20_extract.py
and family_visibility.py (published pins, sha256 de8329e2... and
7dd6ffac..., byte-exact from the K2306/K2310 kit MANIFESTs); P7/
H2/H3 additionally read the sibling K2310 kit's
output/family-visibility-log.json if present (without it the run
passes with 88 checks and skips the dump cross-checks, per the
K2312 Q5 convention).  No repo checkout needed (fast-lane
convention).

## Epistemic status summary

- S(a,b) census-reachable for every domain point (any band-keeping
  order; greedy word exists): PROVED (P1 push lemmas chained
  along the word + P4 prefix replay; the band-keeping greedy
  argument is recorded here).
- inc closed forms (S web, five T3 ladders, Y): PROVED (P2 exact
  polynomial identities).
- Monotonicity, hence r = inc and the closed-form visible regions
  for all seven systems: PROVED (P3 + Theorem VIS, K2310).
- T3 reachability on the stated domains: PROVED (P1 base+push
  lemmas, chained).
- Y census-reachable (2 steps) and whole-line visible: PROVED
  (grammar replay + P2 + 16m <= 20m).
- Shell completeness (16 lines, no strays): COMPUTED on [2,110]
  (H1); the shell enumeration itself is a finite check by
  construction (all 2-step grammars), so the classification is a
  finite complete enumeration, not a sample.
- P4/P5/P6/P7, H2 depth census, H3 remarks: COMPUTED (finite, on
  the stated grids; P7 is one-way membership -- every visible
  ladder point lies in the residual dump/census; the 1,056
  uncovered unique R3 states are 3-block residuals that are not
  visible ladder points, not classified here).
- 11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
- check.py/build.py: not run (no repo checkout; fast-lane
  convention, disclosed).
