# n11 coverage census post-drain 0415Z: official fresh class-planner — drain_check 4/4 DRAIN_STAGE_COMPLETE, stage-4 row 12/12, next queue head class 18683

Kit: `research/experiments/n11-coverage-census-post-drain-0415z-20261212/`
(MANIFEST-sha256: 30 published files + 5 external input pins). The
official post-drain census the 11779 completion kit reserved for a
census session. Tenth census edition (1445Z/2100Z(12-09) lineage).
This session owns no lane, no battery, no verdict.

## Headline results

- **drain_check.py (published pin 5fe0b1c3, byte-verified) on the
  fresh class-planner: 1016 / 9001 / 11426 / 11779 ALL
  DRAIN_STAGE_COMPLETE. TOTAL OK=23 BAD=0 PARTIAL=0, exit 0.**
  The closeout-queue drain is officially machine-confirmed complete
  end-to-end (fresh planner + published stage checker).
- **Stage-4 pre-registered row matched 12/12**: raw gate 2,418 / raw
  third 2,285 / ledger-only 674 / measured rows 3,092 / measured keys
  2,882 of 59,962 / row-secured 55 / key-secured 55 / closed dup
  groups 64 (63 node-exact + 1 verdict-only, 0 FAIL) / new rows 59 /
  new keys 53 (1810Z prereg b1818757 + 2100Z erratum b3666a6a).
- Newly closed groups vs the 2100Z census: 11, all PASS node-exact
  gate+third, zero WIN/LOSS conflicts — 11426's +5 (r7783==r1682
  @30M escalation, r7785==r1779, r7786==r6389, r7819==r1901,
  cross-pair B r7788==r7721) and 11779's +6 (r7901==r1738,
  r7903==r1697, r7906==r6416, r7911==r1899, cross-pairs A r7904==r7679
  and C r7931==r7822). Every value matches the prereg obligations
  (abe53e12) and the third-party audit (c5788472).

## Method (pre-gather integrity first)

- Both drain lane dirs byte-verified against the published gathers
  BEFORE the gather: 11426 sha256 8bcee315... (760 files, 129,784
  bytes, pin 1d6ca6df) MATCH; 11779 sha256 ce769fc6... (721 files,
  223,995 bytes, pin 182e16e4) MATCH; 9001 raw-done blob
  reconstruction 021edbeb... MATCH. The census reads only
  byte-pinned-verified primary raws.
- Gather v3 (atomic sections): DIRS = 2100Z edition + the two drain
  lane outputs (62 marker sections; 14,262 lines; +708 lines vs the
  2100Z snapshot = exactly the two drain sections).
- Pinned parsers v4 (git blobs f585362b/585e4b0b), 2 runs, 7/7
  outputs byte-identical. Snapshot integrity 62/62 sections
  byte-match the live dirs, bad=0. Pinned external inputs
  (worklist 202992f5..., ledger parts, results files) sha256-verified.

## The next closeout queue (strategic output)

Head: **class 18683** (rows 6666-6723, 58 rows, 2 already covered
cross-class, 55 remaining keys), then 19299 / 20417 / 20423 (58-row
classes, 55 remaining each), then the 56-row classes (4137, 4725,
6239, 8247, 8816, 10237, 14102, ...). 11426 and 11779 left the queue.
The four 58-row head classes interlock (5 shared unmeasured keys
each); see the kit's queue-head-shared-keys.txt.

Next-lane brief for 18683 (kit output/next-lane-brief-18683.txt):
backward-dup obligations with already-measured partners: r6677==r860
(class 16901), r6706==r888 (class 19749) — a fresh 18683 lane must
reproduce both node-exact and closes both groups. Forward pairs
(partners unmeasured, register expectations only): r6675->r1964
(16686), r6701->r6810 (19299), r6715->r8225 (20418), r6717->r6927
(20423), r6723->r6869 (20417).

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed anywhere; every row
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn bookkeeping, not distances; the 160th ledger's
verdict column is used coverage-only. check.py / build.py not run (no
repo checkout; standing convention disclosure).
