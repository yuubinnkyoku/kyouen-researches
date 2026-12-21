successfully downloaded text file (SHA: b5df83d02d665db94b12198c86dec11cf774669b)# n11 coverage census 0545Z: measured keys 2,522, row-secured classes 41 -> 42 (14161 machine-confirmed, lane queue complete 58/58), 7 newly closed dup-key groups all PASS node-exact (35 total, 0 FAIL)

Fresh union re-run of the pinned census parser **v4**
(`dupkey_ledger_v4.py` + `class_planner_v4.py`, byte-identical
sha256-verified copies of the scripts published in the 2345Z census
kit) with gather **v3** (atomic per-directory sections), over a NEW
raw done-marker snapshot taken while lanes were mid-flight. Fifth
census edition (1140Z / 1530Z / 1730Z / 2100Z / 2345Z lineage).

This census executes a carried-over obligation from the 04:53Z
session (claim c2afcfe4): reflect the machine-confirmed dup groups
r5755==r1272 and r5871==r1275 (preverify kit 09560f3b) into the
census. Disclosure: both groups were in fact already closed in the
2345Z edition's snapshot (both sides' markers predate 23:45Z Dec-8);
this edition re-confirms both PASS node-exact (gate+third), so the
obligation is satisfied with no change to the closed-group count from
them.

## Publication scope (this commit vs deferred files)

This commit publishes: this README, MANIFEST-sha256 (all 28 staging
files), output/closed-groups.csv, output/closeout-queue.csv,
output/key-secured-gain.txt, scripts/gather_snapshot_v3.sh,
verify/determinism-check.txt, and the session log (published at
research/log/2026-12-09-n11-coverage-census-0545z.md).
The MANIFEST's README.md and session-log.md lines were updated at
publication time to the post-edit hashes (the Publication-scope and
Publication-note sections were added after the staging MANIFEST was
written; the staging copies of the other 26 files are unchanged and
their pins are untouched).

Deferred to a follow-up commit, every one already sha256-pinned in
MANIFEST-sha256 and pinned in this session's staging directory
(_coverage-census-20261209-0545z):

- input/raw-done-snapshot.txt parts 1-5 of 5 (this census's fresh
  gather), input/probe-worklist.csv, input/ledger-measured-rows.csv
  parts 1-2, input/results-170th-kit.md, input/results-180th-shv.md
  (the latter four byte-identical to the published 2345Z census kit
  inputs, reference there until re-published).
- output/class-planner.csv, output/ledger-v2-report.txt.
- scripts/dupkey_ledger_v4.py, scripts/class_planner_v4.py,
  verify/snapshot-integrity.py (byte-identical to the 2345Z kit
  pins, reference there until re-published).
- verify/parser-run1.log, parser-run2.log, planner-run1.log,
  planner-run2.log.
- verify/integrity-run.log: COMPLETED 06:43:50Z, published in the
  follow-up commit (this push): 57/57 sections verified, bad=7, ZERO
  content mismatches - every file present in the snapshot matched
  its live bytes exactly. All 7 FAILs are file-list growth on
  driver-active lanes (5160/34197/14171/15601/14168/14170/8583, all
  closing rows after the 05:45Z snapshot bound), the same explainable
  pattern as the 2345Z edition.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 11,880 snapshot lines, 57 sections (67 gather DIRS; 10
  dirs carry no r*.done markers - third-only batteries and empty
  pre-registered batteries); all 57 headers unique; 3,960 marker
  headers (2,055 gate + 1,905 third), parser-recognized unique rows
  2,025 gate + 1,888 third (the 30 gate / 17 third same-row markers
  appearing in more than one directory all agree; same-row gate true
  conflicts: 0).
- raw gate rows 2,025 / raw third rows 1,888 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 2,708 (raw 2,025 + ledger-only 683);
  **measured keys 2,522 of 59,962 (+93 vs the 2345Z census's
  2,429)**.
- **row-secured classes: 42 (== key-secured 42; +1 vs the 2345Z
  census's 41).** The newly row-secured class is **14161: 58/58 rows
  measured** - the 220th lane's queue completed 05:55:51Z this
  session (LANE14161_DONE 05:58:04; last rows r5792-r5795 closed by
  the post-reclaim driver generations; the lane was reclaimed by this
  session at 05:34Z per claim 2512d795 after the ~03:52Z owner
  env-death). key-secured-but-not-row-secured: 0.
- dup groups: 3,597; **closed groups (>=2 raw gate members): 35
  (+7 vs 2345Z), all 35 PASS node-exact, 0 FAIL, 0 verdict-only**;
  same-row gate true conflicts: 0.
- **the 7 newly closed groups (all PASS node-exact):**
  - r5786 = r5902 (key 1152921504606847008:67108930): gate LOSS(2)
    @8,010,719 @15M + third pair @9,523,143 node-exact on both sides
    (14161 lane / 14168 lane forward dup, both lanes' disclosures).
  - r5793 = r2771 (key ...:70368744177730): gate WIN(1) @5,365,380
    + third pair @6,297,761 node-exact (14161 lane / 14171 lane
    cross-lane dup, both lanes' disclosures).
  - r3054 = r1174 (key 1152921505680592897:67108864): gate LOSS(2)
    @2,853,238 + third pair @3,244,254 node-exact (34197 lane /
    143rd gate lane).
  - r5889 = r593 (key 1152922604118474784:67108866): gate LOSS(2)
    @2,504,702 + third pair @2,847,137 node-exact (14168 lane /
    143rd gate lane).
  - r5779 = r636 (key 1154047404513689632:66): gate WIN(1)
    @7,307,912 + third pair @8,543,646 node-exact (14161 lane pin
    obligation, closed by the 00:45Z preverify and now by census).
  - r5896 = r646 (key 1154047404513689632:67108866): gate LOSS(2)
    @3,168,656 + third pair @3,627,942 node-exact (14168 lane pin
    obligation).
  - r2766 = r638 (key 1154047404513689632:70368744177666): gate
    WIN(1) @7,653,487 + third pair @8,858,144 node-exact (14171
    lane / 143rd gate lane).
- csv-format gate markers recognized (v4): 9 (r3005, r985, r1009,
  r1019, r2795, r2802, r3024, r2809, r2770 - all @100M batteries,
  all agreeing with their rows' other records; r2809/r2770 are new
  in this edition via the +4 DIRS extension).
- closeout-queue head (rank, class, remaining_keys,
  measured/rows): 1) 34197: 1 (55/56), 2) 14168: 5 (53/58), 3)
  14171: 6 (50/56), 4) 15601: 14 (42/56), 5) 14170: 22 (35/58
  rows, 36/58 keys), 6) 5160: 22 (33/55), 7) 14165: 28 (28/58), 8)
  5746: 30 (28/58), 9) 8583: 30 (27/58 rows, 28/58 keys), 10)
  1016: 45 (10/55), 11) 11426: 55 (0/59 rows, 4/59 keys), 12)
  18683: 55 (2/58). **14161 left the queue entirely (row-secured,
  58/58).**

## Integrity (verify/)

- Determinism: dupkey_ledger_v4.py + class_planner_v4.py re-run
  from the pinned inputs after the first full run; all five outputs
  byte-identical (cmp, see verify/determinism-check.txt).
- Snapshot integrity (verify/integrity-run.log): deferred with this
  commit (run still executing at publication time, see Publication
  scope); once published, see the log for
  the per-section result; driver-active lanes may show
  file-list-growth-only drift (the 2345Z edition's explained-FAIL
  pattern) because the 4 live lanes (34197/14171/15601/5160, all
  relaunched 06:00Z by this session per claim 1dd81a4d) keep
  completing rows after the gather passed their directories.

## Inputs (pinned, unchanged from the published census kits)

- probe-worklist.csv (fleet pin 202992f5434aeeaa...),
  ledger-measured-rows.csv parts, results-170th-kit.md,
  results-180th-shv.md: byte-identical copies of the 2345Z census
  kit inputs (sha256-verified against this staging's copies).
- raw-done-snapshot.txt parts 1-5 of 5: this census's fresh gather
  (reassemble byte-exact; cmp).
- scripts: dupkey_ledger_v4.py sha256 575dab808f887958... and
  class_planner_v4.py sha256 9bff90bd03eeff50... byte-identical to
  the 2345Z kit pins; gather_snapshot_v3.sh sha256
  79d7633f103c6cd0... = the 2345Z-pinned gather v3
  (04c78056bf02a57c...) + a 4-line DIRS extension + an edition
  note in the header (diff disclosed; the DIRS additions are the
  r2809/r2770 indef-100M battery dirs (done markers) and the
  r3029 third-60M / 246th r5919-r5931 replication battery dirs
  (no markers, listed for completeness like the other no-marker
  battery dirs)); verify/snapshot-integrity.py sha256
  f8eebb9162da094a... byte-identical to the 2345Z kit pin.

## Gather and session incident disclosure

Three env-reset kills hit this session's bash during the census
staging (a broad `ls */output` glob over the knowledge mount - the
standing "never run broad globs over the knowledge mount" lesson,
violated once and paid for; a 280s foreground gather run that
exceeded its cap; and a polling command that exceeded the default
120s cap). The gather was then relaunched with setsid nohup and
completed cleanly; each kill's partial state was resume-safe (the
v3 per-directory .section design; no torn headers possible). The
env resets also killed this session's own 14161 driver mid-pass
repeatedly (4 generations: 05:34 / 05:39 / 05:46 / 05:57Z); every
generation resumed from the per-pass/per-row .done guards with no
data loss and the queue completed under the 05:57Z generation. No
other session's lane drivers were harmed (the 4-lane owner
session's env-death ~05:41-05:43Z predates this session's
involvement; reclaim claim 1dd81a4d).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable
(scheduled task run).
