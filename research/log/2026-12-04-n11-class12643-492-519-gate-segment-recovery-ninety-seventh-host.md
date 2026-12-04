# n11 class-12643 gate segment 492-519 recovery + r519-end ladder (97th host, 2026-12-04)

Session start HEAD `452dac8b` (w127, 2026-12-03 22:56Z). No newer
commits at session start; the 95th host's class-12643 gate work
(rows 492..519) and the 96th host's class-14103 premeasure
continuation were never published - both sessions died before
pushing, and their evidence survived only in the measurement
sandbox state directories. This host recovers that evidence,
completes the missing third confirmations, and publishes the
ladder to r519-end.

## What was recovered and how it was verified

1. **95th-host gate segment (class 12643, rows 492..519, 28 rows,
   plus row 580)**: raws with 4 gate passes (fresh-cold, one
   process per pass) + 2 third passes per row, and end-caches
   r465end..r519end. Machine-parsed in full:
   - gate 4/4 node-exact on every row (all budgets 15M; no
     escalations in this segment),
   - gate/third key match and legal match on every row,
     quads=95670, legalDerived == legal,
   - third pair node-identical (all fields except wall) on every
     row that resolved within 15M,
   - keys/legals verified against the published 95th-kit facts CSV
     (worklist-facts-492-703-r491end.csv, git blob `134b3e73`):
     0 mismatches.
2. **Five deferred rows**: the 95th host's third passes hit the 15M
   cap on rows 504, 508, 509, 517, 518 (runlimit:cap, 15,000,001),
   and its cache-extension step skipped those inserts (the
   recovered end-cache files labeled r505end..r519end omit them -
   those labels are misleading and none of them was published).
   The gate measurements are decisive on all five.
3. **This host's completion**: k18 calibration byte-exact (third
   pair 3,206,199 / 1,825,665 / ttOverwrites 66,792 / result 2 /
   clean), then third-impl 30M re-runs, two passes per deferred row:

   - r504 `1188967893813952512:4` legal 93: gate LOSS(2) 14,426,396
     4/4 -> third **LOSS(2) 17,033,104 / ttOv 8,944,513** clean,
     pair node-identical. Agree.
   - r508 `1190093793718697984:4` legal 89: gate WIN(1) 13,316,010
     4/4 -> third **WIN(1) 15,584,065 / ttOv 8,384,845** clean,
     pair node-identical. Agree.
   - r509 `1188967893811855488:4` legal 96: gate LOSS(2) 14,242,229
     4/4 -> third **LOSS(2) 16,866,871 / ttOv 8,773,104** clean,
     pair node-identical. Agree.
   - r517 `1188970092835110912:4` legal 92: gate LOSS(2) 13,004,322
     4/4 -> third **LOSS(2) 15,137,063 / ttOv 7,862,964** clean,
     pair node-identical. Agree.
   - r518 `1193471493439225856:4` legal 87: gate WIN(1) 13,686,844
     4/4 -> third **WIN(1) 16,088,297 / ttOv 8,606,634** clean,
     pair node-identical. Agree.

   All five resolved just above the 15M cap (15.1M..17.0M nodes).
   Two-implementation agreement is closed on all 28 segment rows.

## Segment results (all adoption-pending scratch)

**class-12643 rows 492..519: 24 LOSS(2) + 4 WIN(1)** - WIN rows:

- r494 `10412339930666631168:4` legal 82: WIN(1) gate 5,021,280,
  third pair 5,806,719 / ttOv 3,248,352 clean @15M.
- r508 `1190093793718697984:4` legal 89: WIN(1) gate 13,316,010,
  third pair 15,584,065 @30M (see above).
- r513 `1191219693625540608:4` legal 83: WIN(1) gate 7,543,155,
  third pair 8,797,549 / ttOv 4,750,436 clean @15M.
- r518 `1193471493439225856:4` legal 87: WIN(1) gate 13,686,844,
  third pair 16,088,297 @30M (see above).

Largest gate row: r509 14,242,229 (within 15M, no escalation).
Full per-row table: kit `output/gate-segment-492-519-plus-580-ninetyfifth-host.csv`.

**Row 580** (class 13758, cross-class duplicate of 14103's row 628):
gate LOSS(2) 2,208,019 @15M 4/4 + third pair 2,511,005 / 1,460,277 /
ttOverwrites 9,397 clean - node-identical to the 93rd-host published
pair, the 96th-host 13758 premeasure row 580, and the recovered 14103
premeasure row 628. Three hosts, four measurements, one key. Not
inserted into the ladder (rows 520..579 unmeasured); when the ladder
reaches 580/628 no new measurement is needed for either row.

## Concurrent-session premeasure cross-checks (recovered)

- A separate session (2026-12-03 22:50..23:12, died mid-row 529)
  premeasured class 12643 with the same pinned third_impl
  (`08ea958f`): rows 492..503, 519..528 complete pairs + row 529
  single pass. On the 14 rows overlapping the gate segment
  (492..504, 519) its passes are **node-identical to the 95th host's
  third passes on every field** (including row 504's 15M INDET
  15,000,001 / 7,808,429). New premeasure-only rows 520..528: all
  LOSS clean @15M; row 529 LOSS 10,897,398 single pass (B missing).
- The 96th host's unpublished 14103 premeasure continuation
  (rows 598..649 minus 648, died ~00:05): published in the second
  log of this session.

## Chain ladder r491-end -> r519-end

28 inserts (gate result + gate nodes), pins r492-end..r519-end in
`scen/extension-pins.json`. r492-end..r503-end match the 95th
host's own recovered end-cache files byte-exact; r504-end..r519-end
are the true full ladder (the 95th host's partial caches omitting
the five deferred rows are superseded and were never published).

- r492-end `d08697737a9cd526...`, r503-end `0d8ef6692f8c9b74...`,
  r504-end `e5269ce0803fefaa...`, r519-end
  `a68681dcc1bedce51146cbed1868c7a92fe4f55fb999c3475db2104feca19ed2`
  (7,735 data rows).
- Full logs-only replay (kit `reaudit/scripts/replay-r519-end-ninetyseventh.py`)
  run to completion in this sandbox against a mirror of the
  published repo files: k20 head -> k314-end -> r434-end -> r438-end
  -> r445-end -> r452-end -> r453..r464 (94th logs) -> r465..r491
  (95th kit) -> r492..r519 (this kit): **ALL PINS MATCH**.
- Facts CSV at r519-end (kit `output/worklist-facts-492-703-r519end.csv`):
  28 in-chain of 212 rows; frontier **row 520** (class 12643,
  `1188967895959339008:4` legal 91); remaining per class:
  12643: 25, 13758: 53, 14103: 53, 16513: 53.

## Tally (adoption-pending, WIN adjudication with the chain owner)

- class 5687 window 441..491: 44 LOSS / 5 WIN (published, 95th host).
- class 12643 window 492..519: **24 LOSS / 4 WIN** (this kit).
- Lane total 441..519: 68 LOSS / 9 WIN, all rows two-impl agreed,
  all adoption-pending scratch.

## Next candidates

1. Gate-measure class-12643 rows 520..544 (premeasure covers
   520..528; 529 single-pass; 530..544 unmeasured).
2. Gate-confirm the 96th-host 13758 premeasure: WIN candidates 574
   (30M budget), 582, 585; escalation row 597 (LOSS @30M); then LOSS
   rows in probe order.
3. Complete the 14103 premeasure (648, 650) and gate-measure
   598..650 (11 WIN candidates; row 628 already quadruple-measured).
4. class 16513 (651..703): no measurement yet.

## Lessons

1. Unpublished session state is the lane's biggest loss risk: two
   full sessions' work (95th host 12643 segment, 96th host 14103
   continuation) existed only in sandbox state directories. Both
   were recoverable only because the state dirs live under the
   durable knowledge mount. Publish-or-perish applies per segment,
   not per session.
2. A host's own end-cache labels can lie: r505end..r519end files
   omit the deferred rows, so pin-by-file-hash without the insert
   semantics would have published wrong ladder states. The
   serialization-rule replay (not the file names) is the authority.
3. The 15M third cap sits exactly between gate and third node
   counts on this segment (third/gate ratio 1.13..1.18): five rows
   resolved at 15.1M..17.0M third nodes against 13.0M..14.4M gate
   nodes. A 30M third budget closes the whole segment.
4. Two concurrent sessions measuring the same rows are not wasted
   if both survive: the 14-row node-identical overlap (95th third
   vs the 12643 premeasure session) is a free reproducibility
   witness. But the premeasure session should have checked the
   running host's state dir first (the 96th host did this; the
   12643 premeasure session did not).

Standard disclosure: check.py/build.py not run (no full repo
checkout in the measurement sandbox, per convention). Standard
11x11 empty board UNKNOWN; no verdict consumed; all rows
adoption-pending scratch; WIN-row adjudication belongs to the
chain owner; nodes/wall_s are bookkeeping.
