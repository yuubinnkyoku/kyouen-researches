# n11 X5 current snapshot, post-LANE10237_DONE (1440z, 2026-12-16)

Session instance: 1330z long-lane session (the instance that published
`n11-185th-gateesc-xcheck-1330z-20261216`, drove the 10237 lane resume-2
(claim c5f469ba, LANE10237_DONE 14:37:21Z) and harvested it
(`n11-223rd-lane-harvest-1330z-20261216`, claim 4011f44e)). Kit labelled
**1440z** (post-DONE publication window).

Fresh whole-mount walk at **14:41Z** (6,959 marker lines, sha256 b47cd116…),
diffed against the published 1240z walk (12:33Z state, sha256 c0de406c…,
cross-checked via `evidence/walk-index-1240z-sha256.txt`). Derivation logic:
published `x5current_1240z.py` (1155z session) with 4-line diffs (INDEX/PREV
walk paths, summary tag, session label, docstring) — `scripts/x5current_1440z.py`
sha256 8a3c1de0….

## Result: X5CURRENT1440Z_OK checks=28 BAD=0 — 3 runs byte-identical (7651376d…)

**Forward-side open set GREW from 4 to 6 qualifying groups / 0 exclusions.**
Two new forward-side obligations were born from the 10237 lane harvest
(56/56 rows measured, win=0 loss=56 indef=0, two_impl 56/56 agree):

| far row | class | partner | same-cap pin (gate / third, 15M) |
|---------|-------|---------|----------------------------------|
| r4772 | 12914 | r3073 | 2 @2,846,165 / 2 @3,234,635 (pre-existing) |
| r11063 | 6475 | r3064 | 2 @2,073,229 / 2 @2,331,248 (pre-existing) |
| r12981 | 7305 | r3065 | 2 @3,180,906 / 2 @3,668,036 (pre-existing) |
| r17433 | 9435 | r3067 | 2 @3,184,828 / 2 @3,637,048 (pre-existing) |
| **r63237** | **10297** | **r3093** | **2 @2,562,127 / 2 @2,889,750 (NEW, harvest-born)** |
| **r18018** | **12200** | **r3101** | **2 @4,364,740 / 2 @5,048,801 (NEW, harvest-born)** |

Birth mechanism (r1717): the harvest's dup structure contained 7 dup pairs.
The 5 forward pairs (r3064=r11063, r3065=r12981, r3067=r17433, r3073=r4772,
r3093=r63237) leave the larger-id far row unmeasured → open; of the 2 leftover
pairs, r3087=r1515 closed without birth (both members already measured), while
r3101=r18018 leaves r18018 unmeasured → open. Net: +2 new qualifying groups.

**+174 new markers since the 12:33Z walk, all attributed, 0 gone, 0
unattributed**: 10237 lane +77, 8247 lane +31, 8816 lane +28, 4725 lane +18,
6239 lane +18, 185th gateesc bank +2. Structural invariants all hold: worklist
pin 202992f5… (63,758 rows), 3,597 dup groups, r634/r2026 groups closed,
r26286 measured.

## Intermediate corroboration (14:05Z, this session)

Between the 1240z and 1440z walks this session took an intermediate walk at
14:05Z (6,893 marker lines, sha256 0027e590…): X5CURRENT1400Z_OK checks=28
BAD=0, 3 runs byte-identical (d7dc32aa…), open set still 4 qualifying /
0 exclusions, +108 markers all attributed. Run outputs preserved as
`output/x5int-1400z-run{1,2,3}.txt`; the intermediate walk file itself is not
republished (it is bracketed by the published 13:52Z walk of the 1400z kit
and this kit's 14:41Z walk, and adds no open-set fact).

## Overlap disclosure (0840z/0855z precedent)

A parallel session (started 13:32Z, kit window 1400z) independently published
`n11-x5current-1400z-20261216` (13:52Z walk, 6,882 lines, 4 qualifying /
0 exclusions) and `n11-185th-gateesc-xcheck-1400z-20261216`. Its open set
agrees with this session's 14:05Z intermediate (4 qualifying) and is the
immediate predecessor state of this kit's 6-qualifying snapshot. Zero
conflicts across all shared facts.

## ENV_RESET death record

The execution environment reset at ~14:40:30Z killed the first post-DONE X5
run ~40s after its 14:41:08Z launch (partial 1,067B output preserved as
`output/x5run1440-1.txt.partial-ENVRESET-DEATH`). The 3 mid-flight
intermediate runs (d7dc32aa…) and all kit inputs survived; the post-DONE
runs were relaunched and completed 14:44:44–14:45:53Z (rc=0 x3). The lane
driver had already finished LANE10237_DONE 14:37:21Z before the reset.

## Epistemic state

11x11 empty board: **UNKNOWN** (unchanged). Verdicts NOT consumed; the 10237
lane's 56 rows remain adoption-pending scratch (adoption is chain-owner-only);
result=1/2 is the per-row df-pn engine result, not a board verdict. check.py/
build.py not run (no repo checkout; standing disclosure). Owner PC unreachable
(scheduled task run).

## Next obligations

1. Measure the two harvest-born far rows r63237 (class 10297) and r18018
   (class 12200) at the 15M same-cap pin (two-impl, gate+third) — these are
   the only events that can close the two new groups.
2. The 4 pre-existing far rows (r4772/r11063/r12981/r17433) remain open
   forward obligations from the 10237 lane's earlier rows.
3. Re-derive the X5 open set after every lane harvest (r1717 mechanism).
