# n11 coverage census DELTA 5746+1016: measured keys 2,645 -> 2,681, row-secured classes 50 -> 51 (5746 58/58), closed dup groups 49 unchanged (6 anchor obligations close verdict-level, 6/6 MATCH)

Delta census edition over the 1445Z census baseline (kit
`n11-coverage-census-1445z-50-row-secured-20261209`, commit d2d2b3b0):
this kit recomputes the coverage effect of (a) class 5746's full lane
closeout (LANE5746_DONE 15:42:28Z, kit 575aa542: 58/58 two-impl, 14
WIN(1) / 44 LOSS(2) / 0 INDET) and (b) class 1016's gen-2 real-midlane
state (kit 8b63bc15: 16/55 rows closed, all LOSS(2), CLOSEOUT1016V2
OK=167 BAD=0, PREVERIFY OK=66 BAD=0).

**Why a delta and not a fresh gather**: this session is a scheduled
task with no host access; the knowledge mount is unreachable, so no
fresh raw-done snapshot could be gathered. Instead, every post-state
marker value is taken from byte-exact published verifier outputs
(5746 results CSV / preverify / assemble report / lane log; 1016
real-midlane preverify + v2 verifier run), each input sha256-pinned
and git-blob-verified against its publishing kit (16/16 OK, see
Provenance). The baseline is reproduced from the 1445Z snapshot parts
alone (S1: 59 sections, 2,195/2,047 headers, 2,163/2,028 raw rows,
1,259 ledger rows, |raw AND ledger| 582, ledger-only 677, union 2,840
-- all machine-rederived, not copied). This is the ninth census
lineage edition (1140Z/1530Z/1730Z/2100Z/2345Z/0545Z/0800Z/1130Z/1445Z
+ this delta).

## Results (output/delta-summary.csv; verify/run1.log PASS 104 / BAD 0)

- raw gate rows 2,163 -> **2,202** (+33 = r5415-r5447; +6 = r2176-r2181)
- raw third rows 2,028 -> **2,069** (+34 = r5414-r5447; +7 = r2175-r2181)
- ledger-only rows 677 -> **674** (r5442/r5443/r5445, ledger anchors
  of class 5746, became lane-measured and leave the ledger-only set)
- measured rows (union) 2,840 -> **2,876** (+36)
- measured keys 2,645 -> **2,681** (+36: 5746's 30 baseline-remaining
  keys + 1016's 6 newly measured keys; none was measured elsewhere --
  5746's key set intersects the ledger key set in exactly the 6 anchor
  keys, and the 1016 13-pair map has no pair on r2176-r2181)
- **row-secured classes 50 -> 51: class 5746 is 58/58 rows measured**
  (first fully closed closeout-queue head). key-secured 50 -> 51;
  key-secured-but-not-row-secured stays 0.
- **closed dup groups 49 -> 49 (UNCHANGED), and this corrects the
  previous session's interim prediction of "+3 closed groups"**: the
  six 5746 anchor pairs (r5390=r140, r5391=r178, r5412=r360,
  r5442=r487, r5443=r491, r5445=r384) all have their partner rows
  ledger-measured but NOT raw in any snapshot dir (machine-checked),
  so the marker-census closure rule (>=2 raw gate members) is not met
  for any of them. What DID close is the verdict-level obligation: all
  six pairs agree on key and verdict (LOSS/WIN as pinned), 6/6 MATCH,
  machine-checked against the ledger CSV here and by the 5746
  preverify S8. Likewise the interim "row-secured 50 -> 52" was wrong;
  the correct post-state is 51 (5746 only; 1016 is 16/55).
- same-row gate true conflicts: 0 (re-scanned on the post-state record
  set). WIN/LOSS conflicts in anchor pairs: 0.
- dup groups 3,597 unchanged (a pinned-worklist property; the worklist
  is not republished per kit convention, so group counts are asserted
  as published constants with the invariance argument machine-checked:
  the only new raw rows are 5746/1016 segment rows whose dup partners
  are the 6 ledger anchors (absent from raw) and unmeasured 1016
  13-pair partners (none in r2176-r2181)).
- **closeout queue: 5746 leaves entirely (row-secured); new head is
  class 1016 with 39 remaining keys (16/55 rows measured)**, then 9001
  / 11426 / 11779 at 55 each (output/closeout-queue-delta.csv).

## Exclusions (disclosed, not counted anywhere above)

- **r2182** (class 1016, row 17/55): gen-2 driver died mid-r2182 30M
  escalation (~16:01Z); its evidence (15M 4/4 INDET; 30M pp1-3
  node-exact LOSS(2) @26,230,967; pp4 absent) died with the raws.
  Needs re-measurement by the next driver generation; the v2 verifier
  records it PENDING.
- **class 9001 k18cal + r7665 partial raws**: also lost with a dead
  driver; class 9001 remains 0/59 rows measured in this census.

## Driver deaths and reclaim (operational record)

The 1016 gen-3 driver (relaunched 16:56:03Z after reclaim claim
91936205) and the 5746-followup 1016 gen-5 staging died with the
17:30Z sandbox replacement; their raws are gone. Next mount-capable
session should: (1) check the live lane dirs for any surviving
post-16:56Z markers, (2) reclaim class 1016 (queue head, 39 remaining
keys) per the standing reclaim protocol, (3) re-measure r2182 from
scratch (15M gate, escalate per protocol). Nothing in this delta
depends on those lost raws.

## Provenance (every input git-blob-verified against its publishing kit)

- raw-done-snapshot.txt.part1of5..part5of5: 1445Z census kit inputs
  (blobs 875ef8df / b14a71c4 / ad181eea / 6f245dda / 738a1d00)
- ledger-measured-rows.csv.part1of2/2of2: 20261207 ledger kit
  (ea63724c / 66c33e2c)
- results-gate-5746.csv (5eb8a5d3), preverify-5746-output.txt
  (b9e22dbc), assemble-verify-report-5746.txt (da4a5382),
  lane5746-closeout-log.txt (42efbbcb): 5746 closeout kit 575aa542
- real-midlane-16of55-preverify-run1.txt (70a9512e),
  real-midlane-16of55-v2-run1.txt (261c9be5): 1016 closeout-edition
  kit 8b63bc15
- baseline-class-planner.csv (ab8ee834), baseline-closeout-queue.csv
  (dfbb1ba9), baseline-key-secured-gain.txt (15bfc431): 1445Z census
  kit outputs

The parser scan in scripts/delta_census.py is logic-equivalent to the
pinned v4 census parser (dupkey_ledger_v4.py, kit
n11-census-parser-v4-csv-markers-20261208); its worklist filter is a
no-op here because every marker row in every published snapshot is a
worklist row (the unfiltered counts equal the published filtered
counts exactly: 2,163/2,028).

## Reproduction

```
# assemble input/ from the 16 pinned files (paths + git blob SHAs in
# Provenance above; sha256s asserted by the script at S0):
#   raw-done-snapshot.txt.part1of5..part5of5  <- 1445Z census kit input/
#   ledger-measured-rows.csv.part1of2/2of2   <- 20261207 ledger kit input/
#   results-gate-5746.csv, preverify-5746-output.txt,
#   assemble-verify-report-5746.txt,
#   lane5746-closeout-log.txt                <- 5746 closeout kit output/
#   real-midlane-16of55-preverify-run1.txt,
#   real-midlane-16of55-v2-run1.txt          <- 1016 kit output/
#   baseline-class-planner.csv,
#   baseline-closeout-queue.csv,
#   baseline-key-secured-gain.txt            <- 1445Z census kit output/
#   (preverify-5746-output.txt is that kit's preverify-output.txt,
#    byte-identical; renamed for clarity)
python3 scripts/delta_census.py   # reads input/, writes output/
                                   # exit 0 iff BAD=0
```

Per kit convention (as the 1445Z census kit, whose input/ carries only
its fresh snapshot), already-published inputs are pinned by sha256 and
git blob SHA rather than duplicated here; every one is byte-identical
to its publishing kit (16/16 blob-verified this session).

Deterministic; two runs byte-identical (verify/run1.log, run2.log,
determinism-check.txt). SUMMARY DELTA_CENSUS_OK=104 BAD=0.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class UNKNOWN at all
times. No verdict is consumed; every row remains adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner. nodes
figures are df-pn bookkeeping, not win/loss distance. check.py /
build.py not run (no repo checkout on this host; standing disclosure).
User's computer unreachable (scheduled task run).
