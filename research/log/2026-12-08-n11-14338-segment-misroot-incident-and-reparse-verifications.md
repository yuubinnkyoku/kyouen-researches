# n11 session log: 14338 segment closeout + 218th kit, mis-root push incident and full repair, 213th/217th kit independent re-parse verifications, stalled-lane relaunches

Session: 2026-12-08 long-term-lane session (~00:30-02:00Z). Repo main
re-fetched at session start and re-checked before every push (parallel
sessions run hourly).

**Epistemic status (unchanged): standard 11x11 empty board UNKNOWN.
19 roots, two-stone root {60,27}, third move {100,108}, S2 and every
closure class are UNKNOWN at all times. No verdict is consumed by
anything below; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## 1. class-14338 segment 1891-1945 closed: 218th host kit published

- Lane LANE14338_DONE 01:34:31Z Dec 8 (final driver generation launched
  00:58:58Z by a parallel session; 9 driver generations total, every
  death an inter-session environment-reset wave, all relaunches
  resume-safe, no duplicate-driver incident).
- 55/55 rows measured: **7 WIN [1893, 1894, 1898, 1901, 1940, 1941,
  1942], 48 LOSS, 0 INDET**; two-implementation agreement 55/55;
  assembler BAD=0; one 30M escalation (r1942: 15M 4/4 INDET -> 30M
  result=1 @17,980,263 gate / @21,028,610 third).
- Cross-segment duplicate groups both closed node-exact:
  r1893=r1732 (class-6040 lane) reproduced byte-exact across hosts;
  **r1895=r1717 forward prediction confirmed**: r1895 was measured
  first (result=2 @1,738,765 gate / @1,964,626 third) and the
  class-5535 lane later published r1717 with exactly the same values.
  The dup-key ledger closes both groups on its next run.
- Kit published (correct path) as commits cc4866c5 / 0a0af03b /
  eeb31615 under
  `research/experiments/n11-class14338-segment-1891-1945-battery-two-hundred-eighteenth-host/`
  (70 files: README, queue, MANIFEST-sha256, input x57, output x7,
  scripts x4). check.py / build.py not run (repo not fully fetched;
  convention disclosure as in prior lane kits).

## 2. INCIDENT: 218th-kit mis-root push, and the full repair

**What happened.** The first publication attempt of the 218th kit
(commits 5a67b03a / a829ea6f / 2c11d548) supplied push_files paths
WITHOUT the experiment-directory prefix. All 70 kit files landed at
the repo ROOT instead of the experiment directory. The generated kit
README.md overwrote the repo's root README.md.

**Damage.** Root gained stray `queue.txt`, `MANIFEST-sha256`,
`scripts/{assemble,consolidate,gen_manifest,lane14338}` (4 files),
`input/` (55 per-row CSVs + k18.input.csv + rows1891-1945-facts.txt =
57 files), `output/` (7 kit files), and root README.md was replaced
by the kit README.

**Repair (all commits on main, this session).**

1. aa10c571: restored root README.md byte-identical to its
   pre-incident content (the state at 3179459f).
2. cc4866c5 / 0a0af03b / eeb31615: republished the complete kit at
   the CORRECT path (3 commits, same 70 files).
3. 909b7bf3 (queue.txt), 9617400e (MANIFEST-sha256),
   f0a66cef/4be97303/7d02b079/ae71aa89 (4 scripts),
   7e59164a..dc952d88 (55 input rows), 505ea3d3 (k18.input.csv),
   7b9fbe27 (rows1891-1945-facts.txt),
   05df21fc..a7fa4bf6 (7 output files): removed all 69 stray root
   files, one delete_file commit each, uniform message
   "root-stray cleanup (218th-kit mis-root incident): remove stray
   root <path>".
4. Post-repair verification: repo root listing is back to the
   pre-incident set (no input/, no stray queue/MANIFEST/scripts
   files); output/ is back to its 11 pre-existing entries only.

**Lesson (operational rule going forward).** push_files paths must
always carry the full experiment-directory prefix; after any
multi-file kit push, list the repo root and diff against the
expected root set before considering the push done. The 64KB
single-file cap and midpoint-split convention are unchanged.

## 3. 217th host kit (class-16686) independent re-parse verification: ALL PASS

Commit ef448af2
(`research/experiments/n11-class16686-battery-published-raws-reparse-20261208/`
+ this log's sibling). From the PUBLISHED kit blobs only: MANIFEST
9/9 pins sha-exact, 55/55 gate rows re-parsed 4/4 node-exact, k18cal
expectations matched, third A/B node-identical 55/55, results CSV
cross-checked, tally win=4 [1948,1949,1982,1998] / loss=51 /
indef=0 PASS. Dup anchors r1980=r870 and r1998=r845 re-derived and
consistent.

## 4. 213th host kit (class-5535) independent re-parse verification: ALL PASS + stale-pin defect found and repaired

Commit 3179459f
(`research/experiments/n11-class5535-battery-published-raws-reparse-20261208/`).
From the published kit: 55/55 gate rows re-parsed, tally win=9
[1672,1692,1693,1694,1696,1703,1704,1709,1722] / loss=45 /
indef=[1690] PASS (r1690 remains covered by the 211th indef-100m
battery kit), input/scripts 61 files blob-vs-lane-local identical,
output raws byte-identical to lane-local.

**Defect found:** the published MANIFEST-sha256 pinned README.md as
9f663f3f7618466a... while the actual file (edited by repair commit
b04cacd4, which did not regenerate the pin) hashes to
d8b0725c96387b3e.... Repaired by ad42cc24 (MANIFEST re-pin). Lesson:
any commit that edits a kit file must regenerate the kit MANIFEST
pin for that file.

## 5. Stalled lanes relaunched (212th class-23960, 210th class-22637)

Both lanes were found dead after the 01:10-01:19Z environment
outage; relaunched 01:19Z (setsid nohup nice -n 19, 2 cores, deadline
+3h, pin re-verified: bin 36542394eb3f7ab0, third 08ea958ff59c3234,
worklist 202992f5434aeeaa). Relaunch notes appended to both lane
READMEs; no duplicate drivers (SKIP guards confirmed). Alive and
progressing at 01:50Z: 23960 at r2090 (gate passes), 22637 at r2023
(30M escalation pass in flight).

## 6. Coverage census refresh: class-14338 closeout confirmed (kit published)

Fresh gather (02:04-02:10Z, 29 dirs, 6,594 lines) + unchanged pinned
ledger v2 / class-planner scripts; determinism re-run byte-identical;
kit published as 5 commits (296b8d62..1e645ed9) at
`research/experiments/n11-coverage-census-14338-closeout-20261208/`
(13 files, MANIFEST-pinned; all published blobs verified
byte-identical to the local kit after push).

- **class 14338: 55/55 rows measured, remaining_keys 0, row-secured
  AND key-secured — 28th secured class, second consecutive
  closeout-queue #1 completion.**
- raw gate rows 1,156 / third 1,021 / measured rows 1,858 / measured
  keys 1,684 of 59,962; same-row gate conflicts 0; closed dup groups
  11 (unchanged; both 14338 groups [1717,1895] and [1732,1893] were
  already closed at the 00:50Z census; no new closure, free
  cross-class completions still 0).
- Fresh closeout queue: 30565 (6 remaining, active) > 6040 (12,
  active) > 23960 (12, ours, active) > 11641 (15, active) > 25835
  (21, active) > 22637 (29, ours, active) > 11490 (41) > 34912 (48)
  > 5160 (50) > 5746/34197 (52) > 14171 (53) > 23966 (53,
  r2111-r2165, r2153 last free cross-check).

Census incidents (disclosed in the kit README): the first gather
(01:52-01:57Z) hit the 290s timeout with a mid-directory kill,
producing a torn write (r1275.done line cut mid-content) and a
duplicated 164th section; a naive sed repair was attempted before the
torn-write cause was understood; the snapshot file was then
accidentally deleted during split preparation. Resolution: clean
full re-gather (no torn lines, no duplicates), all outputs and the
determinism check recomputed from the clean snapshot; the discarded
first gather is not published. Lessons: never repair a torn snapshot
line in place (re-gather), and keep the original file until the
publish split is complete.

## 7. class-11490 lane (168th) relaunched

Found dead (last activity 22:40Z Dec 7); relaunched 02:13:12Z
(setsid, deadline +3h) after pin re-verification (bin
36542394eb3f7ab0, third 08ea958ff59c3234, worklist 202992f5434aeeaa).
SKIP guards confirmed (r1463/r1464 skipped); computing r1465 at
launch. Relaunch note appended to the lane README. Queue position:
rank 7, 41 remaining keys.

## 8. Independent verification of the 218th kit by a parallel session

A parallel session published
`research/experiments/n11-class14338-battery-published-raws-reparse-20261208/`
(b1fedee4): ALL PASS (70/70 MANIFEST pins incl. lane-local input
identity, 55/55 gate 4/4 node-exact, r1942 30M escalation reproduced,
third pairs identical, two-impl 55/55, CSV field-exact 55/55, tally
win=7/loss=48/indef=0; dup groups r1893=r1732 and r1895=r1717 closed
node-exact vs partner lane raws).

## 9. class-23960 segment 2056-2110 CLOSED: 219th host kit (two-session closeout race, disclosed)

- LANE23960_DONE 02:39:20Z (final driver generation 02:00:33Z by a
  parallel session; this session's 01:19Z generation drove r2075-r2092
  before dying in the ~01:58Z reset). 55/55 rows: **2 WIN [2065,
  2102], 53 LOSS, 0 INDET**; two_impl 55/55; BAD=0; one 30M
  escalation r2067 (result=2 @17,754,847 gate / @20,636,567 third).
- **r2099 = r968 dup closure CONFIRMED node-exact (gate+third)**:
  r2099 gate 4/4 result=2 @4,978,251, third pair result=2 @5,656,829
  pair-identical — byte-exact reproduction of the 154th-class23482
  lane's r968 across hosts and implementations. The ledger closes
  group [968, 2099] on its next run. r2086=r2047 forward cross-check
  stays pending the 22637 lane; r2065=r6 and r2107=r73 are first
  measurements (no anchor).
- **Closeout race (honest record)**: this session claimed assemble
  ownership in the lane README at 02:45Z and assembled/consolidated
  (BAD=0), but a parallel session independently assembled the same
  lane (identical tally) and began publishing the 219th host kit
  first (f67abc3e: README + MANIFEST + 28 inputs). Lane-README
  ownership notes are LOCAL and invisible to parallel sessions —
  the lesson is that ownership claims must be a repo commit to be
  effective. This session then completed the kit at the same path
  (6e51ede6 core, 910715a1 inputs r2083-r2110 + facts, 99ccef6d
  outputs); the two sessions' inputs were verified byte-identical,
  and the final published kit verifies 70/70 files byte-identical
  to the MANIFEST. The two independent assembles agreeing on all 55
  rows is itself a double-verification of the closeout.
- Kit path:
  `research/experiments/n11-class23960-segment-2056-2110-battery-two-hundred-nineteenth-host/`.
- Lane log caveat (disclosed in the kit README): the log begins at
  20:46:10Z Dec 7 mid-lane, so at least one early driver generation's
  log entries were lost (likely a truncation during a reset); the
  per-row guards and replay transcripts carry the ground truth.

## 10. CORRECTION: the aa10c571 root-README restore was TRUNCATED (found and fixed by a parallel session)

This session's earlier claim that aa10c571 restored root README.md
"byte-identical" was WRONG: the restore source was read through
file_system.read_file, whose 64KB cap truncated the 79,102-byte file
to 62,789 bytes. A parallel session discovered this (65d539aa
diagnosis), proved push_files CAN deliver a 79,102-byte single file
(transport cap test, since removed: 8637de5c/e4f790e0), and restored
the full content (48b8bc94; their log section 4 at 11227b1e). Current
root README.md verified 49,965 chars with the proper ending. Lesson:
a restore sourced through read_file must check was_truncated and
compare lengths against the original blob, or split the read.

## 11. Next steps

- Monitor the remaining drivers (22637 at r2027, 11490 at r1491 at
  ~02:55Z; both alive); on completion assemble -> consolidate -> kit
  -> publish (ordinal re-check against main before push; 219th is
  now used, next is 220th+; PUBLISH the ownership claim as a repo
  commit before assembling).
- Queue-top 30565 (was 6 remaining at the census) belongs to another
  session's active lane; do not duplicate.
- Remaining resume candidates: 34912 (48), 5160 (50), 5746/34197
  (52), 14171 (53), 23966 (53; r2111-r2165, r2153 last free
  cross-check), 15453/16008 (not yet staged). The 16513 lane's
  remaining rows are coverage-redundant (class already row+key-secured
  per the census) but provide fresh raw cross-checks if resumed.
- Re-run the coverage census after 23960/30565 closeouts to confirm
  the new queue-top and the [968, 2099] ledger closure.
