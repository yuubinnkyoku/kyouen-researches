# n11 class-34263 segment 1128-1180 battery (173rd host, 2026-12-07)

Frontier-segment measurement of class 34263: all 53 probe-worklist rows
1128..1180 (the class-34263 segment, the next unmeasured segment after the
class-5690 segment 1075-1127 staged by the 161st-prep session), measured by
the pinned gate engine (4-pass fresh-cold battery) and the pinned
third_impl.js (pair), two independent implementations agreeing on every
row.

Segment identity (from the pinned probe worklist sha
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,758 rows, byte-verified before use): rows 1128..1180 all have
serving_class 34263, class_unknown_now 53; worklist closure columns
first=24, third=96 on every row of the segment. No key of this segment
duplicates any worklist row 1..1127 except the two cross-segment
duplicates below (machine-checked, string-compared keys).

## Results (final assemble, BAD=0)

- 53/53 rows measured; verdicts: **4 WIN(1) (r1136, r1137, r1170,
  r1180), 49 LOSS(2), 0 gate-indef**.
- Every row resolved at the 15M cap: **zero 30M escalations** (the
  lightest segment of the battery series so far; compare class-31600
  with 21 escalations and 2 indef rows). Largest row r1164 (LOSS, gate
  12,515,248 nodes, third 14,478,356 nodes).
- Two-implementation agreement: 53/53 rows resolved by both
  implementations agree (node-exact gate battery vs third_impl.js
  pair, node-identical on fields 1-8,10- on every row).
- Segment gate resolving-node sum: 246,440,334; third-impl node sum:
  284,378,162 (bookkeeping only).
- WIN density 4/53 = 7.5% -- class-level WIN density dispersion across
  the measured frontier segments remains extreme (0% to 93%+), which is
  the coordinator's direct prioritization signal.
- k18 calibration byte-exact vs the published pin (gate pair
  `88,0,15000000,2,2794769`, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOv 66,792, quads 95,670).

## Cross-host node-exact confirmation (duplicate keys)

Intra-segment duplicate keys: 0. Cross vs rows 1..1127: 2, both first
measured in the class-16513 segment (rows 651-703, published by the
100th host, third-impl premeasured by the 131st host):

- **r1136 = r668** (key `1153202980657303552:67108864`, legal 80):
  this lane's third pair measured WIN(1) with third nodes **6,602,327**
  -- node-exact vs the 131st-host published pin (expected third line
  `third,<row>,5,80,80,1,6602327,3739685,...`).
- **r1137 = r703** (key `1152921505680592896:67109120`, legal 78):
  this lane's third pair measured WIN(1) with third nodes **3,804,765**
  -- node-exact vs the 131st-host published pin (expected third line
  `third,<row>,5,78,78,1,3804765,2108283,...`).

Both use the same pinned third_impl.js (`08ea958f...`) as the 131st-host
premeasure, so the node counts are directly comparable. Re-check
one-liner (string-compared keys; awk numeric comparison of `lo`
silently conflates keys beyond 2^53 -- pitfall documented by the 154th
session):
`awk -F, 'NR>1 {k=$3":"$4; if($1<=1127) prev[k]=$1; else if($1>=1128 && $1<=1180) {seg[k]=$1; if(seen[k]++) print "DUP-INTRA row "$1}} END{for(k in seg) if(k in prev) print "CROSS row "seg[k]" = row "prev[k]}' input/probe-worklist.csv`
(the worklist itself is sha-pinned, not included in the kit).

## Protocol

- gate: 4 independent fresh-cold passes @15M cap
  (`host_bin --n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=<row input> --exact-replay-budget=<cap>`), node-exactness
  across the 4 passes asserted on replay fields 4-8 (legal, is_or, budget,
  result, nodes); 4/4 INDET -> decisive 30M battery (4 more passes) --
  never needed in this segment. Engine binary sha256
  `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
  (same binary as the 143rd/150th/153rd/154th/156th/160th/161st/163rd
  lane batteries; binary not included, node-exactness is the acceptance
  criterion per lane convention).
- third: pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (k07 kit pin), pair runs at the resolving cap, node-identical on
  fields 1-8,10- (wallS excluded); 15M INDET -> 30M escalation --
  never needed in this segment.
- k18 calibration at battery start: gate pair
  `88,0,15000000,2,2794769` byte-exact vs the published pin, third
  `third,k18cal,5,88,88,2,3206199,1825665,...` byte-exact vs the
  published k18 third calibration (ttOv 66,792, quads 95,670).
- legal: engine-derived legal == worklist advisory on every row
  (asserted by the assembler; quads 95,670 throughout; legal range in
  this segment 76..97).

## Verification

1. Battery-time 4/4 node-exactness per row, logged per row
   (848 gate pass lines, 106 third lines, 9 k18 lines in the
   consolidated raws).
2. `scripts/assemble_lane34263.py` independently re-parses every
   per-pass raw file, re-asserts node-exactness per row, resolves the
   decisive cap, cross-checks key/legal against the segment facts,
   checks third-pair identity and two-implementation verdict agreement,
   and emits `output/results-gate-34263.csv` +
   `output/verify-report-34263.txt` (BAD must be 0).
3. Resume-safe / reset-safe driver (`scripts/lane34263.sh`): per-pass
   `.out` completion markers, `.done` row records, all outputs on the
   knowledge mount.

## Honesty / incidents

- 2026-12-07 ~02:20Z: an infra error wiped the scratch dir and killed
  the driver mid-r1144 (the same incident that killed the 31600 and
  5690 drivers, disclosed in the 163rd-host kit). Resume-safe restart
  at 02:23:46Z; completed passes were skipped by the guards.
- 2026-12-07 ~04:20Z-06:08Z: five further driver deaths caused by
  sandbox rotations and command timeouts in the operating sessions
  (240s/120s tool timeouts, one Koyeb infra error); each death was
  followed by a resume-safe restart (04:20:51, 04:50:24, 05:02:18,
  05:07:18, 06:08:57 -- 7 driver sessions total from the 01:22:07Z
  original launch to LANE34263_DONE 06:20:47Z). The k18cal guard
  re-derived calibration byte-exact on every restart; no partial file
  was ever accepted without its completion marker.
- 2026-12-07 ~06:0xZ-06:2xZ: the driver was twice paused with SIGSTOP
  (process-group) while a second-host verification run used the CPU,
  then continued with SIGCONT. Fresh-cold passes are independent, so
  this has no measurement effect; disclosed for completeness.
- The lane was assembled only after LANE34263_DONE; no mid-progress
  assemble of this lane was published. The final assemble in this kit
  is BAD=0 with 53/53 rows measured.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (12643, 13758, 14103, 16513, 31600, 34263 included)
remain UNKNOWN. Nothing in this kit adopts a verdict, flips a class
status, or claims a board outcome. All rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner (the r544-end
pin `21f6bf7f...` remains the adoption frontier until the owner inserts
the 545-703, 704-756 and 1128-1180 scratch rows). Node counts are
df-pn bookkeeping, not distance or depth claims. check.py/build.py not
run (no full repo checkout, per convention).
