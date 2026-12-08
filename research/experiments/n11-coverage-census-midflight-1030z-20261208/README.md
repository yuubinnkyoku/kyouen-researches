# n11 coverage census: 1030Z mid-flight measurement point, no new secured class (2026-12-08 ~10:11-10:22Z gather, long-term-lane session)

Fresh union re-run of the published dup-key ledger v2 + class-closeout
planner scripts over a NEW raw done-marker snapshot, taken while six
lanes and one battery were mid-flight. No new methodology and no new
secured class: this kit is a timestamped measurement point that (a)
absorbs the 113 new raw rows produced since the 0600Z census, (b)
captures the completed r1764 100M battery markers, (c) refreshes the
closeout queue used for lane coordination, and (d) records one gather
incident (a 300s-timeout kill that duplicated one section; repaired,
with output invariance proven). Verdicts are NOT consumed; every row
stays adoption-pending scratch; WIN/LOSS adjudication remains with the
chain owner. The standard 11x11 empty board and all closure classes
remain UNKNOWN.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 8,265 snapshot lines, 45 gather dirs recorded, 43 sections
  (the 221st third-60M battery and the r1399 third-60M battery carry no
  r*.done markers by design - third-only batteries); all 43 headers
  unique; 2,755 markers (1,453 gate + 1,302 third); full reassembly of
  the 5 line-aligned parts byte-exact (cmp).
- raw gate rows 1,433 / raw third rows 1,295 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated); measured
  rows (union) 2,129 (raw 1,433 + ledger-only 696); measured keys 1,954
  of 59,962 (+113 vs the 0600Z census's 1,841).
- same-row gate true conflicts: 0. dup groups: 3,597; closed (>=2 raw
  gate members): 14, PASS node-exact 14, FAIL 0. The closed-group SET
  is identical to the 0600Z census (no new raw-raw closures this
  window).
- row-secured 32 == key-secured 32 (unchanged; class 6040 remains the
  32nd and most recent secured class, machine-confirmed at the 0600Z
  census). key-secured-but-not-row-secured (free cross-class
  coverage): 0 at the union level. Per-class free keys: 12 classes
  (3560, 3593, 7305, 10237, 12200, 12545, 13952, 32518, 32729, 34138,
  34767, 34812) each gained +1 measured key with 0 measured rows this
  window (their keys duplicate keys newly measured on active lanes);
  these are already-counted union keys, so the union total moves by
  exactly +113.
- point-in-time sampling of active lanes at the gather window
  (mid-flight rows are NOT yet in the snapshot; every driver listed
  below was alive and progressing at gather time unless noted):
  - 14743 (169th lane): 34/55 rows (r1506-r1539; r1508's third, lost in
    the 01:49Z driver death, was manually repaired 07:31:45Z by the
    07:30Z session, log commit 4cd540d2, and IS in the snapshot; the
    one third missing at gather was r1539's, mid-flight, completed
    10:22:51Z); driver mid r1539 third pair at gather.
  - 15453 (170th lane): 24/55 rows (r1561-r1584, all complete pairs);
    driver mid r1585 (30M escalation) at gather.
  - 16008 (171st lane): 22/55 rows (r1616-r1637); driver dead since the
    08:47Z session death, lane re-reclaimed by this session
    (commit 362be2a9), relaunch queued behind 14743.
  - 1016 (172nd lane): 7/55 rows (r2166-r2172); PAUSED 10:17Z by this
    session to free a core for the 14743 relaunch (r2173 partial is
    resume-safe; pause recorded in the claim file).
  - 6203 (173rd lane): 5/55 rows (r2173-r2177); parallel session's
    driver, launched ~10:05Z (commit 1fca0ef8).
  - 14171 / 15601 / 14161 (218th/219th/220th lanes): 13 / 6 / 8 rows.
  - r1764 100M battery (class 6040's one gate-indef-30m row): the
    snapshot now carries BOTH battery markers - gate 100M
    (`2 32167265 100000000`) and the third pair-identical record - in
    addition to the lane's original 30M gate INDET marker. The
    ledger's best-cap selection takes the 100M record; the same-row
    conflict check correctly does not fire (INDET carries res=0).
- closeout queue (partial classes, remaining unmeasured keys):
  **22637(1) > 11641(12) > 25835(18) > 14743(21) > 15453(31) >
  23966(31) > 16008(33) > 34912(34) > 14171(40) > 5160(44) >
  14161(47) > 5746(48) = 15601(48) = 1016(48) > 34197(50) = 6203(50)**.
  14165/14168/14170 sit at 55 remaining each (2 rows measured via
  cross-class dups; lanes staged by the parallel session, commits
  3925469c / 70289cfb). No regressions vs the 0600Z census: every
  class's measured rows/keys are monotonically non-decreasing
  (full per-class diff checked).

## Gather incidents (honest record)

- 1st gather attempt (10:03-10:10Z, foreground): killed by the
  execution-environment 300s timeout mid-way through the 5690 lane
  dir's tail (7th env reset of the day; the reset also killed this
  session's own 15453 and 1016 drivers, both relaunched resume-safe).
  The kill left a partial duplicated section: the foreground pass had
  appended `### DIR ...5690...` plus rows r1075-r1115 with the last
  content line torn mid-word (`...pair-iden`), but had NOT yet written
  the dir's progress line, so the background re-run (10:12-10:22Z,
  completed 45/45 dirs) re-gathered the whole 5690 section. Result:
  8,510 lines with one mid-line merged header and 41 duplicated rows.
- Repair (applied before any script run was trusted): the partial
  first copy (lines 2557-2802 of the torn intermediate) was removed and
  the section header restored to its own line, leaving exactly one
  complete 5690 section (53 rows, byte-identical to the 0600Z
  census's 5690 section - the dir is unchanged since 2026-12-07).
  Post-repair: 43 unique headers, 0 torn lines, 8,265 lines. The torn
  intermediate is preserved on the staging mount as
  `input/raw-done-snapshot.txt.torn-1st-gather` (NOT published; its
  load-bearing defects were the duplicated 41-row partial and the one
  torn line).
- Repair invariance PROVEN: the ledger and planner scripts were run
  on BOTH the torn intermediate and the repaired snapshot; all 5
  outputs are byte-identical (the parser's (key,row) dedup had already
  absorbed the duplicates and skipped the torn line, whose clean twin
  was present from the complete copy). The published numbers were
  therefore never contaminated - but the repaired snapshot is the only
  version fit for independent re-verification, so it is the one
  published.
- LESSON (extends the 0600Z torn-read lesson): a mid-dir kill always
  risks a duplicated section, because the progress line is written
  only AFTER the tail completes. With the DIRS list now at 45 entries
  the gather no longer fits one foreground timeout window; future
  censuses must run the gather in the background (setsid nohup) from
  the start and poll, never foreground.

## Kit contents

- `README.md`, `MANIFEST-sha256` (all published kit files pinned; the
  manifest itself excluded).
- `input/`: raw-done-snapshot.txt in 5 LINE-ALIGNED parts (~27.3KB
  each; direct concatenation reconstructs the original byte-exactly,
  cmp-verified). The 3.6MB probe worklist and the pinned
  ledger-measured-rows / 170th / 180th result files are NOT
  republished (same convention as the previous census kits; worklist
  sha256 pin 202992f5434aeeaa... re-asserted by both scripts at run
  time).
- `output/`: class-planner.csv (789 classes), closed-groups.csv (14
  groups), closeout-queue.csv (757 partial classes, active window
  1..2165), key-secured-gain.txt, ledger-v2-report.txt.
- `scripts/`: dupkey_ledger_v2.py and class_planner.py byte-identical
  to the previous census kit's pins (f935090d... / 1c2b071d...);
  gather_snapshot_v2.sh identical logic, DIRS list extended by the 7
  entries listed in the script header comment (15453 / 16008 / 1016 /
  6203 lanes + 14171 / 15601 / 14161 lanes).
- `verify/`: determinism-check.txt (both scripts re-run twice on the
  frozen snapshot; all 5 outputs byte-identical both runs; repair
  invariance recorded).

Standard 11x11 remains UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch.
