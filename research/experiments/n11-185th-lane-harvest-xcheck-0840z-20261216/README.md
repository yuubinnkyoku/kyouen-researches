# n11 185th class-14102 lane: HARVEST-kit third-party xcheck (0840z long-lane session, 2026-12-16)

Independent third-party cross-check of the 0910z session's harvest kit
`research/experiments/n11-185th-lane-harvest-0910z-20261216/`
(25 files, published 09:24-09:25Z). Performed by a different session (0840z)
from a different vantage: every script family was re-run from scratch on an
independent stage of the lane, and every derived artifact was compared
byte-for-byte against the kit's published versions.

Kit: `research/experiments/n11-185th-lane-harvest-xcheck-0840z-20261216/`
(scripts 4 + output 14 + evidence 4 + README + MANIFEST-sha256).

## Results summary (all PASS)

| leg | what was checked | result |
|-----|------------------|--------|
| X0 | 15 fetched kit files sha256 vs kit MANIFEST | 15/15 MATCH, 0 BAD |
| X1 | 4 script families re-run 3x on an independent stage | all byte-identical to kit logs, all exit 0 |
| X2 | raw transcripts re-derived from lane raws | 3/3 sha256 MATCH (1,104 / 128 / 9 lines) |
| X3 | claim-before-measure ordering (af0d248f) | PASS (09:13:52Z claim < 09:24Z publication) |
| X5 | walk-index equivalence + x5 re-run | PASS (sha256-equal walk index; X5HARVEST_OK 36/0) |

## X0 — kit file verification

All 15 small files of the harvest kit were fetched from origin/main (git blob
SHAs recorded in `evidence/kit-blob-shas.txt`), saved, sha256-hashed and
compared against the kit's own `MANIFEST-sha256`: 15/15 match. The 3 raw
transcripts and the 336,767-byte walk index were not fetched; they are covered
by X2 (independent re-derivation, sha256 match) and X5 (byte-identical local
copy) respectively. The kit's run2/run3 logs are pinned by its MANIFEST to the
same sha256 as run1; this session's own 3x runs reproduce run1's sha256 for
every script family.

## X1 — independent stage, script re-runs

A fresh copy of the mount lane (`_n11-185th-class14102-lane`, input/ + output/,
863 files) was staged at `/tmp/h14102`; the mount itself was never touched
(read-only). The two stage scripts were re-published here with a one-line
`LANE` path diff each (`evidence/stage-provenance.txt` shows the diff touches
only that line); `check_r3338_pin.sh` and `x5_harvest_closeout.py` read the
mount directly and ran byte-unmodified. Three runs per family, all
byte-identical within family and equal to the kit's published run1 logs:

- **assemble**: stdout sha256 `f560d9f9...` == kit log; re-derived
  `results-gate-14102.csv` (`abbe78df...`) and `verify-report-14102.txt`
  (`68bcaf27...`) byte-identical to the kit's published artifacts and to the
  driver's own final assemble on the mount. rows_total=56 measured=56
  pending=0, win=14 loss=40 indef=2 (r3310, r3326), two_impl 52/52 agree,
  **BAD=0**.
- **pincheck**: `PIN_CHECK PASS=7 BAD=0` (r3338 backward pin vs the 143rd
  reference row 634: gate node-exact `2 7230832 15000000`, 4/4 node-exact,
  third pair node-identical result=2 @8,342,021, two-impl agree).
- **consolidate**: stdout `ea421346...` == kit log.
- **x5harvest**: `X5HARVEST_OK checks=36 BAD=0`, stdout `84b95ef9...` == kit log.

## X2 — raw transcript re-derivation

`raw-gate-passes.txt` (1,104 lines), `raw-third.txt` (128), `raw-k18cal.txt`
(9) re-derived on the stage by the path-diffed consolidate script; all three
sha256 match the kit MANIFEST exactly (`a0d7ae53...`, `04123ddd...`,
`8ae5daf9...`). Not re-published here (identical bytes; see the harvest kit).

## X3 — claim ordering

`evidence/claim-timing.txt`: lane completion 09:09:52Z < harvest claim af0d248f
09:13:52Z < kit publication 09:24Z. Claim-before-measure holds.

## X5 — walk-index equivalence and open-set corroboration

The kit's `walk-index-0913z.txt` is byte-identical (sha256 `eac37001...`) to
this session's own independently taken walk
(`n11-185th-lane-x5harvest-addendum-0840z-20261216/evidence/walk-index-harvest.txt`),
so running their x5 script against it is equivalent to a run against theirs.
Their 36-check closeout and this session's own 28-check addendum (different
code, same walk) agree line-by-line on every shared fact:

- pre-harvest open set {r634 group far r3338, r2026 group far r30015}:
  **fully discharged**;
- post-harvest forward-side open set: exactly **1 item** (r26286 vs partner
  r3293, class 12301, same-cap 15M qualifying, 0 exclusions);
- 8 cross-cap partners + 11 cross-cap far rows all marked.

The r26286 obligation is already claimed and kit-published by the 0910z
session (`n11-r26286-duppin-side-0910z-20261216`, claim f1d02e9e 09:27:51Z);
this kit does not touch it.

## Epistemic status

- **11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed; all 56
  rows adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
  result=1/2 are per-row df-pn gate results, NOT board verdicts.
- r3294/r3333 gate-decisive/third-INDEF escalation (40M, b41 precedent) and
  r3310/r3326 complete-INDEF remain chain-owner calls, NOT adjudicated here.
- check.py/build.py not run (no repo checkout; n11-lane convention). PC
  unreachable (scheduled task); mount used read-only; the lane was never
  touched by this session.
