# n11 coverage census: class-6040 closeout CONFIRMED (32nd row+key-secured class) (2026-12-08 ~06:03-06:30Z gather, long-term-lane session)

Fresh union re-run of the published dup-key ledger v2 + class-closeout
planner scripts over a NEW raw done-marker snapshot, taken after the
class-6040 segment (rows 1726-1780) completed on the 173rd lane
(`LANE6040_DONE` 04:37:58Z; published as the 223rd host kit, commits
688b60a1 / c59a091c / 8af87a6e, re-parsed from published blobs with
ALL PASS by a second session, commit 7afc5510). No new methodology:
this kit is a timestamped measurement point that machine-verifies the
6040 closeout predicted by the previous census kit
(`n11-coverage-census-11490-closeout-20261208`, 0356Z gather),
corrects one DIRS-list gap of that census, and refreshes the closeout
queue used for lane coordination. Verdicts are NOT consumed; every row
stays adoption-pending scratch; WIN/LOSS adjudication remains with the
chain owner. The standard 11x11 empty board and all closure classes
remain UNKNOWN.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 7,583 snapshot lines, 38 gather dirs recorded, 36 sections
  (the 221st third-60M battery and the r1399 third-60M battery carry no
  r*.done markers by design - third-only batteries); all 36 headers
  unique; full reassembly of the 4 line-aligned parts byte-exact (cmp).
- raw gate rows 1,320 / raw third rows 1,182 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated); measured
  rows (union) 2,016 (raw 1,320 + ledger-only 696); measured keys 1,841
  of 59,962.
- same-row gate true conflicts: 0. dup groups: 3,597; closed (>=2 raw
  gate members): 14, PASS node-exact 14, FAIL 0; pending (1 raw): 273;
  pending (0 raw): 3,310. The closed-group SET is identical to the
  previous census (no new raw-raw closures this window).
- **class 6040 row-secured AND key-secured: the 32nd secured class,
  machine-confirmed** (55/55 rows, 55/55 keys; previous census: 31
  secured classes with 6040 at 6 remaining). Secured-set diff vs the
  0356Z census: only-in-new = {6040}, only-in-old = {} (no
  regressions). row-secured 32 == key-secured 32;
  key-secured-but-not-row-secured (free cross-class coverage): 0.
- r1764 (class 6040, the segment's one gate-indef-30m row): the
  snapshot carries BOTH raw records - the lane's 30M gate INDET marker
  (`0 30000000 30000000 indef`) and the in-flight r1764 100M battery's
  completed gate marker (`2 32167265 100000000`, gathered ~06:20Z
  while the battery's third A/B pair was still running; battery
  claimed by the parallel session, commit fcef6d43). The ledger's
  best-cap selection takes the 100M record; the same-row conflict
  check correctly does not fire (INDET carries res=0). Point-in-time
  sampling of an active battery, disclosed.
- **14743 correction vs the 0356Z census**: that census's DIRS list did
  not include the 169th-class14743 lane output dir, so its 6 measured
  rows (r1506-r1511; r1508 gate-done, third missing - driver died
  mid-row at 01:49Z) were invisible and class 14743 was reported with
  measured=0. This census includes the dir (class 14743 measured 0 ->
  6, remaining_keys 55 -> 49). The 0356Z kit's own numbers are correct
  for its published DIRS list; the gap was in that list, not in its
  scripts.
- Ledger-anchored vs raw-only closure (no contradiction): the 5746
  owner session's 05:46Z log records dup groups [140,5390] and
  [178,5391] as closed with verdict agreement - those are
  LEDGER-anchored closures (the anchors r140/r178 are measured in the
  pinned r544end.cache ledger, not in any raw lane dir). In the
  raw-only ledger of this kit they correctly remain pending (1 raw
  member: r5390 / r5391). The two closure notions are tracked
  separately by design.
- closeout queue (partial classes, remaining unmeasured keys):
  **22637(1) > 11641(12) > 25835(18) > 23966(31) > 34912(34) >
  5160(44) > 5746(48) > 14743(49) > 34197(50) > 14171(53) >
  15601(54) > 14161(55)**. Lane ownership at gather time: 5160,
  23966, 5746, 34197 owned by the 04:20Z session (log
  2026-12-08-n11-lane-claim-5160-23966.md); 34912 and the r1764
  battery by the 222nd-host session; 22637/11641/25835 claimed by
  sessions whose drivers went silent 04:01-04:03Z (claim deadlines
  06:44Z / 07:05Z).

## Gather incidents (honest record)

- 1st gather (06:03-06:12Z, 5 timeout-bounded invocations): killed at
  batch boundaries twice leaving dangling headers (12857, 6040:
  header written, tail not yet run, progress line not yet written ->
  clean re-entry duplicated the header), and once mid-tail: the
  154th-class23482 section was re-gathered after a torn mount READ of
  r958.done (the file is intact on the mount: `2 2110119 15000000`,
  19 bytes, mtime 2026-12-06 18:54:38Z; the gather's read returned
  only `2` with no trailing newline, so the next section header
  concatenated into `2### DIR ...` and crashed the ledger parser).
  Per the standing lesson (never repair a torn snapshot line in
  place), the whole snapshot was re-gathered cleanly: the 38 dirs were
  pre-read once (mount cache warm), then a single 12.9s invocation
  produced the published snapshot (0 duplicate headers, 0 torn
  lines, every content line re-validated: 3+ fields, res in {0,1,2}).
  The torn 1st gather is preserved on the staging mount as
  `input/raw-done-snapshot.txt.torn-1st-gather` (NOT published; its
  only load-bearing defect was the torn r958 line).
- LESSON (new, for future censuses): a torn READ can happen even when
  the source file is intact and immutable (eventual-consistency mount
  view), so a mid-dir kill is always a torn-section risk. Pre-reading
  the DIRS list once before the gather makes the gather itself
  cache-warm and fast enough (~13s for 38 dirs) to complete inside a
  single timeout window, eliminating batch-boundary tears.

## Kit contents

- `README.md`, `MANIFEST-sha256` (all published kit files pinned; the
  manifest itself excluded).
- `input/`: raw-done-snapshot.txt in 4 LINE-ALIGNED parts (~31.2KB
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
  gather_snapshot_v2.sh identical logic, DIRS list extended by the 12
  entries listed in the script header comment (14743 lane + 23966 /
  5746 / 34197 lanes + 2023 / 1816 / r1764 100M batteries + 221st /
  r1399 third-60M batteries).
- `verify/`: determinism-check.txt (both scripts re-run on the frozen
  snapshot; all 5 outputs byte-identical).

Standard 11x11 remains UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch.
