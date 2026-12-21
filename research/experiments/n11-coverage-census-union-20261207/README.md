# n11 coverage census, union of all sources (2026-12-07 ~21:1xZ): 1,737 measured rows, INDET=0, true conflicts=0, contiguous measured prefix rows 1..989, 21 gaps (573 rows) inside the active window 1..2165, per-class secured coverage 25/789 classes fully measured

Experiment date: 2026-12-07 (~20:46-21:1xZ session). Long-term lane.
This is a point-in-time census snapshot, not a host kit (no host
ordinal consumed; same precedent as the dupkey census and the
lane-scope census snapshot3, commit `29c2f0e9`).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed here; every row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn bookkeeping.**

## What this census adds over the lane-scope census (snapshot3)

The published snapshot3 census (commit `29c2f0e9`) scans the lane-era
raw sources: lane `output/r*.done` markers, the three indef-100m
battery dirs, and the two exploratory-100m kits (1,005 rows at its
20:55Z snapshot). It deliberately does not count the pre-lane era.

This union census adds the fourth source:

4. the **published verdict-consolidation ledger** (160th host,
   `research/experiments/n11-verdict-consolidation-ledger-one-hundred-sixtieth-host/`,
   second-host verified by the 161st kit), used **coverage-only**:
   a row counts as measured if the ledger attributes any source to
   it (e.g. `r544end.cache`, the chain solver-trusted S5 state at the
   r544 end, 7,760 verdicts, sha-pinned in the ledger kit). The
   ledger's verdict column is NOT consumed, re-published, or
   cross-checked here; raw gate results in this census come only
   from the lane-era sources.

## Sources (all read-only)

1. lane dirs `_n11-*-lane/output/rNNN.done` (gate 4-pass batteries;
   superseded stagings such as `_n11-207th-class16686-lane` contribute
   nothing because they were never run)
2. 100M batteries: 188th (r1254), 189th (r818, r847), 211th (r1690)
3. 100M kits: 170th (r735, r750, r985; parsed from the results.md
   gate bullet lines `- rNNN: `legal,0,100000000,verdict,nodes``) and
   180th published SHV (r1079, r1112, r1119)
4. ledger `measured-rows.csv` (coverage-only, see above)

Supersession rule (as in snapshot3): a lower-cap INDET record
superseded by a higher-cap resolution is benign budget escalation;
true conflicts are nonzero-verdict disagreements or same-cap
(result, nodes) mismatches. Fail-closed: any conflict would be
printed and would break the claims below.

## Results (union-census2-out.txt, 21:1xZ snapshot; union-census-out2.txt is the 20:58Z earlier snapshot)

- worklist: 63,758 rows, 59,962 unique (lo,hi) keys (pinned copy,
  sha256 `202992f5...fdb0aa`)
- measured rows (union): **1,737** = 1,031 with raw gate results +
   706 ledger-only coverage rows
- WIN=263 LOSS=768 **INDET=0** (all ten historical INDET@30M rows
  resolved at 100M, per-row sources confirmed)
- **true conflicts: 0**
- dup-key groups with >=2 raw measurements: 10 checked, **10/10 PASS
  node-exact**, 0 FAIL
- unique keys with >=1 measurement: 1,563 of 59,962 (2.61%)
- **contiguous measured prefix: rows 1..989**
- gaps inside the active window 1..2165: 21 gaps, 573 rows, largest
  1453..1670 (218 rows; the staged-never-run 169th/170th/171st
  lanes), middle gap 990..1021 + 1058..1074 (49 rows; the incomplete
  156th-25835 and 160th-30565 lanes are the only thing between the
  campaign and a contiguous prefix of 1..1074)
- **per-class secured coverage (first tally): 789 serving classes in
  the worklist; 25 fully measured, 111 partial, 653 untouched;
  1,290 worklist rows live inside fully-measured classes**
  (fully measured: 1518, 2634, 5535, 5687, 5690, 5830, 8106, 8785,
  8811, 8956, 10968, 12643, 12857, 13758, 14103, 16131, 16513,
  16901, 16930, 19749, 23482, 23964, 31600, 34263, 34948)
- first row-level union dump: `output/measured-rows-union.csv`
  (row, key, legal, serving_class, res, nodes, cap, source;
  ledger-only rows have empty res/nodes/cap)

## Independent cross-check recorded in the same session

The 209th-class16513 lane (rows 651-703, an independent fresh-cold
re-measurement driven by a parallel session) had 13 rows complete at
~20:45Z; all 13 (r651-r663) match the published 143rd gate battery
assembler CSV verdict-, node- and cap-exactly (13/13, all WIN).

## Implementation note

The 170th kit's `output/results.md` is Markdown bullet format
(`- r735: `95,0,100000000,1,32945919``); a regex expecting
`^rNNNx100m,...` matches nothing in that file and leaves rows
735/750/985 wrongly INDET. The fixed parse is in section 3 of
`scripts/union_census.py`. (The published snapshot3 census parses the
170th kit from its raw gate transcripts instead, which is stronger;
the note here is only about the results.md format.)

## Reproduction

`python3 scripts/union_census2.py` (paths are absolute to the
knowledge mount; the scan takes minutes on a busy mount). Outputs are
point-in-time: lanes keep measuring while the census runs.

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed; this is a measurement record
only.
