# n11 class-19749 segment 863-915 battery (155th host, 2026-12-06)

Frontier-segment measurement of class 19749: all 53 probe-worklist rows
863..915 (the class-19749 segment, the next unmeasured segment after the
class-16901 segment 810..862 of this same lane series), measured by the
pinned gate engine (4-pass fresh-cold battery) and the pinned
third_impl.js (pair), two independent implementations agreeing on every
resolved row.

Segment identity (from the pinned probe worklist sha
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,758 rows, byte-verified before use): rows 863..915 all have
serving_class 19749; no duplicate keys in this segment (machine-checked
vs rows 1..862 and intra-segment at preparation time, 2026-12-06
~14:45Z). Segment keys as in `input/rows863-915-facts.txt`.

Protocol (identical to the 143rd-lane gate battery, 150th-lane
class-31600 battery, 153rd-lane class-10968 battery and the 16901
segment):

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

**53/53 rows measured: 1 WIN(1), 52 LOSS(2), 0 gate-indef.** Every row
is gate-decisive at 15M (no 30M escalations); the third-impl agrees on
all 53 rows (two-implementation verdict agreement 53/53,
`output/verify-report-19749.txt` BAD=0). Bookkeeping observation only,
no class status follows until adoption.

- WIN row: 907 (gate 4,343,605 @15M; third pair 4,995,320 @15M,
  node-identical).
- Largest row: 880 (gate 14,596,523 @15M; third pair 16,907,942 @30M -
  the third impl hit its 15M runlimit and resolved at 30M, by design).
- Escalations: none; gate-indef at 30M: none.
- Gate resolving node sum: 217,588,023; third-impl resolving node sum:
  248,952,788 (bookkeeping only).

## Incidents (honest record)

1. The lane was prepared by the 153rd session (~14:45Z) and started by
   the 154th-session continuation at 15:47:34Z after a /proc liveness
   scan (no duplicate driver). k18cal passed at 15:48:25Z.
2. The environment reset at ~17:45Z (session rotation) killed the
   driver mid-r905 (gate pp1 completed, pp2-pp4 not started). The 155th
   session relaunched the driver at 17:55:01Z after a fresh /proc
   liveness scan; the resume-safe driver skipped r863-r904 (.done) and
   reused the completed r905 pp1 (replay_done marker), re-ran pp2-pp4
   and completed the queue at 18:17:52Z. No measurement was affected;
   all reused passes are byte-verified by the assembler re-parse.
3. The assembler was also run mid-progress (17:56Z, 43 rows measured)
   as an intermediate check: BAD=0 on all completed rows at that point.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending scratch;
verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only.
check.py/build.py not run (no repo checkout in sandbox; manual SCHEMA
conformance per lane convention).
