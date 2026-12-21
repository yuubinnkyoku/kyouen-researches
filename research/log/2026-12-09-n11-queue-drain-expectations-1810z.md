# n11 queue-drain expectations + r2182 re-measure pin (1810z, 2026-12-09)

Long-lane session (continuation of the 1815Z delta-census edition,
commit c8876500). Kit:
`research/experiments/n11-queue-drain-expectations-pins-1810z-20261209/`.
This entry pre-registers, BEFORE the remaining rows are measured, the
census deltas the closeout-queue drain is expected to produce, plus the
re-measurement prediction for r2182, so any deviation at the next census
is a machine-detectable signal (parallel writes, pin failures, or census
regressions).

## r2182 re-measure pin (row excluded from the 1815Z census; raws lost)

- gate: done-marker `2 26230967 30000000` (LOSS, 26,230,967 nodes, cap
  30M; space-marker form identical to 5746's escalated rows, e.g. r5397
  `2 20536013 30000000`). Evidence: gen-2 30M-escalation pp1-3 all
  `95,0,30000000,2,26230967` node-exact (PUBLISHED, reclaim claim
  `research/log/2026-12-09-n11-lane1016-reclaim-1700z.md`, commit
  91936205); pp4 node-exact in the gen-4 driver is session-recorded only
  (raws lost with the 17:30Z sandbox death, DISCLOSED). A fresh 4/4 run
  must reproduce node-exactly; any deviation is a WIN/LOSS conflict
  signal -> halt, chain owner adjudicates.
- third: INDET @30M expected, form pin `0 30000001 30000000 indef` (all
  56 INDET third markers in the 1445Z snapshot are byte-identical to
  this canonical form). Weaker evidence (gen-4 session record, raws
  lost, DISCLOSED); form-level pin only, no node signature exists for
  INDET markers. If reproduced: 1016 would be 55/55 measured
  (row-secured) but 54/55 two-impl row-closed; r2182 becomes an
  external-battery candidate for the third side.

## Queue-drain expectations (cumulative, conditions in the kit README)

Baseline (post-1815Z census): raw gate 2,202 / raw third 2,069 /
ledger-only 674 / measured rows 2,876 / measured keys 2,681 /
row-secured 51 / key-secured 51 / closed dup groups 49 (dup groups
3,597, worklist property, unchanged).

| stage | class | new raw rows | new keys | closed after |
|---|---|---|---|---|
| 1 | 1016 (39 remaining, r2182-r2220) | +39 | +39 | 49 |
| 2 | 9001 (59 rows) | +59 | +55 | 53 (+4 backward dups) |
| 3 | 11426 (59 rows) | +59 | +55 | 58 (+4, pair B closes via r7788) |
| 4 | 11779 (59 rows) | +59 | +55 | 64 (+4, pairs A and C close via r7904/r7931) |

Final (full drain, all pinned reproductions PASS): raw gate 2,418 /
raw third 2,285 / ledger-only 674 / measured rows 3,092 / measured keys
2,885 / row-secured 55 / key-secured 55 / closed dup groups 64
(= 49+4+5+6). Conditions: (1) all 12 backward-dup + 3 cross-pair
second-side + r2182-gate node-exact reproductions PASS (any FAIL is a
WIN/LOSS conflict signal); (2) every remaining row writes both gate and
third done-markers (INDET markers count as raw rows: 56 INDET third and
24 INDET gate markers already in the 1445Z snapshot); (3) no parallel
writes for these four classes in the interim; (4) ledger-only 674 and
dup groups 3,597 unchanged.

## Machine recheck (scripts/partner_recheck.py, 34 checks BAD=0, x2 identical)

From the sha-pinned 1445Z snapshot + ledger parts alone: all 12
backward-dup partner gate+third values MATCH the ranks 3-5 pins (commit
a16cf405) exactly; zero ledger rows inside all four drained class ranges
(1016 r2166-r2220, 9001 r7663-r7721, 11426 r7781-r7839, 11779
r7899-r7957); the six cross-pair rows (r7679/r7721/r7822/r7788/r7904/
r7931) and r2182 are snapshot-absent; ranks 3-5 classes have zero
snapshot rows; 1016's snapshot rows are exactly r2166-r2175 and
r2176-r2220 are snapshot-absent.

## Addendum (~18:3xZ): r2182's INDET third does NOT block the 1016 closeout

Machine-derived from the sha-pinned 1445Z snapshot + planner
(scripts/indet_third_precedent.py, 11 checks BAD=0, x2 byte-identical):
a row can carry several done-markers across snapshot dirs (later
re-measurement supersedes earlier), so both readings were pinned. ANY
reading: 56 rows ever carried an INDET third marker, in 20 distinct
classes. FINAL reading: 37 rows' last marker is INDET, in 15 classes.
Every one of those classes is row_secured=True AND key_secured=True with
measured_rows == rows in the planner. 32 rows share r2182's exact FINAL
profile (decisive gate + INDET third); 5 are full-INDET. 19 INDET thirds
were later superseded by decisive re-measurements (escalation/battery
path -- INDET third is not necessarily terminal). Conclusion: r2182's
pinned third-INDET does not block class 1016 from completing
row-secured/key-secured, and the queue-drain expectations stand.

## Addendum 2 (~18:4xZ): drain_check.py -- machine attribution of the next census against the expectations

`scripts/drain_check.py` (fixture-validated, x2 byte-identical runs):
given the next census's fresh class-planner CSV, it attributes each of
1016/9001/11426/11779 to its drain stage per-class (robust to other
lanes' global counters), re-derives the expectations CSV stage
arithmetic (12/12), and flags overshoot/inconsistency as BAD with exit
1. Fixture evidence in verify/drain-check-*.log: baseline 1445Z planner
(OK=19 BAD=0 PARTIAL=4), COMPLETE (4/4 DRAIN_STAGE_COMPLETE, OK=23
BAD=0), CORRUPT 9001 overshoot (BAD=1, exit 1), STAGE1ONLY (OK=20
BAD=0 PARTIAL=3). Additionally confirmed from the published
verify_closeout_1016_v2.sh source: r2182's pinned profile (decisive
gate + INDET third) is reported as STATE TWO-IMPL-OPEN, not FAIL, and
the third.done marker counts toward S4's third-done=55 -- the closeout
pipeline tolerates the pinned profile end-to-end.

## Epistemic state

No verdict is consumed anywhere; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes are df-pn
bookkeeping, not distance. **11x11 empty board: UNKNOWN.** check.py/
build.py not run (no repo checkout; standing convention disclosure).
Mount unreachable (scheduled task): no claim about current driver
state; the next mount session reclaims/relaunches and machine-checks
these pins against the real raws.
