# Session log: 2026-12-07 ~13:46-14:1xZ long-term-lane session (194th host)

## Context at session start (13:46Z)

- Latest main HEAD at first check: `bf5197cd` (192nd host kit,
  13:43:48Z). The 193rd host kit (class-12857 segment battery,
  3 commits `abf259eb`/`4eaf1622`/`652c7ead`, 13:48:37-13:49:00Z)
  was pushed by a parallel session while this session was verifying
  lane driver liveness; re-fetched before this session's own push.
- Knowledge resume notes (191st host entry) read in full; epistemic
  state unchanged: 11x11 empty board UNKNOWN, verdicts not consumed.

## Work item 1: dead lane driver recovery (8956 + 5535 lanes)

Both frontier lane drivers were found dead from sandbox environment
resets (the ~13:41-13:45Z reset wave that also killed the 185th
session host):

- 8956 lane (rows 1288-1341): last write r1324.done 13:45:49Z, no
  third files for r1324 after 3.5+ min (third pairs take ~1 min on
  this row class). 37/54 gate-done at death.
- 5535 lane (rows 1671-1725): last write r1681.done 13:41:22Z, no
  third files for r1681 after 6+ min. 21/55 rows done at death.

Resume-safe relaunched BOTH on this session's host at 13:49:3xZ
(`nice -n 19`, deadline ~16:49Z): k18cal SKIP via gate.ok on both,
SKIP (done) guards verified in both logs (r1288-r1323 / r1671-r1680),
r1324 and r1681 third pairs resumed. Coordination notes appended to
both lane READMEs. CPU budget respected: 2 CPU-bound lanes on this
2-core box, no other jobs launched here while they run.

## Work item 2: r1254 exploratory 100M battery recovery + publication

The r1254 battery (staged by the ~12:4xZ session as nominal 188th,
launched by the 185th session host 12:55:56Z) completed at 13:30:16Z
(BATTERY100M_DONE) but its executing host died ~13:41Z before
kit/publication. The 193rd kit (parallel session) closed the 12857
lane publish WITHOUT the battery, so this session recovered it:

- Verified all pins: bin/host_bin sha256 36542394..., third_impl.js
  sha256 08ea958f... (both equal the all-lane pins); staging
  MANIFEST-sha256 c22c4682... re-hashed 6/6.
- Verified calibration: k18cal gate pp1/pp2 replay fields 4-8 =
  88,0,15000000,2,2794769 (both exact); third k18cal prefix
  third,k18cal,5,88,88,2,3206199,1825665 exact.
- Verified gate: 4/4 passes node-exact `95,0,100000000,1,40839599`.
- Verified third: A/B node-identical on fields 1-8,10-
  (result=1, nodes=48950725; wallS 317.18/323.87 excluded).
- Cross-checked input/r1254.input.csv byte-identical to the 12857
  lane's r1254 input; facts entry 1254,1188950301626863648:0,95;
  upstream lane-log INDET lines (12:11:31/12:15:55/12:18:12Z) match
  the 193rd kit's published lane log.
- Result: **r1254 resolves to result=1 at 100M** (gate 40,839,599
  nodes; third 48,950,725 nodes), two-implementation agreement. The
  30M lane records are unchanged; measurement record only, verdict
  NOT consumed, row remains adoption-pending scratch.

Kit published as
`research/experiments/n11-indef100m-battery-class12857-r1254-one-hundred-ninety-fourth-host/`
(host ordinal re-checked against main immediately before push; the
193rd was the last used n11 host ordinal). Fetch-back git blob sha1
verification recorded in the push session note.

## Incidents and honest limits

- This host did not run any search: the battery raws were produced by
  the 185th session host and recovered from the persistent mount.
- check.py/build.py not run (sandbox has no repo clone; customary
  disclosure).
- The 189th battery staging (r818/r847, class 16901) remains
  UNLAUNCHED: this box already runs 2 CPU-bound lanes; launch is
  deferred to a session with free capacity (check the staging README
  launch note and lane logs first).

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes (12857 included)
UNKNOWN at all times. All rows adoption-pending scratch; verdicts NOT
consumed; WIN/LOSS adjudication is chain-owner only; nodes/wall_s
are df-pn bookkeeping.
