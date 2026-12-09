# n11 coverage census 0800Z: measured keys 2,585, row-secured classes 42 -> 45 (34197 / 14168 / 14171 machine-confirmed), 5 newly closed dup-key groups all PASS node-exact (40 total, 0 FAIL)

Fresh union re-run of the pinned census parser **v4**
(`dupkey_ledger_v4.py` + `class_planner_v4.py`, byte-identical
sha256-verified copies of the scripts published in the 0545Z census
kit) with gather **v3** (atomic per-directory sections, DIRS +1 vs
the 0545Z edition), over a NEW raw done-marker snapshot taken while
lanes were mid-flight. Sixth census edition (1140Z / 1530Z / 1730Z /
2100Z / 2345Z / 0545Z lineage).

Session context: this session reclaimed the 3 lanes 14171 / 15601 /
5160 after their owner's env-death ~07:01Z (claim 109e3e17, relaunch
07:45Z), completed the 14171 lane (LANE14171_DONE 07:49:27Z, queue
56/56), closed r2774 by the third-60M battery (prereg 640b90e3, kit
51fd8f71), and then took this census. The snapshot therefore
contains the 14171 lane at queue-complete and the other two lanes
mid-flight (integrity-check explained FAILs, see below).

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 12,285 snapshot lines, 57 sections (68 gather DIRS; 11
  dirs carry no r*.done markers - third-only batteries and empty
  pre-registered batteries); all 57 headers unique; 4,095 marker
  headers (2,123 gate + 1,972 third; 4,048 unique - the 30 gate /
  17 third same-row markers appearing in more than one directory
  all agree; same-row gate true conflicts: 0).
- raw gate rows 2,093 / raw third rows 1,955 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 2,773 (raw 2,093 + ledger-only 680);
  **measured keys 2,585 of 59,962 (+63 vs the 0545Z census's
  2,522)**.
- **row-secured classes: 45 (== key-secured 45; +3 vs the 0545Z
  census's 42).** The newly row-secured classes are **34197: 56/56
  rows measured** (217th lane queue complete), **14168: 58/58** (177th
  lane queue complete), and **14171: 56/56** (218th lane queue
  complete this session, LANE14171_DONE 07:49:27Z; the last row
  r2779 closed by the post-reclaim driver generation, and r2774's
  two-impl closure is gate LOSS(2) @26,832,817 @30M in-lane + the
  third-60M battery's node-identical LOSS(2) @31,625,565 certified
  by kit 51fd8f71; the battery's verify-outputs are unpinned run
  artifacts per the 250th-kit convention, so the census snapshot
  counts r2774's lane markers only - its in-lane third marker is
  the INDET @30M attempt superseded by the battery).
  key-secured-but-not-row-secured: 0.
- dup groups: 3,597; **closed groups (>=2 raw gate members): 40
  (+5 vs 0545Z), all 40 PASS node-exact, 0 FAIL, 0 verdict-only**;
  same-row gate true conflicts: 0.
- **the 5 newly closed groups (all PASS node-exact):**
  - r3058 = r1175 (key 1152921504623625216:73014444032): gate
    LOSS(2) @2,875,877 @15M + third pair @3,298,421 node-exact on
    both sides (34197 lane / 143rd gate lane).
  - r5911 = r2777 (key 1152921504606847008:70368811286530): gate
    LOSS(2) @10,287,374 @15M + third pair @12,166,790 node-exact
    (143rd gate lane / 14171 lane cross-lane dup).
  - r5947 = r597 (key 1152922604118474784:68719476738): gate
    LOSS(2) @12,769,284 @15M + third @15,109,428 @30M node-exact
    (34197 lane / 143rd gate lane).
  - r6409 = r1898 (key 1441152018197512192:131074): gate WIN(1)
    @4,003,684 @15M + third pair @4,602,586 node-exact (14168
    lane / 143rd gate lane).
  - r649 = r5954 (key 1154047404513689632:68719476738): gate
    WIN(1) @4,207,891 @15M + third @4,916,116 @15M node-exact
    (143rd gate lane / 14168 lane).
- csv-format gate markers recognized (v4): 9 (r3005, r985, r1009,
  r1019, r2795, r2802, r3024, r2809, r2770 - all @100M batteries,
  all agreeing with their rows' other records; unchanged set from
  the 0545Z edition).
- closeout-queue head (rank, class, remaining_keys,
  measured/rows): 1) 8583: 4 (54/58), 2) 15601: 8 (48/56), 3)
  14170: 9 (46/58), 4) 5160: 13 (42/55), 5) 14165: 27 (28/58), 6)
  5746: 30 (28/58), 7) 1016: 45 (10/55), then 9001 / 11426 /
  11779 / 18683 / 19299 at 55. **34197, 14168 and 14171 left the
  queue entirely (row-secured).** 8583 (another session's active
  lane) is now the closest class to key-closeout at 4 remaining
  keys.

## Integrity (verify/)

- Determinism: dupkey_ledger_v4.py + class_planner_v4.py re-run
  from the pinned inputs after the first full run; all five outputs
  byte-identical (cmp, see verify/determinism-check.txt and the
  run1/run2 log pairs).
- Snapshot integrity (verify/snapshot-integrity.log): 57 sections
  verified, 2 explained FAILs - _n11-167th-class5160-lane/output
  (snap=83 live=86) and _n11-219th-class15601-lane/output (snap=94
  live=95), both file-list-growth-only drift from this session's
  own drivers (relaunched 07:45Z per claim 109e3e17) completing
  rows after the gather passed their directories (5160 r1439-r1441
  markers, 15601 r2827 markers). All other 55 sections OK,
  including both other-session lanes 14170 (91 files) and 8583
  (108 files) whose state was stable at gather time.

## Inputs (pinned, unchanged from the published census kits)

- probe-worklist.csv (fleet pin 202992f5434aeeaa...),
  ledger-measured-rows.csv parts, results-170th-kit.md,
  results-180th-shv.md: byte-identical copies of the 0545Z census
  kit inputs (sha256-verified against this staging's copies).
- raw-done-snapshot.txt parts 1-5 of 5: this census's fresh gather
  (reassemble byte-exact; cmp; the parser reads the part files).
- scripts: dupkey_ledger_v4.py sha256 575dab808f887958... and
  class_planner_v4.py sha256 9bff90bd03eeff50... byte-identical to
  the 0545Z kit pins; gather_snapshot_v3.sh sha256
  e64d76fce81aed52... = the 0545Z-pinned gather v3
  (79d7633f103c6cd0...) + a 1-line DIRS extension
  (_r2773-third60m-battery/output, the 250th-kit battery: no
  r*.done markers, listed for completeness like the other no-marker
  battery dirs) + an edition note in the header (diff disclosed);
  verify/snapshot-integrity.py sha256 f8eebb9162da094a...
  byte-identical to the 0545Z kit pin.

## Operational note (parser part-file input)

The v4 parser reads the snapshot ONLY via the part files
(`raw-done-snapshot.txt.part*`); an assembled-only staging yields 0
snapshot rows. This edition split the assembled gather output into
5 parts (2457 lines each, rejoin cmp byte-exact) before parsing -
the same layout the 0545Z edition published. Recorded here so
future editions do not re-trip on it.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable
(scheduled task run).
