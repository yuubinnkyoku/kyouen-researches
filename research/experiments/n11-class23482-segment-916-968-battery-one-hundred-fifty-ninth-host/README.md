# n11 class-23482 segment 916-968 battery (159th host, 2026-12-06)

Frontier-segment measurement of class 23482: all 53 probe-worklist rows
916..968 (the class-23482 segment, the next unmeasured segment after
the class-19749 segment 863-915 published by the 155th host), measured
by the pinned gate engine (4-pass fresh-cold battery) and the pinned
third_impl.js (pair), two independent implementations agreeing on every
resolved row.

Host-numbering disclosure: this kit was prepared by the "154th
session" long-term lane continuation (15:55Z), independently
re-verified by a parallel session (17:0xZ: all pins, 53/53
input-vs-worklist, 53/53 facts-vs-input, dupkey intra 0 / cross 2
re-confirmed, assembler dry-run BAD=0), the lane was started by the
156th session (18:19:45Z), and the segment was completed and is
published by this session as the 159th host (namespace verified free
on main at push time; the 157th/158th host numbers were taken by the
parallel audit lane and the 16901-segment battery respectively).

Segment identity (from the pinned probe worklist sha
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,758 rows, byte-verified before use; the 3.6MB worklist itself is
not republished, the sha pin covers it): rows 916..968 all have
serving_class 23482. Duplicate keys (string-compared): intra-segment
0; cross vs rows 1..915 exactly 2: r924 = r26 (key
`1152921573594759168:272`, legal 80, r26 class 16930) and r960 = r66
(key `1157425104234217473:269484032`, legal 80, r66 class 23964). Both
rows are measured anyway; a fresh gate re-run that is node-exact with
the earlier row's measurement is an independent confirmation of it
(same protocol as r762 = r299 in the 153rd-lane class-10968 segment).

Protocol (identical to the 143rd-lane gate battery, 150th-lane
class-31600 battery, 153rd-lane class-10968 battery, 155th-lane
class-19749 battery and the 158th-lane class-16901 battery):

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

**53/53 rows measured: 0 WIN(1), 53 LOSS(2), 0 gate-indef.** Every row
is gate-decisive at 15M (no 30M escalations on either side);
two-implementation verdict agreement 53/53; assembler BAD=0
(`output/verify-report-23482.txt`). Bookkeeping observation only, no
class status follows until adoption.

- Largest row: 952 (gate 10,292,080 @15M; third pair 11,554,865
  @15M, node-identical).
- Cross-duplicate independent confirmations (both node-exact with the
  chain measurements, cross-host):
  - r924 = r26 (k340, 56th host): fresh gate 2,989,035 @15M 4/4
    node-exact, third pair 3,365,088 @15M node-identical - both
    exactly the values published for k340 (LOSS(2)).
  - r960 = r66 (k380, 58th host): fresh gate 4,035,626 @15M 4/4
    node-exact, third pair 4,662,861 @15M node-identical - both
    exactly the values published for k380 (LOSS(2)).
- Gate resolving node sum: 169,378,834; third-impl resolving node sum:
  193,156,412 (bookkeeping only).

## Incidents (honest record)

1. The lane was started by the 156th session at 18:19:45Z (k18cal OK
   byte-exact on its own host) and ran to r963 by ~19:00Z.
2. Session rotations killed the driver twice mid-row (r964 gate pp2,
   ~19:00Z and ~21:50Z); every relaunch was preceded by a /proc
   liveness scan and the resume-safe driver (per-pass replay_done
   markers, per-row .done guards) resumed without loss. The battery
   completed 2026-12-06 22:02:51Z (LANE23482_DONE).
3. One intermediate assembler run (mid-progress) reported the
   unmeasured tail as PENDING by design; the final assemble (after
   completion) is pending=0, BAD=0.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending scratch;
verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only.
check.py/build.py not run (no repo checkout in sandbox; manual SCHEMA
conformance per lane convention).
