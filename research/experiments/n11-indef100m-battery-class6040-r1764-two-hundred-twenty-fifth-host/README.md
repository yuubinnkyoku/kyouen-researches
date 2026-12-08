# n11 225th host: pinned-protocol 100M battery for r1764 (class-6040 gate-indef-30m row) — resolves to result=2 at the 100M budget

Experiment date: 2026-12-08. Battery staged and claimed by the
~04:46Z session (claim commit fcef6d43, pushed before launch); that
session completed the gate battery (04:57:22Z) but died before the
claimed protocol's third A/B pair. The ~08:47Z long-term-lane session
(also the 16008 lane owner) reclaimed the completion and publication
(reclaim commit 65b0a395, pushed before relaunch; pins re-verified,
stale third.A absence pre-verified per the r1508 lesson), ran the
third A/B pair @100M (08:51:18Z relaunch, gate SKIP via r1764.done,
completed 09:00:18Z), and assembles/verifies/publishes this kit. Host
ordinal re-checked against main immediately before push (highest
published kit ordinal: 224th; "222nd" in the staging directory name
was a nominal label only).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (6040
included) are UNKNOWN at all times. No verdict is consumed by this
experiment; the row remains adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Scope

r1764 (class 6040, segment rows 1726-1780 of the 173rd lane; key
`1155314059088756736:128`, legal 96): the 6040 lane's single row that
finished the pinned 15M/30M protocol fully INDET — gate 15M 4/4 INDET
-> 30M 4/4 node-exact INDET (cap-exhausted) and third A INDET at 30M
(runlimit:cap, 15,600,755 nodes; INDET third does not run a B pass by
protocol). The 223rd-kit closeout (688b60a1) recorded it as the
segment's one open measurement question. This battery is the
r2023/r1816-class exploratory 100M escalation for it. The lane's
pinned records (gate-indef-30m) are unchanged by this battery; the
lane's own r1764 lines are republished here as
`output/lane6040-r1764-lines.txt`.

## Protocol (identical to the 170th/177th/189th/194th/197th/211th-host batteries and the r2023/r1816 batteries)

- Pins: gate binary sha256
  `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`,
  third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`,
  k18.input.csv sha256
  `40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629`,
  r1764.input.csv sha256
  `73ff1ada822a35bee1ce73ab45cc6e5030729fdf9707535fb3f509403de7e8ef`
  (all re-verified by the reclaiming session at 08:53Z).
- Calibration on the executing host before any row: gate reproduces
  the k18 calibration exactly (replay fields 4-8 =
  `88,0,15000000,2,2794769`, 2 passes, 04:47:36Z) and the pinned
  third implementation reproduces
  `third,k18cal,5,88,88,2,3206199,1825665` (1 pass).
- Gate: 4 independent fresh-cold passes @100M budget, node-exact on
  replay fields 4-8.
- Third: pinned third_impl.js A/B pair @100M cap, node-identical on
  fields 1-8,10- (wallS excluded).
- Resume-safe per pass / per side; raw outputs on the persistent
  knowledge mount (`_n11-r1764-indef100m-battery/`, nominal 222nd
  staging).

## Results (independent re-parse from the raw transcripts, this kit)

- Gate 4/4 node-exact: `96,0,100000000,2,32167265` (all four passes
  identical; wall_s 141/149/145/144; run by the claiming 04:46Z
  session).
- Third A/B node-identical: result=2 @ 38,728,057 nodes
  (fields 1-8,10-; wallS A 266.69 / B 268.00; quads=95670,
  ttOverwrites=34,533,753, memoPower=22), status clean (within the
  100M budget; run by the reclaiming 08:51Z session).
- Two-implementation agreement: both implementations resolve r1764
  to result=2 within the 100M budget (gate @32,167,265 nodes, third
  @38,728,057 nodes; node counts differ across implementations as
  expected; the agreement claim is on the result).
- Full values in `output/results.md`; raw transcripts in
  `output/gate/`, `output/third/`, `output/calibration/`; the battery
  driver log in `output/battery100m.log` (complete across both
  driver generations: 04:46Z gate window and 08:51Z third-pair
  window, joined by the `r1764 gate SKIP (done)` resume line; no
  environment reset occurred during either window).

## Frontier significance (scoped, bookkeeping)

r1764, the class-6040 segment's single gate-indef-30m row, RESOLVES
at the 100M budget with full two-implementation agreement. Together
with the r2023 (result=2) and r1816 (result=1) batteries and the
170th/177th/180th/188th/189th/194th/197th/211th batteries, every
gate-indef-30m row measured and published as of the 0600Z census now
has a decisive 100M escalation. Scope: in-flight lanes (14743, 15453,
16008, 22637, 30565, 34912, 5535, ...) may produce NEW gate-indef-30m
rows (15453's r1564 is a known corroboration-gap candidate: gate
result=1 @30M, third INDET @30M — a third-60M battery candidate at
that lane's closeout, not covered here); the claim covers only rows
measured and published as of the census time. Verdicts are NOT
consumed; every row remains adoption-pending scratch.

## Verification

`scripts/verify-battery100m-r1764.py` re-derives everything from
this kit's files alone (gate V1-V8: calibration exactness, gate
node-exactness with key agreement, third A/B node-identity with
facts and budget, two-implementation result agreement, input CSV
well-formedness, driver-log banner/result-line consistency across
both generations, and the lane 15M/30M INDET reference records).
Run: `python3 scripts/verify-battery100m-r1764.py` (exit 0 iff all
gates pass). `scripts/gen_manifest.py` regenerates
`MANIFEST-sha256` (every kit file except itself).

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only. check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention).
