# n11 coverage census DELTA 5746+1016 (1815Z edition): measured keys 2,645 -> 2,681, row-secured 50 -> 51 (5746 58/58), closed dup groups 49 unchanged (6 anchor obligations close verdict-level 6/6 MATCH)

Long-lane session (scheduled task, no host access, knowledge mount
unreachable). Kit:
`research/experiments/n11-coverage-census-delta-5746-1016-1815z-20261209/`.

## What was done

Delta census over the 1445Z baseline (d2d2b3b0): the coverage effect of
class 5746's full closeout (LANE5746_DONE 15:42:28Z, 575aa542) and class
1016's gen-2 real-midlane state (8b63bc15) is recomputed from published
evidence only -- no fresh gather was possible (mount unreachable), so
every post-state marker value comes from byte-exact published verifier
outputs, each git-blob-verified against its publishing kit (16/16 OK).
The baseline is re-derived from the 1445Z snapshot parts alone, not
copied: 59 sections, 2,195/2,047 headers, 2,163/2,028 raw rows, 1,259
ledger rows, |raw AND ledger| 582, ledger-only 677, union 2,840 all
machine-reproduced. The v4 parser's worklist filter is a no-op on
published snapshots (unfiltered scan equals the published filtered
counts exactly), so the delta is computable without the mount-only
worklist.

## Results (104 checks PASS / 0 BAD, x2 byte-identical)

- raw gate rows 2,163 -> 2,202 (+33 5746 r5415-r5447, +6 1016
  r2176-r2181); raw third rows 2,028 -> 2,069 (+34/+7)
- ledger-only 677 -> 674 (r5442/r5443/r5445 anchors became raw);
  measured rows 2,840 -> 2,876; measured keys 2,645 -> 2,681 (+30+6,
  none previously measured elsewhere: 5746 keys AND ledger keys =
  exactly the 6 anchor keys; 1016's 13-pair map has no pair on
  r2176-r2181)
- **row-secured classes 50 -> 51: 5746 is 58/58** (first fully closed
  closeout-queue head); key-secured 50 -> 51; gap 0
- **closed dup groups 49 -> 49 UNCHANGED -- corrects the previous
  session's interim "+3 closed / 52 row-secured" prediction**: all 6
  anchor partner rows (r140/r178/r360/r487/r491/r384) are
  ledger-measured but never raw (machine-checked), so the marker rule
  (>=2 raw gate members) is not met; what closed is the verdict-level
  obligation, 6/6 key+verdict MATCH vs the ledger CSV
- same-row conflicts 0 (post-state re-scan); dup groups 3,597
  (worklist property, unchanged)
- **closeout queue: 5746 left; new head 1016 with 39 remaining keys
  (16/55)**, then 9001/11426/11779 at 55

## Disclosures

- r2182 (1016 row 17) and 9001's k18cal+r7665 raws died with the
  gen-2/17:30Z sandbox replacement; excluded everywhere, need
  re-measurement. Next mount session: check live lane dirs, reclaim
  1016 per protocol, re-measure r2182 from scratch.
- 11x11 empty board UNKNOWN; no verdict consumed; every row
  adoption-pending scratch; nodes are df-pn bookkeeping. check.py /
  build.py not run (no repo checkout). Computer unreachable
  (scheduled task).
