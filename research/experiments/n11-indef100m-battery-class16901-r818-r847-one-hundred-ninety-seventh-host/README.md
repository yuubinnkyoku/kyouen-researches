# n11 197th host: pinned-protocol 100M battery for r818 + r847 (class-16901 segment's two fully-INDET rows), independently confirming the 158th-host kit's exploratory results

Experiment date: 2026-12-07. Long-term lane. Host ordinal re-checked
against main immediately before push (the 195th ordinal was taken by
the audit-15 SHV commit `1872a93b`, 13:59:16Z; the 196th by the
194th-kit SHV commit `178962bd`, 15:04:06Z; the 194th was this
session's r1254 battery kit `40730291`).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; both rows
remain adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**

## Scope

Two rows finished the pinned 15M/30M class-16901 segment 810-862 lane
battery (measured and published by the 158th host) as the segment's
only fully-INDET rows:

- r818 (class 16901, segment 810-862; key 1155454779397242882:131072,
  legal 97): gate 15M 4/4 INDET -> 30M 4/4 node-exact INDET
  (gate-indef-30m) and third A/B pair INDET at 30M.
- r847 (class 16901, segment 810-862; key 1152922054362923008:288,
  legal 91): same pinned-battery outcome (gate-indef-30m, third INDET
  at 30M).

Following the 158th/170th/177th/188th-host exploratory precedents,
this session ran a separated battery at a 100M budget for both rows
under the full pinned battery protocol (k18 calibration + 4-pass
gate + third A/B pair). The pinned lane records (gate-indef-30m)
are unchanged by these runs.

**Correction of this battery's own staging README (honest record):**
the staging README claimed r818/r847 were "the only published
gate-indef-30m rows without a staged or completed 100M escalation".
That was incorrect: the 158th-host kit (published 2026-12-06
22:09:42Z, commit `0aa11fc9`) already contained completed
exploratory 100M escalations for exactly these two rows
(`output/exploratory-100m/`, run by the 155th session, completed and
verified by the 158th host, labeled "NOT part of the pinned
battery"). The staging claim was stale at writing time. The battery
was nonetheless run to completion and its value is exactly this: it
re-measures both rows under the pinned battery protocol on an
independent host and confirms the published exploratory results
node-exactly (see Results).

## Protocol (identical to the 177th/194th-host batteries)

- Calibration on the executing host before any row: the pinned gate
  binary (sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb)
  reproduces the k18 calibration exactly (replay fields 4-8 =
  `88,0,15000000,2,2794769`, 2 passes) and the pinned third
  implementation (sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998)
  reproduces `third,k18cal,5,88,88,2,3206199,1825665` (1 pass).
- Gate: 4 independent fresh-cold passes @100M budget
  (`--n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=<row input> --exact-replay-budget=100000000`),
  node-exact on replay fields 4-8 (legal,is_or,budget,result,nodes).
- Third: pinned third_impl.js A/B pair @100M cap, node-identical on
  fields 1-8,10- (wallS excluded).
- Resume-safe per pass / per side; raw outputs on the persistent
  knowledge mount (`_n11-189th-r818r847-indef100m-battery/`,
  nominal 189th staging; the staging MANIFEST pins the assets).
- input/r818.input.csv (sha256
  7a14aa98176e2db2cec73d71b297d2e1a794f1e87e940d2b03c1d6f70b77599e)
  and input/r847.input.csv (sha256
  8e192a696a3dfe2ad4470fd8a51482c1afe740e43dbeae4cc4514959e3cee842),
  byte-identical to the 16901 lane's inputs (cmp-verified at staging)
  and field-exact against the pinned probe-worklist derivation.

## Results

Both rows resolve within the 100M budget, with two-implementation
agreement each:

- **r818 result=2**: gate 4/4 node-exact `97,0,100000000,2,31239701`;
  third A/B node-identical result=2 at 36,984,239 nodes (wallS
  413.18 / 415.31, excluded).
- **r847 result=1**: gate 4/4 node-exact `91,0,100000000,1,33154651`;
  third A/B node-identical result=1 at 38,788,872 nodes (wallS
  467.89 / 418.61, excluded).

**Independent confirmation of the published 158th-host exploratory
runs:** the 158th kit's `output/exploratory-100m/` transcripts (gate
pp1-pp4 + thirdx A/B per row) agree with this battery on every node
field, including the ttOverwrites counters (r818 third
ttOverwrites=32789935, r847 third ttOverwrites=34594568, identical
across both run sets). Only wall_s differs (this box ran two
CPU-bound lane drivers concurrently). Both rows now have two
independent full 100M run sets (gate 4-pass + third pair each) in
exact agreement.

Details in `output/results.md`; raw outputs in `output/gate/` (8
replay transcripts), `output/third/` (4 pair transcripts),
`output/calibration/` (k18 gate 2 passes + third 1 pass),
`output/battery100m.log` (per-pass timestamps) and
`output/lane16901-r818-r847-lines.txt` (the upstream lane-log INDET
lines and the 155th/158th-host exploratory completion lines,
verified line-by-line against the published 158th kit's lane log).
These are measurement records only; verdicts are NOT consumed and
the rows remain adoption-pending scratch either way. The published
gate-indef-30m lane records are unchanged.

## Incident (honest record)

One sandbox environment reset interrupted the battery: the first
driver start (14:01:34Z, pid 2278) completed the k18 calibration
(14:02:26Z) and began r818's gate passes, then died in the
~14:02-14:07Z reset wave. The relaunched driver (14:08:59Z, pid 212)
re-verified the binary/third sha pins (printed in its START line),
honored the resume guards (k18cal gate.ok marker, per-pass
replay_done, .done markers) and completed the battery
(BATTERY100M_ALL_COMPLETE 14:57:23Z). The calibration was therefore
executed once, in the pre-reset sandbox instance of the same session
host, and not re-run after relaunch; all per-pass outputs survived
on the persistent mount. Determinism makes the merged run
equivalent to a single run; the raw transcripts are the ground truth
either way.

## Reproduction

```
bash scripts/battery100m.sh <deadline-epoch>
```

Staging paths as in the script header
(`BAT=.../_n11-189th-r818r847-indef100m-battery`); the pinned binary
and third_impl are the staging assets sha-pinned above. Inputs are
included in `input/` (byte-identical to the 16901 lane's row inputs;
k18.input.csv is the shared calibration input). One 100M gate pass
took ~2.5-4 min on the executing host class under concurrent lane
load.
