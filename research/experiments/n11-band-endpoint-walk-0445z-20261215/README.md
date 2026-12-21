# K2381 kit: band endpoint walk with BAND-FINAL early termination (BANDWALK)

Long lane 0445z, 2026-12-15. Closes K2378 next-tasks (b) and (c): the
coordinator-facing band endpoint determination for the level-1 L2
residue, and the reduction of the non-empty-pair full walk cost.
Script: `scripts/band_endpoint_walk.py` (stdlib only, exact int +
Fraction arithmetic, no floats, no timestamps, deterministic; three
runs byte-identical, `BANDWALK_OK checks=3765845 failures=0`,
~18 s/run).

## Input state (K2370/K2378)

Level-1 (IGPRUNE) + level-2 probe scan (L2PRUNE, H = 4) resolve every
candidate pair over in-game domain D either to an O(1) empty-band
certificate or leave it UNRESOLVED. On the K2378 measurement (229
synthetic positions, identical generators and LCG constants) the
residue was exactly the 12,209 pairs whose band is truly non-empty;
the published pipeline charged them the full window probe list (mean
82.657 probes = 1,010,154/12,209) plus an O(|D|) brute fallback for
the exact endpoints needed by the witness lambda.

## Design

Two full-board walks per UNRESOLVED pair over the d-class probe list
(the published H = 4 window list is a prefix, verbatim box + r4
filter including offsets that are off-board for every q1; beyond the
window the list continues with every board-reachable offset,
420-580 entries per class):

- walk R (replication, BAND-FINAL disabled): the published l2p scan
  extended to the full board. Reproduces the published accounting
  exactly (closure certificates, shell histogram, probe histogram,
  K-budget curve, guarded K = 16 pipeline) and delivers exhaust
  endpoints for the non-empty pairs.
- walk W (pipeline, BAND-FINAL enabled): the new pipeline.

THEOREM BAND-FINAL (hand proof, machine-checked): after all probes
with r4 <= R are processed (R >= d2), every remaining offset has
A = (r4-d2)/4 >= (R+4-d2)/4 > 0 (r4 = d2 mod 4), so with
Bmax = max |B| over the remaining suffix every remaining
f = A/(2B) satisfies |f| >= (R+4-d2)/(8*Bmax); the running extremes
are therefore final once 4*A_hi*Bmax <= (R+4-d2)*B_hi and
4*A_lo*Bmax <= -(R+4-d2)*B_lo (integer cross-mult, Bmax from a
per-d-class suffix-max array), and a side with no point so far is
final when the suffix has no offset of that B-sign. BAND-FINAL can
only fire on a pair that never closes (final extremes cannot be
updated later), so it never hides an empty band; on closing pairs
walks W and R agree entry-for-entry (machine-checked).

Delivered band certificate for a non-empty pair: exact endpoints
(T_lo, T_hi) with achiever points (O(1) membership + cross-mult
self-consistency checks), verified three ways (walk W certified
endpoints == walk R exhaust endpoints == independent brute band,
machine-checked per pair), plus the midpoint witness
lambda* = (T_lo + T_hi)/2 verified against every point of D
(A_p - 2*lambda*B_p > 0; O(|D|), disclosed: an exact endpoint is a
global minimum over D and cannot be O(1)-verified, unlike the
empty-side O(1) certificates).

GEN-THIGH fusion (K2373): for every UNRESOLVED pair the lattice
closed form gives T_hi^lat = [1/d'^2 - d^2/4 + d'^2*delta1^2]/(2g)
and the binder q1 + w + s1*d' in O(1) from d alone (v'.w = 1 extended
Euclid, s1 = nearest integer to g/2 - w.d'/d'^2, two binders iff the
minimizer is a half-integer; the published reduced form
sigma1 = w.d' mod d'^2 is cross-checked equal). Per-pair laws
machine-verified on all 126,518 UNRESOLVED pairs:
T_hi(D) >= T_hi^lat with equality iff binder in D (reflection side
likewise), and both binders in D => empty band (O(1) empty
certificate re-derived on the closed pairs).

## Results (parts B/C/D)

Baseline + replication pins (parts B/C): every published K2370 and
K2378 aggregate reproduced exactly by the fresh implementation,
including the full l2p accounting: probes_closed 770,066,
evals_closed 333,103, probes_full 1,010,154, evals_full 322,000,
shell histogram {0: 109,530, 1: 4,522, 2: 216, 3: 33, 4: 8},
probe histogram (63 keys, sum 114,309), closed_at_k curve
[52,552 ... 114,309], cost_at_k curve [823,152 ... 2,435,323],
pipeline2p K=16 3,466,648 and guarded K=16 3,441,683.

Band walk measurement (part C, 12,209 non-empty pairs):

- BAND-FINAL certified 10,665/12,209 = 87.3% before list end
  (7,310 within the published window; 1,544 exhausted the 420-580
  entry list). Certification shell distribution:
  {1: 12, 2: 632, 3: 1,838, 4: 4,828, 5: 1,254, 6: 1,076, 7: 289,
  8: 90, 9: 174, 10: 104, 11: 61, 12: 28, 13: 63, 14: 216}.
- Mean walk W cost per band pair 129.7 probes + 27.4 evals +
  24.1 bchecks = 181.2 units, vs 420-580 for the exhaustive walk
  (BAND-FINAL cuts ~70%) and vs the published window charge 82.7
  probes + brute dm2.
- All 12,209 endpoint triples agree (W == R == brute), all witnesses
  verified, 0 false closes (a close always matches an empty brute
  band and vice versa).
- Band structure: width < 1 for 7,884/12,209 (64.6%), lambda = 0
  inside the band for 3,144, one-sided bands 770 (hi None) + 892
  (lo None), hi achiever inside the Thales disk 4,289.
- GEN-THIGH O(1) endpoints on band pairs: hi O(1)-decided 3,371,
  lo O(1)-decided 3,155, neither 5,683 (53.4% have at least one
  O(1) endpoint). Both binders in D on 34,847 closed pairs
  (100% of both-in-D pairs were empty, as the law requires).

Pipeline accounting (part D; cost units disclosed: 1 per
membership test / D read / probe, 1 per A/B evaluation, 1 per
BAND-FINAL boundary check (bcheck, new unit, walk W only; the
published replication accounting excludes bchecks)):

- naive 51,612,288; level-1 only 10,139,519 (19.6%);
  published pipeline2p K=16 3,466,648 (6.7%), guarded 3,441,683
  (6.67%) - both replicated exactly.
- new bandwalk pipeline (no O(|D|) fallback at all):
  4,498,263 = 8.7% of naive (2.25x below level-1 only);
  per-position best vs level-1: 3,920,244 (7.6%);
  dm2 <= 16 guarded: 4,237,486.
- Honest negative result (disclosed): for the 12,209 residue pairs
  the walk costs 2,212,059 units vs 761,075 for the published
  O(|D|) brute (2.9x worse): on these synthetic domains
  (|D| <= 115, mean dm2 62.3) the brute fallback is cheaper. The
  walk's per-pair cost is |D|-independent (181.2 units mean), so
  the coordinator crossover is dm2 ~ 181: for real proof domains
  with dm2 > ~181 (or when D-pass memory traffic dominates) the
  walk replaces the brute; below that, guarded K=16 + brute stays
  the best measured configuration. K2378(c) is therefore closed
  with a quantified answer rather than a blind win: BAND-FINAL
  reduces the full walk by ~70% vs exhaust, but the published
  window+brute remains cheaper at 11x11-scale |D|.

## Development disclosure

Bugs found and fixed during development, none produced a recorded
wrong result: (1) ext_gcd_solve returned a*x + b*y = -1 for some
negative inputs (48 cases on a -6..6 coprime grid; sign
normalization added, would have failed the lat_band identity
check); (2) the first probe list clipped offsets to [-10,10]^2
while the published K2378 window box extends beyond (offsets
off-board for every q1 still count as probes), leaving
probes_full 2,064 short - fixed by taking the published box
verbatim plus beyond-window board-reachable entries; (3) the
K-budget accounting initially ran only on closing pairs, so band
pairs contributed zero to cost_at_k (off by exactly the window
snapshot sums) - fixed to run for every UNRESOLVED pair; (4) the
A3 bound-law check was O(n^2) per class (too slow), restructured
to per-boundary triple checks plus full O(n^2) on the d2 <= 2
classes (the law is trivially implied by r4 monotonicity and the
suffix-max definition; the checks are belt-and-suspenders).

## Epistemic state

The 11x11 empty board remains UNKNOWN (unchanged); no verdicts
consumed; result counts here are certificate-machinery statistics on
synthetic in-game positions, not board outcomes. check.py/build.py
not run (no repo checkout; long-lane convention, disclosed). The
user's computer is unreachable (scheduled task), so measurement on
real df-pn search positions (K2378(a)) remains open. K number note:
K2381 was assumed during development and re-verified free
immediately before push (latest item K2380 at 04:15:11Z).

## Files

- `scripts/band_endpoint_walk.py`: parts A (theory), B (pins),
  C (measurement), D (pipeline accounting).
- `output/bandwalk-log.json`: full log (deterministic, no
  timestamps; includes per-position rows and 40 sample band
  certificates with witness lambda*).
- `output/run{1,2,3}.{log,err}`: three byte-identical runs.
- `MANIFEST-sha256`: sha256 per file.
