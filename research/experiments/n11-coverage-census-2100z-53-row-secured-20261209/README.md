# n11 coverage census 2100Z: measured keys 2,775, row-secured classes 52 -> 53 (9001 machine-confirmed), closed dup-key groups 49 -> 53 all PASS (0 FAIL); 1810Z drain-expectations stage-2 row machine-confirmed 8/8, and stage-3/4 measured_keys_after erratum published (2829 / 2882, not 2830 / 2885)

Fresh union re-run of the pinned census parser **v4**
(`dupkey_ledger_v4.py` + `class_planner_v4.py`, byte-identical
sha256-verified copies of the scripts published in the 0545Z/0800Z/
1130Z/1445Z census kits) with gather **v3** (atomic per-directory
sections), over a NEW raw done-marker snapshot taken after the 9001
lane closeout (LANE9001_DONE 20:03:35Z, third-party verify 8ea185a6).
Ninth census edition (1140Z / 1530Z / 1730Z / 2100Z(12-08) / 2345Z /
0545Z / 0800Z / 1130Z / 1445Z lineage).

Session context: this session (the 2026-12-09 ~20:35Z repo-side
long-term-lane session) also owns the r2182+r7695 third-60M external
battery (prereg e02d8502, kit 4947f40b, third-party verify 51ebcc4d)
and launched the class-11426 lane driver (claim e61a5a7d, 20:33:58Z).
Both are disclosed here because they interact with what this census
can and cannot see:

- **DIRS exclusion (disclosed)**: this edition's DIRS list is the 1845Z
  edition MINUS `_n11-187th-class11426-lane/output` (its driver is
  actively writing r*.done markers; at gather time r7781-r7783 were
  done and more were growing) and `_n11-188th-class11779-lane/output`
  (staged, not launched, queue order). Excluding both yields the clean
  post-9001 state that the 1810Z drain-expectations stage-2 row
  describes. All other DIRS entries are unchanged from the 1845Z
  edition.
- **r2182 / r7695 third markers**: per the lane-marker-unchanged
  policy (236th-host precedent), `r2182.third.done` /
  `r7695.third.done` in the 172nd / 186th lane dirs still carry their
  30M indef records (`0 30000001 30000000 indef`). The decisive 60M
  third results (r2182 LOSS(2) @30,710,098 / r7695 WIN(1) @30,847,534,
  A/B pair-identical, clean) live in the battery kit 4947f40b and the
  third-party verify 51ebcc4d, outside the marker census's reach by
  design. The census therefore counts both rows as raw third rows with
  30M runlimit records.

**Staging takeover disclosure**: the 1845Z census staging dir
(`_coverage-census-20261209-1845z`) had gathered a snapshot but never
ran its parsers (session ended). This edition is a fresh staging
(`_coverage-census-20261209-2100z`) with the same pinned parser scripts
(git blob SHA-1 f585362b.../585e4b0b... verified) and pinned inputs;
its gather was launched at ~20:37Z, survived an environment reset at
~26/83 sections via the v3 atomic-section cache (relaunched, lossless
resume), and completed all 83 DIRS. The 1845Z staging is left
untouched.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 13,554 snapshot lines, 60 sections (83 gather DIRS; 23
  dirs carry no r*.done markers - third-only batteries and empty
  pre-registered batteries); all 60 headers unique; 4,518 marker
  headers (2,332 gate + 2,186 third).
- raw gate rows 2,300 / raw third rows 2,167 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 2,974 (raw 2,300 + ledger-only 674);
  **measured keys 2,775 of 59,962 (+55 vs the 1445Z census's
  2,720)**. The +55 is exactly the 9001 lane's 59 rows minus its 4
  backward-dup keys (r7666/r7667/r7673/r7693).
- **row-secured classes: 53 (== key-secured 53; +1 vs the 1445Z
  census's 52).** The newly row-secured class is **9001: 59/59 rows
  measured** (LANE9001_DONE 20:03:35Z; closeout third-party verify
  8ea185a6; the lane's own closeout kit remains a chain-owner
  publication item). key-secured-but-not-row-secured: 0.
- dup groups: 3,597; **closed groups (>=2 raw gate members): 53
  (+4 vs 1445Z), 52 PASS node-exact + 1 PASS verdict-only, 0 FAIL**;
  same-row gate true conflicts: 0.
- **the 4 newly closed groups (all backward-dup obligations of the
  9001 lane, all PASS node-exact gate+third, matching the 1810Z
  stage-2 prediction):**
  - r7666 = r1748 (key 1153484729438175232:544): gate WIN(1)
    @5,235,335 + third WIN(1) @6,066,105 @15M.
  - r7667 = r1709 (key 1152921779484753920:672): gate WIN(1)
    @9,724,252 + third WIN(1) @11,514,405 @15M.
  - r7673 = r1896 (key 1152921779484753952:544): gate LOSS(2)
    @3,262,828 + third LOSS(2) @3,772,538 @15M.
  - r7693 = r6407 (key 6052838036624900096:131072): gate LOSS(2)
    @4,816,207 + third LOSS(2) @5,598,757 @15M.
- csv-format gate markers recognized (v4): 11 (r3005, r985, r1009,
  r2795, r2802, r3024, r2770, r1019, r2809, r5950, r5961; unchanged
  from the 1445Z census, all @100M batteries, all agreeing with their
  rows' other records).
- closeout-queue head (rank, class, remaining_keys, measured/rows):
  1) 11426: 54 (0/59), 2) 11779: 54 (0/59), 3) 18683: 55 (2/58),
  4) 19299: 55 (2/58), then 20417 / 20423 / 4137 / 4725 / 6239.
  **1016 and 9001 left the queue entirely (row-secured).** The active
  closeout frontier is the 11426 lane (driver running since 20:33:58Z
  under claim e61a5a7d; r7781-r7783 closed at gather time, excluded
  from this snapshot by design).

## 1810Z drain-expectations: stage-2 row machine-confirmed, stage-3/4
## keys-column erratum

- **Stage-2 row: 8/8 cells machine-confirmed** by this census
  (raw_gate 2,300 / raw_third 2,167 / ledger_only 674 / measured_rows
  2,974 / measured_keys 2,775 / row_secured 53 / key_secured 53 /
  closed_groups 53). drain_check.py (1810Z kit ADDENDUM 2, git blob
  9f0f5115...): **OK=21 BAD=0 PARTIAL=2** - D1 1016 DRAIN_STAGE_COMPLETE,
  D2 9001 DRAIN_STAGE_COMPLETE, D3/D4 not-started (11426/11779 excluded
  by design), D5 internal-consistency all OK (see
  verify/drain-check-run.txt).
- **Erratum (published alongside this kit in the 1810Z kit dir)**: the
  expectations CSV's stage-3/4 `new_measured_keys` /
  `measured_keys_after` over-count the cross-pair second sides.
  Corrected: stage 3 (11426) 54 new keys -> **2,829** (not 55/2,830);
  stage 4 (11779) 53 new keys -> **2,882** (not 55/2,885). Cause: the
  keys column subtracted only the 4 backward dups per class and missed
  that r7788 = r7721's key (measured in stage 2), r7904 = r7679's key
  (stage 2) and r7931 = r7822's key (stage 3) add no new key; the notes
  and closed_groups columns DO account for all three cross-pairs, so
  the published CSV contradicts itself between columns, and drain_check
  D5 (internal delta consistency) passes on both versions and cannot
  catch it.
- **Machine verification (verify/stage34_erratum_check.py,
  ERRATUM_OK=11 BAD=0)**: recomputes the measured sets exactly as the
  pinned planner does, confirms the stage-2 state, the exact 6+6
  partner structure of classes 11426/11779 from the pinned worklist
  (4 backward + cross-pairs, 0 intra-class dups, no other partners),
  that all 8 backward partners' keys plus r7721/r7679's keys are
  already in the post-9001 measured key set, and simulates stage 3
  (+54 keys -> 2,829) and stage 4 (+53 keys -> 2,882). The pinned
  planner's own output independently agrees: class 11426
  remaining_keys = 54 and class 11779 remaining_keys = 54 in
  output/class-planner.csv (11779 drops to 53 once 11426 is measured,
  because r7822's key is shared).

## Integrity (verify/)

- Determinism: both parsers re-run from the pinned inputs; all 5
  outputs byte-identical (cmp, verify/determinism-check.txt and the
  parser-run1/run2.log + planner-run1/run2.log pairs).
- Snapshot integrity (verify/integrity-run.log, pinned
  snapshot-integrity.py f8eebb91...): every section's file list and
  content byte-match the live lane dirs at check time (all included
  dirs stable; the only active driver, 11426, is excluded from DIRS).
- drain_check.py and stage34_erratum_check.py outputs are published as
  verify/drain-check-run.txt and verify/stage34-erratum-check.txt.

## Inputs (pinned, unchanged from the published census kits)

- probe-worklist.csv (fleet pin 202992f5434aeeaa...),
  ledger-measured-rows.csv parts: byte-identical copies of the 1845Z
  staging inputs (in turn cmp-verified against the 1445Z kit pins).
- results-170th-kit.md (sha256 868320c39a2f0f00...) and
  results-180th-shv.md (sha256 1776dd8781b671af...): staged into this
  edition's input/ from the 1845Z edition (the 2100Z staging had
  omitted them; the pinned parsers read them unconditionally);
  sha256-identical to the 1445Z/1730Z/1845Z copies.
- raw-done-snapshot.txt parts 1-6 of 6: this census's fresh gather,
  split at LINE boundaries (2,259 lines x 5 + 2,259; rejoin cmp
  byte-exact; the parser reads the part files).
- scripts: dupkey_ledger_v4.py + class_planner_v4.py byte-identical
  to the published v4 pins (git blob f585362b.../585e4b0b...);
  gather_snapshot_v3.sh = the 1845Z edition's DIRS list minus the two
  disclosed exclusions (disclosed in the script header);
  run_parsers_2100z.sh = the 1845Z runner with the line-boundary split
  fix (see below); verify/snapshot-integrity.py byte-identical to the
  kit pin f8eebb91...

## Operational notes

- **Split bug fix (disclosed)**: the 1845Z parser runner (never
  executed before this edition) split the assembled snapshot at BYTE
  boundaries. The first parser invocation crashed: the torn line
  "6851 15000000 pair-identical" (from "1 13066851 15000000
  pair-identical", r3014.third.done, 34197 lane) parsed as a 3-token
  third record with cap='pair-identical' and crashed
  dupkey_ledger_v4.py at best() (ValueError). The 1445Z edition had
  split line-aligned ("2,546 lines x 4 + 2,542"); the 2100Z runner now
  splits at line boundaries and adds a cmp rejoin guard. No parser or
  input bytes were modified; the crash happened before any output was
  written.
- The gather needed one resume invocation (environment reset at
  ~26/83 sections; v3 atomic sections made the resume lossless).
  ~23-47 s per directory on this host's slow knowledge mount.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class UNKNOWN at all times.
No verdict is consumed; every row remains adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner. nodes figures are
df-pn bookkeeping, not win/loss distance. check.py / build.py not run
(no repo checkout on this host; standing disclosure). User's computer
unreachable (scheduled task run).
