# n11 coverage census 1140Z: class 22637 (33rd) and class 6203 (34th) secured classes machine-confirmed (2026-12-08 ~11:40-12:20Z, long-term-lane session)

Fresh union re-run of the pinned dup-key ledger v2 + class-closeout
planner scripts (byte-identical to the published 1030Z census kit;
only the gather DIRS list changed, +1 entry for the 14165 lane
launched 10:39Z) over a NEW raw done-marker snapshot, taken while
five lanes were mid-flight. Two new secured classes are
machine-confirmed at the coverage level: class 22637 (55/55 rows,
55/55 keys; LANE22637_DONE 10:52:12Z; 226th kit published with
two-implementation agreement on all 55 rows) becomes the 33rd
secured class, and class 6203 (55/55 rows, 55/55 keys;
LANE6203_DONE 11:51:01Z, driven in another session's environment)
becomes the 34th. Verdicts are NOT consumed; "secured" here is a
coverage statement only (every worklist row of the class carries a
raw gate record or ledger coverage); every row stays
adoption-pending scratch; WIN/LOSS adjudication remains with the
chain owner. The standard 11x11 empty board and all closure classes
remain UNKNOWN.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 8,745 snapshot lines, 44 sections (46 gather dirs; the
  221st third-60M battery and the r1399 third-60M battery carry no
  r*.done markers by design - third-only batteries); all 44 headers
  unique; 2,915 markers (1,533 gate + 1,382 third); the 5
  line-aligned parts reassemble byte-exact (cmp).
- raw gate rows 1,513 / raw third rows 1,375 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 2,209 (raw 1,513 + ledger-only 696); measured
  keys 2,034 of 59,962 (+80 vs the 1030Z census's 1,954).
- same-row gate true conflicts: 0. dup groups: 3,597; closed (>=2
  raw gate members): 14, PASS node-exact 14, FAIL 0. The closed-group
  SET is identical to the 1030Z census (no new raw-raw closures this
  window).
- row-secured 34 == key-secured 34 (was 32 at 1030Z). New: 22637
  (33rd, completion order) and 6203 (34th).
  key-secured-but-not-row-secured (free cross-class coverage): 0 at
  the union level (the +80 measured-key movement is fully explained
  by the five active lanes' new rows; no class gained a free key
  this window).
- closeout queue refresh (top of output/closeout-queue.csv):
  1. 11641: 45/55 measured, 10 remaining (r1826-r1835); driver
     relaunched by this session (re-claim c5be370e), mid r1826.
  2. 14743: 42/55, 13 remaining (r1548-r1560); driver alive in
     another session's environment, mid r1551 at 12:07Z.
  3. 25835: 35/53, 18 remaining (r1004-r1021); driver dead since
     04:03Z, re-claim 8e9c94b1, relaunch queued after 11641.
  4. 15453: 33/55, 22 remaining (r1594-r1615); driver alive in
     another session's environment.
  5. 23966 22/55, 16008 22/55, 34912 20/54, 14171 15/56, 5160 11/55,
     14165 12/58 (this session's second driver, mid r5807), 14161
     10/58, 5746 10/58.

## Point-in-time sampling of active lanes at the gather window

Mid-flight rows are NOT in the snapshot beyond their completed
markers; done markers are write-once so partially-completed rows
appear only when their gate battery finished. 6203 completed all 55
rows at 11:51:01Z, inside this gather window, and its section was
gathered after completion (110 markers, content-verified).

## Operational discovery (fleet model correction)

Each scheduled session runs in its own execution environment. This
session's environment resets (three during this census: ~11:41Z,
~12:05Z, both disclosed below, plus the initial rotation at ~11:34Z)
killed only THIS session's own drivers (11641/14165, each relaunched
resume-safe with zero measurement loss; SKIP guards verified). The
14743 / 15453 / 6203 drivers, launched by earlier sessions, kept
progressing in their owner sessions' environments straight through
this session's resets (14743 markers continued 11:37-12:07Z across
both resets; 6203 completed 11:51:01Z). Consequence: an env reset is
NOT fleet-wide evidence; lane-log START-line freshness remains the
only valid live-driver test, and reclaiming a lane requires both a
fresh log check and a main-window claim scan.

## Incidents (disclosed)

1. Gather timeout: the first gather invocation hit the
   execution-environment 240s cap and was killed, tearing 4 section
   headers (1 line each) and 1 content line (199th-class14295
   r1877.done); the resume re-gathered those dirs, duplicating the 4
   torn headers and the 199th section. All 4 torn headers were
   removed (complete re-gathered sections kept), and the 199th
   section was removed and re-gathered cleanly (110 files,
   content-verified). The torn pre-repair state is preserved in
   input/raw-done-snapshot.txt.torn-1st-gather (superseded; the
   repaired snapshot is authoritative). The gather was then completed
   in 100s-capped chunked invocations (resume-safe via
   .gather-progress.txt).
2. Two further environment resets during verification (a 15-dir
   integrity chunk exceeded its cap at ~12:05Z; the earlier 240s
   gather kill at ~11:41Z): each killed this session's 11641/14165
   drivers; both were relaunched resume-safe (SKIP-complete confirmed
   in both lane logs); zero measurement loss (all outputs on the
   knowledge mount).
3. The ledger-v2-report.txt header line ("raw snapshot gathered
   2026-12-07 ~22:30-22:45Z") is a static docstring inherited from the
   pinned script; the actual gather window for this kit is
   2026-12-08 ~11:40-11:59Z plus the 199th re-gather at ~12:10Z.
4. Mid-flight drift, not corruption: 14743/r1548.done (11:53:41) and
   15453/r1593.third.done (11:54:24) postdate their sections' gather
   moments but predate the global gather end; both are plain driver
   drift (see verify/active-drift.log).

## Pins

- scripts/dupkey_ledger_v2.py and scripts/class_planner.py are
  byte-identical to the 1030Z census kit (f935090d... / 1c2b071d...
  sha256 prefixes); scripts/gather_snapshot_v2.sh differs only in
  the DIRS list (+_n11-176th-class14165-lane/output) and its header
  comment.
- input parts: probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (asserted at runtime by both scripts); ledger-measured-rows.csv
  parts and results-170th-kit.md / results-180th-shv.md identical to
  the 1030Z kit inputs (pinned there; not re-published here).
- snapshot integrity: see verify/determinism-check.txt (three-tier:
  38 sections byte-identical to the 1030Z snapshot, 6 active sections
  content-verified against live dirs, 199th re-gather verified).

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch.
