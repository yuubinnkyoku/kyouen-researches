# Theorem W: the cross-walk family W(p,a) (s0, 0110z); universal
# reachability with an unconditional merge pattern; 5 new census
# states beyond the published chain inventory

Kit date: 2026-12-14 (fast lane, s0 parabola moment curve),
continuation of the 2259z2/z3/z4/2350z sessions (K2297 census,
K2298 Theorem R/T, 2259z4 Theorem G, K2299 Theorem H).  Main at
session start: 0e98fa00 (unchanged at publish time; the parallel
2259z4 session remains at 2/8, Theorem G's K item unpublished, so
K2300 stays reserved for it and this kit's item is K2301).

## What this kit closes

K2297 residual task 2 (off-ladder m^2/2-class families), the
largest remaining chunk: the 4-block one-off states with slope
signature [0,0,0,0,0,1/2,1/2,4] whose two left singletons are
{-1-p},{-a} and whose middle blocks start at 1.

1. **Theorem W (cross-walk family, proved, universal)**.  For
   1 <= a <= p-1 and m = 2h+p+a+6 (h >= 0; m = p+a mod 2):

       W(p,a)(m) = {-1-p, -a} u [1, (m-4-p-a)/2]
                               u [(m+2-p-a)/2, 4m],
       inc(W(p,a)(m)) = m^2/2 + (p+a+1)m + ((p-a+1)^2-1)/2,

   with the explicit chain

       C(p,a) = (0,0), (0,1) x p, (1,1), (1,2) x a, (2,2),
                (3,3) x h                      (p+a+h+3 steps)

   which is a legal unit-exchange path W(m) -> W(p,a)(m).  Unlike
   Theorems R and H, EVERY merge/non-merge decision on the domain
   is an unconditional polynomial identity (no case splits): the
   (0,1)^p prefix pushes the left singleton down one per step
   while the middle top climbs, the (1,1) bridge frees {0}, the
   (1,2)^a CROSS WALK walks the singleton staircase {0},{-1},...,
   {-a} down one per step (block {-k} empties into the next), the
   single (2,2) hollows the middle block and frees {1}, and the
   (3,3)^h descent eats the middle block exactly (it dissolves
   as [h+3, h+2] at t = h), telescoping to the family state.
   Every step inc = 2(y-x)+2 >= 4 > 0 (symbolic corner checks in
   the Poly4 ring), so cumulative inc is strictly monotone and

       r(W(p,a)(m)) = inc(W(p,a)(m)),

   hence for EVERY cap C: W(p,a)(m) in reachable(m, C) <=>
   C >= m^2/2+(p+a+1)m+((p-a+1)^2-1)/2.

   Proof: symbolic (part S, 43 machine-checked lemmas W0a..W6e in
   the Poly4 ring -- a 4-variable generalization of the published
   Poly3 machinery: every state along the path is affine in
   (h,p,a,u), every skip condition, block-nonemptiness and merge
   adjacency is asserted as a polynomial identity or a corner sign
   check on the exact domain) + the inc closed form as a Faulhaber
   polynomial identity (part X) + a 15,722-chain concrete box with
   the published byte-exact sym_apply (part B).
2. **Corollary W1 (proved)**.  G~_s = W(2s-2, 1): Theorem H's odd
   split ladder is exactly the a=1 slice.  Block-form identity
   asserted on the census box (part E); the chain C(2s-2,1) is
   step-by-step identical to C^G~_s; Theorem H's inc formula is
   reproduced as a polynomial identity under the slice substitution
   (part X check X2).  This is an independent re-verification of
   K2299 under a more general parametrization.
3. **Corollary W2 (cap c*m presence region, proved)**.
   W(p,a)(m) in reachable(m, cm) iff p+a+6 <= m (parity) and
   m^2 + (2p+2a+2-2c)m + (p-a+1)^2-1 <= 0.  c = 20 reproduces the
   published census chain intervals EXACTLY (part C: all 14
   W-form published chains, both directions, plus BFS inside 10 /
   outside 7 spot checks); c = 24 table computed with BFS spots.
4. **Census reconciliation + 5 NEW states (part E)**.  Against
   the verbatim regenerated 833/797 one-off pool: for ALL (p,a)
   with p+a <= 104 and ALL valid m in [1,111), pool membership ==
   the cap-20 region, biconditionally (93 states).  The 93 = the
   88 members of the 14 published len >= 3 chains PLUS exactly 5
   states the published chain census structurally could not
   report (it only reports chains of length >= 3): the len-2
   slice W(7,2)@{15,17} and the isolated W(6,4)@16, W(7,3)@16,
   W(8,1)@15 (the last is G~_5(15), known from K2299's [15,15]
   interval; the other four are new structural identifications).
   Coverage of the 797 after this kit: L_k 72 + G_s 40 + W(p,a)
   93 = 205; remainder 592 (right-split 4m+1, left-drift
   slope-1/2, negative-slope, multi-pass close families; listed
   per state in crosswalk-partE.json).
5. **Cluster context (computed)**.  The full slope-signature
   [0,0,0,0,0,1/2,1/2,4] cluster is 40 published chains / 213
   states; 14 are W-form, the other 26 (singleton pairs such as
   {-1},{0}, or middle blocks starting at 2, 3, ...) are NOT of
   the W form and remain one-off observations.

## Provenance disclosure

q20_patterns.json could not be fetched from the published kit
path during this session (connector "path does not exist" on the
guessed location), so it was REGENERATED locally by running the
published q20_extract.py verbatim; the result is byte-identical
to the published pin (sha256 1900c3ea318e..., asserted against
the 2350z kit's Reproduce section), and the regenerated pool
reproduces the published oneoff-structure.json byte-exactly
(sha256 12f135d8a199...).  No drift.

## Epistemic status

Theorem W parts (a),(b) and Corollaries W1/W2: PROVED (symbolic
polynomial verification over exact step domains in the Poly4
ring, induction stitching, telescope identity; concrete
cross-check 15,722 chains p = 1..15, all valid m in [p+a+6, 320],
plus 8 parity-valid spots up to m = 4001 replayed with the
published byte-exact q20_extract.sym_apply).  Parts C/E:
computed (finite complete enumeration on [1,111),
machine-verified per m, biconditional both directions).  The
other same-signature families are NOT covered by Theorem W and
remain one-off observations.  11x11 empty board: UNKNOWN,
untouched; verdicts not consumed; n11 lane not touched;
generated regions not touched; check.py/build.py not run (no
repo checkout, fast-lane convention, disclosed); user's
computer unreachable (scheduled task).

## Files

- scripts/cross_walk.py -- the verifier (parts X/S/B/C/E).
  Depends on the published machinery, byte-exact (pins in
  MANIFEST-sha256 and in the 2350z kit README):
  q20_extract.py, q20_theorem.py, q20_boundary.py,
  q20_smallm.py, q20_patterns.json (q20 2035z kit),
  cap_threshold_curve.py (K2296 kit), ladder_reachability.py
  (2259z3 kit), oneoff_structure.py + oneoff-structure.json
  (2259z2 kit), split_ladder.py (2350z kit, for G_state/Gt_state).
- output/crosswalk-log.json -- all 92 machine checks
  (X:2, S:43, B:2, C:37, E:8), verbatim.
- output/crosswalk-partE.json -- coverage counts (L/G/W/none)
  and the full 592-state remainder list (m + block state).
- output/crosswalk-run1.log, crosswalk-run2.log -- two runs,
  byte-identical (sha256 in MANIFEST), CROSSWALK_OK.

## Reproduce

python3 cross_walk.py  (in a directory containing the pinned
dependencies listed above; q20_patterns.json is loaded from the
cwd).  Deterministic; two runs must be byte-identical and end
with CROSSWALK_OK.  Total wall time ~8 s.
