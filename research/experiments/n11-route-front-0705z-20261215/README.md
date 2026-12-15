# n11-route-front-0705z-20261215 (ROUTEFRONT, K2387 kit)

Long lane 0705z session, 2026-12-15. Closes K2384 next-tasks (b)
(level-1 ordering census / REJECT_BOTH interface) and (c) (ONE
pairs skip the window scan and launch the sublist walk directly),
and CORRECTS one accounting error in the K2384 hybrid.

## 1. Correction (soundness audit of the published hybrid)

The K2384 binder-diverted pipeline2p K16 hybrid paid its residue
brute only on the 12,209 non-empty-band pairs
(`unres_nonempty * dm2`). Per-pair machine audit on the identical
census: at K = 16 the window scan leaves **5,659 EMPTY
non-diverted (ONE/NONE-route) pairs unclosed**
(`nondiv_empty_unclosed_at_k[2] = 5659`; full curve
[50043, 17607, 5659, 2016, 444, 10, 0] over K = 4/8/16/32/64/128/
full). A complete pipeline must resolve them too, so the sound
residue brute is 1,038,235 (= 581,202 ONE + 457,033 NONE unclosed
dm2), not 761,075.

- sound hybrid at K16 = **3,446,840** (missing term 277,160),
  which is 5,157 ABOVE the published best guarded K16 (3,441,683).
- **The K2384 claim that the hybrid 3,169,680 = 6.15% of naive
  was "the new best measured configuration" is RETRACTED.** The
  sound hybrid curve never beats guarded K16 at any K
  (`hybrid_sound_beats_guarded16` all false). The published
  formula value 3,169,680 is still replicated exactly by the same
  formula (pin), as the value of the (unsound) formula.
- The rest of K2384 (theorems LAT-NONPOS / BOTH-BINDER-EMPTY /
  COR-LAM0-NOBINDER, routing census, routed pipeline
  3,669,653, residue walk 139.4/pair, crossover dm2 ~ 139) is
  unaffected: those configurations never drop unresolved pairs.

## 2. FRONT(K) (K2384 next-task (c), sound)

BOTH: O(1) BOTH-BINDER-EMPTY certificate. ONE: direct
sign-filtered sublist walk (K2384 machine-verified to fully
resolve every ONE pair: closure or exact band endpoints; no
window scan at all). NONE: K-truncated window scan + brute on
every unclosed NONE pair (empty or band).

front(K) = tests + btest + routed_walk + none_scan(K)
+ none_unclosed_dm2(K):
[3572087, 3133246, **3026101**, 3084345, 3241397, 3374668,
3392455]. front(16) = 3,026,101 = **5.86% of naive, 12.1% below
guarded K16** - the best fixed-K sound configuration on this
census (minimum at K = 16).

## 3. Adaptive route strategies (coordinator decision rules)

Per-route (guarded threshold G, walk budget B) sweep from the
per-pair (dm2, walk-units) histograms (published in the log).
Sound by construction: dm2 is known before the walk (brute if
dm2 <= G); a walk exceeding B units is abandoned and the pair
goes to brute (brute is the ground truth).

- ONE route best: **726,685 at (G=10, B=64)** vs full walk
  853,848 / scan16+brute 1,274,587 / brute 4,598,105.
- NONE route best: **850,283 at (G=24, B=24)** vs scan16+brute
  898,055 / full walk 1,541,607 / brute 1,542,571.
- Best static per-route configuration:
  tests + btest + 726,685 + 850,283 = **2,851,166 = 5.53%**.
- Global early-brute threshold G0 (brute BEFORE paying the 2
  btest units when dm2 <= G0): best **G0 = 24, B1 = 64, B2 = 24,
  total 2,848,753 = 5.52% of naive, 17.1% below guarded K16** -
  the new best measured sound configuration on this census.
- Per-pair oracle (btest-always family: min of brute / full walk
  / scan16+brute per pair): 2,458,193 = 4.76% - the lower bound
  for btest-always static strategies. The early-brute family may
  legitimately go below it (it skips btest on small-dm2 pairs).
- The (G, B) optima are census-specific measurements on the 229
  synthetic positions (|D| <= 115, mean dm2 62.3); on large
  df-pn search positions (dm2 > ~139 per K2384) the walk side
  strengthens further. They are decision-rule templates, not
  universal constants.

## 4. Level-1 ordering census (K2384 next-task (b))

Verdict columns: REJ_MIDROW 189,826 / REJ_BLOCKER 235,034 /
AVAIL_UNIT 17,458 / REJECT_BOTH 34,847 / ONE 62,989 / NONE
28,682. REJECT_BOTH integrates at zero extra cost AFTER
midrow/blocker (the btest stage IS the integration). Front-loading
the binder test is measured and counterproductive:
binder-before-blocker (g=1) 1,744,266 and binder-before-midrow
(g>=2) 1,653,850 vs current 1,274,198 (= tests + 2 btest per
unresolved). Category census: g=1 non-unit 334,019 pairs /
2.29 blocker tests mean; g>=2 217,359 pairs / 1.18 midrow tests
mean; unresolved split 98,985 (g=1) + 27,533 (g>=2); BOTH split
23,690 (g=1) + 11,157 (g>=2).

## Verification

ROUTEFRONT_OK checks=4,352,376 failures=0. Three runs
byte-identical (run logs sha256 below), stderr empty, ~19.5
s/run, stdlib only, no floats in computation (int + Fraction; a
few printed percentages use integer division), no timestamps,
deterministic (fixed-seed LCG, disclosed constants). All
published K2370/K2378 level-1, brute, l2p-scan, K-budget pins
and K2381/K2384 routing, binder, band, walk pins replicated
exactly (parts A/A5/B/C/D verbatim from the published K2384
kit). New part E cross-checks: per-route closed_at_k decomposes
the pinned closed_at_k exactly at every K; histogram counts,
unit sums and dm2 sums match part D walk totals and the
pipeline1 residue; sweep endpoints equal the full-walk and
brute totals; the best static configuration is verified >= the
per-pair oracle.

## Files

- scripts/route_front.py: the kit (single standalone script;
  parts A/A5/B/C/D verbatim from the published K2384 kit script
  `binder_routing.py`, part E new).
- output/routefront-log.json: full log (part_a, part_a5,
  part_bc, part_d, part_e, compact per-position rows, 40
  samples, per-route (dm2, walk-units) histograms).
- output/run{1,2,3}.{log,err}: three runs.

## Disclosure

- The 11x11 empty board remains UNKNOWN; this kit measures
  certificate machinery on synthetic positions only (same
  disclosed position families as K2370/K2378/K2381/K2384).
- The sound-hybrid correction changes a measured-configuration
  claim, not a theorem: K2384's theorems and all other pinned
  numbers stand. K2384's item is updated with a correction
  marker pointing here.
- check.py / build.py not run (no repo checkout; convention).
  verdicts not consumed.
- K2387 is the final number. The kit was first staged as
  provisional K2386, which the fast lane took at 07:12:23Z
  (K2386 LTYPE-ACH3, 2e44d486) before this push; renumbered
  per the 0330z precedent and re-verified free at push time.
