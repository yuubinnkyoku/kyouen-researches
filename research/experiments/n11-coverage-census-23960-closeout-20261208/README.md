# n11 coverage census refresh: class-23960 closeout + dup group [968,2099] closure (2026-12-08 ~03:13-03:15Z gather, long-term-lane session)

Fresh union re-run of the published dup-key ledger v2 + class-closeout
planner scripts (byte-identical copies, sha-pinned below) over a NEW
raw done-marker snapshot, taken right after the class-23960 segment
(rows 2056-2110) completed on the 212th lane (`LANE23960_DONE`
02:39:20Z) and was published as the 219th-host battery kit (and
independently re-parsed ALL PASS by the same session). No new
methodology: this kit is a timestamped measurement point that
machine-verifies the queue closeout, closes the predicted dup-key
group, and refreshes the closeout queue used for lane coordination.
Verdicts are NOT consumed; every row stays adoption-pending scratch;
WIN/LOSS adjudication remains with the chain owner. The standard 11x11
empty board and all closure classes remain UNKNOWN.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 6,984 snapshot lines, 29 lane/battery output dirs, all
  headers unique (verified: 29 `### DIR` lines, 0 duplicates), full
  reassembly of the 3 line-aligned parts byte-exact (cmp).
- raw gate rows 1,221 / raw third rows 1,086 / ledger coverage rows
  1,259 (ledger coverage-only, verdict not consumed); measured rows
  (union) 1,921; measured keys 1,747 of 59,962.
- same-row gate true conflicts: 0. dup groups: 3,597 (all cross-class,
  unchanged structural fact).
- **closed dup-key groups: 12 (was 11), all PASS node-exact, FAIL 0.
  NEW closure: [968, 2099]** (key 1152922604185583616:66560,
  class-23482 r968 vs class-23960 r2099): gate 4/4 result=2
  @4,978,251 @15M and third pair result=2 @5,656,829 @15M node-exact
  on both implementations — the closure the 219th kit predicted, now
  machine-verified by the ledger from both lanes' raw markers.
- **class 23960: 55/55 rows measured, remaining_keys 0, row-secured
  AND key-secured — the 29th secured class** (16686 27th, 14338 28th,
  23960 29th; third consecutive former closeout-queue top-3 class to
  close). Row-secured 29 == key-secured 29; free cross-class
  completions still 0 (key-secured-gain.txt).
- fresh closeout queue (closeout-queue.csv, active window):
  1. 30565: 2 remaining (r1073 in flight, r1074; 160th lane active,
     this session)
  2. 11490: 3 remaining (r1503 in flight at gather time, r1504-r1505;
     168th lane, parallel session)
  3. 6040: 11 remaining (r1770 in flight at 30M; 173rd lane active,
     this session)
  4. 11641: 15 / 5. 25835: 19 / 6. 22637: 23 / 7. 34912: 48 /
  8. 5160: 50 / 9. 5746: 52 / 10. 34197: 52 / 11. 23966: 52 /
  12. 14171: 53 / 13. 15601: 54 / 14. 14161: 55.
- pending dup groups: 258 with exactly 1 raw member, 3,327 with 0 raw
  members.
- upcoming free cross-checks remaining: 2 ([945 -> r2040, 22637
  lane], [961 -> r2153, 23966 lane]); [968 -> r2099] is now closed.

## In-flight rows at gather time (disclosed)

The snapshot is a point-in-time union: 30565 r1073 (START 03:12:29Z),
6040 r1770 (30M escalation in flight) and 11490 r1503 (START
03:09:04Z) had no .done markers when their directories were gathered,
so they count as unmeasured here.

## Gather incident (honest record): first gather destroyed by an environment snapshot revert, re-gathered clean

The first gather (03:00-03:10Z, same script, 6,948 lines, 29 dirs,
unique headers) completed and its 2-part line-aligned split verified
byte-exact reassembly; the ledger/planner first run on that snapshot
already showed the same 12 closed groups and the 23960 closeout.
Minutes later the snapshot and progress files were found REVERTED to
a mid-gather state (16 dirs, 4,192 lines, fresh mtimes) — an
environment-level knowledge-volume revert between tool calls, not a
script failure (no gather process was running; the lane drivers
survived). The reverted file was NOT repaired in place (the 0200Z
census lesson): the snapshot, progress file and parts were deleted and
a clean full re-gather was done (03:13-03:15Z, 6,984 lines, 29 dirs,
unique headers, byte-exact 3-part reassembly). All published outputs
are from the clean re-gather only; the first gather's outputs were
discarded. Lesson: after any environment reset suspicion, re-verify
the snapshot's dir count and line count against the progress file
before splitting, and re-gather rather than repair.

## Reproduction

Scripts are unchanged copies of the published ledger v2 kit
(sha256-pinned below; the ledger script's banner text still says
"gathered 2026-12-07 ~22:30-22:45Z" — that is inherited docstring
prose from the pinned script, not this kit's gather time). Inputs:
the 3 snapshot parts concatenate byte-exact to
`raw-done-snapshot.txt` (sha256 7a1b65d0027cbd98...); the probe
worklist (sha256 202992f5434aeeaa...), ledger-measured-rows.csv parts
and results-170th/180th files are the same published inputs the
0200Z census kit used (not republished here; same convention).
Run `python3 scripts/dupkey_ledger_v2.py` then
`python3 scripts/class_planner.py` from the kit root; the determinism
re-run (verify/determinism-check.txt) reproduced all five outputs
byte-identically.

## Pins (MANIFEST-sha256 covers every published file except itself)

- scripts/gather_snapshot_v2.sh fee141738f4056a88...
- scripts/dupkey_ledger_v2.py f935090d4350e02b...
- scripts/class_planner.py 1c2b071db103192f...
- input/raw-done-snapshot.txt.part1of3 43693299da498ea9...
- input/raw-done-snapshot.txt.part2of3 85cf919baebdbf3b...
- input/raw-done-snapshot.txt.part3of3 a6b723f9e87f8239...

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN at
all times. No verdict is consumed by this census; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping. check.py / build.py were not run
in this session (the repo was not fully fetched; convention
disclosure as in prior census kits). No K item was created or changed
(census precedent); the session log records the operational facts.
