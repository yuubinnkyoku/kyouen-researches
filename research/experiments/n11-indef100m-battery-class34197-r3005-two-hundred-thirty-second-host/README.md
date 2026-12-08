# n11 232nd host: pinned-protocol 100M battery for r3005 (class-34197 gate-indef-30m row) — resolves to result=2 at the 100M budget

Experiment date: 2026-12-08. Battery staged and pre-registered
BEFORE launch by the 15:07Z long-term-lane session (34197 lane
owner, claim 21872379; pre-registration
`research/log/2026-12-08-n11-r3005-indef100m-battery-staging.md`,
commit 58cb5a62, 15:33:50Z). Launched 15:33:56Z immediately after
that push; completed 16:13:18Z in a single driver window (no
environment reset, no relaunch; driver log complete from
BATTERY100M_R3005_START to BATTERY100M_R3005_ALL_COMPLETE). Kit
assembly, verification and publication by the 16:15Z successor
session of the same lane series. Host ordinal re-checked against
main immediately before push.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (34197
included) are UNKNOWN at all times. No verdict is consumed by this
experiment; the row remains adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Scope

r3005 (class 34197, segment rows 3004-3059 of the 217th staging; key
`10376293542535364609:67108864`, legal 99): a row that finished the
pinned 15M/30M lane protocol fully INDET — gate 15M 4/4 INDET
(cap-exhausted) -> 30M 4/4 node-exact INDET (cap-exhausted,
`0 30000000 30000000 indef`) and third A INDET at 30M
(runlimit:cap, 30,000,001 nodes; B not run per lane protocol). It is
the segment's first gate-indef-30m row; no exploratory 100M
resolution existed for it (this battery is the FIRST 100M attempt).
The lane's pinned records (gate-indef-30m) are unchanged by this
battery; the lane's own r3005 primary records are republished here
as `output/lane34197-r3005-lines.txt` (re-derived from the lane's
raw transcripts and .done markers; see Incidents).

## Protocol (identical to the r985/r1009 indef-100m batteries and the 170th/177th/189th/194th/197th/211th/221st-host batteries)

- Pins: gate binary sha256
  `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`,
  third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`,
  k18.input.csv sha256
  `40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629`,
  r3005.input.csv sha256
  `19db0beff7c7ce63d2eb4910e6239e5fd45155c83af7eeda32dcd857f3bfe190`
  (cmp-verified byte-identical copy of the 34197 lane's r3005.input.csv),
  scripts/battery100m_r3005.sh sha256
  `552ab427f5f8842563a7abcd046f401c38db00d13df9e9e025c95c9c1cd2d86a`.
- Calibration on the executing host before any row: gate reproduces
  the k18 calibration exactly (replay fields 4-8 =
  `88,0,15000000,2,2794769`, 2 passes, 15:35:17Z) and the pinned
  third implementation reproduces
  `third,k18cal,5,88,88,2,3206199,1825665` (1 pass).
- Gate: 4 independent fresh-cold passes @100M budget, node-exact on
  replay fields 4-8.
- Third: pinned third_impl.js A/B pair @100M cap, node-identical on
  fields 1-8,10- (wallS excluded).
- Resume-safe per pass / per side; raw outputs on the persistent
  knowledge mount (`_n11-r3005-indef100m-battery-20261208/`).

## Results (independent re-parse from the raw transcripts, this kit)

- Gate 4/4 node-exact: `99,0,100000000,2,41580593` (all four passes
  identical on replay fields 4-8; wall_s 266/302/302/334).
- Third A/B node-identical: result=2 @ 49,313,183 nodes
  (fields 1-8,10-; wallS A 519.88 / B 545.30; quads=95670,
  ttOverwrites=45,118,879, memoPower=22), status clean (within the
  100M budget).
- Two-implementation agreement: both implementations resolve r3005
  to result=2 within the 100M budget (gate @41,580,593 nodes, third
  @49,313,183 nodes; node counts differ across implementations as
  expected; the agreement claim is on the result).
- Full values in `output/results.md`; raw transcripts in
  `output/gate/`, `output/third/`, `output/calibration/`; the
  battery driver log in `output/battery100m_r3005.log` (complete:
  single driver window 15:33:56Z - 16:13:18Z).

## Frontier significance (scoped, bookkeeping)

r3005, the class-34197 segment's first gate-indef-30m row, RESOLVES
to result=2 at the 100M budget with full two-implementation
agreement. Together with r985 (221st third-60M kit, result=1),
r1816 (221st 100M kit, result=1), r2023 (result=2), r1764 (225th
kit, result=2) and r1399 (224th third-60M kit, result=2), every
gate-indef-30m / corroboration-gap row published as of the 1530Z
census now has a decisive escalation except r1009 (class-25835),
whose pinned 100M battery (parallel 15:15Z session) had already
logged gate 4/4 node-exact result=1 @31,555,497 @100M at 16:14:17Z
with the third pair in flight at kit-assembly time. Scope:
in-flight lanes (25835, 15601, 34197, 16008, 34912, 14165, 15453,
14168 and others) may produce NEW gate-indef-30m rows; the claim
covers only rows measured and published as of the census time.
Verdicts are NOT consumed; every row remains adoption-pending
scratch. The 34197 lane closeout (future, by its owner session)
must cite this kit for r3005.

## Verification

`scripts/verify-battery100m-r3005.py` re-derives everything from
this kit's files alone (gates V1-V8, all PASS, deterministic):
k18cal exactness (gate 2 passes + third prefix + gate.ok), gate 4/4
node-exactness on replay fields 4-8 plus r3005.done consistency,
third A/B pair node-identity plus r3005.third.done consistency,
verdict/nodes/status, two-implementation agreement, input-CSV
well-formedness, driver-log consistency, and the lane-lines file's
pre-battery records (gate-indef-30m).

## Incidents (honest record)

1. **No incidents during execution**: the battery ran in a single
   driver window (15:33:56Z - 16:13:18Z), no environment reset, no
   relaunch; the driver log is complete from the START banner to
   BATTERY100M_R3005_ALL_COMPLETE.
2. **Lane log transient EIO at kit assembly** (~16:2xZ): the 34197
   lane driver log (`lane34197.log`, live driver, last write
   16:06Z) was under a transient EIO (stat OK, read EIO; same class
   as the 14171/14161 incident disclosed by the 15:07Z session).
   The live driver was left untouched (no rename while appending);
   `output/lane34197-r3005-lines.txt` was instead re-derived from
   the lane's raw transcript files and .done markers, all of which
   read cleanly and match the pre-registration's machine-checked
   staging facts.
3. **Concurrent sessions**: the 15:15Z session owned the 25835 /
   16008 / 34912 lanes and the r1009 100M battery (in flight); the
   16:12Z session published the read-only preverify of
   14165/15453/14168. No overlapping compute claim existed on this
   battery dir (single START banner, single driver window).

Verdicts NOT consumed; 11x11 empty board UNKNOWN.
