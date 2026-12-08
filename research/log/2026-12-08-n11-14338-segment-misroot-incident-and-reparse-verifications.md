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

## 6. Next steps

- Monitor both relaunched drivers; on completion perform
  assemble -> consolidate -> kit -> publish (ordinal re-check against
  main before push; 218th is used, next is 219th+).
- Re-run the coverage census / class-planner: with 14338 closed
  (55/55) the planner queue-top is expected to change; confirm
  before staging the next lane.
- Resume candidates remain 16513 (20/53), 11490 (14/55), 34912
  (6/54), 5160 (5/55), 14743 (3/55), 15453/16008/23966 (not yet
  launched). r2153 (23966 lane) is the last free cross-check.
