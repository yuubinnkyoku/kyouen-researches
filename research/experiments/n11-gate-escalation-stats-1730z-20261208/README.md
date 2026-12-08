# n11 gate-cap escalation statistics from the 1730Z census snapshot (2026-12-08 ~18:1xZ, long-term-lane session)

Measurement note over the raw gate done-marker records of the
1730Z coverage census snapshot
(`research/experiments/n11-coverage-census-1730z-23-closed-groups-20261208/`,
same pinned inputs; no new search was run). Purpose: quantify how
well the 15M-then-30M gate ladder is tuned, whether 15M-INDET rows
carry verdict information, and how much per-class cost heterogeneity
the closeout queue should expect (coordinator input; no verdict is
consumed, no row changes status).

## Findings (output/escalation-stats.txt, deterministic re-run
byte-identical)

- Cap distribution over 1,766 raw gate records: **87.7% resolve at
  15M, 11.9% escalate to 30M, 0.4% need a 100M battery.** The ladder
  keeps ~7 of 8 rows at the cheap cap.
- **Verdict asymmetry: rows that escalate to 30M resolve WIN(1) at
  62.4% (131/210), vs 19.9% WIN among 15M-resolved rows (308/1,549)
  - a factor of ~3.1x.** A 15M-INDET is therefore not
  verdict-neutral bookkeeping: it is a moderately strong WIN signal
  (this is a frequency observation over raw records, NOT an
  adjudication; every row stays adoption-pending scratch and the
  WIN/LOSS call remains with the chain owner and the two-impl
  protocol).
- Per-class escalation concentration is strong: among classes with
  >=20 measured rows, the escalation rate ranges from 0% (5 classes:
  19749, 23482, 34263, 8956, 23966) to 43.8%
  (class 25835; also 31600 39.6%, 5690 34.0%, 5160 33.3%). Mean
  node counts co-vary (14.3M for 25835 vs 3.2M for 23482): the
  expensive classes are expensive in both escalation rate and
  per-pass node count.
- Expected-cost multiplier per remaining queue row
  (1 + class escalation rate; a 30M pass costs ~2x a 15M pass, so
  an escalated row costs ~2 row-units): 25835 ~1.44x (its 5
  remaining rows are the most expensive per-row of the queue head),
  15453 ~1.21x, 15601/14165 ~1.27x, 5160 ~1.33x, 34912 ~1.02x,
  1016/14170 ~1.00x (caveat: only 7 / 2 measured rows - no data,
  default 1.0). In row-units the queue head costs are: 25835 ~7,
  16008 ~9, 15453 ~14.5, 34912 ~13.3, 14171 ~28, 14161 ~29.8,
  15601 ~40.7, 34197 ~39.3, 14165 ~43.3, 5160 ~45.3, 5746 ~40.5,
  14168 ~44.3, 1016 ~48, 14170 ~55.
- Operational reading (no protocol change made): the 15M gate
  budget is well-tuned overall (87.7% cheap resolution); the
  escalation asymmetry justifies keeping INDET-at-15M rows in the
  normal lane flow rather than diverting them to batteries (most
  resolve at 30M in-lane); classes with high escalation rates
  (25835, 31600, 5690, 5160) will need disproportionately more
  wall time per remaining row, which the queue's remaining_keys
  ranking underestimates by up to ~1.4x.

## Reproducibility

- scripts/escalation_stats.py (python3, stdlib only) reads the
  pinned inputs of the 1730Z census kit on the knowledge mount
  (probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
  raw-done-snapshot.txt parts reassembled byte-exact) and writes
  output/escalation-stats.txt. Deterministic: two consecutive runs
  byte-identical (cmp).
- The 100M rows in the sample (7 records, 3 WIN) are the
  indef-100M battery resolutions (r985, r1009, r2023, r1816, r1764,
  r1690, r1254/r847 family) - small sample, no rate claim.

## Addendum (~18:2xZ): free key-securing projection
(scripts/coverage_projection.py, output/coverage-projection.txt,
deterministic re-run byte-identical)

- Projecting the completion of the 14 active full-class lanes
  (1016, 5160, 5746, 14161, 14165, 14168, 14170, 14171, 15453,
  15601, 16008, 25835, 34197, 34912 - each secures its own class):
  **0 INACTIVE classes become key-secured for free via cross-class
  duplicate keys.** 26 inactive classes advance by exactly 1 key
  each (the maximum spillover any inactive class receives from the
  whole active fleet); no class gains more.
- Coordinator reading: cross-class dup spillover is marginal at
  the class level, so (a) every additional secured class requires
  its own lane or a targeted battery on its own rows - there are
  no "free wins" being missed by the current queue, and (b) the
  closeout queue's remaining_keys ranking is a faithful cost model
  (no rank distortions from anticipated free coverage). This
  justifies continuing the one-lane-per-class grind in queue order.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed by this note; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention).
