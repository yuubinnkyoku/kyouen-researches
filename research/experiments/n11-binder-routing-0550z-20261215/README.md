# n11-binder-routing-0550z-20261215 (BINDROUTE, K2384 kit)

Long lane 0550z session, 2026-12-15. Closes K2381 next-tasks (b) and (c):
coordinator-facing candidate routing by the GEN-THIGH binders, and the
reduction of the residue walk cost.

## What this kit measures

On the identical K2370/K2378/K2381 census (229 synthetic positions,
identical generators and LCG constants, 568,836 pairs, 126,518
level-1-UNRESOLVED), every unresolved pair pays 2 btest units (one O(1)
binder membership test per band side, offsets memoized per d-class)
and is routed to:

- BOTH (binder and reflection binder in D; 34,847 pairs, all
  empty-band): O(1) empty certificate, no probe scan at all
  (THEOREM BOTH-BINDER-EMPTY);
- ONE (exactly one side's binder in D; 62,989 pairs): the known
  side's endpoint is O(1)-final; the unknown side is walked on its
  sign-filtered probe sublist only, with per-side BAND-FINAL early
  termination and closure detection against the known extreme;
- NONE (neither binder in D; 28,682 pairs): the K2381 full
  two-sided walk.

## New theory (hand proof, machine-checked in part A5)

- LEMMA LAT-NONPOS: T_hi^lat <= 0 for every d with d^2 >= 2
  (g >= 2 is K2373 BAND-EMPTY-G2; g = 1 with d'^2 = 2 has sigma1
  odd hence delta1 = 0 and T_hi^lat = 0; g = 1 with d'^2 >= 3 has
  1/d'^2 + delta1^2 <= 1/3 + 1/4 < d'^2/4). Census: all 436 board
  d-classes with d^2 >= 2.
- THEOREM BOTH-BINDER-EMPTY: d^2 >= 2, binder in D and reflection
  binder in D => band empty (T_hi(D) = T_hi^lat <= 0 = -T_lo(D)...
  nonempty needs T_hi^lat > 0). Upgrades K2381's empirical
  34,847/34,847 into a sound O(1) certificate. Machine: all 34,847
  BOTH pairs verified empty against the brute ground truth, with the
  full O(1) certificate chain (points in D, B = +-g, f = +-t_hi,
  t_hi <= 0).
- COR-LAM0-NOBINDER: a pair with a binder in D never has lambda = 0
  in its band (lambda = 0 in band needs T_hi > 0, contradicting
  LAT-NONPOS via the equality law). Machine census: 0/3,371 hi-only
  and 0/3,155 lo-only band pairs; all 3,144 lambda=0-in-band pairs
  are NONE-route.
- Per-side BAND-FINAL on the sign-filtered sublist: sound by the
  K2381 theorem applied to one side (sublist Bmax <= full-list Bmax
  only strengthens the bound). Direct brute verification on the
  d^2 <= 8 classes: 324,924 (boundary, extreme) cases.

## Headline numbers (part D, cost units: probe/eval/bcheck/btest = 1)

- Published pins replicated: naive 51,612,288 / pipeline1
  10,139,519 / pipeline2p K16 3,466,648 / guarded K16 3,441,683 /
  K2381 bandwalk 4,498,263 (published constant; NOT re-derived here
  because ONE-route pairs are not re-walked full).
- NEW binder-routed pipeline (no brute fallback at all):
  3,669,653 = 7.11% of naive (btest 253,036 + routed walks 853,848
  + full walks 1,541,607 + level-1 tests 1,021,162). Guarded16
  variant 3,414,784 (just below guarded K16). Per-position best
  3,181,733.
- NEW binder-diverted pipeline2p hybrid (level-1 + btest + K16 scan
  on non-diverted pairs + residue brute): **3,169,680 = 6.15% of
  naive, 7.9% below the published best guarded K16 (3,441,683)** -
  the new best measured configuration on this census. The BOTH
  route diverts 241,144 K16-scan units (mean 6.92/pair) at 2 btest
  per pair.
- Residue (12,209 band pairs): new walk cost 1,702,382 = 139.4/pair
  (routed 86.9/pair over 6,526 pairs, full 199.8/pair over 5,683)
  vs the published full walk 181.2/pair (2,212,059) and brute
  761,075 (62.3/pair). Honest crossover: the routed residue is
  |D|-independent, so the walk-vs-brute crossover moves from
  dm2 ~ 181 to dm2 ~ 139; on this |D| <= 115 census brute still wins
  the residue, which is why the hybrid (not the pure routed
  pipeline) is the best measured configuration.
- ONE-route closures are nearly free: 52,876/56,463 (93.6%) close
  at shell 0 (the first unknown-side D point already crosses the
  known T_hi^lat <= 0), mean 5.08 units vs their 11.01 K16-scan
  units. Routed closure probes <= replication-walk probes
  machine-verified on all 56,463.

## Verification

BINDROUTE_OK checks=4,352,311 failures=0. Three runs byte-identical
(run logs and JSON sha256 below), stderr empty, ~19 s/run, stdlib
only, no floats (int + Fraction), no timestamps, deterministic
(fixed-seed LCG, disclosed constants). All published K2370/K2378
level-1, brute, l2p-scan, K-budget, and K2381 binder-statistics pins
replicated exactly; every routed/full-walk endpoint, closure, and
band witness verified against the independent brute ground truth on
every pair.

## Files

- scripts/binder_routing.py: the kit (single standalone script;
  level-1 / brute / probe lists / band walk / GEN-THIGH sections
  verbatim from the published K2381 kit).
- output/bindroute-log.json: full log (part_a, part_a5, part_bc
  overall, part_d, compact per-position rows, 40 samples).
- output/run{1,2,3}.{log,err}: three runs.

## Disclosure

- The 11x11 empty board remains UNKNOWN; this kit measures
  certificate machinery on synthetic positions only (same disclosed
  position families as K2370/K2378/K2381).
- hi_in_disk / lo_in_disk are computed from the BRUTE achievers
  (ground truth); K2381 used the walk achievers, which may differ in
  tie cases, so those two counters are not pinned.
- check.py / build.py not run (no repo checkout; fast-lane
  convention). verdicts not consumed.
- K2384 is a provisional number confirmed free at push time.
