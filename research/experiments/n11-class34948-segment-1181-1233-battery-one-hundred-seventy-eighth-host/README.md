# n11 class-34948 segment 1181-1233 battery (178th host, 2026-12-07)

Frontier-segment measurement of class 34948: all 53 probe-worklist rows
1181..1233 (the class-34948 segment, staged by the 163rd-prep session,
driven from 09:13:27Z by the lane driver, completed LANE34948_DONE
10:40:20Z), measured by the pinned gate engine (4-pass fresh-cold
battery) and the pinned third_impl.js (pair), two independent
implementations agreeing on every row.

Segment identity (from the pinned probe worklist sha
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,758 rows, byte-verified at preparation): rows 1181..1233 all have
serving_class 34948. No key of this segment duplicates any worklist
row 1..1180 and no intra-segment duplicate exists (machine-checked,
string-compared keys, at preparation and re-derived by the
assembler). Every key in this segment is measured for the first
time.

## Results (final assemble, BAD=0)

- 53/53 rows measured; verdicts: **1 WIN(1), 52 LOSS(2), 0 INDET** --
  the first fully decisive battery of the series (no gate-indef
  rows at all; compare class-5690 with 3 gate-indef-30m rows,
  resolved LOSS at 100M by the 177th host).
- The single WIN row is **r1191** (key 1152921504606848001:70368744177920,
  legal 82, resolved at the 15M cap: gate 5,552,862 nodes, third
  A/B pair node-identical at 6,497,715 nodes).
- **Only 1 escalation to the 30M cap** (r1219, LOSS, 17,562,835
  nodes at 30M -- also the largest decisive row). 52 rows resolved
  at 15M.
- Two-implementation agreement: 53/53 rows agree (node-exact gate
  battery vs third_impl.js pair, node-identical on fields 1-8,10-
  on every row).
- Segment gate resolving-node sum: 250,214,791; third-impl node sum:
  292,237,046 (bookkeeping only).
- **WIN density 1/53 = 1.9%** -- class-level WIN density dispersion
  across the measured frontier segments remains extreme (class-5690
  19/53 = 35.8%, class-34263 4/53 = 7.5%, class-34948 1/53 = 1.9%),
  which is the coordinator's direct prioritization signal: class
  34948 is strongly LOSS-dominated on this segment.
- k18 calibration byte-exact vs the published pin (gate pair
  `88,0,15000000,2,2794769`, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOv 66,792, quads
  95,670; identical to the class-34263/5690 lanes' calibration).

## Incident (honest record)

The lane driver (started 09:13:27Z, pid 719) was killed by an
environment reset at ~10:10Z, immediately after logging the r1212
START line and before any r1212 pass output existed. A resume-safe
relaunch at 10:11:04Z (fresh driver, same script, per-pass/per-row
.done guards) skipped all 31 completed rows (r1181..r1211 SKIP
confirmed in the lane log), restarted r1212 cleanly, and completed
the queue at 10:40:20Z. The same platform reset was disclosed by
the 177th host (its 100M battery was relaunched the same way);
per-pass outputs on the lane mount survived both resets.

## Protocol

- gate: 4 independent fresh-cold passes @15M cap
  (`host_bin --n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=<row input> --exact-replay-budget=<cap>`),
  node-exactness across the 4 passes asserted on replay fields 4-8
  (legal, is_or, budget, result, nodes); 4/4 INDET -> decisive 30M
  battery (4 more passes). Engine binary sha256
  `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
  (same binary as the 143rd/150th/153rd/154th/156th/160th/161st/
  163rd/173rd/175th lane batteries; binary not included,
  node-exactness is the acceptance criterion per lane convention).
- third: pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (k07 kit pin), pair runs at the resolving cap, node-identical on
  fields 1-8,10- (wallS excluded); 15M INDET -> 30M escalation.
- k18 calibration at battery start (and re-derived byte-exact on
  every driver restart): gate pair byte-exact vs the published pin,
  third byte-exact vs the published k18 third calibration.
- legal: engine-derived legal == worklist advisory on every row
  (asserted by the assembler; quads 95,670 throughout; legal range
  in this segment 82..96).

## Verification

1. Battery-time 4/4 node-exactness per row, logged per row
   (216 gate replay lines, 107 third lines, 9 k18 lines in the
   consolidated raws).
2. `scripts/assemble_lane34948.py` independently re-parses every
   per-pass raw file, re-asserts node-exactness per row, resolves
   the decisive cap, cross-checks key/legal against the segment
   facts, checks third-pair identity and two-implementation verdict
   agreement, and emits `output/results-gate-34948.csv` +
   `output/verify-report-34948.txt` (BAD=0 required). Re-runnable
   from the kit alone against the per-row raws.
3. `scripts/consolidate_lane34948.py` rebuilds the three raw
   transcripts from the per-pass files.
4. `scripts/gen_manifest.py` pins every kit file by sha256
   (MANIFEST-sha256).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (34948
included) remain UNKNOWN at every point. No verdict is consumed;
all rows remain adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s figures are df-pn
bookkeeping. check.py/build.py not run (no repo checkout on this
host; convention disclosure).
