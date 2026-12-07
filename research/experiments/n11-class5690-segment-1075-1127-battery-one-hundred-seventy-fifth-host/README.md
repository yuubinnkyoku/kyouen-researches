# n11 class-5690 segment 1075-1127 battery (175th host kit 2, 2026-12-07)

Frontier-segment measurement of class 5690: all 53 probe-worklist rows
1075..1127 (the class-5690 segment, staged by the 161st-prep session,
driven from 01:22Z by the lane driver lineage, completed
LANE5690_DONE 09:45:34Z), measured by the pinned gate engine (4-pass
fresh-cold battery) and the pinned third_impl.js (pair), two
independent implementations agreeing on every decisive row.

Segment identity (from the pinned probe worklist sha
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,758 rows, byte-verified at preparation): rows 1075..1127 all have
serving_class 5690. No key of this segment duplicates any worklist
row 1..1074 and no intra-segment duplicate exists (machine-checked,
string-compared keys, at preparation and re-derived by the
assembler). Every key in this segment is measured for the first
time.

## Results (final assemble, BAD=0)

- 53/53 rows measured; verdicts: **19 WIN(1), 31 LOSS(2), 3
  gate-indef-30m** (r1079, r1112, r1119: 4/4 node-exact INDET at
  the 30M cap on both implementations).
- **18 of 53 rows escalated to the 30M cap** (the heaviest
  escalation share of the battery series so far; compare class-34263
  with 0 escalations and class-31600 with 21). 35 rows resolved at
  15M.
- Two-implementation agreement: 50/50 decisive rows agree
  (node-exact gate battery vs third_impl.js pair, node-identical on
  fields 1-8,10- on every row); the 3 indef rows are INDET on both
  implementations.
- Segment gate resolving-node sum: 656,847,387; third-impl node
  sum: 669,173,584 (bookkeeping only). Largest decisive row r1099
  (LOSS, gate 22,033,675 nodes at 30M); the indef rows r1079/r1112/
  r1119 exhausted the 30,000,000-node budget on both implementations
  (third A-side 15,172,778 / 15,424,986 / 15,296,022 nodes at the
  30M cap, all runlimit:cap INDET).
- **WIN density 19/53 = 35.8%** -- class-level WIN density
  dispersion across the measured frontier segments remains extreme
  (class-34263 4/53 = 7.5% the day before), which is the
  coordinator's direct prioritization signal: class 5690 carries a
  far higher WIN rate on this segment than its neighbors.
- k18 calibration byte-exact vs the published pin (gate pair
  `88,0,15000000,2,2794769`, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOv 66,792, quads
  95,670; identical to the class-34263 lane's calibration).

## Protocol

- gate: 4 independent fresh-cold passes @15M cap
  (`host_bin --n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=<row input> --exact-replay-budget=<cap>`),
  node-exactness across the 4 passes asserted on replay fields 4-8
  (legal, is_or, budget, result, nodes); 4/4 INDET -> decisive 30M
  battery (4 more passes). Engine binary sha256
  `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
  (same binary as the 143rd/150th/153rd/154th/156th/160th/161st/
  163rd/173rd lane batteries; binary not included, node-exactness
  is the acceptance criterion per lane convention).
- third: pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (k07 kit pin), pair runs at the resolving cap, node-identical on
  fields 1-8,10- (wallS excluded); 15M INDET -> 30M escalation.
- k18 calibration at battery start (and re-derived byte-exact on
  every driver restart): gate pair byte-exact vs the published pin,
  third byte-exact vs the published k18 third calibration.
- legal: engine-derived legal == worklist advisory on every row
  (asserted by the assembler; quads 95,670 throughout; legal range
  in this segment 64..96).

## Verification

1. Battery-time 4/4 node-exactness per row, logged per row
   (1,136 gate pass lines, 126 third lines, 9 k18 lines in the
   consolidated raws).
2. `scripts/assemble_lane5690.py` independently re-parses every
   per-pass raw file, re-asserts node-exactness per row, resolves
   the decisive cap, cross-checks key/legal against the segment
   facts, checks third-pair identity and two-implementation verdict
   agreement, and emits `output/results-gate-5690.csv` +
   `output/verify-report-5690.txt` (BAD must be 0; final assemble
   BAD=0 with 53/53 measured, 0 pending).
3. Resume-safe / reset-safe driver (`scripts/lane5690.sh`):
   per-pass `.out` completion markers, `.done` row records, all
   outputs on the knowledge mount.

## Honesty / incidents (driver lineage 01:22:07Z -> 09:45:34Z)

- The lane ran as **7+ driver sessions** across its lifetime: the
  01:22:07Z original launch (161st-prep session), a death ~04:31Z
  discovered and relaunched by the 172nd host at 06:04:59Z, and
  further restarts by this session at 09:07:39Z and 09:38:31Z
  (the last after the 172nd's driver died ~09:28Z mid r1124 third
  pair). Every restart was resume-safe (guards skip completed
  rows/passes); the k18cal guard re-derived calibration byte-exact
  on every restart; no partial file was ever accepted without its
  completion marker.
- **Duplicate-driver incident (2026-12-07 09:07:39-09:20:24Z,
  disclosed in full in the 175th host session log)**: this session
  misdiagnosed the 172nd's driver as dead (log silence during a
  third-impl pair; the driver was invisible to /proc because it
  lived in a lingering prior environment) and launched a duplicate.
  The two drivers raced through r1118-r1120 for ~13 minutes before
  this session killed its own duplicate. Consequences: duplicated
  in-flight work on r1118-r1120 (deterministic and idempotent;
  every re-measured pass was node-exact with the first measurement,
  asserted by the assembler), one cross-environment log-append
  clobber (the duplicate's first SKIP/START lines at 09:07:56Z are
  absent from the published lane log, and the log interleaves both
  drivers' lines for r1118-r1120), and ~13 min of duplicated CPU.
  The raw per-pass files and .done records are the ground truth
  and are unaffected; the assembler re-derives every verdict from
  the raw files, not the log.
- One environment reset was triggered by a 300 s command timeout
  in this session (~09:04Z); the knowledge mount survived, the lane
  driver (in its own environment) was not interrupted by it.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes remain UNKNOWN at every point. The WIN/LOSS figures
above are df-pn bookkeeping for adoption-pending scratch rows only;
no verdict is consumed and WIN/LOSS adjudication belongs to the
chain owner. check.py/build.py not run (no repo checkout on this
host; standing disclosure).
