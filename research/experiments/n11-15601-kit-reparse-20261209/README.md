# n11 15601 closeout preverify kit: second-session re-parse (2026-12-09)

Independent third-party re-parse of the 15601 closeout preverify kit (main
commit `fa105feb`, pushed 2026-12-09T08:51:57Z by the owner session;
LANE15601_DONE 08:47:16Z, 56/56 rows r2780-r2835). Executed by a different
session with a fresh implementation (`reparse_15601.py`, P1-P5) that does
not reuse preverify_15601.py logic; the pinned preverify was additionally
re-executed twice as a subprocess.

## Result

**REPARSE_OK=12 / REPARSE_BAD=0, two runs byte-identical**
(`output/reparse-output.txt`, `output/reparse-output-run2.txt`).

The 15601 lane's closeout state is confirmed end-to-end by a second
session: **56/56 rows two-impl closed from primary raws** (53 in-lane
resolved rows with 0 two-impl conflicts + 3 full-INDET rows r2795/r2802/
r2809 closed by the published indef-100M battery kits, re-derived here from
the mount battery raws). This supports the next census's expected
row-secured 45 -> 46 transition for class 15601.

## What was checked (P1-P5)

- P1 transport: all 8 kit-dir files fetched from main a second time,
  git-blob-SHA1-verified byte-exact.
- P2 pinned-preverify rerun x2: exit 0 both times, outputs byte-identical
  to each other AND to the kit's published preverify-output.txt. NEW
  machine fact: the regenerated snapshot.txt and hashes-manifest.txt are
  byte-identical to the published ones, proving the lane output dir is
  unchanged since closeout (stability check).
- P3 independent in-lane re-derivation (fresh implementation):
  - pinned probe-worklist sha 202992f5...; class-15601 rows = 56
    (r2780-r2835);
  - 53 resolved gate rows: 4/4 pp replay node-exact at the done cap,
    key/legal == worklist;
  - 3 INDET gate rows (r2795/r2802/r2809): 4/4 runlimit node-exact at BOTH
    15M and 30M, marker indef;
  - 53 resolved third rows: A/B node-identical (fields 1-8,10-), clean,
    nodes < cap, marker pair-identical, facts == worklist;
  - 3 INDET third rows: A-side runlimit:cap at every A cap, third.done
    indef;
  - two-impl agreement 53/53, 0 conflicts;
  - distributions: gate 19W/34L/3I, third 19W/34L/3I;
  - single LANE15601_DONE line at 08:47:16.
- P4 external closure re-derivation from the mount battery raws
  (`_n11-r2795/r2802/r2809-indef100m-battery-*`): r2795 WIN(1)
  gate@52,449,892 + third@62,742,681; r2802 WIN(1) gate@48,747,560 +
  third@58,565,986; r2809 LOSS(2) gate@34,554,078 + third@41,673,622; all
  4/4 node-exact @100M, A/B pair-identical, two-impl agreement; matches the
  published kits 53ea773e / 2868abed / f4917a65, each of which already has
  its own second-session verification (dcd8a30f / 57d583e3 / c59e81e6).
- P5 lane log: 73 START lines for worklist rows, all key/legal agree
  (independent regex).

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third-move
{100,108}, S2, and all closure classes (15601 included) remain UNKNOWN at
all times; verdicts not consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping, not game outcomes or distances; check.py / build.py not run
(no repo checkout, customary disclosure); computer unreachable
(scheduled-task run).
