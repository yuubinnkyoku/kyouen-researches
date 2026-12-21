# n11 coverage census 1130Z: measured keys 2,635, row-secured classes 45 -> 48 (15601 / 5160 / 8583 machine-confirmed), closed dup-key groups 40 -> 43 all PASS node-exact (0 FAIL)

Fresh union re-run of the pinned census parser **v4**
(`dupkey_ledger_v4.py` + `class_planner_v4.py`, byte-identical
sha256-verified copies of the scripts published in the 0545Z/0800Z
census kits) with gather **v3** (atomic per-directory sections, DIRS
+8 vs the 0800Z edition), over a NEW raw done-marker snapshot taken
while two lanes were mid-flight. Seventh census edition (1140Z /
1530Z / 1730Z / 2100Z / 2345Z / 0545Z / 0800Z lineage).

Session context: this session owns NO lane and NO battery (third-party
verification session; it published the r5961 independent-implementation
kit re-parse, commit aa87cf62, earlier in the session). The 14165 and
14170 drivers are owned by a parallel session (relaunched 11:25Z per
reclaim b5f22cac after the ~11:22Z env reset); the r5964 and r1449
third-60M batteries (prereg a3f1dac6 / b5f22cac lineage) were running
during the gather and completed AFTER it (11:39:53Z / 11:38:54Z,
post-snapshot; third-only batteries write no r*.done markers, so they
do not affect this census's marker counts).

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 12,627 snapshot lines, 59 sections (76 gather DIRS; 17
  dirs carry no r*.done markers - third-only batteries and empty
  pre-registered batteries); all 59 headers unique; 4,209 marker
  headers (2,179 gate + 2,030 third; 2,147 unique gate rows / 2,011
  unique third rows - the 32 gate / 19 third same-row markers
  appearing in more than one directory all agree; same-row gate true
  conflicts: 0).
- raw gate rows 2,147 / raw third rows 2,011 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 2,824 (raw 2,147 + ledger-only 677);
  **measured keys 2,635 of 59,962 (+50 vs the 0800Z census's
  2,585)**.
- **row-secured classes: 48 (== key-secured 48; +3 vs the 0800Z
  census's 45).** The newly row-secured classes are **15601: 56/56
  rows measured** (LANE15601_DONE 08:47:16Z, closeout preverify
  fa105feb + re-parse 87b001a1), **5160: 55/55** (LANE5160_DONE
  10:10:31Z, closeout preverify fb0eed93 + re-parse cf96b603), and
  **8583: 58/58** (LANE8583_DONE 09:35:39Z, closeout preverify
  5829b78b + third-party 1d94dfe9). key-secured-but-not-row-secured:
  0.
- dup groups: 3,597; **closed groups (>=2 raw gate members): 43
  (+3 vs 0800Z), all 43 PASS node-exact, 0 FAIL, 0 verdict-only**;
  same-row gate true conflicts: 0.
- **the 3 newly closed groups (all PASS node-exact, matching the
  pinned dup-partner predictions byte-for-byte):**
  - r5830 = r588 (key 1152921504606847008:65542): gate LOSS(2)
    @4,227,341 @15M node-exact (14165 lane / 143rd gate lane,
    gate-only pin on the partner side; r5830's in-lane third LOSS(2)
    @4,865,836 @15M).
  - r5838 = r641 (key 1154047404513689632:65538): gate LOSS(2)
    @4,301,131 @15M node-exact (14165 lane / 143rd gate lane,
    gate-only pin on the partner side; r5838's in-lane third LOSS(2)
    @4,902,270 @15M).
  - r5960 = r5794 (key 1152921504606847008:68719476802): gate
    LOSS(2) @11,227,634 + third pair @13,241,289 @15M node-exact
    BOTH sides (14170 lane / 14161 lane) - the third-party prereg
    chain aab72372 -> f97fdd0d closed end-to-end.
- csv-format gate markers recognized (v4): 11 (r3005, r985, r1009,
  r2795, r2802, r3024, r2809, r2770, r1019 + NEW r5950
  @36,145,025 and r5961 @33,441,202, both @100M batteries, both
  agreeing with their rows' other records).
- closeout-queue head (rank, class, remaining_keys,
  measured/rows): 1) 14170: 2 (54/58), 2) 14165: 8 (46/58), 3)
  5746: 30 (28/58), 4) 1016: 45 (10/55), then 9001 / 11426 / 11779
  (0/59 rows, 4/59 keys via cross-class dups) and 18683 / 19299 /
  20417 / 20423 / 4137. **15601, 5160 and 8583 left the queue
  entirely (row-secured).** 14170 (parallel session's active lane,
  r5965 done at gather) is now the closest class to key-closeout at
  2 remaining keys; 14165 (r5840 gate at gather) follows at 8.

## Integrity (verify/)

- Determinism: dupkey_ledger_v4.py + class_planner_v4.py re-run
  from the pinned inputs after the first full run; all five outputs
  byte-identical (cmp, see verify/determinism-check.txt and the
  run1/run2 log pairs).
- Snapshot integrity (verify/integrity-run.log): 59 sections
  verified, 58 OK, 1 explained FAIL - _n11-176th-class14165-lane/output
  (snap=91 live=93), file-list-growth-only drift from the parallel
  session's active 14165 driver completing r5840/r5841 markers after
  the gather passed the directory. All other 58 sections OK,
  including the parallel session's 14170 lane (r5964 done, r5965
  in flight at gather, stable file list at check time) and both
  new indef-100M battery dirs (r5950, r5961: 2 markers each).

## Inputs (pinned, unchanged from the published census kits)

- probe-worklist.csv (fleet pin 202992f5434aeeaa...),
  ledger-measured-rows.csv parts, results-170th-kit.md,
  results-180th-shv.md: byte-identical copies of the 0800Z census
  kit inputs (cmp-verified against the 0800Z staging copies).
- raw-done-snapshot.txt parts 1-5 of 5: this census's fresh gather
  (reassembled byte-exact; cmp; the parser reads the part files).
- scripts: dupkey_ledger_v4.py sha256 575dab808f887958... and
  class_planner_v4.py sha256 9bff90bd03eeff50... byte-identical to
  the 0545Z/0800Z kit pins; gather_snapshot_v3.sh sha256
  c6c3b77ff52b4e79... = the 0800Z-pinned gather v3
  (e64d76fce81aed52...) + an 8-line DIRS extension (the r5796 /
  r5931 / r5952 third-60M batteries, the r5950 / r5961 indef-100M
  batteries, and the r5964 / r1399-r1449 / r1449 third-60M
  batteries; disclosed in the script header) + an edition note in
  the header (diff disclosed); verify/snapshot-integrity.py sha256
  f8eebb9162da094a... byte-identical to the 0545Z/0800Z kit pin.

## Operational notes

- The v4 parser reads the snapshot ONLY via the part files
  (raw-done-snapshot.txt.part*); the gather was split into 5 parts
  (2,526 lines x 4 + 2,523, rejoin cmp byte-exact) before parsing.
- The gather needed 5 resume invocations (~23 s per directory on
  this host's slow knowledge mount; each bash call capped below the
  300 s env-reset threshold). Gather v3's atomic per-directory
  sections made the resumes lossless (59/59 complete sections, no
  torn headers).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable
(scheduled task run).
