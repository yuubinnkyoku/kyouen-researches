# n11 coverage census 0830Z plan-align edition: 58 row-secured classes (18683/19299/20417 secured), 0 WIN/LOSS conflicts â and the NEW plan-alignment measurement: the probe worklist addresses only 5,102 of the 31,859 frozen-update8-required S5s (16.0%)

Eleventh census edition (0415Z / 2100Z(12-09) / ... / 0415Z(12-12)
lineage), run by the 2026-12-13 ~08:06Z long-term-lane session (which
launched the class-4137 lane, claim 955305ac; the lane was taken over
at ~08:45Z by the next session after this session's container was
wiped, commits 9978e209 / b69fd0af - this census is read-only and
does not touch the lane).
Two outputs in one kit:

1. the regular fresh census (gather v3 + pinned v4 parsers) over the
   post-19299/20417 measured set â 68 marker-carrying sections,
   15,543 snapshot lines;
2. the NEW plan-alignment measurement (scripts/plan_align.py): the
   first machine-checked join of the frozen update8 joint plan's
   required-S5 union with the probe worklist, the dependency graph,
   and the census measured set. This answers a question the 0415Z
   census README explicitly left to "a future census session" â
   whether the closeout-queue lane program advances the 19-root
   plan, and how much of the plan it can even reach.

Verdicts are NOT consumed; every row stays adoption-pending scratch;
WIN/LOSS adjudication remains with the chain owner. The standard 11x11
empty board and all 19 central-reply roots remain UNKNOWN.

## Census results (output/, determinism PASS, see verify/)

- snapshot: 15,543 lines / 68 sections / 90 DIRS entries (0415Z
  edition + 6 new marker-carrying dirs: 18683/19299/20417/20423/4137
  lanes + r6687 twoimpl60m battery). Snapshot integrity vs live dirs:
  65/68 byte-exact; the 3 exceptions are the in-flight lanes
  (20423 @0755z session, 4137 @this session, 16513 @its owner) which
  appended new r*.done markers after gather time â the snapshot is the
  pinned point-in-time record (verify/integrity-run.log).
- raw gate rows 2,629 / ledger-only 667 / measured rows (union) 3,296 /
  measured keys 3,078 of 59,962.
- same-row gate true conflicts: 0. closed dup groups: 79 (78 PASS
  node-exact + 1 PASS verdict-only, FAIL 0). No WIN/LOSS conflict
  anywhere in the fresh measured set.
- row-secured classes 58 == key-secured 58 (0415Z: 55). Newly secured
  since 0415Z: 18683 (58/58), 19299 (58/58, 181st kit + third-party
  xcheck c6077c07), 20417 (58/58, completion record 3451e4d4).
- fresh closeout queue head: 20423 (23 remaining, in flight @0755z),
  4137 (50 remaining, in flight @this session), then 20418 (53),
  4725 / 6239 / 8247 / 8816 / 10237 / 14102 (55 each).

## Plan-alignment results (the new measurement)

Setup (all pinned, see scripts/plan_align.py docstring):
probe-worklist.csv 202992f5...; repaired-joint-plan-update8.json
b658290a... (kit input copy, byte-length and parsed-field verified
against the live repo blob on 2026-12-13; the repo file itself is the
canonical published copy at
research/experiments/n11-night-plan-update8-20261016/output/);
dependency-graph.json.gz 54f9c364... (EXTERNAL, not republished here;
staged local copy of the repo file, sha256-pinned).

INDEX SPACE (settled first): the worklist s5_index column and the
plan's required_new_s5 are both indices into the dependency graph's
s5_masks table (962,525 entries). All 63,758 worklist rows verified
(s5_index -> s5_masks -> "lo:hi" == the row's own key); all 31,859
plan indices have s4_cost parents (0 orphans).

HEADLINE FINDING â addressability:

- plan-required S5s with a worklist row: **5,102 of 31,859 (16.0%)**
- plan-required S5s with NO worklist row: **26,757 (84.0%)**
- plan-selected S4 classes: 352; served by the worklist: 62; NOT
  served: 290.

The probe worklist (789 serving classes, closure-candidate scoped) is
NOT a plan-requirement worklist: 290 of the 352 plan-selected S4
classes have none of their required children in it. Even a complete
drain of the entire worklist cannot close the frozen update8 plan;
a plan-serving worklist extension (or a re-selection refresh that
changes the requirement) is structurally necessary. Top unaddressed
requiring classes (class: plan-required children with no worklist
row): 24454:115, 18390:115, 21042:114, 25113:114, 31917:114,
32483:114, 33822:114, 20168:114, 15921:114, 32065:114.

PROGRESS on the addressable subset (5,102 keys, fresh census
measured set, adoption-pending raws included):

- measured LOSS: 516
- measured WIN: 288 (selection-breaking; the plan can re-select
  around them, but they do not advance the frozen plan as-is)
- measured INDET-only: 2
- unmeasured: 4,296

For scale: the canonical (adopted-only) refresh of 2026-11-29 stood
at remaining_now 31,321 of 31,859 (resolved 310). The raw-vs-canonical
gap is the adoption backlog, not a contradiction.

PER-ROOT (exact attribution: union of the 19 per-root requirements ==
R; see output/plan-align-per-root.csv). Requirement sizes 3,024
(first=38) to 6,146 (first=1). Most-measured roots: first=48 (278:
L169/W109), first=5 (228: L199/W29), first=12 (167: L90/W75).
Least-advanced: first=3 (0 measured), first=1 (13), first=26 (19).
WIN-heavy (selections already broken): first=36 (W88), first=48
(W109), first=12 (W75), first=25 (W48), first=24 (W47), first=49
(W50) â these roots will need re-selection regardless of new
measurements.

PLAN-ALIGNED QUEUE (output/plan-align-queue.csv, 679 classes with
plan-unmeasured rows; ranked by plan-required unmeasured rows):
top classes 327 (107), 33260 (103), 11009 (102), 25956 (102),
21934 (100), 22095 (100), 25218 (100), 34117 (100), 28978 (99),
16881 (96) â all plan-selected, 93-100% plan-required, and all far
outside the census active window (probe_order 45k-60k; the closeout
program's active window is 1..2165).

CENSUS-QUEUE vs PLAN alignment (output/plan-align-summary.txt): the
current closeout-queue head is mostly NOT plan-required â 20423:
1/58 plan-required rows (its value is class closure / free-class
banking), 4725: 1/56, 8247: 1/56, 6239: 2/56. Exceptions: **4137:
56/56 (100%, plan-selected â the in-flight lane of this session is
fully plan-aligned)**, 8816: 56/56, 7948: 57/57, 7791: 56/56. After
the in-flight 20423/4137, the queue's next fully-plan-aligned classes
are 8816 (rank 7) and 7791 (rank 19).

STRATEGIC READING (measurement, not a verdict): the census lane
program and the frozen plan are two different optimisations. The
closeout queue banks secured/free classes â the re-selection currency
(the 2026-11-29 joint greedy re-selection needed 43,163 > 31,859, so
re-selection is not currently cheaper than the frozen plan). The
plan-aligned queue measures the frozen plan's own requirement, 84% of
which is unreachable through the current worklist. Coordinator
implication, recorded for the queue owner's call: after 20423/4137,
preferring 8816 / 7791 / 7948 over equally-sized non-plan classes
(same row count, same closure gain) additionally advances the plan;
and a plan-serving worklist extension for the 290 unserved selected
classes is the structural next step for the plan lane.

## Reproduce

```sh
# stage external pinned inputs into input/ (sha256s above):
#   probe-worklist.csv, ledger-measured-rows.csv.part*, results-170th-kit.md,
#   results-180th-shv.md, repaired-joint-plan-update8.json
# stage the dependency graph to the GRAPH path in scripts/plan_align.py
bash scripts/gather_snapshot_v3.sh        # resume-safe; writes input/raw-done-snapshot.txt
bash scripts/run_parsers_0830z.sh         # splits parts, runs ledger+planner
python3 scripts/plan_align.py             # plan-alignment outputs
python3 verify/snapshot-integrity.py      # 65/68 exact (3 in-flight lanes grow)
```

Parser runs twice, all outputs byte-identical (verify/determinism-check.txt).
