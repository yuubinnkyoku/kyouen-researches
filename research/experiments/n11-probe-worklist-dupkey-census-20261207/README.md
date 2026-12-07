# n11 probe worklist duplicate-key census + cross-check ledger (2026-12-07)

Experiment date: 2026-12-07 (snapshot gathered ~17:59-18:04Z; census,
ledger and publication by the same long-term-lane session that
relaunched the class-6040 and class-14338 lane drivers at 17:45Z and
wrote the 17:5xZ coordination KNOWLEDGE entry).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.**

## Scope

Worklist-structure census and measurement cross-check ledger for the
pinned n11 probe worklist (probe-worklist.csv sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa, the
same pinned copy every lane staging carries; the worklist itself is
not republished here, per kit convention). Keys are `lo:hi` strings
compared as strings — never numerically: `lo` exceeds 2^53 and numeric
comparison silently conflates distinct keys (154th-session pitfall,
re-checked here: the census uses python string keys throughout).

## Part 1: census (pure worklist structure, no measurements involved)

- Worklist rows: 63,758 (rows 1..63758).
- Unique keys: 59,962. Duplicate keys: 3,597 (3,398 keys appear
  exactly twice, 199 appear exactly three times).
- Rows involved in duplicate groups: 7,393 (11.59% of the worklist).
- Consequence: measuring the worklist by unique key instead of by row
  saves 3,796 row-measurements (5.96% of the total frontier battery
  cost) once the frontier program reaches the deep worklist; the
  redundancy is concentrated in rows 2001+ (7,090 dup-involved rows
  there vs 303 in rows 1..2000).
- Frontier zone rows 1..2000: 283 duplicate groups have at least one
  member; 20 groups lie fully inside rows 1..2000; 202 groups have a
  member in the measured frontier core (rows 1..1341).

## Part 2: cross-check ledger (local lane snapshot)

Snapshot sources (gathered by `scripts/gather_snapshot.sh`): the lane
assemblers' results-gate CSVs (12 lanes, assembler re-derivations
with BAD=0 at their publish time) and the per-row `.done` /
`.third.done` markers of the in-progress lanes (driver records
`verdict nodes cap` / `verdict nodes cap pair-identical`). 731 rows
measured at snapshot time (589 in rows 704-1341, 142 in rows
1342-2000). Rows measured only by older repo kits (the rows 1..703
region) are outside this snapshot and appear as coverage gaps, not as
disagreements.

- Duplicate groups with >=2 locally measured members: **2, both PASS
  (gate verdict, gate node count, third verdict and third node count
  all identical across lanes)**, 0 FAIL:
  - `1152921779484753952:1040` rows [1298, 1841]: LOSS, gate
    3,757,641 @15M, third 4,297,223 pair-identical (r1298 via the
    198th-host 8956 CSV; r1841 via the 14295-lane done markers).
    Independently re-derives the 14295 lane README's documented
    cross-check.
  - `1153484454560268320:544` rows [1732, 1893]: WIN, gate 4,642,734
    @15M, third 5,385,620 pair-identical (r1732 via the 5535-lane
    done markers; r1893 via the 14338-lane done markers).
    Independently re-derives the 14338 lane README's documented
    cross-check.
- Pending cross-checks (exactly one measured member): **118 groups**,
  listed in `output/census-report.txt`. Notable ones whose second
  member falls in an already-staged lane: r1980 = r870 and
  r1998 = r845 (class-16686 lane, 155th/158th-kit pins), r1751 =
  r1703 (class-6040 lane), r1717 = r1895 (class-5535 lane), r668 =
  r1136 and r703 = r1137 (class-16513 lane, 205th-SHV pins).
- Upcoming-lane cross-check density (snapshot-time): 5535: 1
  expected free cross-check among its 21 unmeasured rows; 6040: 1 of
  31; 16686: 2 of 44; 16513: 2 of 53; 11641/14295/14338: 0.
- INDET-at-cap rows in the snapshot (100M-battery jurisdiction,
  listed for bookkeeping only): 735, 750, 818, 847, 985, 1079, 1112,
  1119, 1254, 1690.

## Incidents (honest record)

1. **First script version: network-mount random-access timeout.** The
   first census parsed ~9,000 raw per-pass transcript files directly
   over the knowledge mount and hit the execution-environment timeout
   twice. Fix: the snapshot gather (sequential grep over globs) plus
   local parsing; the gather step is published as
   `scripts/gather_snapshot.sh`.
2. **Parser suffix bug produced two false FAILs (found and fixed
   before publication).** The `.done`-marker parser checked
   `endswith(".done")` first, which also matches `.third.done`; the
   third values then overwrote the gate values, and the ledger
   reported r1298/r1841 and r1732/r1893 as FAIL with swapped node
   counts. Fix: check `.third.done` first. Both entries re-derived as
   PASS afterwards. This is exactly the class of false alarm a
   cross-check ledger must be audited for; the bug and its
   resolution are recorded here rather than hidden.
3. **5535-driver death misdiagnosis (no damage).** During the same
   window the 5535 lane driver was diagnosed dead from a silent
   ~8-minute 30M-escalation gap in its log; it was in fact alive and
   completed r1704 at 17:57:08Z. No relaunch was made, so no
   duplicate-driver incident occurred. Lesson (already in the lane
   READMEs): allow at least one full pass-cycle of log lag before
   diagnosing death.

## Reproduction

```
# on the lane host (knowledge mount present):
bash scripts/gather_snapshot.sh        # refreshes input/ snapshots
# from the kit root, with the pinned worklist copy:
python3 scripts/dupkey_census.py /path/to/probe-worklist.csv
```

Deterministic: two consecutive runs produce a byte-identical
`output/census-report.txt` (verified, sha256 equal). The published
snapshot in `input/` is the one the published report was generated
from; refreshing the snapshot advances the per-lane counts (the lanes
keep running) but the Part-1 census is timeless.

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes UNKNOWN at all
times. All rows adoption-pending scratch; verdicts NOT consumed;
WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping. This experiment makes no new mathematical claim: the
census is a machine-checked structural fact about the pinned
worklist, and the ledger re-derives already-documented cross-checks
from a consolidated snapshot.
