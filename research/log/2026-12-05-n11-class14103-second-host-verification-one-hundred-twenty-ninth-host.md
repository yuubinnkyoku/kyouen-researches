# 2026-12-05 n11 129th host: class-14103 segment upgraded to two-host node-exact status (independent full re-measurement of all 53 rows 598-650 converges wallS-excluded-field-identical with the parallel 128th host on every raw line; results CSV byte-identical, 11 WIN + 42 LOSS unchanged, 51/51 premeasure agreement, 580/628 key now four-host-confirmed); 11x11 UNKNOWN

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

This host planned the class-14103 segment premeasure (rows
598..650) following the 127th host's class-13758 completion. The
full segment was measured independently: all 53 rows at cap 15M
with 30M escalation on INDET, every resolved row run twice, all
pairs node-identical. Before pushing, the latest-main re-fetch
revealed that a parallel run of the same hourly task had already
published the identical segment premeasure as the 128th host
(commit `a4303bed`, kit
`n11-class14103-thirdimpl-premeasure-one-hundred-twenty-eighth-host/`).
Per the 94th/101st renumbering precedent this session renumbered
to the 129th host and published its completed measurement as a
**second-host verification** of the 128th kit.

## Results

- **Full two-host replication**: all 124 raw lines of this host
  (61 passA including 8 INDET-at-15M + 53 passB) are
  field-identical with the 128th host's published raws, wallS
  excluded: 0 diffs. The results CSV is byte-identical (sha256
  `0e45559b...` in both kits), as is the queue (`b880a261...`).
  The 128th raws were fetched via the connector API and
  sha256-verified against the 128th MANIFEST before comparison
  (6/6 exact); sha-verified reference copies are published in the
  kit (`reference/128th-kit/`) so the crosscheck is re-runnable
  offline (`scripts/verify-vs-128th.py`, output
  `output/crosscheck-vs-128th.txt`, FAILURES: 0).
- **Verdicts (unchanged, now two-host-confirmed): 11 WIN(1) +
  42 LOSS(2)** - the WIN set is exactly the 11 WIN candidates of
  the 102nd-host input-kit premeasure notes (598, 599, 601, 608,
  617, 618, 622, 635, 636, 638, 649).
- **51/51 exact agreement with the published premeasure notes**
  (verdict + nodes on every premeasured row), independently
  reproduced. Fresh rows measured for the first time: 648 = 15M
  INDET 15,000,001 -> 30M LOSS(2) 22,209,499; 650 = 15M LOSS(2)
  14,622,943.
- Escalations at 30M: 606, 608, 611, 616, 617, 618, 644, 648
  (matching the published advisories plus fresh 648). All eight
  15M INDET raws retained on both hosts. Largest row: 608 (WIN(1)
  28,316,904 @30M). Segment third-node sum: 455,281,366
  (bookkeeping).
- **Row 628 = the 580/628 duplicate key** `1189231845321998368:0`:
  LOSS(2) 2,511,005 @15M - node-exact convergence with the 93rd
  host (original measurement), the 127th host (row 580), and the
  128th host (row 628): four third-impl measurements of the same
  key across four hosts, all identical. One gate run closes both
  worklist rows 580 and 628.
- k18 calibration byte-exact with the published k18 third
  calibration (3,206,199 / ttOv 66,792 / result 2), run twice,
  pair identical. legal derived = legal declared 53/53; quads
  95,670 throughout.
- The 128th host's README discloses a mid-run sandbox reset that
  destroyed its first instance's raws. This host's clean
  single-instance run converging field-identical on every line
  independently confirms the published 128th data carries no
  residue of that reset.

## Environment and integrity

Audit-class host (same constraint class as the 93rd/127th/128th
hosts): direct network 403, no compilers, node v22.23.5 +
python3 only, GitHub via the connector API alone. Inputs verified
before use: third_impl.js sha256 `08ea958f...` (k07-kit pin; 28
identical local copies), queue built from the local
115th-recovery-kit facts CSV and cross-checked per row against the
published 102nd-host input kit manifest (53/53). Driver adapted
from the 127th-host driver13758.sh (deadline-checked, synchronous
in-call execution; the known exp=-logging quirk reproduced and is
disclosed in the kit README). check.py/build.py not run (no full
repo checkout, per convention).

## Publication

Kit `research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/`
(15 files: README, MANIFEST-sha256, results CSV, raw-passA (61),
raw-passB (53), raw-indet-15m (8), calibration-k18 (2),
crosscheck-vs-128th, queue14103.csv (53), driver14103.sh,
verify-vs-128th.py, reference/128th-kit/ 6 sha-verified reference
copies + PROVENANCE.txt). Fetch-back verified after push (all file
sha256 vs MANIFEST).

## Next candidates

(a) A zig-gate measurement host should confirm the 53 rows (608
needs a 30M gate budget) and adopt them into the chain; the same
host should pick up the 127th host's 53 class-13758 rows (574 needs
30M) and the shared 580/628 key. (b) The last untouched segment is
16513 (rows 651..703, 53 rows); its third-impl premeasure would
leave all three post-r544 segments premeasured and is the natural
next audit-class task.

Standard 11x11 empty board UNKNOWN; no verdict consumed; all rows
adoption-pending scratch; WIN-row adjudication belongs to the
chain owner; nodes/wall_s are bookkeeping.
