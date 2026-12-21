# n11 class-14103 third-impl premeasure (128th host, 2026-12-05)

Frontier-segment premeasure of class 14103: all 53 worklist rows
598..650 measured by the pinned third_impl.js, the second
frontier segment after the r544-end frontier (following the
127th-host premeasure of class 13758, rows 545..597, published
and fetch-back verified as commit bae70df4 earlier this session).
Verdicts: **42 LOSS(2) + 11 WIN(1)** (WIN rows: 598, 599, 601,
608, 617, 618, 622, 635, 636, 638, 649). Every resolved row was
run twice at its resolving cap and **all 53 pairs are
node-identical** (all fields except wallS; independent
re-verification 53/53). Escalations 15M INDET -> 30M on 8 rows:
606 (LOSS 17,085,569), 608 (WIN 28,316,904, the largest row of
the segment), 611 (LOSS 20,139,304), 616 (LOSS 17,520,496), 617
(WIN 18,610,085), 618 (WIN 16,663,175), 644 (LOSS 17,463,843),
648 (LOSS 22,209,499); all 8 INDET-at-15M raws are retained.
Segment third-node sum: 455,281,366 (bookkeeping).

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this kit adopts a verdict, flips a
class status, or claims a board outcome. All rows below are
premeasure scratch pending gate confirmation; WIN-row
adjudication belongs to the chain owner (r544-end `21f6bf7f...`
remains the ladder frontier pin until adoption). Node counts are
df-pn-free minimax bookkeeping, not distance or depth claims.

## 0. Environment (audit-class host, third-impl channel only)

Same constraint class as the 93rd/127th hosts: direct network
403, no compilers (zig/gcc/clang), node v22 + python3 only,
GitHub through the connector API alone. The zig gate could not
be built, so this session used the pinned third_impl.js (k07
kit, sha256
`08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`,
recovered byte-exact from the local knowledge mount and
sha-verified). check.py/build.py not run (no full repo checkout,
per convention).

This host is a fresh environment instance: the session suffered
a mid-run remote-execution failure that reset the sandbox and
destroyed the first instance's local raws (rows 598..605 plus a
606 15M INDET pass, all PAIR_MATCH on that instance). Everything
was rebuilt from published pins and re-measured from row 598 on
the new instance; the published raws in this kit are entirely
from the new instance. The lost instance's batch-log values for
598..601 and 603..605 (retained in the session transcript only)
are node-exact identical to the re-measurement - a
cross-instance determinism observation, disclosed as anecdotal
since its raws are gone.

## 1. Calibration

k18 row `1152921504606848033:268435456` legal 88: byte-exact
with the published k18 third calibration on every run
(3,206,199 / ttOv 66,792 / result 2). Run once before the queue
and twice after it on this instance; the retained raw pair in
`output/calibration-k18.txt` is the post-queue pair
(wallS 10.14 / 10.09, pair identical excluding wallS).

## 2. Queue and protocol

Queue = the published 115th-recovery-kit facts CSV
`worklist-facts-492-703-r544end.csv` (sha256
`3026bc71462b51c9d265865da43e1f82a00426c60870abbdf6d1907adfec9890`,
byte-verified against the kit MANIFEST before use) filtered to
serving_class 14103, in_chain_r544end = 0: exactly rows 598..650
(53 rows, class_unknown_now 53). Protocol identical to the
93rd/127th hosts: third_impl.js at cap 15M, escalate to 30M on
INDET, every resolved row run twice at the resolving cap, pair
comparison on fields 1-8,10- (wallS excluded). Driver
`scripts/driver14103.sh` (adapted from the 127th-host
driver13758.sh; raws under `out14103/`, deadline-checked before
every node run, conservative min-rate estimate, synchronous
in-call execution only). quads 95,670 throughout; legal derived =
legal declared on every row (53/53, worklist advisory matched).

## 3. Results (all class 14103, third-impl only, gate confirmation pending)

Full table in `output/results-class14103-rows598-650.csv`. WIN
rows (11, the first WIN scratches in the class-14103 lane):

- **598** = s5 `1189794726555942944:0` legal 86: **15M WIN(1)
  13,905,266** clean, ttOv 9,710,962.
- **599** = s5 `3495074785816215584:0` legal 79: **15M WIN(1)
  10,396,077** clean.
- **601** = s5 legal 80: **15M WIN(1) 7,378,819** clean.
- **608** = s5 legal 95: 15M INDET -> **30M WIN(1) 28,316,904**
  clean, the largest row of the segment.
- **617** = s5 legal 89: 15M INDET -> **30M WIN(1) 18,610,085**.
- **618** = s5 legal 90: 15M INDET -> **30M WIN(1) 16,663,175**.
- **622** = s5 legal 87: **15M WIN(1) 13,492,795** clean.
- **635** = s5 legal 78: **15M WIN(1) 5,365,966** clean.
- **636** = s5 legal 92: **15M WIN(1) 8,543,646** clean.
- **638** = s5 legal 84: **15M WIN(1) 8,858,144** clean.
- **649** = s5 legal 94: **15M WIN(1) 4,916,116** clean.

These are third-impl-only scratch: gate confirmation is pending
and adjudication belongs to the chain owner. Escalation
disclosure: exactly the 8 rows listed above were INDET at 15M;
all 8 INDET raws are retained in `output/raw-indet-15m.txt`.

## 4. Triple confirmation of the 580/628 duplicate key

Row 628 = key `1189231845321998368:0` (legal 82) is the
within-window duplicate flagged by the 91st host: worklist row
580 (class 13758) and row 628 (class 14103) share the exact key.
Measured here as row 628: **LOSS(2) 2,511,005 @15M, pair
node-identical** - the third independent third-impl measurement
of this key (93rd host, 127th host row 580, this host row 628),
all node-exact. A single future gate run of this key closes both
worklist rows.

## 5. Segment coverage after this premeasure (conditional, no status claim)

All 53 worklist rows of class 14103 (598..650) now have a
measurement on record. Conditional on gate confirmation of the
53 rows, the segment tally is **42 LOSS / 11 WIN**. This is a
measurement-order artifact, not a class claim; the class status
stays UNKNOWN and adoption belongs to the chain owner. Remaining
worklist census after r544-end: 13758: 53 (premeasured,
gate-pending) / 14103: 53 (now premeasured, gate-pending) /
16513: 53 (the last untouched class in the window).

## 6. Publication

Kit `research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/`
(README + MANIFEST-sha256 + output/results-class14103-rows598-650.csv
+ output/raw-passA.txt (61 lines: 53 resolving A passes + 8
INDET 15M A passes) + output/raw-passB.txt (53 B passes) +
output/raw-indet-15m.txt (8) + output/calibration-k18.txt (2) +
scen/queue14103.csv + scripts/driver14103.sh). The queue input
facts CSV is not duplicated here; it is the published
115th-recovery-kit file, byte-verified by sha256 before use.
Every file sha256-pinned in MANIFEST-sha256; fetch-back verified
after push.

## 7. Lessons

1. The 93rd-host driver quirk reproduced as expected on resumed
   rows (610, 616, 622, 634, 639, 650): the PAIR_MATCH log line
   carries an empty exp= field when the A pass ran in a previous
   batch. Data unaffected; the raws and the results CSV carry the
   true node counts.
2. A mid-run remote-execution failure can reset the entire
   sandbox and destroy local raws. Recovery was possible only
   because every input was pinned (third_impl.js, facts CSV) and
   the protocol is deterministic: rebuild from pins, re-measure.
   The re-measurement of 598..605 reproduced the lost instance's
   logged values node-exactly.

## 8. Next candidates

(a) A measurement host with the zig gate should confirm the 53
rows (608 will need a 30M gate budget) and adopt them into the
chain. (b) The duplicate key `1189231845321998368:0` closes
worklist rows 580 and 628 with a single gate run (now
triple-confirmed by third impl). (c) The last untouched class in
the window is 16513 (rows 651..703, 53 rows).

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending
scratch; WIN-row adjudication belongs to the chain owner;
nodes/wall_s are bookkeeping.
