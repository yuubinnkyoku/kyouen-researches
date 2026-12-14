# HD(a,k) family (chains idx 11 and 12 generalized)
(s0, 0414z); the census chains idx 11 and 12 -- the two
slope-(-1/2) B1-drift one-off chains singled out as the next
targets at the end of the 0402z XR kit -- generalized to a
two-parameter family with a UNIVERSAL symbolic sufficiency proof
and an exact inc closed form; TWO overlap lines found (the k=2
subfamily IS the RS e=0/w=0/f=1 degenerate line, the k=3
subfamily IS the XR r=0 subfamily), so the genuinely new content
is k >= 4; census visibility = the inc sublevel set, EXACTLY the
ellipse a^2+ak+k^2-4a-7k <= 5 (10 cap-20 window states reachable,
90 beyond the inc cap); 973-point box replay

Kit date: 2026-12-14 (fast lane, s0 parabola moment curve),
continuation of the 0337z/0402z session (K2305 Theorem LD, K2306
Theorem XR).  K2306's declared residual -- the 10 remaining
individual-grammar chains of the 25 no-V chains -- is the
target; this kit closes two of them (idx 11 and 12).  Main at
session start: 55591f05 (K2306 publish), plus the 37169dab
erratum/ellipse commit.

## What this kit establishes

1. **The HD family form (generalization of chains idx 11/12)**.
   The census chains idx 11 (ms [4,6,8]) and idx 12 (ms [5,7,9])
   are the two diagonals of the two-parameter family

     HD(a, k)(m) = {-(a+1)} u {2-k} u [3, 4m-1] u {4m+1},
     domain a >= k-1, k >= 2,
     relation  m = a + k + 1

   (idx 11: HD(1,2)@4, HD(2,3)@6, HD(3,4)@8; idx 12:
   HD(2,2)@5, HD(3,3)@7, HD(4,4)@9).  The relation is the
   reachability budget: the prefix (0,1)^a consumes a; the (1,1)
   split (legal iff k >= 3) creates the walker {0} and pushes
   {k} into B3; the middle block [2, k-1] (size k-2) is consumed
   by k-2 rounds of (1,2), each moving one point from the middle
   top into B3 while the walker steps down by 1; the final round
   splits the B3 maximum 4m -> {4m+1}.  At k = 2 the middle is
   already empty at the (1,1) stage -- in fact block1 = [1,1] is
   a singleton, (1,1) is illegal, and the single (1,2) both
   creates the walker and splits the maximum.  The domain
   a >= k-1 is forced by the B1/B2 separation (a = k-2 would make
   B1 = {-(k-1)} adjacent to B2 = {2-k}: gap 0).

2. **Constructive grammar (PROVED universally, Part S)**.  Every
   HD state is reached from W(m) by the template

     (0,0), (0,1)^a, [(1,1) iff k >= 3], (1,2)^(k-2)
     (k = 2: the single (1,2) replaces the whole tail)

   by exact symbolic verification: every state form along the
   grammar is affine in (a, k, u) (u = round index) after
   substituting m(a,k), so every legality / merge / non-merge /
   emptiness decision is an exact affine comparison.  The prover
   (_min_sub) is the K2305/K2306 sound design: EXACT sequential
   minimization only (u at its affine bound, then a at the exact
   coupling bound, then k/K at its branch minimum; a negative
   coefficient of an unbounded variable returns "unbounded" and
   the proof FAILS loudly).  The case splits are exactly
   k = 2 / k = 3 / k >= 4: the (1,1) remainder emptiness flips
   at k = 3 (block [1, k-1] is a pair at k = 3, a singleton at
   k = 2 where (1,1) is illegal), and the k >= 4 branch
   reparametrizes k := K+4 (prover minimum 0 stays exact).  In
   the k >= 4 branch the generic rounds run t in [1, K]
   (VACUOUS when K = 0, i.e. k = 4), then an explicit
   singleton-middle round t = K+1 (block2 = [2,2]: the remainder
   is empty EXACTLY, y == s, no split needed), then the final
   round splits 4m.  All three branches end at the SAME uniform
   final form (proved by substitution against HD_form; constant
   substitutions k := 2 / k := 3 and the reparametrization
   k := K+4 are separate helpers, the latter carrying old-k
   coefficients into K unchanged).  Every step proves y-x >= 1,
   no add-add collision, inc = 2(y-x)+2 >= 4, so
   r(HD) = inc(HD) by the inc identity.

3. **inc closed form (Part X, PROVED, exact algebra)**.  By the
   norm identity inc = sum(state) - sum(W(m)) with Faulhaber
   simplification on the relation subvariety,

     inc = m^2 + 8m + (a+1)^2 + (k-2)^2 - 4

   PROVED as a coefficient-exact polynomial identity in (a, k)
   (bivariate polynomial comparison, no numeric fitting), and
   cross-checked on the 973-point box (path inc == norm identity
   == closed form at every point) and against the census inc
   values of the six chain members (chain 11: 48 / 90 / 144,
   chain 12: 70 / 118 / 178 -- all == closed form).

4. **Window accounting (Part E, computed on [3,22], cap 20m)**.
   Complete (a, k) scan: 100 predicted HD states in the window.
   At every m: every BFS-reachable state that structurally
   solves the HD parametrization (form match WITHOUT imposing
   the relation) is among the predictions AND satisfies the
   relation (no necessity counterexample in the window), and
   every predicted state that is reachable has inc == closed
   form.  Reachability within the cap: EXACTLY 10 states -- 5 on
   the k=2 line (a = 1..5), 3 on the k=3 line (a = 2,3,4), 2
   with k = 4 (a = 3,4); the other 90 are beyond the cap, NOT
   unreachable (sufficiency is unconditional by Part S).

4b. **Census visibility = the inc sublevel set, EXACTLY (Part
   E2, PROVED)**.  The published bfs caps the CUMULATIVE PATH
   INC (a neighbor is admitted iff its discovery-path inc <=
   cap), inc is path-independent (the norm identity), so a
   reachable HD state is in the cap-20m census IFF
   inc(HD(a,k)) <= 20m.  By the closed form,

     inc - 20m = 2 * (a^2 + ak + k^2 - 4a - 7k - 5)

   (coefficient-exact bivariate identity), so the visible
   region is the ELLIPSE a^2 + ak + k^2 - 4a - 7k <= 5
   (positive definite, discriminant 1 - 4 < 0).  Pointwise
   equivalence ellipse-membership == BFS cap-20m membership is
   machine-verified on all 100 window predictions.  This is the
   K2306 Addendum-10 argument applied verbatim to the third
   family, as predicted there.

5. **Census reconciliation (Part B, byte-exact)**.  Chains idx
   11 and 12: all 6 members byte-exact against hd_state with
   inc == closed form.  TWO overlap lines (byte-exact):
   HD(a,3) == XR(a,0) for every a >= 2 -- the whole r=0
   subfamily of Theorem XR lies in HD; and HD(a,2) == RS(a,0,1)
   for every a >= 1 -- the k=2 subfamily IS the e=0, w=0, f=1
   degenerate line of Theorem RS (e = (m-2-g-f)/2 = 0 exactly
   on the relation m = g+3).  So the genuinely new HD content is
   k >= 4 (B2 = {2-k} <= -2, below every RS B2 (lo = w >= 0),
   every XR B2 (lo = -1), every LD B4 structure, and no V).
   Visibility accounting of the 10 window states: ALL lie in
   published chains (no census singletons): the 5 k=2 states on
   RS lines (chains 0/1/3/5 at their minimal m, the RS g-walk
   line chain 10, the RS (g,e) anti-diagonal chain 13), the 3
   k=3 states on the XR r=0 line (chains 11/12/14), the 2 k=4
   states in chains 11/12.  The one-off residual of the 25
   no-V chains drops from 10 to 8 (idx 11, 12 closed by this
   kit; idx 14 was closed by XR).

6. **Concrete box replay (Part C)**.  All 969 points of
   k in [2,20] x a in [k-1,60] plus 4 far spots ((99,2),
   (60,30), (150,50), (200,2); m up to 203) replayed with the
   PUBLISHED sym_apply: final state byte-exact against
   hd_state, path inc == norm identity == closed form.

## Non-duplication (structural, hand-checked)

HD(k >= 4) is not RS: RS(g,w,f) has B2 = [w, w+e+f-1] with
lo = w >= 0; HD has B2 = {2-k} <= -2.  HD is not XR: XR has
B2 = [-1, r-1] (a singleton only at r = 0, where it is {-1} =
the k = 3 overlap line); HD k >= 4 has B2 = {2-k} <= -2.  HD is
not LD: LD has B4 = [4+s+t, 4m] (max 4m, no 4m hole); HD has
B4 = {4m+1} and B3 hi = 4m-1.  HD is not V: chains idx 11/12
are among the 25 no-V chains by the published full-census
V-scan.  The k = 2 and k = 3 subfamilies ARE RS and XR lines
respectively -- recorded as overlap lines, not as new content.

## Provenance disclosure

Dependency pins are the published artifacts, verified byte-exact
against the 0324z/0337z/0402z kits' MANIFEST-sha256 before use
and copied into this kit's scripts/: q20_extract.py (de8329e2...),
nov-chains.json (d7460aa6...).  No drift; no repo checkout was
made (connector access only).  hd_family.py was executed twice
with byte-identical output logs (sha256 6fd0f0c7...); its
concrete cross-check replays the published sym_apply
(q20_extract.py pin).

## Epistemic status

inc closed form: PROVED (coefficient-exact polynomial identity).
Grammar sufficiency (reachability of HD(a,k)(m) from W(m) for
EVERY a >= k-1 >= 1, k >= 2, with r(HD) = inc(HD)): PROVED
(symbolic, exact affine decisions, hd_family.py Part S; the
973-point box replay is corroboration, not the proof).  Window
accounting: computed (finite complete enumeration on [3,22],
cap 20m, machine-verified); census visibility region: PROVED
(the ellipse a^2+ak+k^2-4a-7k <= 5, by path-independent inc +
the inc cap + the closed form; Part E2).  NOT proved: the
NECESSITY direction -- that every reachable HD-shape state
satisfies the relation -- remains window-computed only
(Part E); the 90 states beyond the cap are explicitly NOT
claimed unreachable (sufficiency is unconditional).  11x11
empty board: UNKNOWN, untouched; verdicts not consumed; n11
lane not touched; generated regions not touched; check.py/
build.py not run (no repo checkout, fast-lane convention,
disclosed); user's computer unreachable (scheduled task).

## Files

- scripts/hd_family.py -- the family kit verifier (parts
  S/X/B/E/E2/C), HD_FAMILY_OK on success; 48,286 checks.
- scripts/q20_extract.py -- published pin (BFS, sym_apply,
  W_blocks).
- scripts/nov-chains.json -- published pin (25 no-V chains).
- output/hd-family-log.json -- all 902 logged check lines
  (every Part S proof decision; routine replay/window checks
  counted and summarized; checks: 48286).

## Reproduce

    cd scripts && python3 hd_family.py
    # expect: HD_FAMILY_OK checks=48286 (under a minute),
    # twice, byte-identical output/hd-family-log.json

## Next steps (declared)

- Necessity of the relation beyond the window (Part E analogue)
  -- the remaining half of Theorem HD (same residual as XR/LD).
- The remaining 8 individual-grammar chains of the 25 no-V
  chains (idx 11, 12, 14 closed; K2303/K2304/K2305/K2306/K2307
  residual).
- The overlap-line structure suggests checking whether the
  remaining one-off chains pair up along diagonals of further
  two-parameter families with RS/XR/HD overlap lines at their
  low-k edges.
