# n11 coverage census refresh: class-23960 AND class-30565 closeouts, dup groups [968,2099] + [945,2040] closed (2026-12-08 ~03:26-03:31Z gather, long-term-lane session; repaired edition of 61283d51)

Fresh union re-run of the published dup-key ledger v2 + class-closeout
planner scripts (byte-identical copies, sha-pinned below) over a NEW
raw done-marker snapshot, taken right after the class-30565 segment
(rows 1022-1074) completed on the 160th lane (`LANE30565_DONE`
03:25:20Z) — itself immediately after the class-23960 closeout
(219th-host kit). No new methodology: this kit is a timestamped
measurement point that machine-verifies two queue closeouts, closes
two predicted dup-key groups, and refreshes the closeout queue used
for lane coordination. Verdicts are NOT consumed; every row stays
adoption-pending scratch; WIN/LOSS adjudication remains with the
chain owner. The standard 11x11 empty board and all closure classes
remain UNKNOWN.

**This is the repaired, internally-consistent edition of the census
first published as 61283d51** (see "Gather incident" below): every
published file — parts, outputs, README pins, MANIFEST — is now
regenerated from ONE clean snapshot, and the MANIFEST pins match the
published blobs exactly.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 7,080 snapshot lines, 29 lane/battery output dirs, all
  headers unique (verified: 29 `### DIR` lines, 0 duplicates), full
  reassembly of the 3 line-aligned parts byte-exact (cmp).
- raw gate rows 1,237 / raw third rows 1,102 / ledger coverage rows
  1,259 (ledger coverage-only, verdict not consumed); measured rows
  (union) 1,936; measured keys 1,762 of 59,962.
- same-row gate true conflicts: 0. dup groups: 3,597 (all
  cross-class, unchanged structural fact).
- **closed dup-key groups: 13 (was 11 at the 0200Z census), all PASS
  node-exact, FAIL 0. TWO NEW closures, both predicted in advance:**
  - **[968, 2099]** (key 1152922604185583616:66560, class-23482
    r968 vs class-23960 r2099): gate 4/4 result=2 @4,978,251 @15M
    and third pair result=2 @5,656,829 @15M node-exact on both
    implementations (the closure the 219th kit predicted).
  - **[945, 2040]** (key 1152921573594763264:16, class r945 vs
    class-22637 r2040): gate result=2 @9,116,305 @15M and third
    result=2 @10,574,340 @15M node-exact on both implementations —
    the free cross-check the 218kit-reparse session predicted from
    the 22637 lane's in-flight watch, closed here by the ledger from
    both lanes' raw markers.
- **class 23960: 55/55 rows measured, remaining_keys 0, row-secured
  AND key-secured — the 29th secured class. class 30565: 53/53 rows
  measured, remaining_keys 0, row-secured AND key-secured — the 30th
  secured class.** Row-secured 30 == key-secured 30; free
  cross-class completions still 0 (key-secured-gain.txt).
- fresh closeout queue (closeout-queue.csv, active window):
  1. 11490: 2 remaining (r1504 in flight, r1505; 168th lane active,
     this session, relaunched 03:26:26Z after its driver died with
     the earlier session at ~03:09Z)
  2. 6040: 10 remaining (r1771 in flight at 30M; 173rd lane active,
     this session)
  3. 22637: 12 remaining (210th lane active, parallel session;
     r2040/r2041 measured since the last census)
  4. 11641: 15 / 5. 25835: 19 / 6. 34912: 48 / 7. 5160: 50 /
  8. 5746: 52 / 9. 34197: 52 / 10. 23966: 52 / 11. 14171: 53 /
  12. 15601: 54 / 13. 14161: 55.
- pending dup groups: 261 with exactly 1 raw member, 3,323 with 0 raw
  members.
- upcoming free cross-checks remaining: 1 ([961 -> r2153, 23966
  lane]); [968 -> r2099] and [945 -> r2040] are now closed.

## In-flight rows at gather time (disclosed)

The snapshot is a point-in-time union: 11490 r1504 (START
03:30:20Z), 6040 r1771 (30M escalation in flight) and 22637's
in-flight row had no .done markers when their directories were
gathered, so they count as unmeasured here.

## Gather incident (honest record): two foreign rewrites of the working directory; final clean re-gather after the 30565 closeout

1. The first gather (03:00-03:10Z, 6,948 lines, 29 dirs, unique
   headers) completed and its 2-part line-aligned split verified
   byte-exact reassembly. Minutes later the snapshot and progress
   files were found REVERTED to a mid-gather state (16 dirs, 4,192
   lines, fresh mtimes) — an environment-level knowledge-volume
   artifact between tool calls, not a script failure (no gather
   process was running; the lane drivers survived). The reverted
   file was NOT repaired in place (the 0200Z census lesson): it was
   deleted and cleanly re-gathered (03:13-03:15Z, 6,984 lines).
2. That second gather's snapshot and parts were then REWRITTEN a
   second time (~03:16Z) by a parallel session working the same
   directory (a fresh re-gather + re-split, 6,988 lines) whose
   replica of the shared knowledge volume lagged this session's own
   lane writes (it was MISSING this session's 30565 r1071/r1072
   done markers, written 03:10-03:12Z and present in this session's
   03:13-03:15Z gather). The first publication (61283d51)
   consequently shipped parts from the parallel session's snapshot
   against a MANIFEST pinning this session's split and outputs
   computed from the 6,984-line snapshot — internally inconsistent
   (the stale-pin defect class of the 213th kit, ad42cc24).
3. Repair: after the 30565 closeout (03:25:20Z), this session
   performed one final clean gather from its own — most current —
   view (03:26-03:31Z, 7,080 lines, 29 dirs, unique headers,
   byte-exact 3-part reassembly), re-ran both scripts, and pushed
   this fully consistent edition. All published outputs are from
   the final clean gather only; the earlier gathers' outputs were
   discarded. Lessons: (a) after any environment reset suspicion,
   re-verify the snapshot's dir count and line count against the
   progress file before splitting, and re-gather rather than
   repair; (b) on this shared-volume setup, a census working
   directory can be rewritten by a parallel session at any moment —
   publish only from a just-verified snapshot, and treat
   line-count/dir-count drift between split and push as a
   stop-and-re-gather signal.

## Reproduction

Scripts are unchanged copies of the published ledger v2 kit
(sha256-pinned below; the ledger script's banner text still says
"gathered 2026-12-07 ~22:30-22:45Z" — that is inherited docstring
prose from the pinned script, not this kit's gather time). Inputs:
the 3 snapshot parts concatenate byte-exact to
`raw-done-snapshot.txt` (116,197 bytes); the probe worklist (sha256
202992f5434aeeaa...), ledger-measured-rows.csv parts and
results-170th/180th files are the same published inputs the 0200Z
census kit used (not republished here; same convention). Run
`python3 scripts/dupkey_ledger_v2.py` then
`python3 scripts/class_planner.py` from the kit root; the
determinism re-run (verify/determinism-check.txt) reproduced all
five outputs byte-identically.

## Pins (MANIFEST-sha256 covers every published file except itself)

- scripts/gather_snapshot_v2.sh fee141738f4056a88...
- scripts/dupkey_ledger_v2.py f935090d4350e02b...
- scripts/class_planner.py 1c2b071db103192f...

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN at
all times. No verdict is consumed by this census; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping. check.py / build.py were not run
in this session (the repo was not fully fetched; convention
disclosure as in prior census kits). No K item was created or
changed (census precedent); the session log records the operational
facts.
