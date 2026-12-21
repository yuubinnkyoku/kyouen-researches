# Session log: 2026-12-07 long-term-lane session (197th host)

## Context at session start

- Continuation of the ~13:46-14:1xZ session (194th host): this
  session's earlier work published the 194th kit (r1254 battery
  recovery, commit `40730291`, 13:54:54Z), resolved the 8956
  duplicate-driver incident (self-kill after a false liveness
  diagnosis; all 7 affected rows machine-verified 4/4 node-exact),
  staged the 11641 lane (PREPARED, NOT STARTED), cross-checked the
  193rd kit's r1264/r1271 third lines against the 96th/128th host
  pins, launched and completed the 189th battery (r818/r847), and
  finished the 8956 lane (LANE8956_DONE 14:58:12Z).
- Epistemic state unchanged: 11x11 empty board UNKNOWN, verdicts
  not consumed, all rows adoption-pending scratch.

## Work item: 189th battery verification + publication (this kit)

- Verified all pins: bin/host_bin sha256 36542394... and
  third_impl.js sha256 08ea958f... (equal to the all-lane pins);
  input hashes re-hashed (r818 7a14aa98..., r847 8e192a69...).
- Verified calibration: k18cal gate pp1/pp2 replay fields 4-8 =
  88,0,15000000,2,2794769 (both exact); third k18cal prefix
  third,k18cal,5,88,88,2,3206199,1825665 exact.
- Verified gate: r818 4/4 node-exact `97,0,100000000,2,31239701`;
  r847 4/4 node-exact `91,0,100000000,1,33154651`.
- Verified third: r818 A/B node-identical result=2 @36,984,239
  (wallS 413.18/415.31); r847 A/B node-identical result=1
  @38,788,872 (wallS 467.89/418.61); .done markers consistent.
- Discovered during kit preparation: the published 158th-host kit
  already contains exploratory 100M runs of both rows
  (`output/exploratory-100m/`, added by commit `0aa11fc9`,
  2026-12-06 22:09:42Z). Fetched all 6 published transcripts from
  main and compared field-by-field: every node field agrees with
  this battery, including ttOverwrites (32789935 / 34594568). The
  upstream lane-log INDET lines and exploratory completion lines
  were verified line-by-line against the published 158th kit's
  lane16901.log.
- Honest correction recorded in the README: the battery staging
  README's "only rows without a completed 100M escalation" claim
  was stale; the 158th kit's exploratory runs predate it.
- Host ordinal re-checked before push: 195th taken by the audit-15
  SHV commit `1872a93b` (13:59:16Z), then 196th taken by the
  194th-kit SHV commit `178962bd` (15:04:06Z) while this kit was
  being assembled; this kit publishes as 197th. HEAD at final
  re-check: `178962bd` (no n11 commits beyond it at push time).

## Concurrent work on this box (CPU budget)

- 5535 lane driver (rows 1671-1725) running since 14:09Z relaunch,
  `nice -n 19`, deadline ~17:09Z; not touched by this publication.
- 8956 lane complete (LANE8956_DONE 14:58:12Z); assemble/consolidate
  pending ownership check against the parallel session (no
  assemble outputs present at kit-build time).

## Incidents and honest limits

- The battery's own environment-reset incident is recorded in the
  README (one reset between the 14:01:34Z and 14:08:59Z driver
  starts; calibration executed once pre-reset, resume guards
  honored after relaunch).
- check.py/build.py not run (sandbox has no repo clone; customary
  disclosure).
- This host did run the searches published here (unlike the 194th
  kit, which recovered a dead host's runs).

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes (16901 included)
UNKNOWN at all times. All rows adoption-pending scratch; verdicts NOT
consumed; WIN/LOSS adjudication is chain-owner only; nodes/wall_s
are df-pn bookkeeping.
