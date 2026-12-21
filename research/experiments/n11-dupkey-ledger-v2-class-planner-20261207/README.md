# n11 dup-key cross-check ledger v2 + class-closeout planner (2026-12-07 ~22:20-23:00Z snapshot)

Experiment date: 2026-12-07 (long-term-lane session; snapshot gathered
22:30-22:45Z, analysis and publication by the same session). This is a
point-in-time verification and planning record, not a host kit (no
host ordinal consumed; same precedent as the dupkey census, the
coverage-census union and the class-14295 re-parse).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed here; every row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn bookkeeping. The 160th ledger's verdict column is used
coverage-only, exactly as in the union census.**

## What this adds over the two 2026-12-07 predecessors

1. Over the dupkey census (18:04Z snapshot, 2 closed groups): the raw
   snapshot is ~4.5 hours later, so 8 more duplicate-key groups have
   two raw-measured members; all are closed here.
2. Over the union coverage census (gate-only, best-cap dup check,
   10 groups PASS): this ledger checks the **third implementation
   independently** (6 of the 10 closed groups carry third records on
   both members; all third node-exact), formalizes the cap-asymmetry
   pair rule (different caps, same verdict -> verdict-only PASS;
   nodes are not compared across caps), and gives the full pending
   taxonomy instead of a single count.
3. New: a **class-closeout planner** (per-class row/key coverage,
   closeout queue ranked by remaining unmeasured keys, and the
   key-secured vs row-secured comparison).
4. New: the raw-marker path of the **209th-class16513 fresh
   re-measurement cross-check** (13/13 gate node-exact vs the
   143rd-gate-lane originals, including 5 rows where the 15M->30M
   escalation reproduced identically - same escalated cap and same
   node count), complementing the union census's 13/13 against the
   143rd battery assembler CSV.

## Sources (all read-only; pinned under input/)

Publication note: files larger than ~55KB are published as
`<name>.partNofM` chunks, each safely under the ~64KB single-call
transfer cap that truncated the 213th kit's raw transcript (see the
battery-kit transfer-truncation audit, commit 4004bfa). Concatenating
the parts of one file in sorted order reproduces the original
byte-exactly; both scripts rejoin chunks automatically.

- `input/raw-done-snapshot.txt.part*of2`: every `rNNN.done` /
  `rNNN.third.done` marker of the 26 lane dirs + 3 indef-100m battery
  dirs listed in `scripts/gather_snapshot_v2.sh`, gathered
  22:30-22:45Z (2,049 markers, 1,082 distinct rows with gate
  records, 946 with third records). The knowledge mount lags the
  host: lanes kept running after the gather, so later host state is
  not reflected here.
- `input/results-170th-kit.md`, `input/results-180th-shv.md`: the
  same published 100M-kit result files the union census parses.
- `input/ledger-measured-rows.csv`: the published 160th
  verdict-consolidation ledger, coverage-only (verdict column not
  consumed), 1,259 worklist rows covered.
- `input/results-216th-published.csv`: the 216th host kit's published
  `output/results-gate-14295.csv`, fetched from main; sha256
  `b10745784baea6efad3de15d1947c5fc492ee465037fd18deef0d5c1dab50e40`
  matches the 216th kit MANIFEST-sha256 line byte-exactly.
- The pinned probe worklist (sha256
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`)
  is read from the lane input copy; not republished here, per kit
  convention.

## Results

### Part 1: dup-key two-impl cross-check ledger (`output/ledger-v2-report.txt`, `output/closed-groups.csv`)

- Same-row gate true conflicts across all sources: **0**.
- Provenance anchor A (reproducible from this kit's published
  inputs): rows 1836-1890 of the snapshot match the repo-published
  216th kit CSV **55/55 gate+third exact** (verdict, nodes, cap on
  both implementations); the pinned copy's sha256 matches the 216th
  kit's MANIFEST-sha256 line.
- Provenance anchor B (session-recorded; input not republished): the
  snapshot's gate table agrees with the parallel census session's
  22:20Z union dump on **1,071/1,071** shared rows, 0 mismatches,
  with **11 snapshot-only** rows (post-22:20Z lane completions in the
  14338/16686/16513/22637/23960 lanes). The 22:20Z dump is transient
  local state of that session; the check re-runs automatically if
  its chunked parts are placed next to the kit (see the script).
- Duplicate-key groups (>=2 worklist rows): 3,597. **Closed (>=2 raw
  gate members): 10, all PASS node-exact, 0 FAIL**; 6 of the 10 have
  third records on both members, all third node-exact:
  - `[560, 1264]` LOSS gate 2,314,940 @15M (120th lane vs 164th-12857
    lane; cross-era agreement)
  - `[580, 628]` LOSS gate 2,208,019 @15M (143rd-gate-lane internal)
  - `[613, 1271]` LOSS gate 1,800,555 @15M (143rd vs 164th-12857)
  - `[668, 1136]` WIN gate 5,638,052 / third 6,602,327 @15M (143rd +
    209th-16513 vs 162nd-34263; three-lane agreement on the key)
  - `[703, 1137]` WIN gate 3,306,094 @15M (143rd vs 162nd-34263)
  - `[870, 1980]` LOSS gate 2,790,916 / third 3,151,299 @15M
    (153rd-19749 vs 208th-16686)
  - `[1298, 1841]` LOSS gate 3,757,641 / third 4,297,223 @15M
    (165th-8956 vs 199th-14295; re-derives the 14295 lane README
    cross-check)
  - `[1703, 1751]` WIN gate 2,902,082 / third 3,349,407 @15M
    (172nd-5535 vs 173rd-6040)
  - `[1717, 1895]` LOSS gate 1,738,765 / third 1,964,626 @15M
    (172nd-5535 vs 205th-14338)
  - `[1732, 1893]` WIN gate 4,642,734 / third 5,385,620 @15M
    (173rd-6040 vs 205th-14338; re-derives the 14338 lane README
    cross-check)
- Pending groups: **224** with exactly one raw member (155 of them
  have the second member covered only ledger-side, i.e. pre-lane
  measurements whose raw records are not in the scanned lane dirs and
  whose ledger verdicts are not consumed here); **3,363** with no raw
  member yet. The 224-row pending list is in the report; the 3,363
  0-raw list is omitted (fully derivable from the pinned worklist
  dup-key map plus the published measured-set inputs) and only its
  count is recorded.
- Upcoming free cross-checks (the unmeasured partner row falls in a
  currently-staged/running lane segment): **4** -
  `[845 -> r1998 (16686 lane)]`, `[945 -> r2040 (22637 lane)]`,
  `[961 -> r2153 (23966 lane)]`, `[968 -> r2099 (23960 lane)]`
  (`output/upcoming-crosschecks.txt`).

### Part 2: 209th-class16513 re-measurement vs 143rd originals (`output/16513-remeasure-check.txt`)

13 common rows (655-669 minus 660/666) measured by both the
143rd-gate-lane (original) and the 209th-class16513 lane (fresh cold
re-run): **13/13 gate node-exact** (verdict, nodes, cap), including
**5 rows where the 15M->30M escalation reproduced identically** on
both sides. The 143rd side predates the third-impl protocol, so
third comparison is not applicable there.

### Part 3: class-closeout planner (`output/class-planner.csv`, `output/closeout-queue.csv`, `output/key-secured-gain.txt`)

- Measured rows at snapshot: **1,785** (1,082 raw + 703 ledger-only);
  measured keys: **1,611 of 59,962**.
- Classes: 789. **Row-secured: 26. Key-secured: 26.** No class is
  key-secured without being row-secured, so cross-class duplicate
  measurements have not yet bought any class for free - but see the
  structural fact below for why they will later.
- **Structural fact: all 3,597 duplicate-key groups are
  cross-class** (no duplicate key ever has two rows in the same
  serving class). Consequences: (a) the 3,796-row key-addressed
  saving counted by the dupkey census can only be harvested by a
  scheduler that measures keys across classes, and (b) from now on,
  every class closeout should check whether its remaining keys are
  being measured anyway inside another class's segment.
- Closeout queue head (remaining unmeasured keys):
  class 16686 (4 keys: rows 1996-2000), 14338 (8: rows 1938-1945),
  30565 (16: rows 1059-1074), 6040 (18), 11641 (21), 25835 (32),
  23960 (34), 22637 (36), 11490 (41), 34912 (48), 5160 (50), 5746
  (52). Of each class's remaining rows, the count whose key is shared
  with another class's row: 16686: 1, 30565: 6, 6040: 3, 23960: 15,
  22637: 15, 25835: 11, 11641: 1, 11490: 4, 5160: 3 - measuring the
  partner row instead can save those measurements if the partner
  segment is scheduled anyway.

### Part 4: ledger-vs-worklist consistency check (`output/ledger-vs-worklist-check.txt`)

Follow-up check (same session, after the 3-commit publication): all
1,259 ledger-measured rows that carry a probe_order were matched
against the pinned worklist (`input/probe-worklist.csv`, sha256
202992f5...) on (lo:hi key, legal, serving_class). Result:
**1,259/1,259 agree on all three fields** - 0 key mismatches, 0
legal mismatches, 0 serving_class differences. The ledger's
row->key attribution is therefore consistent with the worklist the
lanes actually consumed, so the Part 1 cross-check groups and the
Part 3 planner queue rest on verified row/key/class data.

### Part 5: reproducibility re-run (`output/rerun-determinism.txt`)

Second follow-up (commit 5): the published kit was copied to a
clean directory, output/ emptied, and both published scripts re-run
from the published chunked inputs only. **All five script outputs
are byte-identical to the published files (5/5, cmp)**, and the
re-run stdout reproduces every headline number (3,597 groups, 10
closed / 10 PASS node-exact / FAIL 0, 224 pending, 1,785 measured
rows, 1,611 keys, 26 == 26 secured, queue head 16686 with 4
remaining keys). The kit is self-contained and deterministic; the
only session-recorded (non-republished) item remains the 22:20Z
union-dump cross-check, as disclosed above.

## Incidents (honest record)

1. Two execution-environment timeouts during the first gather
   attempt (a single mount-wide pass over all lane dirs, and then a
   29-dir sequential loop in one command) - the same forbidden
   pattern the dupkey census recorded (wide mount reads inside one
   long-running command). Fix: batched per-directory gathers
   (scripts/gather_snapshot_v2.sh, ~0.2s per file open on the busy
   mount; 8 batches of 3-5 dirs). No measurement data was lost; the
   .done markers are host artifacts untouched by this session.
2. First version of the 16513 re-measurement comparison printed
   13/13 as DIFF because it required third records on both sides;
   the 143rd side predates the third protocol. Fixed to compare gate
   records (the only comparable ones) and to state the third-side
   limitation explicitly.

## Reproduction

```
bash scripts/gather_snapshot_v2.sh     # refreshes input/raw-done-snapshot.txt
python3 scripts/dupkey_ledger_v2.py    # Part 1 (+ anchors)
python3 scripts/class_planner.py       # Part 3 (Part 2 is a small
                                       # standalone check recorded in
                                       # output/16513-remeasure-check.txt)
```

Both scripts read only `input/` and write only `output/`;
deterministic given the pinned inputs (the worklist sha256 is
asserted at startup). This session ran as a scheduled task without
host access: the snapshot is the knowledge-mount state at gather
time, which lags the host lanes; refreshing the gather advances the
per-lane counts but the closed-group results above are pinned to the
published inputs.

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed; this is a measurement and
planning record only.

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes UNKNOWN at
all times. All rows adoption-pending scratch; verdicts NOT consumed;
WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping. No new mathematical claim is made here: the ledger is a
machine-checked consistency record over already-published raw
measurements, and the planner is coverage bookkeeping.
