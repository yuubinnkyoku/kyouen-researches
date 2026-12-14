# Theorem V: the master cross-walk family V(p,k,a,l) (s0, 0158z);
# all 40 dominant-cluster chains unified; universal reachability;
# 5 W-emanating signature chains identified beyond the family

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
5. **NEW observation (E2b)**.  The 5 remaining sorted-signature
   chains are NOT V under ANY parameters (their positional c_m
   pattern differs; each V endpoint's m-coefficient is
   parameter-free).  They are len-3 unfitted chains whose 15
   member states are all present cap-20 census states: the 4
   chain heads are W-slice V-states -- W(3,2) at m=15,17,19 and
   W(4,2) at m=16 -- and the other 11 tail states lie in the
   published 592 remainder.  These chains EMANATE from the V
   family (their heads are W states) but immediately leave it:
   after the head, block 2 grows a slope-1/2 top and block 3 a
   slope-1/2 bottom while the cap keeps a FIXED bottom [t+3,4m]
   -- a new grammar (candidate family for the next run), plus
   one even-parity variant with a slope-1/2 FIRST block top.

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
output logs (md5 7d0b5a3f...).

## Epistemic status

Theorem V parts (a),(b),(c) and Corollaries V1/V2/V4: PROVED
(symbolic polynomial verification over the exact step domains in
the composite-coordinate ring; induction stitching; all decisions
unconditional on each run domain; the inc closed form derived
twice independently).  Corollary V3 and observation E2b:
computed (finite complete enumeration on [1,111),
machine-verified per m, biconditional both directions).  The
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
- output/master-walk-log.json -- all 1015 machine-check lines
  (X:3, S:1003 incl. the six run headers/footers, B:2, E:7).
- output/master-walk-run1.log, output/master-walk-run2.log --
  twin run logs (byte-identical).

## Reproduce

    cd scripts && python3 master_walk.py
    # expect: MASTER_WALK_OK (about 7 seconds), twice,
    # byte-identical output/master-walk-log.json
