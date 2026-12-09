# n11 coverage census 1445Z: measured keys 2,645, row-secured classes 48 -> 50 (14165 / 14170 machine-confirmed), closed dup-key groups 43 -> 49 all PASS (0 FAIL)

Fresh union re-run of the pinned census parser **v4**
(`dupkey_ledger_v4.py` + `class_planner_v4.py`, byte-identical
sha256-verified copies of the scripts published in the 0545Z/0800Z
census kits) with gather **v3** (atomic per-directory sections, DIRS
+5 vs the 1130Z edition), over a NEW raw done-marker snapshot taken
after both remaining active lanes completed. Eighth census edition
(1140Z / 1530Z / 1730Z / 2100Z / 2345Z / 0545Z / 0800Z / 1130Z
lineage).

Session context: this session owns NO lane and NO battery (third-party
census session). The 14165 and 14170 lanes were completed by their
owner sessions (LANE14170_DONE 12:55:58Z, LANE14165_DONE 13:35:31Z,
closeout kits 919dda7f / ce00c8fe), and the consolidated dup-obligation
ledger was closed PENDING 4 -> 0 (b05948a7) before this gather. The
r5849 and r5853 third-60M batteries (verify scripts published
script-first at 341c9174) were launched by their owner session at
~13:40Z and were still in flight during the gather; third-only
batteries write no r*.done markers, so they do not affect this
census's marker counts (their dirs are listed in DIRS for
completeness). POST-GATHER (disclosed, outside the snapshot): the two
batteries completed ~14:0xZ and their CLOSED kits were published
(fbbb3d7d, completing 14165's full-class 58/58 two-impl closure
evidence), and a parallel session reclaimed class 5746 (claim
84402257, 14:09:07Z) as the next closeout-queue head; the 5746
relaunch's future markers are outside this snapshot by construction.
The integrity check (59/59 OK) ran after the gather and observed a
stable 5746 file list at check time.

**Staging takeover disclosure**: the 1230Z census staging dir
(`_coverage-census-20261209-1230z`, prepared 12:16Z by a session that
never ran its gather) was taken over as the base for this edition. Its
parser scripts and the five pinned inputs were sha256-verified
byte-identical to the published 1130Z kit pins before reuse; the
gather script was re-extended (+3 DIRS on top of the 1230Z staging's
+2) and the snapshot was gathered fresh (the 1230Z staging never
produced one).

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 12,726 snapshot lines, 59 sections (81 gather DIRS; 22
  dirs carry no r*.done markers - third-only batteries and empty
  pre-registered batteries); all 59 headers unique; 4,242 marker
  headers (2,195 gate + 2,047 third). Same 59 sections as the 1130Z
  census (no new marker dirs; the three new battery dirs are
  third-only), with +99 marker lines from the two lane completions.
- raw gate rows 2,163 / raw third rows 2,028 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 2,840 (raw 2,163 + ledger-only 677);
  **measured keys 2,645 of 59,962 (+10 vs the 1130Z census's
  2,635)**. The +10 is exactly the two lanes' remaining rows at the
  1130Z gather (14165: 8, 14170: 2).
- **row-secured classes: 50 (== key-secured 50; +2 vs the 1130Z
  census's 48).** The newly row-secured classes are **14165: 58/58
  rows measured** (LANE14165_DONE 13:35:31Z, closeout kit ce00c8fe +
  crosscheck 9df5d2ad + tail-segment kit 232fd674) and **14170:
  58/58** (LANE14170_DONE 12:55:58Z, closeout kit 919dda7f +
  closeout-final kit 47fd2497 lineage). key-secured-but-not-row-secured:
  0.
- dup groups: 3,597; **closed groups (>=2 raw gate members): 49
  (+6 vs 1130Z), 48 PASS node-exact + 1 PASS verdict-only, 0 FAIL**;
  same-row gate true conflicts: 0.
- **the 6 newly closed groups (all matching the pinned dup-partner
  predictions and the published dup-closure kits byte-for-byte):**
  - r5791 = r5844 (key 1152921504606847008:65602): gate WIN(1)
    @14,107,041 + third WIN(1) @16,848,100 @15M node-exact BOTH sides
    (14161 lane / 14165 lane) - the pinned set's only WIN(1)
    reproduction obligation, closed by kit bb4a3b9d.
  - r5850 = r5906 (key 1152921504606847008:67174402): gate LOSS(2)
    @11,864,790 + third LOSS(2) @13,945,250 @15M node-exact (kit
    9b7ae4d2).
  - r2775 = r5851 (key 1152921504606847008:70368744243202): gate
    WIN(1) @5,114,744 + third WIN(1) @5,988,723 @15M node-exact (kit
    726461f4).
  - r5910 = r5967 (key 1152921504606847008:68786585602): gate LOSS(2)
    @14,766,033 + third LOSS(2) @17,614,366 @15M node-exact (kit
    224c4d05).
  - r2779 = r5969 (key 1152921504606847008:70437463654402): gate
    LOSS(2) @7,147,849 + third LOSS(2) @8,417,208 @15M node-exact
    (kit 47aaaa06 lineage).
  - r5853 = r5964 (key 1152921504606847008:68719542274): gate LOSS(2)
    @28,217,209 @30M node-exact BOTH sides; the marker-level status is
    **PASS verdict-only (cap asymmetry)** because both in-lane third
    records are 30M runlimits (INDET `0 30000001 30000000` on both
    sides, identical bytes) - the full two-impl closure evidence is
    in the published kits (r5964 third-60M CLOSED kit 5228ca2f: third
    LOSS(2) @33,381,208 @60M A/B node-identical; reverse closure kit
    e05420c4: VERIFY_DUPCLOSURE5_OK=33/BAD=0), outside the marker
    census's reach by design.
- csv-format gate markers recognized (v4): 11 (r3005, r985, r1009,
  r2795, r2802, r3024, r2770, r1019, r2809, r5950, r5961; unchanged
  from the 1130Z census, all @100M batteries, all agreeing with their
  rows' other records).
- closeout-queue head (rank, class, remaining_keys,
  measured/rows): 1) 5746: 30 (28/58), 2) 1016: 45 (10/55), 3) 9001:
  55 (0/59 rows, 4/59 keys via cross-class dups), then 11426 / 11779
  (same shape), 18683 / 19299 / 20417 / 20423 (2/58), 4137 / 4725 /
  6239. **14165 and 14170 left the queue entirely (row-secured).**
  The active closeout frontier is now class 5746 (30 remaining keys).

## Integrity (verify/)

- Determinism: dupkey_ledger_v4.py + class_planner_v4.py re-run
  from the pinned inputs after the first full run; all outputs
  byte-identical (cmp, see verify/determinism-check.txt and the
  run1/run2 log pairs).
- Snapshot integrity (verify/integrity-run.log): all 59 sections
  verified OK, bad=0 - every section's file list and content
  byte-match the live lane dirs at check time (both completed lanes
  stable; no active lane drivers at gather time; the only in-flight
  writers were the two third-only batteries, which write no r*.done
  markers).

## Inputs (pinned, unchanged from the published census kits)

- probe-worklist.csv (fleet pin 202992f5434aeeaa...),
  ledger-measured-rows.csv parts, results-170th-kit.md,
  results-180th-shv.md: byte-identical copies of the 1130Z census
  kit inputs (sha256-verified against the 1230Z staging copies
  before the gather; the staging copies were in turn cmp-verified
  against the 1130Z kit at 12:16Z).
- raw-done-snapshot.txt parts 1-5 of 5: this census's fresh gather
  (reassembled byte-exact; cmp; the parser reads the part files).
- scripts: dupkey_ledger_v4.py sha256 575dab808f887958... and
  class_planner_v4.py sha256 9bff90bd03eeff50... byte-identical to
  the 0545Z/0800Z/1130Z kit pins; gather_snapshot_v3.sh = the
  1130Z-pinned gather v3 + the 1230Z staging's 2-DIRS extension
  (r5965 / r5840 third-60M batteries) + this edition's 3-DIRS
  extension (r5966 / r5849 / r5853 third-60M batteries; disclosed
  in the script header); verify/snapshot-integrity.py sha256
  f8eebb9162da094a... byte-identical to the kit pin.

## Operational notes

- The v4 parser reads the snapshot ONLY via the part files
  (raw-done-snapshot.txt.part*); the gather was split into 5 parts
  (2,546 lines x 4 + 2,542, rejoin cmp byte-exact) before parsing.
- The gather needed 5 resume invocations (~23-47 s per directory on
  this host's slow knowledge mount; each bash call capped below the
  300 s env-reset threshold). Gather v3's atomic per-directory
  sections made the resumes lossless (59/59 complete sections, no
  torn headers). Stale .tmp.* section leftovers from killed gather
  runs were removed before assembly (they are never read by the
  assembler; disclosed here for cleanliness).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable
(scheduled task run).
