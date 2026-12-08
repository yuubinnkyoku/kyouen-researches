# n11 coverage census refresh: class-14338 closeout (2026-12-08 ~02:04-02:10Z gather, long-term-lane session)

Fresh union re-run of the published dup-key ledger v2 + class-closeout
planner scripts (byte-identical copies, sha-pinned below) over a NEW
raw done-marker snapshot, taken right after the class-14338 segment
(rows 1891-1945) completed on the 205th lane (`LANE14338_DONE`
01:34:31Z) and was published as the 218th-host battery kit. No new
methodology: this kit is a timestamped measurement point that
machine-verifies the queue-top closeout and refreshes the closeout
queue used for lane coordination. Verdicts are NOT consumed; every row
stays adoption-pending scratch; WIN/LOSS adjudication remains with the
chain owner. The standard 11x11 empty board and all closure classes
remain UNKNOWN.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 6,594 snapshot lines, 29 lane/battery output dirs, all
  headers unique (no duplicate sections this time), gathered
  2026-12-08 ~02:04-02:10Z in two resumable calls.
- raw gate rows 1,156 / raw third rows 1,021 / ledger coverage rows
  1,259 (ledger coverage-only, verdict not consumed); measured rows
  (union) 1,858; measured keys 1,684 of 59,962.
- same-row gate true conflicts: 0. dup groups: 3,597 (all cross-class,
  unchanged structural fact).
- closed dup-key groups: 11, all PASS node-exact, FAIL 0 (same 11
  groups as the 00:50Z census: both 14338-segment groups
  [1717,1895] and [1732,1893] were already closed there; no NEW
  closure in this window, consistent with free cross-class
  completions = 0).
- **class 14338: 55/55 rows measured, remaining_keys 0, row-secured
  AND key-secured — the second consecutive closeout-queue #1
  completion.** Row-secured classes: 28 (was 27), key-secured 28;
  free cross-class completions still 0 (key-secured-gain.txt).
- fresh closeout queue (closeout-queue.csv, active window):
  1. 30565: 6 remaining (r1068-r1074 area; 160th lane active)
  2. 6040: 12 remaining (173rd lane active)
  3. 23960: 12 remaining (212th lane active, relaunched this session,
     at r2097+ at gather time)
  4. 11641: 15 remaining (174th lane active)
  5. 25835: 21 remaining (156th lane active)
  6. 22637: 29 remaining (210th lane active, relaunched this session)
  7. 11490: 41 / 8. 34912: 48 / 9. 5160: 50 / 10. 5746: 52 /
  11. 34197: 52 / 12. 14171: 53 / 13. 23966: 53 (r2111-r2165;
     r2153 is the last free cross-check).
- pending dup groups: 247 with exactly 1 raw member, 3,339 with 0 raw
  members.

## Reproduction

Scripts are unchanged copies of the published ledger v2 kit
(`research/experiments/n11-dupkey-ledger-v2-class-planner-20261207/`):
dupkey_ledger_v2.py sha256 f935090d4350e02b48aa37aef1b483e23a6f1f6e0fa6f1ef85afa162e6d40f97,
class_planner.py 1c2b071db103192f918e0b09438835b1e04ead56e8d5f28d771658c69c958173,
gather_snapshot_v2.sh fee141738f4056a88c3f4813881839b49025647b036eb6012836f956c027a024,
gather_one_dir.sh eb3ada18b41a73a6ee53f97d791f2e309baecb4a66b473df8aafd7207fc0f747.

Static inputs are the ledger v2 kit's pinned files, sha256-verified
copies (NOT republished here, same convention as the 16686-closeout
census kit): probe-worklist.csv
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
results-170th-kit.md
868320c39a2f0f008be454b404449cb7c9dd079c8755a65baaafad5e6263e9ed,
results-180th-shv.md
1776dd8781b671af029e666f780ec5514097ee2a5a5c29a231a0ce94645ddbf1,
ledger-measured-rows.csv.part1of2
d0d611de2b1730e43bfa42ba48d115921d0af3bd18172faace6e33f1cc4bc596 /
part2of2
26ea737bdef5ab671c5d39c5ef56dcc9e25c724ce8e25a2f0596ce3ca7521add.

To reproduce the outputs from this kit:

```sh
cat input/raw-done-snapshot.txt.part1of2 input/raw-done-snapshot.txt.part2of2 \
  > input/raw-done-snapshot.txt.part1of1        # scripts glob part*
# place the four pinned static inputs above into input/
python3 scripts/dupkey_ledger_v2.py             # writes output/ledger-v2-report.txt, closed-groups.csv
python3 scripts/class_planner.py                # writes class-planner.csv, closeout-queue.csv, key-secured-gain.txt
```

**WARNING (verified footgun, this session): the concatenation step is
NOT optional.** The parts are a midpoint BYTE split, so one snapshot
line is cut in half at the boundary. Running the scripts directly on
part1of2+part2of2 silently loses that one record (measured in this
kit's own data: raw gate rows drop 1,156 -> 1,155 and class 14338
falls to 54/55, losing its row-secured status). With part1of1 present
the glob reads the intact line first and the duplicate records from
the parts collapse harmlessly (row-keyed dicts); the two boundary
fragments parse as unattributable garbage and are skipped. Following
the instructions exactly reproduces all five outputs byte-identically
(verified this session from the published blobs in a clean
directory).

verify/determinism-check.txt records that an immediate second run of
both scripts reproduced all five outputs byte-identically. Note: the
report header inside ledger-v2-report.txt says "gathered 2026-12-07
~22:30-22:45Z" — that string is hardcoded in the pinned script and
refers to the ORIGINAL ledger v2 snapshot; THIS kit's snapshot was
gathered 2026-12-08 ~02:04-02:10Z (the script was run unchanged).

## Snapshot contents / caveats (auditor notes)

- The snapshot is a MID-FLIGHT measurement: the 212th (23960) and
  210th (22637) lanes were actively computing during the gather
  (both relaunched 01:19Z by this session after the 01:10-01:19Z
  environment outage). Their sections reflect the done markers that
  existed by ~02:10Z (23960 through r2096, 22637 through r2023).
- All 29 dir headers are unique and every `==> file <==` header starts
  at line start (checked: no torn or glued lines in the published
  snapshot).

## Incidents (this session)

1. **The first gather attempt (01:52-01:57Z) hit the 290s execution
   timeout and the environment was reset mid-directory.** The
   discarded first snapshot contained (a) a torn write: the 164th
   section's r1275.done line was cut mid-content ("1 7055066 1" from
   "1 7055066 15000000") because the kill landed inside that
   file's tail output, and (b) a duplicated 164th section (the
   resume re-gathered the dir whose progress record had not been
   written). A naive sed "repair" of the torn line was attempted
   before the torn-write cause was understood.
2. **The operator then accidentally deleted that first snapshot file
   during split preparation.** Rather than reconstructing it, the
   session performed a CLEAN FULL RE-GATHER (02:04-02:10Z, two
   resumable calls, no mid-dir kill, no torn lines, no duplicate
   sections) and recomputed ALL outputs and the determinism check
   from the clean snapshot. The discarded first snapshot and its
   outputs are NOT published; everything in this kit derives from
   the clean second gather. Lesson: never repair a torn snapshot
   line in place — re-gather; and keep the original file until the
   publish split is complete.
3. Environment resets kill long single-call gathers; the
   .gather-progress.txt resume mechanism worked as designed both
   times.

## Epistemic state

All numbers above are coverage/bookkeeping measurements over raw
df-pn done markers; nodes are df-pn bookkeeping. No verdict is
consumed, no WIN/LOSS adjudication is made here, and the standard
11x11 empty board (19 roots, two-stone root {60,27}, third moves
{100,108}) and every closure class remain UNKNOWN at all times.
