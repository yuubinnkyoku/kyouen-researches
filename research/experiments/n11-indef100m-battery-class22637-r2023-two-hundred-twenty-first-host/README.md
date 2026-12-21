# n11 221st host: pinned-protocol 100M battery for r2023 (class-22637 lane's first fully-INDET row) — resolves to result=2 at the 100M budget

Experiment date: 2026-12-08 (battery staged ~02:2xZ by the 02:0xZ
long-term-lane session; launched 03:07:05Z by this session after
finding it NOT STARTED; completed 03:30:32Z on this session's host
after one environment-reset relaunch; kit assembly, verification and
publication by the same session). Host ordinal re-checked against
main immediately before push ("219th" in the staging directory name
was a nominal label only; 219th was taken by the class-23960 segment
kit).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (22637
included) are UNKNOWN at all times. No verdict is consumed by this
experiment; the row remains adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Scope

r2023 (class 22637, segment rows 2001-2055, 210th staging; key
`1152921504876335104:16`, legal 101): the class-22637 lane's first
row that finished the pinned 15M/30M protocol fully INDET — gate
15M 4/4 INDET -> 30M 4/4 node-exact INDET (cap-exhausted,
`101,0,30000000,0,30000000`) and third A INDET at 30M
(runlimit:cap, 30,000,001 nodes; the lane wrote r2023.third.done at
02:07:38Z). At the battery's staging time (~02:2xZ) it was the only
known gate-indef-30m row of the measured frontier without a staged
or completed 100M escalation (after the 170th r735/r750/r985, 177th
r1079/r1112/r1119, 180th r724/r730, 188th/194th r1254,
189th/197th r818/r847 and 211th r1690 batteries). The lane's
pinned records (gate-indef-30m) are unchanged by this battery; the
lane's own r2023 lines are republished here as
`output/lane22637-r2023-lines.txt`. (The ~03:1xZ raw-level census
later found a second such row, r1816 of class 11641; its own 100M
battery was staged alongside and is in flight on the same host.)

## Protocol (identical to the 170th/177th/189th/194th/197th/211th-host batteries)

- Pins: gate binary sha256
  `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`,
  third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101e88ea0546800cc4a1998`,
  k18.input.csv sha256
  `40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629`,
  r2023.input.csv sha256
  `4c2cc5a7b47f10049f99904fc3e2266682e74bcd52b2c43914511ab89bf146b1`
  (all cmp-verified copies from the 22637 lane staging).
- Calibration on the executing host before any row: gate reproduces
  the k18 calibration exactly (replay fields 4-8 =
  `88,0,15000000,2,2794769`, 2 passes; the relaunch SKIPped it via
  the k18cal.gate.ok marker) and the pinned third implementation
  reproduces `third,k18cal,5,88,88,2,3206199,1825665` (1 pass).
- Gate: 4 independent fresh-cold passes @100M budget
  (`--n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=input/r2023.input.csv
  --exact-replay-budget=100000000`), node-exact on replay fields 4-8.
- Third: pinned third_impl.js A/B pair @100M cap, node-identical on
  fields 1-8,10- (wallS excluded).
- Resume-safe per pass / per side; raw outputs on the persistent
  knowledge mount (`_n11-219th-r2023-indef100m-battery/`, nominal
  219th staging; the staging README pins the assets and the scoped
  backlog-closure claim).

## Results (independent re-parse from the raw transcripts, this kit)

- Gate 4/4 node-exact: `101,0,100000000,2,38096570` (all four passes
  identical; wall_s 195/189/177/174).
- Third A/B node-identical: result=2 @ 45,180,875 nodes
  (fields 1-8,10-; wallS A 295.23 / B 250.25; quads=95670,
  ttOverwrites=40,986,571, memoPower=22), status clean (within the
  100M budget).
- Two-implementation agreement: both implementations resolve r2023
  to result=2 within the 100M budget (gate @38,096,570 nodes, third
  @45,180,875 nodes; node counts differ across implementations as
  expected; the agreement claim is on the result).
- Full values in `output/results.md`; raw transcripts in
  `output/gate/`, `output/third/`, `output/calibration/`; the
  battery driver log in `output/battery100m.log`.

## Frontier significance (scoped, bookkeeping)

r2023, the first fully-INDET row of the class-22637 lane and — at
this battery's staging time — the only known gate-indef-30m row of
the measured frontier without a staged/completed 100M escalation,
RESOLVES at the 100M budget with full two-implementation agreement.
With the 170th/177th/180th/188th/189th/194th/197th/211th batteries
and this one, every gate-indef-30m row measured and published as of
the 02:2xZ staging now has a decisive 100M escalation, except r1816
(class 11641, found by the ~03:1xZ census), whose own 100M battery
is in flight. Scope: in-flight lanes (22637, 30565, 6040, 11490,
11641, 25835, 23960) may produce NEW gate-indef-30m rows; the claim
covers only rows measured and published as of the staging time.
Verdicts are NOT consumed; every row remains adoption-pending
scratch.

## Verification

`scripts/verify-battery100m-r2023.py` re-derives everything from
this kit's files alone (gates V1-V7, all PASS, deterministic):
k18cal exactness (gate 2 passes + third prefix), gate 4/4
node-exactness on replay fields 4-8, third A/B pair node-identity,
verdict/nodes/status, two-implementation agreement, input-CSV
well-formedness, and driver-log consistency.

## Incidents (honest record)

1. **~03:14:26Z environment reset killed the original driver**
   (launched 03:07:05Z) mid pp3. Measurement loss zero: pp1/pp2 had
   completed with `# replay_done` markers; the 03:15:31Z relaunch
   confirmed the resume guards (k18cal SKIP via gate.ok; pp1/pp2
   skipped via replay_done; pp3/pp4 fresh-cold). The battery LOG
   file was lost to the reset (only the raw .out files persisted);
   the relaunched driver recreated it, so `output/battery100m.log`
   begins at the relaunch START banner and does not contain the
   original 03:07:05Z launch line or the pre-reset k18cal/pp1/pp2
   lines. The raw .out files carry the ground truth; the launch
   record and pin re-verification are documented in the battery
   staging README on the knowledge mount and in the session log
   (`research/log/2026-12-08-n11-battery-launches-census-race.md`).
2. **Driver comment fix at launch**: the staged script's line-3
   comment still said "the class-5535 segment's only fully-INDET
   row" (a template remnant from the 5535 battery); corrected to
   "the class-22637 segment first fully-INDET row" — comment-only,
   no behavioral change, bash -n re-checked. The published
   `scripts/battery100m.sh` is the corrected copy.
3. **Concurrent sessions**: two parallel long-term-lane sessions
   were active (02:55Z session: 30565/6040/11490 lanes + census kit
   61283d51; 03:07Z session: 22637 lane). No overlapping compute
   claim existed on this battery dir at launch (empty output, no
   START banner, no repo claim).

Verdicts NOT consumed; 11x11 empty board UNKNOWN.
