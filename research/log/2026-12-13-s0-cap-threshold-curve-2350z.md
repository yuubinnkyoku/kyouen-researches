# 2026-12-13/14 s0 cap-threshold-curve fast-lane session (2350z)

Session start: main at b79c3513 (the 2259z3 Theorem R/T publish).
Scope: K2297 residual task 2 (off-ladder m^2/2-class families),
fast lane; no branch/PR, direct main; 11x11 lane untouched.

## Main results (all machine-verified, 2 runs byte-identical)

Kit: research/experiments/parabola-ddim-moment-curve-s0-odd-split-
ladder-2350z-20261213/ (verifier split_ladder.py, parts
S/ST/C/B/B2/D/P/E/F, SPLIT_LADDER_OK, run sha256 d28a9fd6...).

1. Theorem H (PROVED, universal): the odd split ladder
   G~_s(m) = {-(2s-1),-1} u [1,h-2] u [h+1,4m], h=(m-2s+1)/2,
   s >= 2, odd m >= 2s+5, is reached from W(m) by the explicit
   chain (0,0),(0,1) x (2s-2),(1,1),(1,2),(2,2),(3,3) x (h-3);
   every step inc >= 4 (symbolic), cumulative inc telescopes to
   m^2/2+2sm+2s^2-4s+3/2 (Faulhaber polynomial identity +
   inc_algebraic scan, 940 states).  Hence r = inc and
   reachable(m,C) <=> C >= that value.  Corollary H1: cap-20m
   presence intervals [9,31],[11,27],[13,21],[15,15] (s=2..5),
   both directions (BFS: 67 inside + 521 outside-unreachable
   checks).  Corollary H2: inc(G~_s) = inc(L_{2s-1}) - (4s-2).
2. Even companion ladder, INDEPENDENT re-derivation (part S):
   G_s(m) = {-s,-s+1} u [1,m/2-s-1] u [m/2-s+2,4m], inc =
   m^2/2+(2s-1)m, chain (0,0),(0,1) x (s-1),(1,1),(1,2) x (s-1),
   (1,1),(2,2) x (h-s-2); 11 lemmas GA..GF3 in g = h-s
   coordinates.  Derived in this session BEFORE the parallel
   2259z4 push was seen; under s -> s-1 it is EXACTLY their
   companion ladder Theorem G (identical blocks/chains/inc).
   Their kit (2259z4, README/MANIFEST pushed 23:54-23:55Z)
   covers only the even side; the two independent derivations
   agree on everything, a genuine cross-verification of
   Theorem G.  Their kit was left at 2/8 pushes (verifier/
   output/logs/K item/session log missing) for 20+ minutes at
   session end -- their K item had NOT appeared when K2299 was
   taken; if 2259z4 resumes it should take K2300 for Theorem G.
3. Parity remark (part P): every unit-exchange step pays even
   inc, so reachable states have even Delta-norm; on odd m the
   balanced-pair rearrangement {-s,-s+1} has ODD Delta-norm
   (algebra + all 558 candidate states on the box) --
   unreachable at EVERY cap; this is why the odd family uses
   {-(2s-1),-1}.  G~_s states pass the filter (0 violations).
4. Census reconciliation (part E): the 797 one-off pool
   contains the split ladders exactly on their cap-20m presence
   intervals: G 40 + G~ 27 = 67 of 797, biconditional on
   [1,111); the 7 published len>=4 census chains with those
   member sets identified by exact endpoint-form matching.
5. ERRATUM (part F, finding): the published oneoff_structure.py
   fit_quadratic has a sign error (B denominator -d instead of
   d), so all exact quadratics fell through to fit_cubic and
   were labelled "cubic".  Corrected census: affine 59, quadratic
   387 (131 len>=4 + 256 len=3), cubic 0, unfitted 0.  Published
   inc_form VALUES remain exact; K2297 prose claims unaffected;
   only inc_kind labels and the T3 log line are wrong.  Follow-
   up: fix oneoff_structure.py in the 2259z2 kit.

## Epistemic status

Theorem H + Corollaries H1/H2 + part S (even, re-derivation):
PROVED (Poly3 symbolic verification over exact domains,
induction stitching, telescope identities; 1148+1140 concrete
chains with the byte-exact published sym_apply, s = 2..9,
m <= 300 + spots).  Parity remark: even-inc lemma trivial, odd-
Delta claim algebra + machine check on the box.  Parts E/F
computed (finite complete enumeration on [1,111)).  Remaining
off-ladder families (right-split 4m+1, left-drift negative
lead, keep-0 variants) NOT covered.  11x11 UNKNOWN, verdicts
not consumed, n11 lane untouched, generated regions untouched,
check.py/build.py not run (no repo checkout, fast-lane
convention, disclosed); user's computer unreachable (scheduled
task).

## Published

K2299 + kit + this log.  Main at push: b79c3513 + the parallel
2259z4 pushes (de969758/2073e741) + this session's pushes.

## Next candidates (fast lane)

1. Remaining off-ladder families: right-split 4m+1 variants,
   left-drift negative-lead families, keep-0 variants (the
   split-ladder Poly3 method applies directly).
2. Iso-inc on the odd side: does any G~_s value have a second
   distinct achiever (2259z4 found the first iso-inc pair on
   the even side at m = 16, 18)?
3. Value-spectrum insertion now includes the split-ladder
   quadratic values (both parities).
4. 2259z4 kit completion watch: their verifier/output/logs/K
   item were still unpushed at session end; if they resume,
   reconcile Theorem G naming (their G_s = this kit's G_{s+1})
   and their iso-inc discovery against the odd family.
