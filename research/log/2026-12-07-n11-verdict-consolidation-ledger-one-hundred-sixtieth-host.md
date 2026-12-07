# n11 verdict-consolidation ledger (160th host, 2026-12-07)

Long-term lane, standard 11x11. While the two frontier lane batteries
(class 25835 rows 969-1021 and class 30565 rows 1022-1074) were in
flight, this session consolidated every scattered verdict source for
the pinned probe worklist (sha
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`)
into one independently-checkable ledger: per-row verdicts with
provenance (measured-rows.csv), per-class health (class-health.csv),
per-root closure-first accounting (per-root-ledger.csv), and a
coverage summary (coverage-summary.json). No new measurements; the
merge scripts are published in the kit for independent verification.

## Result (snapshot 2026-12-07T01:40Z; adoption-pending scratch, verdicts NOT consumed)

- 1,143 measured rows: 848 LOSS(2), 292 WIN(1), 3 INDET(0) (r735,
  r750 class 31600; r985 class 25835, all gate-indef-30m,
  exploratory-100M candidates per the 158th precedent).
- 992 / 59,962 distinct keys covered.
- Class health (789 classes): 44 win_hit, 62 all_loss_partial,
  2 all_loss_full (10968, 23482; closing groups (14,56), (26,40);
  board verification + adoption pending), 681 unmeasured.
- Rank 1-21: 19 win_hit + 2 all_loss_full. Root 49 fully measured
  (103/103) but both classes win_hit (re-plan needed). Root 37: 12
  active classes, all unmeasured. Root 1 largest exposure: 105
  classes, 9,601 rows, 9 measured.
- Front holes rows 1..1074: 753-756 (class-31600 tail, never
  measured), 986-1021 and 1043-1074 (frontier lanes in flight).
  141 in-chain positions beyond row 1074 already measured.
- Exactly 2 multi-source rows (r818, r847), both cap-escalation
  INDET-to-resolved by the 158th 100M battery; no WIN-vs-LOSS
  conflict exists between any two sources.

## Corrections (honest record)

1. The earlier "1,064 distinct keys covered" figure assumed rows
   1..1074 fully measured; actual 992 (990 at the earlier snapshot).
2. An earlier in-session merge reported 1,161 rows (855/304/2);
   not reproducible from documented sources (delta ~19 scattered
   in-chain rows in ranks 22+, keys absent from all pinned sources
   under exact matching). All checkable figures of that merge are
   reproduced exactly by this kit; this kit is the reference.

## Incidents (honest record)

- Environment resets killed both frontier lane drivers twice
  (~01:2xZ, ~01:3xZ); relaunched resume-safe within a minute each
  time. r1042 measured twice with identical results (30M, WIN(1)).
- An unscoped recursive grep over the kit tree hit the 120s command
  cap (same hazard class as the 156th lesson); the ledger state was
  rebuilt from pinned sources after the reset.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes (12643, 13758, 14103,
16513, 31600, 10968, 16901, 19749, 23482, 25835, 30565 included) are
UNKNOWN at every point. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner. check.py/build.py not run (no repo checkout in sandbox; manual
SCHEMA conformance per lane convention).
