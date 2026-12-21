# n11 class-16901 segment 810-862 battery (158th host, 2026-12-06)

Frontier-segment measurement of class 16901: all 53 probe-worklist rows
810..862 (the class-16901 segment, the segment between the class-10968
segment 757-809 published by the 153rd host and the class-19749 segment
863-915 published by the 155th host), measured by the pinned gate engine
(4-pass fresh-cold battery) and the pinned third_impl.js (pair), two
independent implementations agreeing on every resolved row.

Host-numbering disclosure: this lane was prepared and started by the
"153rd session" continuation and driven across several session
rotations (153rd/154th/155th/156th and this completion session); the
155th session's note planned "157th" for this publication, but the
parallel audit session published its kits as the 157th host first, so
this publication is numbered 158th (namespace verified free on main at
push time).

Segment identity (from the pinned probe worklist sha
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,758 rows, byte-verified before use; the 3.6MB worklist itself is
not republished, the sha pin covers it): rows 810..862 all have
serving_class 16901; no duplicate keys in this segment (machine-checked
vs rows 1..809 and intra-segment at preparation time and re-checked by
the assembler at completion). Segment keys as in
`input/rows810-862-facts.txt`.

Protocol (identical to the 143rd-lane gate battery, 150th-lane
class-31600 battery, 153rd-lane class-10968 battery and the 155th-lane
class-19749 battery):

- gate: 4 independent fresh-cold passes @15M budget
  (`host_bin --n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=input/rNNN.input.csv --exact-replay-budget=<cap>`),
  node-exact on replay fields 4-8; 4/4 INDET -> decisive 30M battery
  (4 more passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); 15M INDET -> 30M.
  Node counts differ by design between implementations; agreement is at
  verdict level.
- k18 calibration byte-exact at battery start:
  gate `88,0,15000000,2,2794769`, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`.

Pins: bin/host_bin sha256
`36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`,
third_impl.js sha256
`08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`.

## Results (gate engine + third-impl, adoption-pending scratch, verdicts NOT consumed)

**53/53 rows measured: 13 WIN(1), 38 LOSS(2), 2 gate-indef at 30M
(rows 818, 847).** Two-implementation verdict agreement 51/51 on the
51 resolved rows (the 2 indef rows have no verdict to compare);
assembler BAD=0 (`output/verify-report-16901.txt`). Bookkeeping
observation only, no class status follows until adoption.

- WIN rows: 810, 811, 814, 817, 824, 836, 837, 843, 844, 845, 854,
  858, 860 (13 rows, 24.5% of the segment - class 16901 is by far the
  most WIN-heavy segment measured so far in this lane series, vs 1/53
  for class 19749 and 0/53 for class 10968).
- Gate 30M escalations (8): 814, 818, 820, 824, 827, 836, 847, 854.
  Largest decisive gate row: 820 (LOSS, 22,075,199 @30M); largest WIN:
  814 (20,415,335 @30M).
- Third-side 30M resolutions (runlimit escalations, by design): 810,
  814, 819, 820, 824, 827, 836, 838, 841, 854.
- Gate resolving node sum: 494,228,149; third-impl resolving node sum:
  504,764,026 (bookkeeping only).

## Exploratory 100M follow-up of the two gate-indef rows (NOT part of the pinned battery)

The pinned battery leaves rows 818 and 847 at gate-indef-30m. The
155th session launched, and this session completed and verified,
separated exploratory batteries at a 100M budget
(`scripts/r818_explore_100m.sh`, `scripts/r847_explore_100m.sh`,
`scripts/indef_third_100m.sh`; raw outputs in
`output/exploratory-100m/`). The pinned battery records
(gate-indef-30m) are unchanged by these runs.

- **r818 resolves to LOSS(2) at 100M**: gate 4/4 node-exact
  result=2 at 31,239,701 nodes; third-impl A/B pair node-identical
  result=2 at 36,984,239 nodes (two-implementation agreement).
- **r847 resolves to WIN(1) at 100M**: gate 4/4 node-exact result=1
  at 33,154,651 nodes; third-impl A/B pair node-identical result=1
  at 38,788,872 nodes (two-implementation agreement).

These are measurement records only; verdicts are NOT consumed and the
rows remain adoption-pending scratch either way.

## Incidents (honest record)

1. Environment reset ~14:10Z wiped /home/user/kwork; the first driver
   launch aborted at k18cal (pre-fix script did not create its WORK
   dir); fixed with `mkdir -p "$WORK"`.
2. Duplicate driver 14:23-14:36Z (START log line lost in a log
   truncation): two drivers raced on identical deterministic outputs
   for r810/r811 with zero content divergence; the duplicate tree was
   killed and an OPERATOR_NOTE appended to `output/lane16901.log`.
3. Multiple environment rotations (e.g. ~17:45Z, ~19:2xZ, ~21:4xZ)
   killed the driver mid-row; every relaunch was preceded by a /proc
   liveness scan and the resume-safe driver (per-pass replay_done
   markers, per-row .done guards) resumed without loss. The battery
   completed 2026-12-06 22:04:23Z (LANE16901_DONE).
4. The assembler was also run mid-progress (17:5xZ, 28 rows) as an
   intermediate check; it reported a transient BAD (r837 "15M passes
   incomplete") that was an artifact of assembling while r837's pp4
   was still being written; all 4 r837 passes are complete and
   node-exact in the final assemble (BAD=0).
5. The k18cal success marker is an empty touch-file in this lane's
   driver, so every relaunch re-ran the k18 third pass harmlessly
   (byte-identical); fixed by `echo ok >` in the later lane scripts.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending scratch;
verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only.
check.py/build.py not run (no repo checkout in sandbox; manual SCHEMA
conformance per lane convention).
