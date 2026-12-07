# n11 211th host: pinned-protocol 100M battery for r1690 (class-5535 segment's only fully-INDET row) — the measured frontier's last open INDET@30M row resolves to result=2

Experiment date: 2026-12-07 (battery launched 18:18:02Z by the
210th-nominal staging session; completed 19:56:25Z on this session's
host after nine environment-reset relaunches; kit assembly,
verification and publication by the 212th-nominal session). Host
ordinal re-checked against main immediately before push.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; the row
remains adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**

## Scope

r1690 (class 5535, segment 1671-1725; key 1155877026222047232:0,
legal 94): the only row of the class-5535 lane battery that finished
the pinned 15M/30M protocol fully INDET — gate 15M 4/4 INDET -> 30M
4/4 node-exact INDET (cap-exhausted, `94,0,30000000,0,30000000`) and
third A pair INDET at 30M (runlimit:cap). At the battery's staging
time (2026-12-07 ~18:2xZ) it was the only published gate-indef-30m
row of the entire measured frontier without a staged or completed
100M escalation (after the 170th r735/r750/r985, 177th
r1079/r1112/r1119, 180th r724/r730, 188th/194th r1254 and
189th/197th r818/r847 batteries). The 5535 lane's pinned records
(gate-indef-30m) are unchanged by this battery; the lane's own
r1690 lines are republished here as
`output/lane5535-r1690-lines.txt`.

## Protocol (identical to the 177th/189th/194th/197th-host batteries)

- Pins: gate binary sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
  k18.input.csv sha256
  40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629,
  r1690.input.csv sha256
  7d7362823ae967112c4a43426be460bb9db6ef73b9e0b1a848b0b3581aebdec2
  (all cmp-verified copies from the 5535 lane staging).
- Calibration on the executing host before any row: gate reproduces
  the k18 calibration exactly (replay fields 4-8 =
  `88,0,15000000,2,2794769`, 2 passes, 18:18:24Z; every relaunch
  SKIPped it via the k18cal.gate.ok marker) and the pinned third
  implementation reproduces `third,k18cal,5,88,88,2,3206199,1825665`
  (1 pass).
- Gate: 4 independent fresh-cold passes @100M budget
  (`--n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=input/r1690.input.csv
  --exact-replay-budget=100000000`), node-exact on replay fields 4-8.
- Third: pinned third_impl.js A/B pair @100M cap, node-identical on
  fields 1-8,10- (wallS excluded).
- Resume-safe per pass / per side; raw outputs on the persistent
  knowledge mount (`_n11-211th-r1690-indef100m-battery/`, nominal
  211th staging; the staging README pins the assets and the scoped
  backlog-closure claim).

## Results (independent re-parse from the raw transcripts, this kit)

- Gate 4/4 node-exact: `94,0,100000000,2,30363350` (all four passes
  identical; pp1 wall_s 207).
- Third A/B node-identical: result=2 @ 36,124,445 nodes
  (fields 1-8,10-; wallS A 378.18; quads=95670,
  ttOverwrites=31,930,141, memoPower=22).
- Two-implementation agreement: both implementations resolve r1690
  to result=2 within the 100M budget (gate @30,363,350 nodes, third
  @36,124,445 nodes; node counts differ across implementations as
  expected; the agreement claim is on the result).
- Full values in `output/results.md`; raw transcripts in
  `output/gate/`, `output/third/`, `output/calibration/`; the
  battery driver log in `output/battery100m.log`.

## Frontier significance (scoped, bookkeeping)

With this battery, all ten INDET@30M rows of the measured frontier
(735, 750, 818, 847, 985, 1079, 1112, 1119, 1254, 1690) have
decisive pinned-protocol 100M batteries: r735/r750/r985 result=1
(170th), r1079/r1112/r1119 result=2 (177th), r818 result=2 / r847
result=1 (197th), r1254 result=1 (194th), r1690 result=2 (this
kit). Scope: in-flight lanes (5535, 6040, 11641, 16686, 14295,
14338, 16513, 22637) may produce NEW gate-indef-30m rows; the claim
covers only rows measured and published as of 2026-12-07. Verdicts
are NOT consumed; every row remains adoption-pending scratch.

## Incidents (honest record)

1. **Nine relaunches, zero measurement damage.** Ten
   BATTERY100M_START lines survive in the log (18:18:02Z pid 498
   original launch; 18:30/18:39/18:44/18:46/19:00/19:03/19:15/19:25
   relaunches after platform environment-reset waves; 19:29:01Z pid
   1223 final). The first nine drivers each died mid pp1 (a 100M
   gate pass needs ~3.5 min unloaded; the reset waves in this period
   were 1-15 min apart); no pass file from them survives with a
   replay line. The final driver ran the complete battery in a single
   27-minute window (19:29:01Z - 19:56:25Z): pp1-pp4, third A, third
   B, all fresh-cold, no duplicate-driver overlap (the 19:25:14Z
   driver was verifiably dead — zombie — before 19:29:01Z). Every
   relaunch honored the resume guards (k18cal SKIP via gate.ok;
   per-pass replay_done SKIP).
2. **The 19:15:07Z relaunch wave raced the still-alive 19:03Z
   drivers** on this box (documented in the 16686 lane README for
   its r1968 third.A casualty). For THIS battery the race was
   harmless: the 19:15 driver died before completing pp1, and the
   19:29 driver's pp1 re-run truncated and rewrote the file cleanly;
   the surviving pp1 transcript carries a single replay line with
   wall_s 207, consistent with the 19:29:01Z start.
3. **CPU starvation management**: the battery ran at nice -n 10 from
   18:18Z while four heavy processes shared this 2-core box, then at
   normal priority from the 19:29:01Z relaunch after the 22637 lane
   driver was deliberately parked (see the 22637 lane README) —
   three heavy processes on two cores for the completing window.

Verdicts NOT consumed; 11x11 empty board UNKNOWN.
