# n11 221st host: pinned-protocol 100M battery for r1816 (class-11641 gate-indef-30m row) — resolves to result=1 at the 100M budget

Experiment date: 2026-12-08 (battery staged ~03:1xZ by the 02:55Z
session alongside the r2023 battery; launched 03:30:36Z by this
session after the third-60M battery freed a core; completed
03:39:16Z on this session's host in a single driver window, no
relaunch; kit assembly, verification and publication by the same
session). Host ordinal re-checked against main immediately before
push ("222nd" in the staging directory name was a nominal label
only).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (11641
included) are UNKNOWN at all times. No verdict is consumed by this
experiment; the row remains adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Scope

r1816 (class 11641, segment rows 1809+ of the 174th staging; key
`1152921504606912512:34359742468`, legal 99): a row that finished
the pinned 15M/30M protocol fully INDET — gate 15M 4/4 INDET -> 30M
4/4 node-exact INDET (cap-exhausted, `99,0,30000000,0,30000000`)
and third A INDET at 30M (runlimit:cap, 30,000,001 nodes). It was
found by the ~03:1xZ raw-level corroboration-gap census (session
log section 7 of the 02:55Z session) as the second gate-indef-30m
row without a staged/completed 100M escalation, after r2023; this
battery was staged alongside the r2023 battery for it. The lane's
pinned records (gate-indef-30m) are unchanged by this battery; the
lane's own r1816 lines are republished here as
`output/lane11641-r1816-lines.txt`.

## Protocol (identical to the 170th/177th/189th/194th/197th/211th-host batteries and the r2023 battery)

- Pins: gate binary sha256
  `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`,
  third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101e88ea0546800cc4a1998`,
  k18.input.csv sha256
  `40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629`,
  r1816.input.csv sha256
  `f0be8d494f79e7a11fa3c55a2c70c3d84a507815dc443f1995256f747d628f98`
  (cmp-verified copies from the 11641 lane staging).
- Calibration on the executing host before any row: gate reproduces
  the k18 calibration exactly (replay fields 4-8 =
  `88,0,15000000,2,2794769`, 2 passes, 03:30:58Z) and the pinned
  third implementation reproduces
  `third,k18cal,5,88,88,2,3206199,1825665` (1 pass).
- Gate: 4 independent fresh-cold passes @100M budget, node-exact on
  replay fields 4-8.
- Third: pinned third_impl.js A/B pair @100M cap, node-identical on
  fields 1-8,10- (wallS excluded).
- Resume-safe per pass / per side; raw outputs on the persistent
  knowledge mount (`_n11-222nd-r1816-indef100m-battery/`, nominal
  222nd staging).

## Results (independent re-parse from the raw transcripts, this kit)

- Gate 4/4 node-exact: `99,0,100000000,1,33667673` (all four passes
  identical; wall_s 68/65/67/64).
- Third A/B node-identical: result=1 @ 40,052,920 nodes
  (fields 1-8,10-; wallS A 110.59 / B 111.10; quads=95670,
  ttOverwrites=35,858,616, memoPower=22), status clean (within the
  100M budget).
- Two-implementation agreement: both implementations resolve r1816
  to result=1 within the 100M budget (gate @33,667,673 nodes, third
  @40,052,920 nodes; node counts differ across implementations as
  expected; the agreement claim is on the result).
- Full values in `output/results.md`; raw transcripts in
  `output/gate/`, `output/third/`, `output/calibration/`; the
  battery driver log in `output/battery100m.log` (complete: this
  battery ran in a single driver window, no environment reset
  during its execution).

## Frontier significance (scoped, bookkeeping)

r1816, the second gate-indef-30m row found by the ~03:1xZ census,
RESOLVES at the 100M budget with full two-implementation agreement.
Together with the r2023 battery (result=2, same session) and the
170th/177th/180th/188th/189th/194th/197th/211th batteries, every
gate-indef-30m row measured and published as of the census time now
has a decisive 100M escalation. Scope: in-flight lanes (22637,
30565, 6040, 11490, 11641, 25835, 23960) may produce NEW
gate-indef-30m rows; the claim covers only rows measured and
published as of the census time. Verdicts are NOT consumed; every
row remains adoption-pending scratch.

## Verification

`scripts/verify-battery100m-r1816.py` re-derives everything from
this kit's files alone (gates V1-V7, all PASS, deterministic):
k18cal exactness (gate 2 passes + third prefix), gate 4/4
node-exactness on replay fields 4-8, third A/B pair node-identity,
verdict/nodes/status, two-implementation agreement, input-CSV
well-formedness, and driver-log consistency.

## Incidents (honest record)

1. **No incidents during execution**: the battery ran in a single
   driver window (03:30:36Z - 03:39:16Z), no environment reset, no
   relaunch; the driver log is complete from the START banner to
   BATTERY100M_ALL_COMPLETE.
2. **Driver comment fix at staging** (by the staging session, before
   this host): the staged script's line-3 comment was corrected from
   the 5535-battery template remnant to the class-11641 description
   — comment-only, no behavioral change. The published
   `scripts/battery100m.sh` is the corrected copy.
3. **Concurrent sessions**: two parallel long-term-lane sessions
   were active (02:55Z session: 30565/6040/11490 lanes + census
   repair; 03:07Z session: 22637 lane). No overlapping compute claim
   existed on this battery dir at launch (empty output, no START
   banner, no repo claim).

Verdicts NOT consumed; 11x11 empty board UNKNOWN.
