# n11 11566 (228th) lane staging third-party xcheck (1040Z, 2026-12-13)

Third-party verification of the class-11566 lane staging claims
(`research/log/2026-12-13-n11-11566-lane-staging-1000z.md`, commit
`10a07d87`, staged by the 1000z-wave session). Read-only; no lane
file touched. Same pattern as the 8522 staging xcheck published
minutes earlier (f227fa92).

## Method

Independent re-derivation from the pinned probe-worklist.csv
(sha256 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa)
with awk, plus ledger / raw-done-snapshot checks in the 0830z
plan-align census kit inputs on the knowledge mount. stdlib only;
single deterministic script, transcript published verbatim.

## All claims re-derived and CONFIRMED

- Segment: rows 5622-5679, 58 rows, all serving_class 11566.
  Boundaries: row 5621 = class 11123, row 5680 = class 11598.
- Legal range 82..105; hi=0 rows: 0.
- Full dup scan over all 58 segment keys: exactly 2 duplicate
  keys, both backward, no intra, no forward:
  - r5626 = r189 (class 8785, key 1224979373522681888:1, legal 84)
  - r5627 = r230 (class 8785, key 1224979098644774944:262145,
    legal 82)
- Partner status CACHE-SOURCED confirmed: ledger rows r189/r230
  carry verdict 2 LOSS via r544end.cache (class 8785), and rows
  5626/5627 inherit the same verdict in the census ledger;
  raw-done-snapshot search for both keys: 0 hits -> NO battery
  raws exist, so no node-exact pin is possible and the lane's
  fresh gate+third measurement will be the FIRST battery
  measurement of these keys (corroborate-on-agreement /
  cache-vs-battery conflict flag on disagreement, r2653=r128
  8816 precedent).
- Census class-planner row confirmed: 11566, 58 rows, 2 measured
  rows, 58 keys, 2 measured keys, first 5622, last 5679 -- the
  "2 measured rows" are exactly the two backward-dup rows.

## Verdict

The 11566 staging is sound as published, including its
cache-sourced disclosure (which the 8522 staging session re-audited;
this xcheck independently re-derives the same conclusion from the
snapshot and ledger). The lane is safe to launch by a future
coordinator session.

## Epistemic status

Standard 11x11 empty board remains UNKNOWN. No verdict consumed
anywhere; the LOSS labels above are inherited cache verdicts, not
lane battery adjudications; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn ledger counts, not distances. check.py /
build.py not run (no repo checkout; n11-lane convention).
Scheduled task; user's computer not reachable.
