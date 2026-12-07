# General point sets: count m-1 does NOT imply count m-3 for square windows (5-point cross counterexample, proved); rectangles: no counterexample found (conjecture)

Experiment date: 2026-12-07. Lane: fast lane (K1829/K1830 follow-up).
Status: Proposition 1 (cross counterexample for square windows) PROVED below
(hand proof, machine-checked witnesses); minimality and uniqueness PROVED for
m<=4 / COMPUTED for the declared exhaustive scopes; the rectangle implication
is a CONJECTURE (finite evidence only, explicitly not proved). Two independent
implementations (Python main `scripts/excluded13_general_search.py`, JS
independent spec-only rewrite `scripts/excluded13_general_indep.js`), all
fail-closed, full agreement on every number.

## Context

K1829 proved, for general finite point sets P in Z^2: a containment window
realises count m-1 iff P has a unique extreme point. K1830 proved for "lo"
circles (centre in (1/2 Z)^2): tangent point iff count m-1 realisable iff
count m-3 realisable (Extension E: tangent => BOTH m-1 and m-3 realised,
with an explicit square-window construction).

Natural question (this experiment): for ARBITRARY finite point sets, does
"some window realises count m-1" imply "some window realises count m-3"?
The answer splits by window family:

* **Square windows (n x n): NO.** A 5-point counterexample exists (the cross,
  Proposition 1, proved). It is the unique one up to translation in the
  exhaustive scopes below, and m=5 is the smallest possible size
  (Proposition 2), so it is THE minimal counterexample. Larger sparse
  counterexamples exist (m=12 witness found by random search, machine-
  verified by both implementations), so the cross is minimal but not the
  only one in general.
* **Axis-parallel rectangles: conjecturally YES.** Zero counterexamples in
  1,087,922 exhaustively enumerated sets and 18,000 random sets (both
  implementations). Stated as Conjecture 3, NOT proved.

This delimits K1829/K1830: the positive implication of K1830 Extension E is
circle-specific (it uses the lo-circle class structure), not a general
point-set fact for square windows. K1829's lemma is consistent: the cross has
unique extreme points (all four extreme classes have size 1), so count m-1
being realisable matches K1829 (a).

## Setting and definitions

P finite, |P| = m >= 2. Windows:

* RECT: axis-parallel rectangles [l,r) x [b,u), integer edges. Complete
  enumeration: coverage only depends on critical cut positions, so edges in
  [min-1, max+1] suffice.
* SQ: n x n squares [l,l+n) x [b,b+n), n >= 1. Complete enumeration:
  n in [1, span+2], l in [minx-n, maxx+1], b in [miny-n, maxy+1].

count(W) = |P ∩ W|; excluded(W) = m - count(W). count m-1 realisable
<=> excluded 1 in the spectrum; count m-3 <=> excluded 3. A
"counterexample" (CE) is a set realising excluded 1 but not excluded 3
(meaningful only for m >= 5; for m <= 4 see Proposition 2).

## Proposition 1 (PROVED): the cross breaks the square implication

Let C = {(0,1), (1,0), (1,1), (1,2), (2,1)} (m = 5; centre c=(1,1) plus four
arms N=(1,2), S=(1,0), E=(2,1), W=(0,1)).

1. Square count m-1 = 4 IS realised: the square [-1,2) x [0,3) contains
   exactly {(0,1), (1,0), (1,1), (1,2)} (machine witness `sq_excl1` =
   [-1, 0, 3] in `output/excluded13_cross.json`).
2. Square count m-3 = 2 is NOT realised: **no n x n square contains exactly
   2 points of C**.
3. Rectangle count 2 IS realised: [1,2) x [0,2) contains exactly {(1,0),(1,1)}
   (so the failure is specifically the square constraint width = height).

Proof of (2). The cross is invariant under the dihedral group D4 of the
square, so unordered point pairs fall into three orbits:
{centre, arm}, {adjacent arms}, {opposite arms}. We show any square
containing both points of a pair contains a third point of C; hence a square
with >= 2 points has >= 3, so count 2 is impossible.

* **Opposite arms** (e.g. N, S): a square containing both has x-range
  containing 1 and y-range containing {0, 1, 2}, hence contains (1,1).
* **Adjacent arms** (e.g. N, E): a square containing both has x-range
  containing {1, 2} and y-range containing {1, 2}, hence contains (1,1).
  (Same for every adjacent pair: the two arms jointly pin both coordinates
  of the centre into the respective ranges.)
* **Centre + arm** (e.g. c, S): a square containing both has y-range
  containing {0, 1}, so its side n >= 2; its x-range is [l, l+n) with
  n >= 2 containing 1, hence it also contains 0 or 2. If it contains 0,
  then (0,1) is in the square (its y, 1, is in the y-range); if it contains
  2, then (2,1) is in the square. Either way a third point is included.

QED. Machine check: the square spectrum of C over all n <= 7 and all
positions is {0, 1, 2, 4, 5} in EXCLUDED counts (3 absent), the rectangle
spectrum is {0,1,2,3,4,5} (full); both implementations agree
(`output/excluded13_cross.json`, `output/excluded13_indep.json`).

## Proposition 2 (PROVED, finite): minimality of m = 5

For 3 <= m <= 4 no counterexample can exist: count m-3 is 0 or 1, which is
always realisable (for m = 3, any square avoiding all points gives count 0;
for m = 4, a 1x1 square on any point gives count 1). (m = 2 is degenerate:
m - 3 < 0, and the scripts require m >= 5 for the CE notion.) Hence m = 5
is the smallest size where a square-window counterexample is possible, and
the cross attains it: **the cross is a minimum-size counterexample**.

## Computed facts (exhaustive, both implementations agree exactly)

Translation-normalised enumeration of all m-point subsets of a g x g grid
(min corner at origin), full RECT and SQ spectra per set, CE := realises
excluded 1 but not excluded 3:

| scope | sets | excl-1 realised | RECT CEs | SQ CEs | SQ CE shapes |
|---|---|---|---|---|---|
| 5x5, m=5,6 | 230,230 | 222,580 | 0 | 1 | the cross |
| 5x5, m=7 | 480,700 | 445,722 | 0 | 0 | - |
| 6x6, m=5 | 376,992 | 373,792 | 0 | 1 | the cross |

So: up to translation, **the cross is the unique m=5 square-window
counterexample with span <= 5**, and there is none at m=6,7 with span <= 4.
(Python main line and JS independent reimplementation report identical
counts and identical CE shape lists.)

## The m=12 sparse witness (square CE, NOT a rectangle CE)

Random search (12x12 grid, m=12, seed 20261207, 2000 trials) found one
square-window counterexample:

  W12 = {(0,0), (0,9), (1,0), (1,11), (3,0), (5,11), (6,11), (7,8),
         (9,0), (9,7), (9,11), (10,6)}

It realises square count 11 (excluded 1) but never square count 9
(excluded 3); its RECTANGLE spectrum contains both 1 and 3. Both
implementations verify this directly (fail-closed asserts). Frequency:
1 CE in 8,000 random m=12 sets (seeds 20261207, 1, 2, 3: 2000 each, only
the first found any). This shows (i) square CEs are not confined to the
cross, and (ii) the same set can be a square CE while being rectangle-clean,
sharpening the square-vs-rectangle distinction.

## Conjecture 3 (NOT proved): the rectangle implication

**Conjecture.** For every finite P in Z^2 with m >= 5: if some axis-parallel
rectangle excludes exactly 1 point of P, then some axis-parallel rectangle
excludes exactly 3 points.

Evidence: 0 counterexamples in the 1,087,922 exhaustive sets above and in
18,000 random sets (Python: 12x12, m in {5,8,9,10,11,12}, 2000 each, seed
20261207, plus 6000 extra m=12 sets seeds 1-3; JS: 12x12, m=5..12, 500
each, own PRNG). Structural remark (proof direction): excluded-1 realisable
iff some extreme class (min-x / max-x / min-y / max-y class) has size
exactly 1, and x-classes meet y-classes in at most one point
(|Xi ∩ Yj| <= 1), which strongly constrains how all "3-building" cut
combinations can simultaneously fail. A full case analysis is open.

## Relation to K1829 / K1830

* The cross is consistent with K1829: it has unique extreme points (all four
  extreme classes are singletons), so count m-1 realisability is exactly
  K1829's prediction. K1829 made no claim about m-3.
* K1830 Extension E (lo circles: tangent => m-1 AND m-3 realised, square
  construction) does NOT extend to general point sets with square windows:
  the cross is a proved counterexample. For lo circles the class structure
  (Lemma 1: sizes 0 or 2, size 1 iff tangent) blocks the cross pathology:
  the cross has x-classes {(0,1)}, {(1,0),(1,1),(1,2)}, {(2,1)} - a size-3
  mid class, impossible for lo circles.
* The rectangle version of the implication is conjecturally true in general,
  which would strictly generalise the m-3 half of K1830 Extension E from lo
  circles to all finite point sets (the m-1 half is K1829's lemma plus the
  extreme-class observation above).

## Incident record (honest disclosure)

Two bugs in the v1 search script were caught by sanity checks and fixed
before any result was trusted:

1. **Square edge cap (v1)**: window edge lists were capped at the bounding
   box, missing squares larger than the box (e.g. for 5 collinear points,
   [0,3) x [0,3) realises count 3 but its right edge exceeded the cap). v1
   reported 1,314 bogus square "counterexamples" including a fully collinear
   set. Fixed by enumerating n in [1, span+2] with positions in
   [min-n, max+1] (complete).
2. **Semantics inversion (v1)**: the CE condition tested `m-1 in spectrum`
   (excluded m-1) instead of `1 in spectrum` (excluded 1 = count m-1).
   Caught because the corrected run changed the answer qualitatively
   (all-sets-realise-excluded-m-1 was suspicious). Both fixes verified by
   re-deriving the cross spectra by hand.

Neither bug affects the published results (v2 = the published scripts; the
cross hand proof is independent of both scripts).

## Machine verification summary

* `scripts/excluded13_general_search.py` (Python main): modes cross /
  exhaustive / random, writes one JSON per scope, fail-closed asserts.
* `scripts/excluded13_general_indep.js` (JS independent, spec-only rewrite,
  no code shared): verifies the cross and W12 claims by direct fail-closed
  asserts, re-runs all three exhaustive scans (identical counts and CE
  shapes), and runs an own-seed random stress (0 CEs).
* All numbers in the table above are identical across the two
  implementations.

## Reproduction

    python3 scripts/excluded13_general_search.py cross output/excluded13_cross.json
    python3 scripts/excluded13_general_search.py exhaustive 5 5 6 output/excluded13_exh_5x5_m56.json
    python3 scripts/excluded13_general_search.py exhaustive 5 7 7 output/excluded13_exh_5x5_m7.json
    python3 scripts/excluded13_general_search.py exhaustive 6 5 5 output/excluded13_exh_6x6_m5.json
    python3 scripts/excluded13_general_search.py random 12 <M> 2000 20261207 output/excluded13_random_m<M>.json
    node scripts/excluded13_general_indep.js output/excluded13_indep.json

Deterministic (fixed seeds; both implementations byte-identical on rerun in
this environment).

## Scope and limits

* Propositions 1 and 2 are proved (hand proofs above; machine witnesses).
* The uniqueness statement is COMPUTED, not proved: it holds in the declared
  exhaustive scopes (5x5 m=5,6,7; 6x6 m=5). Larger spans / m=8+ are covered
  only by random sampling (and by the m=12 witness, which shows CEs exist
  beyond the exhaustive scopes).
* Conjecture 3 is a conjecture. No general proof is claimed.
* Standard 11x11 empty-board, 19 roots, two-stone root {60,27}, third move
  {100,108}, all closure classes remain UNKNOWN at all times; no verdicts
  consumed. check.py/build.py not run (no full repo checkout in this
  environment; standing disclosure). The user's computer is unreachable
  (scheduled task run).
