# n11 14171 closeout preverify: 171 OK / 0 BAD, 56/56 gate rows re-derived from primary raws, 52/52 resolved-third rows two-impl, 4 third-INDET rows all closed by published external battery kits

Read-only closeout preverify of the 14171 lane (218th lane, mount
_n11-218th-class14171-lane/output/), run AFTER the lane queue
completed (LANE14171_DONE 07:49:27Z Dec-9, 56/56 rows). Adapted from
preverify_14161.py (14161 closeout preverify, 180 OK). Nothing is
written to the lane dir; the script writes only its own snapshot and
hash manifest.

## Checks (exit 0 iff PREVERIFY_BAD == 0)

- S1 snapshot: sorted (name, size) listing of the lane output dir
  (112 files: 56 gate .done + 56 third .done markers + raws).
- S2 worklist: pinned probe-worklist sha (202992f5...); class-14171
  rows = 56; all done rows are pinned worklist rows; whole-worklist
  dupkey partner scan (recorded).
- S3 gate rows: every .done verdict re-derived from its 4/4 pp
  replays at the done cap (result+nodes node-exact, key/legal vs
  worklist); the 1 INDET gate (r2770) verified as 4/4 runlimit at
  BOTH the 15M escalation cap and the 30M done cap, marker indef.
- S4 third rows: every .third.done re-derived from A/B raws (pair
  node-identity on fields 1-8,10-, wall excluded); the 4 INDET
  thirds verified as A-side runlimit:cap at every A cap.
- S5 two-impl: third verdict == gate verdict on every resolved-third
  row (52/52); the 4 third-INDET rows honestly recorded as
  two-impl-open within the lane, each closed by a published external
  battery kit (r2746 61be95ec, r2770 302e4d70, r2773 250th kit,
  r2774 51fd8f71).
- S6 sha256 of every file read (453 files; output/hashes-manifest.txt).
- S7 lane log: 62 START lines for worklist rows, all key/legal agree
  with the worklist.

## Results

- gate 56 rows = 13 WIN(1) / 42 LOSS(2) / 1 INDET (r2770, closed
  externally @100M); third 56 rows = 12 WIN(1) / 40 LOSS(2) / 4 INDET
  (r2746, r2770, r2773, r2774 - all closed externally).
- two-impl agreement 52/52 resolved-third rows, 0 conflicts.
- 0 pending rows: class-14171 worklist 56 rows, 56 gate-done.
- With the 4 external battery closures, all 56 rows of the 14171
  lane have two-impl closure evidence from primary raws.

## Lane history (disclosed)

The lane queue completed 07:49:27Z Dec-9 (single DONE line). The
final row r2779 spans two driver generations: gate LOSS(2) closed by
the 06:00Z owner generation 07:01:49Z, third pair closed by the
post-reclaim generation (claim 109e3e17, relaunch 07:45Z) 07:49:26Z.
The preverify script's pre-correction draft header erroneously said
the queue finished at 06:12:49Z; corrected by the closing session
before any run (the lane log contains no 06:12 event).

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
