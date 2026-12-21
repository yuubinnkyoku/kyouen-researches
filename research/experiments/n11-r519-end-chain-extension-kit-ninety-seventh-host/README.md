# n11 r519-end chain extension kit (97th host, 2026-12-04)

Recovery and completion of the ninety-fifth host's unpublished
class-12643 gate segment (worklist rows 492..519), plus the ladder
extension pins r492-end..r519-end.

## Provenance (why this kit exists)

The 95th host gate-measured class-5687 rows 465..491 (published in
three logs with the r491-end kit) and then continued with the
class-12643 segment rows 492..519 plus the cross-class duplicate row
580 (= 628), but its session ended before any of that was published.
The measurements survived only in the session state directory of the
measurement sandbox (raws r492..r519, r580 with 4 gate passes + 2
third passes each; end-caches r465end..r519end). This kit recovers
that evidence, completes the missing third confirmations, and
publishes the ladder.

## What is in this kit

- `scen/chain-r519-end-extension-rows.json` - the 28 ladder inserts
  r492..r519 (gate result + gate node count, serialization per the
  published 55th-kit rule).
- `scen/extension-pins.json` - pins r492-end..r519-end (28 pins).
  r492-end..r503-end are byte-identical to the 95th host's own
  end-cache files (verified directly against the recovered state
  directory); r504-end..r519-end include the five rows the 95th host
  had to defer (see below) and are the true full ladder.
- `output/gate-segment-492-519-plus-580-ninetyfifth-host.csv` -
  per-row summary of the recovered gate segment (28 class-12643 rows
  + row 580): verdict, gate nodes (4/4 node-exact), third pair,
  budget, third reason.
- `output/gate-raws-r492-519-580.txt` - all 116 recovered gate
  `replay,...` lines (29 rows x 4 passes), labeled per pass.
- `output/third-raws-r492-519-580.txt` - all 58 recovered third
  `third,...` lines (29 rows x 2 passes), labeled per pass.
- `output/third-30m-reruns-deferred-rows.txt` - THIS host's 30M
  third re-runs for the five deferred rows (10 lines).
- `output/premeasure-12643-492-529-recovered.csv` and
  `output/premeasure-12643-raws.txt` - a second, concurrent session's
  third-impl premeasure of class 12643 (rows 492..504, 519..529;
  died 2026-12-03 23:12), recovered from its work directory. On the
  14 rows that overlap the gate segment (492..504, 519) its passes
  are node-identical to the 95th host's third passes on every field.
  `output/premeasure-12643-batch.log` is that session's batch log,
  which documents its abrupt death at 2026-12-03 23:12.
- `output/premeasure-14103-598-649-ninetysixth-host.csv` and
  `output/premeasure-14103-raws.txt` - the 96th host's unpublished
  class-14103 premeasure continuation (rows 598..649 minus 648; the
  session died 2026-12-04 ~00:05 before rows 648/650), recovered
  from its work directory. 51 rows, all pairs node-identical,
  40 LOSS + 11 WIN, 7 escalations to 30M. Row 628 (duplicate key of
  row 580) is node-identical to the 93rd/95th/96th measurements.
- `output/worklist-facts-492-703-r519end.csv` - worklist facts
  (rows 492..703) against the r519-end chain state: in-chain flags,
  verdicts, node counts; frontier row 520 (class 12643).
- `reaudit/scripts/replay-r519-end-ninetyseventh.py` - logs-only
  replay: rebuilds the whole ladder from the published k20 head
  cache through the 55th/90th/91st/94th/95th kits and logs to
  r491-end, then inserts this kit's 28 rows and verifies all 28 new
  pins byte-exact, then verifies the facts CSV, frontier and
  per-class census. Requires a repo checkout as argument.

## The five deferred rows and their 30M completion

The 95th host's third passes hit the 15M cap (runlimit:cap, nodes
15,000,001) on rows 504, 508, 509, 517, 518, so its cache-extension
step skipped those five inserts (its recovered end-cache files
r505end..r519end omit them; the labels are therefore misleading and
those files are NOT the published pins). The gate measurements for
all five rows are decisive (gate 4/4 node-exact within 15M). This
host re-ran the third implementation at cap 30M for the five rows,
two passes each:

| row | key | gate (4/4 @15M) | third @30M (pair node-identical, clean) | agree |
|-----|-----|-----------------|------------------------------------------|-------|
| 504 | 1188967893813952512:4 | LOSS 14,426,396 | LOSS 17,033,104 / ttOv 8,944,513 | yes |
| 508 | 1190093793718697984:4 | WIN 13,316,010 | WIN 15,584,065 / ttOv 8,384,845 | yes |
| 509 | 1188967893811855488:4 | LOSS 14,242,229 | LOSS 16,866,871 / ttOv 8,773,104 | yes |
| 517 | 1188970092835110912:4 | LOSS 13,004,322 | LOSS 15,137,063 / ttOv 7,862,964 | yes |
| 518 | 1193471493439225856:4 | WIN 13,686,844 | WIN 16,088,297 / ttOv 8,606,634 | yes |

All five resolved just above the 15M cap (15.1M..17.0M nodes),
verdicts match the gate, pairs are node-identical except wall time.
The two-implementation agreement is therefore closed on all 28 rows
and the full ladder r492..r519 is published.

## Verification performed in this session

1. k18 calibration before the 30M re-runs: third pair
   3,206,199 / 1,825,665 / ttOverwrites 66,792 / result 2 / clean -
   byte-exact vs the published calibration lines.
2. All 29 recovered rows: gate 4/4 node-exact, gate/third key match,
   third pair node-identical (except wall), quads=95670, legal
   derived == legal on every row.
3. Recovered pins r492-end..r503-end re-derived from the r491-end
   cache and matched byte-exact against the 95th host's own
   end-cache files.
4. Full logs-only replay (script above) run to completion in this
   sandbox against a mirror of the published repo files:
   k20 head -> k314-end -> r434-end -> r438-end -> r445-end ->
   r452-end -> r453..r464 -> r465..r491 -> r492..r519: ALL PINS
   MATCH; r519-end = 7,735 data rows,
   sha256 a68681dcc1bedce51146cbed1868c7a92fe4f55fb999c3475db2104feca19ed2.
5. Facts CSV at r519-end: 28 in-chain of 212 rows 492..703; frontier
   row 520 (class 12643); remaining per class: 12643: 25, 13758: 53,
   14103: 53, 16513: 53.

## Results (all rows adoption-pending scratch)

- class-12643 gate segment 492..519: **24 LOSS(2) + 4 WIN(1)**
  (WIN rows 494, 508, 513, 518).
- Row 580 (class 13758, duplicate key of 628): gate LOSS(2)
  2,208,019 @15M 4/4 + third pair 2,511,005 / 1,460,277 /
  ttOverwrites 9,397 - node-identical to the 93rd-host published
  pair, the 96th-host premeasure row 580 and its 14103 row 628.
  Not inserted into the ladder (rows 520..579 are unmeasured); one
  future gate measurement is already satisfied for both 580 and 628.
- Recovered 12643 premeasure: rows 492..503, 519..528 pairs clean
  LOSS except 494 WIN; row 504 INDET at 15M (identical to the 95th
  third: 15,000,001 / 7,808,429); row 529 single pass LOSS
  10,897,398 (B pass missing, session died mid-row).
- Recovered 14103 premeasure: 40 LOSS + 11 WIN (598, 599, 601, 608,
  617, 618, 622, 635, 636, 638, 649); escalations to 30M on 606, 608,
  611, 616, 617, 618, 644; rows 648 and 650 unmeasured.

## Handover to the next host

1. Gate-measure class-12643 rows 520..544 (premeasure already covers
   520..528; 529 has a single pass; 530..544 have nothing).
2. Gate-confirm the 96th-host 13758 premeasure WIN candidates
   574 (30M budget), 582, 585 and the 30M escalation row 597
   (LOSS); rows 545..579 LOSS rows in probe order.
3. Complete the 14103 premeasure (rows 648, 650) and gate-measure
   598..650 (11 WIN candidates listed above; row 628 needs no new
   measurement - use the 580/628 triple agreement).
4. class 16513 (rows 651..703) has no measurement at all yet.

Standard disclosure: check.py/build.py not run (no full repo
checkout in the measurement sandbox, per convention). Standard
11x11 empty board UNKNOWN; no verdict consumed; all rows
adoption-pending scratch; WIN-row adjudication belongs to the
chain owner; nodes/wall_s are bookkeeping.
