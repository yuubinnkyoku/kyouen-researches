# n11 coverage census 2100Z: measured keys 2,369, row-secured classes 37 -> 39 (25835 + 16008 machine-confirmed), 3 newly closed dup-key groups all PASS node-exact (incl. the 14170 WIN pin r5929=r1278) (2026-12-08 ~21:03-21:55Z, long-term-lane session)

Fresh union re-run of the pinned census parser **v4**
(`dupkey_ledger_v4.py` + `class_planner_v4.py`, byte-identical
sha256-verified copies from the published v4 parser kit
`n11-census-parser-v4-csv-markers-20261208/`, per the 1730Z census
session's adoption agreement) with gather **v3** (atomic per-directory
sections), over a NEW raw done-marker snapshot taken while lanes
were mid-flight. The 2000Z census was never published (its staging
session died before gathering); this kit is the first census after
1730Z. DIRS extended +7 vs the 1730Z gather (the r2795 / r2802 /
r3024 indef-100M battery dirs - empty outputs, no markers yet; the
r5919 / r5931 / 236th-r1016 third-60M battery dirs - third raws
only, no r*.done by design; and the r1572 indef-100M battery dir,
which contributed its single r1572.done gate marker).

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 10,856 snapshot lines, 54 sections (63 gather DIRS; 9
  dirs carry no r*.done markers - third-only batteries and empty
  pre-registered batteries); all 54 headers unique; 3,583 markers
  (1,861 gate + 1,722 third). Gather v3 ran without a single
  torn-header incident (the v2 incident class is structurally
  impossible with per-directory atomic sections; three invocations
  were env-reset-killed mid-run and each resumed cleanly from the
  completed .section files - disclosed in the session log).
- raw gate rows 1,861 / raw third rows 1,722 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 2,553 (raw 1,861 + ledger-only 692);
  **measured keys 2,369 of 59,962 (+92 vs the 1730Z census's
  2,277)**.
- **row-secured classes: 39 (== key-secured 39; +2 vs the 1730Z
  census's 37).** The two newly row-secured classes are exactly the
  two closeout candidates the 19:35Z session flagged:
  - **class 25835: 53/53 rows measured** (241st host kit, closeout
    20:16:12Z) - machine-confirmed row-secured.
  - **class 16008: 55/55 rows measured** (238th host kit, closeout
    19:38:33Z) - machine-confirmed row-secured.
  key-secured-but-not-row-secured: 0.
- dup groups: 3,597; **closed groups (>=2 raw gate members): 26
  (+3 vs 1730Z), all 26 PASS node-exact, 0 FAIL, 0 verdict-only**;
  same-row gate true conflicts: 0.
- **the 3 newly closed groups (all PASS node-exact):**
  - r1278 = r5929 (key 1152921504607895584:68719476738): gate
    WIN(1) @6,295,954 + third WIN(1) @7,348,597 @15M node-exact on
    both sides - this closes the 14170 lane's WIN-keyed pin
    obligation against the 193rd kit r1278, machine-confirmed.
  - r1694 = r6378 (key 1155877266740215808:0): gate WIN(1)
    @6,836,726 + third WIN(1) @7,997,195 @15M node-exact.
  - r1780 = r6379 (key 1155314316786794496:128): gate LOSS(2)
    @3,543,918 + third LOSS(2) @4,037,547 @15M node-exact.
- csv-format gate markers recognized (v4): 4 (r3005, r985, r1009,
  r1019 - all @100M, all agreeing with their rows' other records;
  the v2 parser would have silently skipped them).
- closeout-queue head (rank, class, remaining_keys, measured/rows):
  1) 15453: 5 (50/55; this session's driver active, r1611-r1615),
  2) 34912: 6 (48/54; this session's driver active, r1390-r1395),
  3) 34197: 20 (36/56), 4) 14171: 22 (34/56; this session's driver
  active), 5) 14161: 25 (33/58; this session's driver active),
  6) 15601: 26 (30/56; a parallel session's driver observed active
  at 21:33Z), 7) 5160: 32 (23/55), 8) 14168: 33 (25/58),
  9) 14170: 33 (25/58), 10) 5746: 34 (24/58), 11) 14165: 34 (24/58;
  a parallel session's driver observed active at 21:33Z).

## Integrity (verify/)

- Determinism: dupkey_ledger_v4.py + class_planner_v4.py re-run
  from the pinned inputs after the first full run; all five outputs
  byte-identical (cmp).
- Snapshot integrity (verify/integrity-run.log): 54 sections
  verified in 3 invocations; 50 byte-identical to the live dirs; 4
  FAILs all explained (3 file-list-growth-only drifts on lanes with
  drivers active at check time - 14171 this session, 15601 and
  14165 parallel sessions; 1 false positive on the r1572 battery
  section: single-file tail output carries no ==> header so the
  parser counts 0 files, while the section content is byte-equal to
  the live r1572.done - direct comparison disclosed). No quiescent
  section drifted.

## Inputs (pinned, unchanged from the published census kits)

- probe-worklist.csv (fleet pin 202992f5434aeeaa...),
  ledger-measured-rows.csv parts, results-170th-kit.md,
  results-180th-shv.md: byte-identical copies from the published
  1730Z census kit inputs (themselves identical to the 1530Z/1140Z
  kit inputs; cmp-verified).
- raw-done-snapshot.txt parts 1-5 of 5: this census's fresh gather
  (reassemble byte-exact; cmp).

## Gather incident disclosure

Three env-reset kills of the hosting session's bash hit the gather
mid-run (21:08Z, 21:26Z, 21:33Z windows); each kill also killed
this session's four lane drivers and the r1572 battery driver, all
relaunched resume-safe with zero completed-pass loss (disclosed in
the reclaim/x4 claim and the r1572 takeover log). The gather v3
resumed cleanly each time from its per-directory .section files;
the assembled snapshot is built only from complete sections.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable (scheduled
task run).
