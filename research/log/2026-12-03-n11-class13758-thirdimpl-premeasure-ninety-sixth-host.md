# n11 class-13758 third-impl premeasure (96th host, 2026-12-03)

Session start HEAD `6bf72b9d` (w124 続行). The 95th host was still
actively gate-measuring the class-12643 segment (its state dir
showed r502-end at session start, r519-end at the 13758-finish
moment), so this host took the complementary lane: a third-impl-only
premeasure of the **next** class segment, 13758 rows 545..597, with
zero row overlap with the running host. Role model: the 93rd-host
premeasure that the 94th/95th hosts then gate-confirmed.

## What was done

1. Inputs verified byte-exact before use: `third_impl.js`
   sha256 `08ea958ff59c3234...` (pinned k07 copy), and the
   95th-host facts CSV `worklist-facts-492-703-r491end.csv`
   (sha256 `33adf009...`, git blob `134b3e73...`). Lesson
   re-confirmed: a hand-transcribed copy of the facts CSV was
   off by one trailing empty field per row (git blob mismatch
   caught it; fixed by machine comparison, not eyeballing).
2. k18 calibration: two runs, byte-exact vs published
   (3,206,199 / 1,825,665 / ttOv 66,792 / result 2).
3. All 53 class-13758 rows premeasured with the 93rd protocol
   (cap ladder 15M/30M/60M, pass A + pass B, pair node-identity
   on all fields except wallS). Two single-threaded node workers
   on interleaved queue halves (2 processes). 53/53 pairs
   node-identical, 0 mismatch, 0 rows left INDET at 60M.

## Results (all third-impl scratch, gate pending, adoption-pending)

- **50 LOSS(2) + 3 WIN(1)**: WIN rows 574 (18,493,080 @30M,
  15M INDET), 582 (7,907,274 @15M), 585 (3,628,170 @15M).
- Escalations: 574 (WIN) and 597 (LOSS 15,109,428 @30M).
- Duplicate-key cross-check: row 580 = 628 =
  `1189231845321998368:0` - this host's pair is node-identical
  to the 93rd-host published pair (2,511,005 / 1,460,277 /
  ttOv 9,397): two-host third-impl agreement on the cross-class
  duplicate key; one gate measurement closes both rows.
- The `1152922604118474784:*` family (rows 583..597, 15 rows)
  is fully measured: 14 LOSS + 1 WIN (585).

## Handover to the next gate host

- Gate priority for this segment: WIN candidates 574 (needs a 30M
  gate budget), 582, 585, then the LOSS rows in probe order.
  Expected two-host third agreement on every row (compare
  against `results-class13758-rows545-597.csv`).
- After 13758, the next classes in probe order are 14103
  (rows 598..650; row 628 duplicate of 580) and 16513
  (rows 651..703). This host started a 14103 premeasure in the
  same session (separate log if completed).

Standard disclosure: check.py/build.py not run (no full repo
checkout in the measurement sandbox, per convention). Standard
11x11 empty board UNKNOWN; no verdict consumed; all rows
adoption-pending scratch; WIN-row adjudication belongs to the
chain owner; nodes/wall_s are bookkeeping.
