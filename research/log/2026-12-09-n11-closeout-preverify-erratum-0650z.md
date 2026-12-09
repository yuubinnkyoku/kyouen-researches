# n11 closeout preverify erratum (06:50Z): 14161 r5778 + 34197 four INDEF rows were already resolved by published batteries

Session: 2026-12-09 ~06:35Z long-term-lane session (publisher of the
14161/34197 closeout preverify kits b1535833 / 6da67675 at 06:28Z).

## What was wrong

Both closeout preverify kits verified the LANE-side 30M protocol state
correctly, but their INDEF-row prose implied the rows were unresolved:

- 14161 kit: "The 60M third battery is preregistered (e34920cf); its
  launch/adjudication belongs to the chain owner. Two-impl closure for
  this row remains OPEN." - stale: the 247th host kit had closed r5778
  two-impl WIN(1) (third A/B node-identical WIN(1) @34,961,532 @60M
  clean + gate WIN(1) @29,379,147 @30M) at 02:15Z, replicated by the
  247th-kit reparse at 0420Z.
- 34197 kit: "High-cap batteries for these rows are chain-owner
  decisions" over 4 INDEF rows - all four already resolved: r3005
  two-impl LOSS(2) @100M (232nd kit), r3006 two-impl WIN(1) @60M
  (233rd kit), r3024 two-impl WIN(1) @100M (249th kit), r3029 two-impl
  WIN(1) @60M (248th kit).

## Fix

Erratum sections appended to both kit READMEs (this commit). The
preverify numbers (180/0 and 171/0, 2-run byte-identical) are
unchanged; the manifests hash only consumed lane files, so no manifest
rehash was needed.

## Corrected closeout state (bookkeeping, not verdicts)

- class 14161: 58/58 rows two-impl decisive (57 lane-protocol + r5778
  via 60M battery). Two-impl OPEN set EMPTY.
- class 34197: 56/56 rows two-impl decisive (52 lane-protocol + 4 via
  external batteries). Two-impl OPEN set EMPTY.

Both classes are row-secured candidates for the next census edition;
census adjudication belongs to the census lane.

## Process lesson (recorded for future kits)

The acc00d42 lesson ("re-check main for existing resolution before
publishing a resolution claim") applies not only to battery preregs
but also to any kit statement that a row/set is OPEN: before writing
"remains OPEN" or "no resolution exists", search main for the row id
and for battery kits. The closeout preverify scripts verify lane
protocol state only; the prose must not silently downgrade
already-published external resolutions.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (14161, 34197
included) UNKNOWN at all times. No verdict consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes/wall_s are df-pn bookkeeping. check.py / build.py not run (no
repo checkout; customary disclosure). User's computer unreachable
(scheduled task run).
