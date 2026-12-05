# 2026-12-05 n11 128th host: class-14103 frontier segment fully premeasured by third impl (53 rows 598-650: 42 LOSS + 11 WIN, all pairs node-identical, 580/628 duplicate triple-confirmed, sandbox-reset recovery); 11x11 UNKNOWN

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a
class status, or claims a board outcome. All rows below are
premeasure scratch pending gate confirmation; WIN-row adjudication
belongs to the chain owner (r544-end `21f6bf7f...` remains the
ladder frontier pin until adoption). Node counts are bookkeeping,
not distance or depth claims.

## What was done

Following the 127th-host premeasure of class 13758 (rows
545..597, published and fetch-back verified as commit bae70df4
earlier in this session), this host premeasured the entire
class-14103 segment with the pinned third_impl.js: all 53 rows
598..650 at cap 15M with 30M escalation on INDET, every resolved
row run twice, all pairs node-identical (fields except wallS;
independent re-verification 53/53).

- **42 LOSS(2) + 11 WIN(1)** (WIN rows 598, 599, 601, 608, 617,
  618, 622, 635, 636, 638, 649 - the first WIN scratches in the
  class-14103 lane).
- Escalations 15M INDET -> 30M on 8 rows: 606 (LOSS 17,085,569),
  608 (WIN 28,316,904, the largest row of the segment), 611 (LOSS
  20,139,304), 616 (LOSS 17,520,496), 617 (WIN 18,610,085), 618
  (WIN 16,663,175), 644 (LOSS 17,463,843), 648 (LOSS 22,209,499).
  All 8 INDET-at-15M raws retained.
- k18 calibration byte-exact with the published k18 third
  calibration (3,206,199 / ttOv 66,792 / result 2) on every run,
  pre- and post-queue.
- Row 628 = key `1189231845321998368:0` (duplicate with worklist
  row 580, class 13758): LOSS(2) 2,511,005 @15M pair
  node-identical - **the third independent third-impl measurement
  of this key** (93rd host, 127th host, this host), all
  node-exact. One gate run closes both worklist rows.
- legal derived = legal declared 53/53; quads 95,670 throughout;
  segment third-node sum 455,281,366 (bookkeeping).
- Conditional on gate confirmation, the segment tally is
  42 LOSS / 11 WIN. No class status claim; adoption belongs to
  the chain owner.

## Sandbox reset and recovery (experimental fact)

Mid-run, a remote-execution infrastructure failure reset the
entire sandbox and destroyed the first environment instance's
local raws (rows 598..605 plus a 606 15M INDET pass, all
PAIR_MATCH on that instance; its batch log survives only in the
session transcript). Recovery: every input was re-fetched from
published pins (third_impl.js sha256 `08ea958f...` from the
knowledge mount, facts CSV sha256 `3026bc71...` = 115th-recovery-
kit MANIFEST match, both sha-verified), the queue regenerated,
calibration re-run byte-exact, and the full segment re-measured
from row 598. The re-measurement reproduced the lost instance's
logged node counts exactly on rows 598..601 and 603..605 (a
cross-instance determinism observation; disclosed as anecdotal
since the lost raws cannot be re-published). Lesson: pinned inputs
plus a deterministic protocol make local raw loss recoverable at
pure compute cost.

## Environment and integrity

Audit-class host (same constraint class as the 93rd/127th hosts):
direct network 403, no compilers, node v22 + python3 only, GitHub
via the connector API alone. Driver adapted from the 127th-host
driver13758.sh (deadline-checked, synchronous in-call execution,
min-rate estimate, raws under out14103/); the known stream2
exp=-logging quirk reproduced on resumed rows (610, 616, 622,
634, 639, 650) and is disclosed in the kit README (raws and
results CSV authoritative). check.py/build.py not run (no full
repo checkout, per convention).

## Publication

Kit `research/experiments/n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/`
(9 files: README, MANIFEST-sha256, results CSV, raw-passA (61
lines), raw-passB (53), raw-indet-15m (8), calibration-k18 (2),
queue14103.csv, driver14103.sh). The queue-input facts CSV is not
duplicated in the kit; it is the published 115th-recovery-kit
file, byte-verified by sha256 before use. Fetch-back verified
after push (all file sha256 vs MANIFEST).

## Next candidates

(a) A zig-gate measurement host should confirm the 53 rows (608
needs a 30M gate budget) and adopt them into the chain. (b) The
580/628 duplicate key needs one gate run (triple-confirmed by
third impl). (c) The last untouched class in the window: 16513
(rows 651..703, 53 rows).

Standard 11x11 empty board UNKNOWN; no verdict consumed; all rows
adoption-pending scratch; WIN-row adjudication belongs to the
chain owner; nodes/wall_s are bookkeeping.
