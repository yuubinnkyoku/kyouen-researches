# Erratum (2100Z census session, 2026-12-09): stage-3/4 measured_keys_after over-count the cross-pair second sides

This erratum corrects two cells of this kit's
`output/queue-drain-expectations.csv` (the pre-registered drain-stage
predictions). The original file is left untouched;
`output/queue-drain-expectations.corrected.csv` carries the fix. All
other columns of the two rows (rows, measured_rows, raw_gate_after,
raw_third_after, ledger_only_after, row/key_secured_after,
closed_groups_after, notes) are unaffected and were re-confirmed by the
2100Z post-9001 census.

## The error

| stage | class | cell | published | corrected |
|---|---|---|---|---|
| 3 | 11426 | new_measured_keys | 55 | **54** |
| 3 | 11426 | measured_keys_after | 2830 | **2829** |
| 4 | 11779 | new_measured_keys | 55 | **53** |
| 4 | 11779 | measured_keys_after | 2885 | **2882** |

## Cause

The keys-column arithmetic subtracted only each class's 4 backward-dup
rows (keys already measured pre-drain). It missed that the three
cross-pair SECOND sides add no new key either, because their keys were
already measured in an earlier drain stage:

- r7788 (11426) has the same key as r7721 (9001, measured in stage 2):
  5836665254511116288:131072
- r7904 (11779) has the same key as r7679 (9001, stage 2):
  1152921779484819456:544
- r7931 (11779) has the same key as r7822 (11426, stage 3):
  1224979236083728384:131073

The notes column and `closed_groups_after` of the same rows DO account
for all three cross-pairs (stage 3 "+4 backward-dup groups close;
cross-pair B closes (r7788 second side)", stage 4 "+4 backward-dup
groups close; cross-pairs A (r7904) and C (r7931) close as second
sides"), so the published CSV contradicts itself between columns. The
1810Z session knew about the cross-pairs (they are in the notes) but the
keys-column subtraction was never updated for them.

## Machine-checkable derivation

From the pinned worklist (sha256 202992f5...) alone, the partner
structure of the two classes is exactly:

- class 11426: 59 rows, 59 distinct keys, 0 intra-class dups; rows with
  a key-sharing partner outside the class are exactly
  r7783->r1682 (5535), r7785->r1779 (6040), r7786->r6389 (8583),
  r7819->r1901 (14338) [backward, pre-drain measured],
  r7788->r7721 (9001, stage 2), r7822->r7931 (11779, unmeasured at
  stage 3). New keys at stage 3 = 59 - 4 - 1 = 54.
- class 11779: 59 rows, 59 distinct keys, 0 intra-class dups; partners
  exactly r7901->r1738 (6040), r7903->r1697 (5535), r7906->r6416
  (8583), r7911->r1899 (14338) [backward], r7904->r7679 (9001, stage
  2), r7931->r7822 (11426, stage 3). New keys at stage 4 = 59 - 4 - 2
  = 53.

The 2100Z post-9001 census (kit
`research/experiments/n11-coverage-census-2100z-post9001-20261209/`)
machine-verifies the full chain: its `verify/stage34_erratum_check.py`
recomputes the measured row/key sets exactly as the pinned
class_planner_v4.py does, confirms the stage-2 row of this CSV
(measured_rows 2974, measured_keys 2775), confirms all 8 backward
partners' keys plus r7721/r7679's keys are already in the post-9001
measured key set, and simulates stages 3 and 4: +54 keys (2775 -> 2829)
and +53 keys (2829 -> 2882). Result: ERRATUM_OK=8 ERRATUM_BAD=0.

## Impact assessment

- `drain_check.py` D1-D4 (per-class planner checks) are unaffected: the
  corrected cells are global counters, not per-class planner fields.
- `drain_check.py` D5 checks only internal delta consistency
  (`measured_keys_after` delta == `new_measured_keys`), which holds in
  the corrected CSV as well (2829-2775=54, 2882-2829=53), so D5 passes
  on either version and cannot catch this class of error.
- row_secured/key_secured/closed_groups predictions are unchanged and
  remain correct.
- Practical risk if left uncorrected: the post-11426 census will output
  measured_keys 2829 and a session comparing against the published 2830
  would misread a 1-key discrepancy (2882 vs 2885 = 3 keys after
  11779) as a coverage gap or census regression. The corrected values
  are exactly what the pinned parsers will output.

## Epistemic status

No verdicts are consumed; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only. 11x11 empty board UNKNOWN.
