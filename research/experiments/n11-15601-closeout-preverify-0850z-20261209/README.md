# n11 15601 closeout preverify: 172 OK / 0 BAD, 56/56 gate rows re-derived from primary raws, 53/53 resolved-third rows two-impl, 3 full-INDET rows all closed by published indef-100M battery kits

Read-only closeout preverify of the 15601 lane (219th lane, mount
_n11-219th-class15601-lane/output/), run AFTER the lane queue
completed (LANE15601_DONE 08:47:16Z Dec-9, 56/56 rows r2780-r2835).
Adapted from preverify_14171.py (14171 closeout preverify, 171 OK)
via preverify_14161.py. Nothing is written to the lane dir; the
script writes only its own snapshot and hash manifest.

## Checks (exit 0 iff PREVERIFY_BAD == 0)

- S1 snapshot: sorted (name, size) listing of the lane output dir.
- S2 worklist: pinned probe-worklist sha (202992f5...); class-15601
  rows = 56; all done rows are pinned worklist rows; whole-worklist
  dupkey partner scan (recorded).
- S3 gate rows: every .done verdict re-derived from its 4/4 pp
  replays at the done cap (result+nodes node-exact, key/legal vs
  worklist); the 3 INDET gates (r2795, r2802, r2809) verified as 4/4
  runlimit at BOTH the 15M escalation cap and the 30M done cap,
  marker indef.
- S4 third rows: every .third.done re-derived from A/B raws (pair
  node-identity on fields 1-8,10-, wall excluded); the 3 INDET
  thirds verified as A-side runlimit:cap at every A cap.
- S5 two-impl: third verdict == gate verdict on every resolved-third
  row (53/53); the 3 full-INDET rows (gate AND third runlimit @30M
  in-lane) honestly recorded as two-impl-open within the lane, each
  closed by a published indef-100M battery kit (r2795 53ea773e,
  r2802 ebe388c3-lineage, r2809 f4917a65 + third-party c59e81e6).
- S6 sha256 of every file read (461 files; output/hashes-manifest.txt).
- S7 lane log: 73 START lines for worklist rows, all key/legal agree
  with the worklist.

## Results

- gate 56 rows = 19 WIN(1) / 34 LOSS(2) / 3 INDET; third 56 rows =
  19 WIN(1) / 34 LOSS(2) / 3 INDET (same 3 rows: r2795, r2802,
  r2809 - full-INDET rows).
- two-impl agreement 53/53 resolved-third rows, 0 conflicts.
- 0 pending rows: class-15601 worklist 56 rows, 56 gate-done.
- With the 3 external indef-100M battery closures, all 56 rows of
  the 15601 lane have two-impl closure evidence from primary raws.

## Lane history (disclosed)

The lane was reclaimed by the closing session (claim 109e3e17,
relaunch 07:45Z) after the owner env-death ~07:01Z; a second
relaunch 08:31:08Z followed the closing session's own env reset
(both resume-safe, no data loss; the second reset killed the driver
mid-r2831/r1440, the guards re-ran the partial passes). The queue
completed under the 08:31:08Z generation: LANE15601_DONE 08:47:16Z,
final rows r2834 LOSS(2) @7,268,155 + third @8,357,488 @15M and
r2835 WIN(1) @4,437,479 + third @5,175,487 @15M.

## Determinism

Two full runs byte-identical (output/preverify-output.txt,
output/preverify-output-run2.txt; snapshot.txt and
hashes-manifest.txt also identical across runs - the lane dir is
static, driver exited at DONE).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN at
all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. nodes figures are df-pn bookkeeping, not win/loss distance.
check.py / build.py not run (no repo checkout on this host; standing
disclosure). User's computer unreachable (scheduled task run).
