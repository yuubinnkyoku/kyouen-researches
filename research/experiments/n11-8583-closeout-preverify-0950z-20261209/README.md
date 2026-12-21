# n11 8583 closeout preverify: 194 OK / 0 BAD, 58/58 gate rows re-derived from primary raws, 58/58 resolved-third rows two-impl, 0 INDET, 3 dupkey pairs byte-verified against partner lanes

Read-only closeout preverify of the 8583 lane (179th lane, mount
_n11-179th-class8583-lane/output/), run AFTER the lane queue
completed (LANE8583_DONE 09:35:39Z Dec-9, 58/58 rows). Adapted from
preverify_14171.py (14171 closeout preverify, b9e44c92, 171 OK),
plus the S8 dup-partner machine check. Nothing is written to the
lane dir; the script writes only its own snapshot and hash manifest.

## Checks (exit 0 iff PREVERIFY_BAD == 0)

- S1 snapshot: sorted (name, size) listing of the lane output dir
  (716 files: 58 gate .done + 58 third .done markers + raws);
  58/58 gate and third rows present, done set == the full
  class-8583 worklist row set.
- S2 worklist: pinned probe-worklist sha (202992f5...); class-8583
  rows = 58; all 116 done rows are pinned worklist rows;
  whole-worklist dupkey partner scan (3597 groups recorded).
- S3 gate rows: every .done verdict re-derived from its 4/4 pp
  replays at the done cap (result+nodes node-exact, key/legal vs
  worklist). No INDET gates.
- S4 third rows: every .third.done re-derived from A/B raws (pair
  node-identity on fields 1-8,10-, wall excluded), marker
  pair-identical. No INDET thirds.
- S5 two-impl: third verdict == gate verdict on every resolved-third
  row (58/58); no third-INDET rows: every row two-impl closed
  in-lane.
- S6 sha256 of every file read (479 reads incl. S8 partner-lane
  reads; output/hashes-manifest.txt).
- S7 lane log: 64 START lines for worklist rows, all key/legal agree
  with the worklist; single LANE8583_DONE line.
- S8 dup-partner: the three dupkey rows with MEASURED partners are
  byte-compared against the partner lanes' primary .done/.third.done
  files: r6378 == r1694 (5535 lane), r6379 == r1780 (6040 lane),
  r6409 == r1898 (14338 lane) -- all three pairs byte-identical,
  zero WIN/LOSS conflicts; the dup-partner-verification.txt pin
  (09:08:00Z) is present and consistent. Three further dupkey rows
  have UNMEASURED partners (r6389==r7786 class 11426, r6407==r7693
  class 9001, r6416==r7906 class 11779): recorded as pending
  cross-lane obligations, no conflict possible yet; the remaining 52
  rows have worklist-unique keys.

## Results

- gate 58 rows = 5 WIN(1) / 53 LOSS(2) / 0 INDET; third 58 rows =
  5 WIN(1) / 53 LOSS(2) / 0 INDET.
- two-impl agreement 58/58 resolved-third rows, 0 conflicts.
- 0 pending rows: class-8583 worklist 58 rows, 58 gate-done.
- All 58 rows of the 8583 lane have two-impl closure evidence from
  primary raws, entirely in-lane (no external battery needed).

## Lane history (disclosed)

The lane queue completed 09:35:39Z Dec-9 (single DONE line). Rows
6376-6429 were closed by pre-reclaim generations (owner env-death
~08:00Z, interim closures recorded in commit 81bb3866); rows
6430-6433 were closed by the post-reclaim generation (claim
7d38da26 08:57Z; relaunch 09:29Z after the ~09:27Z execution-
environment reset; the reset also killed an in-flight r6433 gate
pass, which the resume-safe driver re-ran from scratch). The final
row r6433 closed 09:35:38Z (gate LOSS(2) @3,644,054 @15M, third
LOSS(2) @4,210,558 @15M pair-identical). An earlier draft of this
preverify run at the 56/58 mid-lane state (PREVERIFY_OK=178/BAD=0)
was lost with the session's local scratch in the ~09:27Z env reset;
this closeout edition is the re-run at 58/58 (the draft's numbers
are session-record only, superseded by this kit).

## Determinism

Two full runs byte-identical (output/preverify8583-output.txt,
output/preverify8583-output-run2.txt; snapshot.txt and
hashes-manifest.txt also identical across runs - the lane dir is
static, driver exited at DONE).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (8583
included) UNKNOWN at all times. No verdict is consumed; every row
remains adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable
(scheduled task run).
