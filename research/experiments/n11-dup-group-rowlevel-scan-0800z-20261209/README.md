# n11 dup-group row-level host scan (pinned, 0800Z): 40 both-measured groups, 0 gate-value conflicts

Session: 2026-12-09 ~08:00Z long-term-lane session (third party,
read-only).

## Purpose

Supplement E
(`n11-dup-group-supplement-e-r649-r5954-0755z-20261209`) reported a
definitive row-level host scan ("40 both-measured dup groups, 0
gate-value conflicts") that detected the newly closed group
r649(14103)==r5954(14170). This kit publishes the scan itself so the
claim is independently reproducible: a pinned, deterministic,
read-only script plus its two byte-identical run outputs.

## Method

Row-level directory resolution, no class-to-lane map (this host has
multiple lanes per class and gate-battery lanes holding other
classes' rows; see supplement D's erratum). Two passes, designed to
stay inside the sandbox time cap that defeated an earlier
read-everything scan:

- pass 1: filename-only index - list each of the 190 top-level
  `_n11*` lane `output/` directories once, record
  (row, directory, kind) for every `r*.done` / `r*.third.done` name.
  No file contents read.
- pass 2: for each dup group of the pinned `probe-worklist.csv`
  (fleet pin sha256 `202992f5434aeeaa...`) with >=2 member rows in
  the index, read every gate `.done` location of each member row
  (sorted directory order) and compare all values.

Exit 0 iff conflicts == 0 and the group count equals the pinned
expectation (40).

## Results (output/scan-run1.txt, scan-run2.txt)

- **groups=40, conflicts=0, SCAN_OK=1**; 2-run byte-identical.
- 82 GROUP lines for 40 groups: two rows carry their gate marker in
  more than one directory (same-row duplicate locations), and all
  such duplicate locations agree - consistent with the census's
  same-row marker agreement observations.
- The 40 groups are the 39 verified from primary raws by
  supplements A-D and the earlier dup-group kits, plus
  r649(14103)==r5954(14170) verified at gate level by supplement E.

## Epistemic status

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third moves {100,108}, S2 and every closure class remain UNKNOWN at
all times. Verdicts are NOT consumed; all rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner only.
Nodes/wall_s are df-pn bookkeeping, not game outcomes or distances.

(check.py/build.py not run; no repo checkout; computer unreachable.)
