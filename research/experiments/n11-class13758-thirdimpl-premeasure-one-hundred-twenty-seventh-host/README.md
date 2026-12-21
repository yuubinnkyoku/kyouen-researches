# n11 class-13758 third-impl premeasure (127th host, 2026-12-05)

Frontier-segment premeasure of class 13758: all 53 worklist rows
545..597 measured by the pinned third_impl.js, the first measurement
pass over the segment that starts at the r544-end frontier (row 545).
Verdicts: **50 LOSS(2) + 3 WIN(1)** (rows 574, 582, 585). Every
resolved row was run twice at its resolving cap and **all 53 pairs are
node-identical** (all fields except wallS). Escalations: 574 (15M
INDET 15,000,001 -> 30M WIN(1) 18,493,080) and 597 (15M INDET
15,000,001 -> 30M LOSS(2) 15,109,428); both 15M INDET raws are
retained. Largest row: 574. Segment third-node sum: 319,968,513
(bookkeeping).

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this kit adopts a verdict, flips a
class status, or claims a board outcome. All rows below are
premeasure scratch pending gate confirmation; WIN-row adjudication
belongs to the chain owner (r544-end `21f6bf7f...` remains the
ladder frontier pin until adoption). Node counts are df-pn-free
minimax bookkeeping, not distance or depth claims.

## 0. Environment (audit-class host, third-impl channel only)

Same constraint class as the 93rd host: direct network 403, no
compilers (zig/gcc/clang), node v22.23.5 + python3 only, GitHub
through the connector API alone. The zig gate could not be built,
so this session used the one measurement channel that does not need
a compiler: the pinned third_impl.js (k07 kit, sha256
`08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`,
fetched byte-exact from the local knowledge mount and sha-verified
against the published pin). check.py/build.py not run (no full repo
checkout, per convention).

## 1. Calibration

k18 row `1152921504606848033:268435456` legal 88, run twice:
`third,k18cal,5,88,88,2,3206199,1825665,...,quads=95670,ttOverwrites=66792`
both times - byte-exact with the published k18 third calibration
(3,206,199 / 3,206,199, ttOv 66,792, result 2; pair identical
excluding wallS). Raw retained in `output/calibration-k18.txt`.

## 2. Queue and protocol

Queue = the published 115th-recovery-kit facts CSV
`worklist-facts-492-703-r544end.csv` (sha256
`3026bc71462b51c9d265865da43e1f82a00426c60870abbdf6d1907adfec9890`,
byte-verified against the kit MANIFEST before use) filtered to
serving_class 13758, in_chain_r544end = 0: exactly rows 545..597
(53 rows, class_unknown_now 53). Protocol identical to the 93rd
host: third_impl.js at cap 15M, escalate to 30M on INDET, every
resolved row run twice at the resolving cap, pair comparison on
fields 1-8,10- (wallS excluded). Driver `scripts/driver13758.sh`
(adapted from the 93rd-host stream2.sh; deadline-checked before
every node run, conservative min-rate estimate, synchronous
in-call execution only). quads 95,670 throughout; legal derived =
legal declared on every row (53/53, worklist advisory matched).

## 3. Results (all class 13758, third-impl only, gate confirmation pending)

Full table in `output/results-class13758-rows545-597.csv`. WIN rows:

- **574** = s5 `1188950507784241184:0` legal 84: 15M INDET
  15,000,001 -> **30M WIN(1) 18,493,080** clean, ttOv 14,298,776.
  Pair node-identical. Largest row of the segment.
- **582** = s5 `1188950370345287712:2` legal 78: **15M WIN(1)
  7,907,274** clean, ttOv 3,713,297. Pair node-identical.
- **585** = s5 `1152922604118474784:70368744177666` legal 82:
  **15M WIN(1) 3,628,170** clean, ttOv 160,768. Pair
  node-identical.

These are the first WIN scratches in the class-13758 lane. They are
third-impl-only scratch: gate confirmation is pending and
adjudication belongs to the chain owner. Escalation disclosure:
only 574 and 597 were INDET at 15M; both 15M INDET raws are
retained in `output/raw-indet-15m.txt`.

## 4. Cross-host convergence on the 580/628 duplicate key

Row 580 = key `1189231845321998368:0` (legal 82) is the
within-window duplicate flagged by the 91st host: worklist row 580
(class 13758) and row 628 (class 14103) share the exact key.
Measured here: **LOSS(2) 2,511,005 @15M, pair node-identical** -
node-exact cross-host convergence with the 93rd host's published
measurement of the same key (2,511,005, LOSS(2)), now confirmed by a
second host. A single future gate run of this key closes both rows.

## 5. Segment coverage after this premeasure (conditional, no status claim)

All 53 worklist rows of class 13758 (545..597) now have a
measurement on record. Conditional on gate confirmation of the 53
rows, the segment tally is **50 LOSS / 3 WIN**. This is a
measurement-order artifact, not a class claim; the class status
stays UNKNOWN and adoption belongs to the chain owner. Remaining
worklist census after r544-end: 13758: 53 (now premeasured,
gate-pending) / 14103: 53 (row 628 shares the measured 580 key) /
16513: 53.

## 6. Publication

Kit `research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/`
(README + MANIFEST-sha256 + output/results-class13758-rows545-597.csv
+ output/raw-passA.txt (55 lines: 53 resolving A passes + 2 INDET
15M A passes) + output/raw-passB.txt (53 B passes) +
output/raw-indet-15m.txt + output/calibration-k18.txt +
scen/queue13758.csv + scripts/driver13758.sh). The queue input facts
CSV is not duplicated here; it is the published 115th-recovery-kit
file, byte-verified by sha256 before use. Every file sha256-pinned
in MANIFEST-sha256; fetch-back verified after push.

## 7. Lessons

1. The 93rd-host driver quirk reproduced as expected: when a row's
   A pass was completed in a previous batch and only the B pass ran
   in the current batch, the PAIR_MATCH log line carries an empty
   exp= field (the EXP variable is only set inside the A-run
   branch). Data unaffected; the raws are authoritative.
2. The pinned third_impl.js was recoverable byte-exact from the
   local knowledge mount (28 identical copies, all sha
   `08ea958f...`), avoiding any hand-transcription of the
   implementation on a network-blocked host.

## 8. Next candidates

(a) A measurement host with the zig gate should confirm the 53
rows (expected gate nodes ~0.85x third on the k18/88th ratios; 574
will need a 30M gate budget) and adopt them into the chain.
(b) The duplicate key `1189231845321998368:0` closes worklist rows
580 and 628 with a single gate run (now double-host-confirmed by
third impl). (c) The next untouched class in the window is 14103
(rows 598..650, 53 rows, one shared key premeasured) and then
16513 (rows 651..703).

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending
scratch; WIN-row adjudication belongs to the chain owner;
nodes/wall_s are bookkeeping.
