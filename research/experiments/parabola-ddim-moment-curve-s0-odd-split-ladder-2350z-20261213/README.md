# Theorem H: the odd split ladder G~_s (s0, 2350z); independent
# cross-verification of the even companion ladder; census erratum

Kit date: 2026-12-13/14 (fast lane, s0 parabola moment curve),
continuation of the 2259z2/z3/z4 sessions (K2297 census, K2298
Theorem R/T, 2259z4 Theorem G companion ladder).  Main at session
start: b79c3513; the parallel 2259z4 session pushed its companion
kit (de969758/2073e741) while this session was running -- the
relationship is worked out below and in the verifier docstring.

## What this kit closes

K2297 residual task 2 (off-ladder m^2/2-class families), odd-m
side, plus an independent re-derivation of the even side and a
correction of the published census labels.

1. **Theorem H (odd split ladder G~_s, proved, universal)**.  For
   s >= 2 and odd m >= 2s+5 (h = (m-2s+1)/2 >= 3):

       G~_s(m) = {-(2s-1), -1} u [1, h-2] u [h+1, 4m],

   with the explicit chain

       C^G~_s = (0,0), (0,1) x (2s-2), (1,1), (1,2), (2,2),
                (3,3) x (h-3)                (2s+h-2 steps)

   which is a legal unit-exchange path W(m) -> G~_s(m) whose every
   step has inc >= 4 > 0 and whose cumulative increment telescopes
   to exactly

       inc(G~_s(m)) = m^2/2 + 2sm + 2s^2 - 4s + 3/2.

   Hence r(G~_s(m)) = inc(G~_s(m)) for ALL s >= 2, odd m >= 2s+5,
   and for EVERY cap C:

       G~_s(m) in reachable(m, C) <=> C >= m^2/2+2sm+2s^2-4s+3/2.

   Proof method: the published Poly3 machinery (imported verbatim
   from the K2298 kit), parametrized by (h, s, u) -- on the odd
   side the domain h >= 3 is already uncoupled, and the s-coupling
   lives inside the forms so every merge/emptiness decision is
   (h, s, u)-uniform on its exact domain; 8 lemma instances
   (HA base, HB (0,1)-steps, HC bridge, HD, HE/HE2 split h>=4/h=3,
   HF1 (3,3)-steps, HF2 final) stitch by induction; the telescope
   is asserted as a polynomial identity (Faulhaber sums in the
   Poly3 ring) and scanned with the published inc_algebraic on
   940 states.
2. **Corollary H1 (cap c*m presence region for G~_s, proved)**.
   G~_s(m) in reachable(m, cm) iff m odd, 2s+5 <= m <= the upper
   root of m^2 + (4s-2c)m + (4s^2-8s+3) = 0.  c = 20:
   [9,31], [11,27], [13,21], [15,15] for s = 2..5, empty s >= 6
   -- exactly the observed one-off odd chains (upgraded
   computed -> proved, both directions; BFS cross-check inside
   the intervals and unreachability outside, 521 outside checks).
3. **Corollary H2 (iso-inc, algebra)**.  inc(G~_s) =
   inc(L_{2s-1}) - (4s-2): the odd split rung sits exactly 4s-2
   below the odd ladder rung with the same leading and linear
   coefficients (even analogue: inc(G_s) = inc(L_{2s-2}) - 2s(s-1),
   published by 2259z4 as their Corollary G2 with index s-1).
4. **Independent cross-verification of Theorem G (2259z4, even
   companion ladder)**.  This session derived the even family

       G_s(m) = {-s, -s+1} u [1, m/2-s-1] u [m/2-s+2, 4m],
       inc = m^2/2 + (2s-1)m,  s >= 2, even m >= 2s+4,

   with chain (0,0),(0,1) x (s-1),(1,1),(1,2) x (s-1),(1,1),
   (2,2) x (h-s-2) -- BEFORE seeing the 2259z4 push.  Under the
   index shift s -> s-1 this is EXACTLY their companion ladder
   G_{s-1} (identical blocks, identical chain, identical inc).
   Part S re-proves it with a different parametrization
   (g = h-s vs their T = h-s-3), 11 lemma instances GA..GF3;
   part D reproduces their cap-20 intervals [8,34],[10,30],
   [12,26],[14,22],[16,18] independently.  Both derivations were
   fully machine-verified before either was published: a genuine
   two-independent-derivation cross-check of Theorem G.
5. **Parity remark (part P)**.  Every unit-exchange step pays
   inc = 2(y-x)+2, an even number, so every reachable state has
   even Delta-norm.  On odd m the balanced-pair rearrangement
   {-s,-s+1} (the direct odd analogue of the even split) has ODD
   Delta-norm (algebra: s^2+(s-1)^2-(2s)^2 = -(2s^2+2s-1) relative
   to L_{2s-1}, plus even inc(L_{2s-1}); machine-checked on all
   558 candidate states of the box) -- unreachable at EVERY cap.
   This is WHY the odd family must relocate {-(2s-1),-1} instead;
   the G~_s states pass the parity filter everywhere (0
   violations on the box).
6. **Census reconciliation (part E)**.  The published one-off
   pool (797 states after Q/Q~) contains the split ladders on
   exactly their cap-20m presence intervals: G 40 states
   (s=2..6) + G~ 27 states (s=2..5) = 67 of 797, biconditionally
   on [1,111).  The 7 published len>=4 census chains with those
   member sets are identified as split-ladder member chains by
   exact endpoint-form matching (blocks + inc form asserted).
7. **ERRATUM (finding, wrong-at-publish, part F)**.  The
   published oneoff_structure.py fit_quadratic has a sign error
   in the B coefficient (denominator -d instead of d), so every
   exact quadratic FAILED the all-points check, fell through to
   fit_cubic, and was labelled "cubic".  Corrected classification
   of the len>=3 chains over the 797 pool: affine 59 (unchanged),
   quadratic 387 = 131 len>=4 (the published "cubic" records, all
   with 3-coefficient forms -- ZERO true cubics) + 256 len=3
   (the published "unfitted", interpolation-only), cubic 0,
   unfitted 0.  The published inc_form VALUES remain exact
   (fit_cubic verified them on all members); K2297's prose claims
   (len>=5 chains all strictly quadratic, 57 with lead 1/2) are
   unaffected; only the inc_kind labels and the T3 log line are
   wrong.  The K2297 kit's oneoff_structure.py should be
   corrected in a follow-up push (not done here; the published
   JSON is data-accurate).

## Epistemic status

Theorem H (a),(b), Corollary H1/H2: PROVED (symbolic polynomial
verification over exact step domains, induction stitching,
telescope identities; concrete cross-check 1140 odd chains
s = 2..9, all valid m in [2s+5, 300] replayed with the published
byte-exact q20_extract.sym_apply, spots at m ~ 1000).  Part S
(even): PROVED here independently, same statement as 2259z4
Theorem G (cross-verification, not a new claim).  Parity remark:
even-inc lemma trivial; the odd-Delta claim machine-checked on
the box + algebra.  Parts E/F: computed (finite complete
enumeration on [1,111), machine-verified per m).  The remaining
off-ladder families (right-split 4m+1 variants, left-drift
negative-lead families, keep-0 variants) are NOT covered by
Theorem H and remain one-off observations.  11x11 empty board:
UNKNOWN, untouched; verdicts not consumed; n11 lane not touched;
generated regions not touched; check.py/build.py not run (no repo
checkout, fast-lane convention, disclosed); user's computer
unreachable (scheduled task).

## Files

- scripts/split_ladder.py -- the verifier (parts S/ST/C/B/B2/D/P/
  E/F).  Depends on the published machinery, byte-exact:
  q20_extract.py, q20_theorem.py, q20_boundary.py, q20_smallm.py
  (q20 2035z kit), cap_threshold_curve.py (K2296 kit),
  q20_patterns.json (K2296 kit pin), ladder_reachability.py
  (2259z3 kit: Poly3 machinery, sym_step_sym, expect, P/pc/pv),
  oneoff_structure.py (2259z2 kit), oneoff-structure.json
  (2259z2 kit output).  Dependency sha256 pins in the Reproduce
  section.
- output/split-ladder.json -- symbolic lemma inventories (even
  11 + odd 8 instances with domains and inc forms), inc
  identities, concrete chain counts and spots, BFS inside/
  outside checks, cap-region tables, parity data, census
  reconciliation and the corrected inc-fit census.
- output/split-ladder-run1.log, run2.log -- two runs,
  byte-identical (sha256 in MANIFEST), SPLIT_LADDER_OK.

## Reproduce

python3 split_ladder.py  (in a directory containing the pinned
dependencies: q20_extract de8329e27bb7..., q20_theorem
e945b393c2d4..., q20_boundary 15dbc21c566c..., q20_smallm
112db36fc447..., q20_patterns.json 1900c3ea318e..., 
cap_threshold_curve 64bb29c06cdb..., ladder_reachability
a1aa6cefbf8e..., oneoff_structure 34be0d1e2bdf...,
oneoff-structure.json 12f135d8a199...).  Deterministic; two runs
must be byte-identical and end with SPLIT_LADDER_OK.
