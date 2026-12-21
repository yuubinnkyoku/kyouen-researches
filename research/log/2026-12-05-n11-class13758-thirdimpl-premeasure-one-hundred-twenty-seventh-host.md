# 2026-12-05 n11 127th host: class-13758 frontier segment fully premeasured by third impl (53 rows 545-597: 50 LOSS + 3 WIN 574/582/585, all pairs node-identical, 580/628 duplicate double-host-confirmed); 11x11 UNKNOWN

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

The 12643-completion left the worklist frontier at row 545 (class
13758, unknown_now 53, per the published 115th-recovery-kit facts
CSV). This host premeasured the entire class-13758 segment with
the pinned third_impl.js: all 53 rows 545..597 at cap 15M with 30M
escalation on INDET, every resolved row run twice, all pairs
node-identical (fields except wallS).

- **50 LOSS(2) + 3 WIN(1)** (rows 574, 582, 585 - the first WIN
  scratches in the class-13758 lane).
- Escalations: 574 (15M INDET 15,000,001 -> 30M WIN(1) 18,493,080,
  the largest row of the segment) and 597 (15M INDET -> 30M
  LOSS(2) 15,109,428). Both 15M INDET raws retained.
- k18 calibration byte-exact with the published k18 third
  calibration (3,206,199 / ttOv 66,792 / result 2), run twice,
  pair identical.
- Row 580 = key `1189231845321998368:0` (duplicate with worklist
  row 628, class 14103): LOSS(2) 2,511,005 @15M pair
  node-identical, **node-exact cross-host convergence with the
  93rd host's published measurement** - the key is now
  double-host-confirmed by third impl; one gate run closes both
  rows.
- legal derived = legal declared 53/53; quads 95,670 throughout;
  segment third-node sum 319,968,513 (bookkeeping).
- Conditional on gate confirmation, the segment tally is
  50 LOSS / 3 WIN. No class status claim; adoption belongs to the
  chain owner.

## Environment and integrity

Audit-class host (same constraint class as the 93rd host): direct
network 403, no compilers, node v22.23.5 + python3 only, GitHub
via the connector API alone. Inputs byte-verified before use:
third_impl.js sha256 `08ea958f...` (k07-kit pin; recovered
byte-exact from the local knowledge mount, 28 identical copies),
facts CSV sha256 `3026bc71...` (115th-recovery-kit MANIFEST
match), r544-end ladder cache sha256 `21f6bf7f...` (published pin
match, local copy verified). Driver adapted from the 93rd-host
stream2.sh (deadline-checked, synchronous in-call execution,
min-rate estimate); the known stream2 exp=-logging quirk
reproduced on resumed rows and is disclosed in the kit README
(raws authoritative). check.py/build.py not run (no full repo
checkout, per convention).

## Publication

Kit `research/experiments/n11-class13758-thirdimpl-premeasure-one-hundred-twenty-seventh-host/`
(9 files: README, MANIFEST-sha256, results CSV, raw-passA (55
lines), raw-passB (53), raw-indet-15m (2), calibration-k18 (2),
queue13758.csv, driver13758.sh). The queue-input facts CSV is not
duplicated in the kit; it is the published 115th-recovery-kit
file, byte-verified by sha256 before use. Fetch-back
verified after push (all file sha256 vs MANIFEST).

## Next candidates

(a) A zig-gate measurement host should confirm the 53 rows (574
needs a 30M gate budget) and adopt them into the chain. (b) The
580/628 duplicate key needs one gate run. (c) Next untouched
classes in the window: 14103 (rows 598..650; row 628 already
premeasured via the shared key) and 16513 (rows 651..703).

Standard 11x11 empty board UNKNOWN; no verdict consumed; all rows
adoption-pending scratch; WIN-row adjudication belongs to the
chain owner; nodes/wall_s are bookkeeping.
