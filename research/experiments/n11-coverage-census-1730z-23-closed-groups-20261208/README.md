# n11 coverage census 1730Z: measured keys 2,277, 5 newly closed dup-key groups all PASS node-exact (incl. the 14168 WIN pin r5871=r1275), secured classes unchanged at 37 (2026-12-08 ~17:29-18:0xZ, long-term-lane session)

Fresh union re-run of the pinned dup-key ledger v2 + class-closeout
planner scripts (byte-identical to the published 1530Z census kit
scripts; sha256-verified copies; only the gather DIRS list changed,
+6 entries: the r3005 / r985 / r1009 indef-100M battery dirs (232nd /
235th kits, gate+third done markers), the r3006 third-60M battery dir
(233rd kit), the r1564 third-60M battery dir (234th kit) and the
r1572 indef-100M battery dir (pre-registered 16:57Z, in flight at
gather time) - all created after the 1530Z gather window) over a NEW
raw done-marker snapshot, taken while lanes were mid-flight. No new
class reached full row coverage since 1530Z (the closest, 25835,
stood at 48/53 at snapshot time), so the secured-class count is
unchanged; the census machine-confirms five newly closed duplicate-
key groups, all PASS node-exact, and re-ranks the closeout queue.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 10,279 snapshot lines, 48 sections (54 gather dirs; the
  221st / r1399 / r1538-r1560-r1827 / r3006 / r1564 third-60M
  batteries carry no r*.done markers by design - third-only - and
  the in-flight r1572 indef-100M battery had none yet at gather
  time); all 48 headers unique; 3,393 markers (1,766 gate + 1,627
  third); the 5 line-aligned parts reassemble byte-exact (cmp).
- **Torn-gather incident (disclosed, repaired):** the gather ran in
  four invocations against the 270s command timeout (the script is
  resumable); passes 1-3 were timeout-killed right after writing a
  section header on three occasions, leaving THREE orphaned
  duplicate header lines with no content (dirs 34948, 14295, 16008;
  preserved as input/raw-done-snapshot.txt.torn-1st-to-3rd-gather on
  the mount, not published). The resumed pass re-wrote all three
  sections completely. The orphaned headers were removed; the
  ledger/planner outputs are byte-identical with and without them
  (cmp, machine-checked from the preserved torn copy), confirming
  they carried no records. Same incident class as the 1140Z/1530Z
  censuses.
- raw gate rows 1,766 / raw third rows 1,627 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 2,458 (raw 1,766 + ledger-only 692);
  **measured keys 2,277 of 59,962 (+102 vs the 1530Z census's
  2,175)**.
- **row-secured classes: 37 (== key-secured 37; unchanged vs the
  1530Z census - no class completed between the two snapshots).**
  key-secured-but-not-row-secured: 0.
- dup groups: 3,597; **closed groups (>=2 raw gate members): 23
  (+5 vs 1530Z), all 23 PASS node-exact, 0 FAIL, 0 verdict-only**;
  same-row gate true conflicts: 0.
- **the 5 newly closed groups (all PASS node-exact):**
  - r5871 = r1275 (key 1152921504607895584:67108866): gate WIN(1)
    @7,055,066 @15M node-exact on both sides - this is the 14168
    lane's WIN-keyed pin obligation (193rd kit r1275 gate 15M
    result=1 @7,055,066 + third pair @8,238,527); r5871 reproduces
    the gate node-exact, machine-confirmed.
  - r3013 = r659 (key 1153202980657299457:67108864): gate WIN(1)
    @6,674,221 + third WIN(1) @7,828,962 @15M node-exact on both
    sides (34197 lane vs the 143rd/209th lanes) - one of the 34197
    lane's cross dupkeys from its claim verification.
  - r3014 = r696 (key 1152921505680588801:67109120): gate WIN(1)
    @10,959,714 @15M node-exact on both sides (34197 vs 143rd).
  - r1272 = r5755 (key 1152921504607895584:66): gate WIN(1)
    @9,974,293 + third WIN(1) @11,769,370 @15M node-exact on both
    sides.
  - r1280 = r2742 (key 1152921504607895584:70368744177666): gate
    LOSS(2) @3,829,414 + third LOSS(2) @4,316,276 @15M node-exact
    on both sides.
- closeout-queue head (rank, class, remaining_keys, measured/rows):
  1) 25835: 5 remaining (48/53; lane log-active, rows r1017-r1021),
  2) 16008: 8 (47/55; r1663-r1670), 3) 15453: 12 (43/55),
  4) 34912: 13 (41/54), 5) 14171: 24 (32/56), 6) 14161: 27 (31/58),
  7) 15601: 32 (24/56), 8) 34197: 33 (23/56), 9) 14165: 34 (24/58),
  10) 5160: 34 (21/55), 11) 5746: 35 (23/58), 12) 14168: 38 (20/58),
  13) 1016: 48 (7/55).

## Integrity (verify/)

- Determinism: dupkey_ledger_v2.py + class_planner.py re-run from
  the pinned inputs after the first full run; all five outputs
  byte-identical (cmp) across runs (also byte-identical across the
  torn-header repair, machine-checked).
- Snapshot integrity (verify/integrity-run.log): 48 sections
  verified; 44 quiescent sections byte-identical to the live lane
  dirs; 4 sections drifted (verify/active-drift.log), ALL of them
  lanes with a driver running at check time (~17:50Z: 25835, 34912,
  5160, 5746) - file-list growth only, expected mid-flight drift,
  no quiescent section drifted.

## Inputs (pinned, on the knowledge mount; not republished here)

- probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (asserted by both scripts at run time).
- ledger-measured-rows.csv part1of2+part2of2 (pinned input, not
  regenerated; byte-identical copies of the 1530Z census kit's
  inputs), results-170th-kit.md, results-180th-shv.md (same).
- raw-done-snapshot.txt gathered 17:36-17:49Z by
  scripts/gather_snapshot_v2.sh (resumable; .gather-progress.txt
  shows all 54 dirs).
- Known inherited label: the ledger report's header line still says
  "raw snapshot gathered 2026-12-07 ~22:30-22:45Z" - a stale string
  inside the byte-identical pinned script (v2 lineage); the actual
  gather window for THIS kit is 17:36-17:49Z as stated above. Same
  disclosure as the 1530Z kit.

## Addendum (~18:1xZ, same session): gather v3 (torn-header-proof) + done-marker format audit

- **scripts/gather_snapshot_v3.sh (NEW, tested, not yet used for a
  published census):** same output format and same 54-entry DIRS
  list as this kit's v2 gather, but each directory's section is
  written to a temp file and moved into place atomically
  (per-directory .section files), and the final snapshot is
  assembled from complete sections only. This makes the torn-header
  incident class of the v2 editions (1140Z/1530Z/1730Z: timeout kill
  between the header append and the content append leaves orphaned
  duplicate headers) structurally impossible. Test (fresh gather of
  the same 54 DIRS into a scratch kit, verify/v3-test-report.txt +
  verify/v3-test-integrity-run.log): one pass, 49 sections, 0
  orphaned/duplicate headers; the single integrity FAIL is the
  r1572 battery section caught mid-write (the 17:48Z takeover host
  overwrote the dead 16:15Z host's transient INDEF-content markers
  with the real WIN(1) @32,567,492 @100M record at 17:57Z) -
  expected mid-flight drift, not a defect. The NEXT census can use
  v3 as-is (the ledger/planner inputs are unchanged).
- **Done-marker format audit (disclosed observation, currently
  zero-impact):** two done-marker formats exist across battery
  generations. Whitespace `result nodes cap [label]` (all lanes,
  r3005/r1572 indef-100M batteries) is what the census parsers read;
  CSV `legal,0,cap,result,nodes` (r985/r1009 indef-100M battery,
  235th kit) is silently skipped by both dupkey_ledger_v2.py and
  class_planner.py (`len(parts) < 3`). Impact at this snapshot:
  NONE - r985/r1009 remain counted as measured rows via their
  lanes' INDEF markers (the census's coverage notion counts a raw
  gate record regardless of verdict), and machine-verification
  shows r985, r1009, r3005, r1572, r1564 all have ZERO duplicate
  rows elsewhere in the worklist, so no dup-group pair check misses
  anything. Latent hazard: a future CSV-format battery row WITH a
  dup partner would be invisible to the census-level pair check
  (kit-level re-parses would still catch it). Recommendation for
  the next census edition: extend the parsers to also read the CSV
  format (result=field[3], nodes=field[4], cap=field[2]), or have
  battery scripts write the whitespace format.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed by this census; all
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention).
