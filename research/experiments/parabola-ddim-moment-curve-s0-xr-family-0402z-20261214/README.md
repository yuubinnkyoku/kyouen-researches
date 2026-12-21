# XR(p,r) cross-rounds family (chain idx 14 generalized)
(s0, 0402z); the census chain idx 14 -- the only one of the 25
no-V 4-block chains with zero RS states and zero LD states --
generalized to a two-parameter family with a UNIVERSAL symbolic
sufficiency proof and an exact inc closed form; census
visibility = the inc sublevel set, EXACTLY the ellipse
p^2+3pr+3r^2-p-9r <= 17 (6 cap-20 window states reachable, 51
beyond the inc cap); 628-point box replay

Kit date: 2026-12-14 (fast lane, s0 parabola moment curve),
continuation of the 0337z/0410z session (K2305 Theorem LD).
K2305's declared residual -- the 11 individual-grammar chains of
the 25 no-V chains -- is the target; this kit closes the first of
them (idx 14).  Main at session start: 9399bd47 (K2305 publish).

## What this kit establishes

1. **The XR family form (generalization of chain idx 14)**.  The
   census chain idx 14 (ms [8,10,12], unfitted, endpoint forms
   with the slope-1/2 B1 drift ['1/2','-9']) is the diagonal
   p + r = 4 of the two-parameter family

     XR(p, r)(m) = {-(p+1)} u [-1, r-1] u [r+3, 4m-1] u {4m+1},
     domain p >= 2, r >= 0,
     relation  m = p + 3r + 4

   (idx 14 members: XR(4,0)@8, XR(3,1)@10, XR(2,2)@12).  The
   relation is the reachability budget: the middle block
   [2, 3r] after the (1,2) step is consumed by the rounds, each
   generic round shrinking it by 3 (one point into B2, two into
   B3), the final round consuming the last pair [r+1, r+2]
   exactly; at r = 0 the middle block vanishes already at the
   (1,1) split.  The domain p >= 2 is forced by the B1/B2
   separation (p = 1 would make B1 = {-2} adjacent to B2 lo -1).

2. **Constructive grammar (PROVED universally, Part S)**.  Every
   XR state is reached from W(m) by the single template

     (0,0), (0,1)^p, (1,1), (1,2), [(2,2),(2,3)]^r

   by exact symbolic verification: every state form along the
   grammar is affine in (p, r, u) (u = round index) after
   substituting m(p,r), so every legality / merge / non-merge /
   emptiness decision is an exact affine comparison on
   p >= 2, r >= 0, u in [ulo, uhi].  The prover (_min_sub) is the
   K2305 sound design: EXACT sequential minimization only
   (u at its affine bound, then p at 2, then r at 0; a negative
   coefficient of an unbounded variable returns "unbounded" and
   the proof FAILS loudly).  Merges are proved by exact affine
   equality (merge-lo/merge-hi) or strict separation
   (below/above); undecidable relations raise an error demanding
   a case split.  The only case splits: r = 0 vs r >= 1 (the P2
   remainder emptiness flips exactly at r = 0); the r >= 1
   branch reparametrizes r := R+1 (prover minimum 0 stays
   exact).  Rounds: generic j in [1, R] (VACUOUS when R = 0,
   i.e. r = 1 -- no separate small-r split needed) plus an
   explicit final round j = R+1 in which (2,2) splits the last
   pair [r+1, r+2] and (2,3) splits the B3 maximum 4m -> {4m+1}.
   Phases: P0 seed (0,0) from W(m), P1 (0,1)^p generic
   u in [0, p-1], P2 (1,1), P3 (1,2), rounds.  Every step proves
   y-x >= 1, no add-add collision, inc = 2(y-x)+2 >= 4, so
   r(XR) = inc(XR) by the inc identity.  Both branches end at
   the SAME uniform final form (proved by substitution against
   XR_form).

3. **inc closed form (Part X, PROVED, exact algebra)**.  By the
   norm identity inc = sum(state) - sum(W(m)) with Faulhaber
   simplification on the relation subvariety,

     inc = m^2 + 8m + (p+1)^2 - 3r^2 - 6r - 3

   PROVED as a coefficient-exact polynomial identity in (p, r)
   (bivariate polynomial comparison, no numeric fitting), and
   cross-checked on the 628-point box (path inc == norm identity
   == closed form at every point) and against the census inc
   values 150 / 184 / 222 of the idx 14 members.  Restricted to
   the census diagonal p = 4-r (m = 8+2r) the closed form is a
   quadratic in m, explaining the chain's "unfitted" census
   label (3 members, no fit attempted).

4. **Window accounting (Part E, computed on [3,22], cap 20m)**.
   Complete (p, r) scan: 57 predicted XR states in the window.
   At every m: every BFS-reachable state that structurally
   solves the XR parametrization (form match WITHOUT imposing the
   relation) is among the predictions AND satisfies the relation
   (no necessity counterexample in the window), and every
   predicted state that is reachable has inc == closed form.
   Reachability within the cap: EXACTLY the triangle
   p + r <= 4 -- 6 states: XR(2,0)@6, XR(3,0)@7, XR(4,0)@8,
   XR(2,1)@9, XR(3,1)@10, XR(2,2)@12; the other 51 (all
   p + r >= 5) are beyond the cap, NOT unreachable (sufficiency
   is unconditional by Part S).

4b. **Census visibility = the inc sublevel set, EXACTLY (Part
   E2, PROVED)**.  The published bfs caps the CUMULATIVE PATH
   INC (a neighbor is admitted iff its discovery-path inc <=
   cap; NOT a node count -- correcting the first publication of
   this kit, which said "BFS node budget").  inc is
   path-independent (the Part X norm identity: every path to a
   state has inc = sum(state) - sum(W(m))), so a reachable XR
   state is in the cap-20m census IFF inc(XR(p,r)) <= 20m.  By
   the closed form,

     inc - 20m = 2 * (p^2 + 3pr + 3r^2 - p - 9r - 17)

   (coefficient-exact bivariate identity), so the visible
   region is the ELLIPSE p^2 + 3pr + 3r^2 - p - 9r <= 17
   (positive definite, discriminant 9 - 12 < 0).  Pointwise
   equivalence ellipse-membership == BFS cap-20m membership is
   machine-verified on all 57 window predictions.  The
   small-window shadow of the ellipse is the triangle p+r <= 4.
   This closes the "why does the cut sit exactly at p+r = 4"
   question of the first publication: it is the inc cap, in
   closed form.

5. **Census reconciliation (Part B, byte-exact)**.  Chain idx
   14: all 3 members byte-exact against xr_state with
   inc == closed form (150, 184, 222).  The family crosses the
   published chains: XR(2,0)@6 IS chain 11's m=6 member and
   XR(3,0)@7 IS chain 12's m=7 member (intersection points; the
   other members of those slope-(-1/2)-drift chains are not XR
   states).  XR(2,1)@9 is reachable but appears in NO published
   chain: its endpoint-form continuation (fixed B1 {-(p+1)},
   growing B2) has no 3-member affine line in the census
   grouping, so it is a census singleton -- a new visibility
   fact produced by the family view.

6. **Concrete box replay (Part C)**.  All 624 points of
   p in [2,40] x r in [0,15] plus 4 far spots ((99,0), (2,30),
   (60,25), (200,50); m up to 1354) replayed with the PUBLISHED
   sym_apply: final state byte-exact against xr_state, path inc
   == norm identity == closed form.

## Non-duplication (structural, hand-checked)

XR is not RS: RS(g,w,f) has B2 = [w, w+e+f-1] with lo = w >= 0;
XR has B2 lo = -1 (f = 1 would give the B4 singleton {4m+1} and
B3 hi 4m-1, but B2 = [0, e] still differs from [-1, r-1]).  XR
is not LD: LD has B4 = [4+s+t, 4m] (max 4m, no 4m hole); XR has
B4 = {4m+1} and B3 hi = 4m-1 (the 4m hole).  XR is not V: chain
idx 14 is one of the 25 no-V chains by the published full-census
V-scan (its members solve to no V-parameters).

## Provenance disclosure

Dependency pins are the published artifacts, verified byte-exact
against the 0324z/0337z kits' MANIFEST-sha256 before use and
copied into this kit's scripts/: q20_extract.py (de8329e2...),
nov-chains.json (d7460aa6...).  No drift; no repo checkout was
made (connector access only).  xr_family.py was executed twice
with byte-identical output logs (sha256 3f1fdb34...); its
concrete cross-check replays the published sym_apply
(q20_extract.py pin).

## Epistemic status

inc closed form: PROVED (coefficient-exact polynomial identity).
Grammar sufficiency (reachability of XR(p,r)(m) from W(m) for
EVERY p >= 2, r >= 0, with r(XR) = inc(XR)): PROVED (symbolic,
exact affine decisions, xr_family.py Part S; the 628-point box
replay is corroboration, not the proof).  Window accounting:
computed (finite complete enumeration on [3,22], cap 20m,
machine-verified); census visibility region: PROVED (the
ellipse p^2+3pr+3r^2-p-9r <= 17, by path-independent inc +
the inc cap + the closed form; Part E2).  NOT proved: the NECESSITY direction -- that
every reachable XR-shape state satisfies the relation -- remains
window-computed only (Part E); the 51 states beyond the cap are
explicitly NOT claimed unreachable (sufficiency is
unconditional).  11x11 empty board: UNKNOWN, untouched;
verdicts not consumed; n11 lane not touched; generated regions
not touched; check.py/build.py not run (no repo checkout,
fast-lane convention, disclosed); user's computer unreachable
(scheduled task).

## Files

- scripts/xr_family.py -- the family kit verifier (parts
  S/X/B/E/E2/C), XR_FAMILY_OK on success; 27,489 checks.
- scripts/q20_extract.py -- published pin (BFS, sym_apply,
  W_blocks).
- scripts/nov-chains.json -- published pin (25 no-V chains).
- output/xr-family-log.json -- all 610 logged check lines
  (every Part S proof decision; routine replay/window checks
  counted and summarized; checks: 27489).

## Reproduce

    cd scripts && python3 xr_family.py
    # expect: XR_FAMILY_OK checks=27489 (about 35 seconds),
    # twice, byte-identical output/xr-family-log.json

## Next steps (declared)

- Necessity of the relation beyond the window (Part E analogue)
  -- the remaining half of Theorem XR.
- The remaining 10 individual-grammar chains of the 25 no-V
  chains (idx 14 closed by this kit; K2303/K2304/K2305
  residual).
- The visibility ellipse generalizes: for ANY cap C*m the
  census-visible XR region is {inc <= C*m}, a growing family of
  ellipses; the same argument (path-independent inc + inc cap)
  applies verbatim to the W/V/RS/LD families -- their census
  visibility regions are their inc sublevel sets in closed
  form.
