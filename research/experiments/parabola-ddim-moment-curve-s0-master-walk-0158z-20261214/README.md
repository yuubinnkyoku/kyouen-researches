# Theorem V: the master cross-walk family V(p,k,a,l) (s0, 0158z);
# all 40 dominant-cluster chains unified; universal reachability;
# ERRATUM 0158z+e: the 5 extra signature chains are DIAGONAL V-chains;
# NEW (part F): 238 of 446 census chains are straight V-lattice lines

Kit date: 2026-12-14 (fast lane, s0 parabola moment curve),
continuation of the 0110z session (K2301 Theorem W; its Addendum 2
mapped the 26-chain lead this kit closes).  Main at session start:
d37eb328 (unchanged at publish time; K2302 free by commit-message
scan).

## What this kit closes

The 0110z Addendum 2 lead: the 26 same-signature non-W chains,
hypothesized there as "second cross-walk" states.  They are -- and
more: ALL 40 chains of the dominant [0,0,0,0,0,1/2,1/2,4] cluster
(the 14 W chains AND the 26 others) are members of ONE
five-parameter family V(p,k,a,l), whose reachability from W(m) is
proved universally.

1. **Theorem V (master cross-walk family, PROVED, universal)**.
   For q >= 1, a >= 1, k >= 1, l >= 0, h >= 0 (p = q+a, so p >= 2
   and 1 <= a <= p-1), m = 2h + M0 with
   M0 = p+5+(k-1)(p+1)+a+k+l(a+2), S = (k-1)(p+1)+a:

     V(p,k,a,l)(m) = [-1-p, -p+k-2] u [k-1-a, k+l-1-a]
                     u [k+l, k+l+h] u [m-2-p-S-l(a+1)-h, 4m],

     inc(V(p,k,a,l)(m)) = m^2/2 + (pk+al+a+1) m
         + (p+2) k (p - a - pk/2 - al) + (a(a+2)/2)(1 - l^2),

   reached by the explicit chain

     C(p,k,a,l,h) = (0,0), (0,1) x p, (1,1),
                    [(1,2) x p, (1,1)]^(k-1),    merging rounds
                    (1,2) x a,                   last level-1 run
                    (2,2),
                    [(2,3) x a, (2,2)]^l,        level-2 rounds
                    (3,3) x h                    descent

   Structure: the (0,1)^p prefix pushes the left walker down; each
   of the k-1 MERGING level-1 rounds walks a fresh walker (created
   by a (1,1) bridge) down exactly p steps so it lands adjacent to
   the accumulated left interval (unconditional merge); the LAST
   level-1 run walks only a <= p-1 steps (unconditional
   non-merge, q = p-a >= 1); the (2,2) closing splits the fresh
   walker {k} off the middle block; each of the l level-2 rounds
   walks a fresh walker down exactly a steps (adjacent to the
   walker complex: unconditional merge) and re-bridges; the
   (3,3)^h descent dissolves the middle block exactly.  Every
   step inc = 2(y-x)+2 >= 4 > 0, so cumulative inc is strictly
   monotone and

       r(V(p,k,a,l)(m)) = inc(V(p,k,a,l)(m)),

   hence for EVERY cap c (Corollary V4, proved):
   V(p,k,a,l)(m) in reachable(m, c*m) iff m^2 + 2(B-c)m + 2C <= 0
   within the parity domain, B = pk+al+a+1, C the constant term.

   Method (composite coordinates).  The state forms contain the
   degree-2 combinations (k-1)(p+1), l(a+1), (i-1)(p+1); they are
   introduced as AUXILIARY VARIABLES S = (k-1)(p+1)+a,
   T = l(a+1), r = (i-1)(p+1) (level-1) / (i-1)(a+1) (level-2),
   which keeps every state form affine in (h,q,a,k,l,S,T,i,r,u).
   Decisions are proved over the box i in [1,imax], r in [0,rmax]
   (rmax affine in S or T), which CONTAINS the true curve, so box
   decisions are sound; polynomial identities are proved in
   composite coordinates and instantiated before comparison with
   full-coordinate claims.  The proof is executed on SIX
   sub-domains -- h in {0},{1},>=2 crossed with l in {0},>=1 --
   because block EMPTINESS at the minimal m is degenerate there
   (the middle block dissolves one step earlier at h=0; the
   level-2 closing of the last round empties it only at h=0);
   within l >= 1 the last level-2 round is verified separately
   (i := l, r := T-a-1 substituted) from the body rounds.  The
   merge pattern itself is identical on all six runs; every
   decision is UNCONDITIONAL on its run domain (polynomial
   identity or exact affine corner minimum); legality is the
   census check y-x >= 1 (subsuming both sym_apply skips x == y
   and x == y+2).  1002 asserted decisions across the six runs
   (phase lemmas SV0..SV7, induction-stitched over the round
   index i).  Part X proves the inc closed form twice
   independently: as a Faulhaber norm identity (X1) and by
   symbolically summing the step incs (X3); X2 checks the W
   slice.
2. **Corollary V1 (proved)**.  W(p,a) = V(p,1,a,0): K2301's block
   form and inc formula reproduce exactly as a polynomial
   identity (X2).
3. **Corollary V2 (proved by transitivity)**.  G~_s =
   V(2s-2,1,1,0): K2299's odd split ladder is a slice of a slice
   (V1 with a=1, p=2s-2; K2301's published E2 already verified
   G~_s == W concretely, so no new computation).
4. **Corollary V3 (census reconciliation, computed on [1,111))**.
   (E1) For ALL (p,k,a,l) with M0 < 111 and ALL parity-valid m in
   [1,111): V-state in the published pool <=> inc <= 20m,
   biconditionally; 244 present states (93 W-slice + 151 with
   k >= 2 or l >= 1).  Passing also proves no V-state on [1,111)
   is a Q/Q~ or L or G state (those are 2- or 3-block; V-states
   are 4-block).  (E2) Of the 45 published chains carrying the
   SORTED signature [0,0,0,0,0,1/2,1/2,4] with 4 blocks, the 40
   with V's POSITIONAL pattern solve to V-parameters: 14 with
   (k,l)=(1,0) (the W chains) and 26 with k>=2 or l>=1; every
   endpoint form, every fitted inc form and every member m
   (byte-exact chain run, 213 member states total) reproduce;
   each chain's ms == its cap-20 presence region on [1,111).
   (E4) 26 further non-W V-members are invisible to the published
   chain census (it only reports len >= 3 chains); they are
   listed explicitly.  (E3) Coverage recount of the 797: L 72 +
   G 40 + V 244 (93 W-slice + 151 new) + uncovered 441 (was 592
   before Theorem V).
5. **ERRATUM of the 0158z E2b observation (corrected result)**.
   The 5 remaining sorted-signature chains are DIAGONAL chains of
   the V parameter lattice: every one of their 15 member states
   solves uniquely to V-parameters.  The 0158z claim that they are
   NOT V under any parameters is RETRACTED -- the positional-
   pattern argument only rules out a chain being a FIXED-(p,k,a,l)
   line; a census chain can also run diagonally through the
   lattice with consecutive members at different (l,h_d) (resp.
   (k,l)) while the endpoint schema stays constant along the
   chain.  Structure: 4 chains are a=2 anti-diagonals (k=1, p
   fixed, l+h_d constant, l up by 1 per step: p=3 with l+h_d=2,3,4
   and p=4 with l+h_d=2); their heads are the l=0 corners
   W(3,2)@{15,17,19} and W(4,2)@16.  1 chain is the a=1
   k-diagonal (p=3, h_d=0, k+l=3): V(3,1,1,2)(16) ->
   V(3,2,1,1)(18) -> V(3,3,1,0)(20).  13 of the 15 members also
   lie in the 40 fixed-line chains (census chains share states:
   the decomposition is a schema grouping, not a partition); the
   other 2 (V(4,1,2,2)(20), V(3,3,1,0)(20)) lie on len<3 lines.
   inc along a diagonal is not quadratic in m (consecutive first
   differences differ), which is exactly why the census inc fit
   is unfitted.  The E1/E2/E3/E4 numbers are unchanged (they are
   state-level); only the E2b interpretation was wrong.
6. **NEW observation (part F: full-census V-scan)**.  Solving
   EVERY member of EVERY 4-block census chain against the V
   template: 238 of the 446 published chains consist ENTIRELY of
   V-states, and each is a STRAIGHT line of the V parameter
   lattice (a single constant direction vector in (p,k,a,l,h_d)):
   the 40 fixed lines, plus l-walks, k-walks, p-walks, anti- and
   k-diagonals and mixed directions -- the E2b diagonals were the
   tip of this iceberg.  They cover 238 of the 244 present
   V-states; the 6 remaining lie in NO census chain (each on
   lines with < 3 present members).  9 chains share exactly one
   state with V (crossing points).  25 4-block chains have no V
   member at all: the genuinely new 4-block grammar (the largest
   signature group has THREE endpoints with m-coefficient 4) --
   the next family candidate.

## Concrete cross-check (part B)

12,672 chains over the box p=2..12, a=1..p-1, k=1..3, l=0..3, all
parity-valid m in [M0, min(M0+30,340)], replayed with the
published byte-exact q20_extract.sym_apply: every chain legal,
endpoint == V(p,k,a,l)(m), cumulative inc == formula == norm
difference, every step inc >= 4.  Plus 50 far-spot chains (p up
to 40, k up to 9, l up to 9, a=p-1 extremes, m up to 4001): all
legal, endpoints exact, inc identities hold.

## Provenance disclosure

The four dependency pins are the published artifacts, verified
byte-exact against the K2301 kit's MANIFEST-sha256 before use:
cross_walk.py (4260a184...), q20_extract.py (de8329e2...),
oneoff-structure.json (12f135d8...), crosswalk-partE.json
(f9025475...).  No drift; no repo checkout was made (connector
access only); the verifier was executed twice with byte-identical
output logs (md5 013cc9db... after the E2b erratum fix and the
part F full-census V-scan; the pre-erratum 0158z log was
7d0b5a3f...).

## Epistemic status

Theorem V parts (a),(b),(c) and Corollaries V1/V2/V4: PROVED
(symbolic polynomial verification over the exact step domains in
the composite-coordinate ring; induction stitching; all decisions
unconditional on each run domain; the inc closed form derived
twice independently).  Corollary V3: computed (finite complete
enumeration on [1,111), machine-verified per m, biconditional
both directions).  E2b: computed, and CORRECTED by this erratum
(the 5 extra chains are diagonal V-chains; all 15 member states
solve uniquely to V-parameters; the 0158z "not V under any
parameters" claim is retracted).  Part F: computed (every member
of every 4-block census chain solved against the V template;
straight-line directions verified per chain; coverage and
invisibility accounting exact on [1,111)).  The
off-family remainder (441 states: right-split 4m+1, left-drift
slope-1/2, negative-slope, multi-pass close families) is NOT
covered and stays one-off.  11x11 empty board: UNKNOWN,
untouched; verdicts not consumed; n11 lane not touched;
generated regions not touched; check.py/build.py not run (no
repo checkout, fast-lane convention, disclosed); user's computer
unreachable (scheduled task).

## Files

- scripts/master_walk.py -- the verifier (parts X/S/B/E),
  MASTERWALK_OK on success; 1084 lines.
- scripts/poly_core.py -- the multivariate polynomial ring
  (name-based monomials, Fraction coefficients, affine_min).
- scripts/cross_walk.py -- published K2301 verifier (pin).
- scripts/q20_extract.py -- published census BFS/sym_apply (pin).
- scripts/oneoff-structure.json -- published 446-chain census
  structure (pin, from the 2259z2 kit).
- scripts/crosswalk-partE.json -- published K2301 part-E
  remainder (592 states) + coverage counts (pin).
- output/master-walk-log.json -- all 1018 machine-check lines
  (X:3, S:1003 incl. the six run headers/footers, B:2, E:10).
- output/master-walk-run1.log, output/master-walk-run2.log --
  twin run logs (byte-identical).

## Reproduce

    cd scripts && python3 master_walk.py
    # expect: MASTER_WALK_OK (about 7 seconds), twice,
    # byte-identical output/master-walk-log.json
