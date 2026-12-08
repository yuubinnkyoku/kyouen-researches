# n11 third-60M escalation battery: r3006 (233rd host kit, 2026-12-08)

Closure of the gate-only WIN corroboration gap r3006 found by the
2026-12-08 16:15Z session's in-flight preverify of the active lanes
(kit n11-lane-preverify-15601-34197-20261208, commit 32d87ccf):
probe-worklist row r3006 (class 34197, key
1153484455634010113:67108864, legal 89) resolved decisively on the
gate at the 30M cap (result=1, 25,812,344 nodes, 4/4 node-exact,
class-34197 lane log 2026-12-08 15:41:50Z; 15M 4/4 INDET -> 30M
escalation) but the pinned third_impl.js exhausted its 30M cap
(runlimit:cap, 30,000,001 nodes, A-side; B skipped per lane protocol
on deterministic runlimit; the lane's r3006.third.done records
"0 30000001 30000000 indef") - third-side budget insufficiency, not
a verdict conflict. This battery re-runs the pinned third_impl.js
pair (A/B independent runs) at the 60M cap, following the 180th-host
r724/r730, 221st-host r989/r1814/r2026 and 224th-host r1399
precedents. Pre-registered BEFORE launch in
research/log/2026-12-08-n11-r3006-third60m-battery-staging.md
(commit ba361486).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (34197
included) are UNKNOWN at all times. No verdict is consumed by this
experiment; the row remains adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Results (independent re-parse from the raw transcripts, this kit)

| row | class | key | legal | third @60M (A==B) | gate @30M (reference) |
|-----|-------|-----|-------|-------------------|----------------------|
| r3006 | 34197 | 1153484455634010113:67108864 | 89 | result=1 @30,500,189, clean | result=1 @25,812,344 |

The A/B pair is node-identical on fields 1-8,10- (wallS excluded:
412.02 A / 407.80 B); the row resolves within the 60M budget (status
clean). With the published gate verdict, the row now carries
complete two-implementation agreement - the preverify kit's OPEN
corroboration-gap set (r3006 was the only gate-only WIN gap found
there) is empty again for the 34197 segment measured so far.

## Protocol

- Pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet pin; `scripts/third_impl.js` byte-exact copy), run as
  `node third_impl.js --lo=1153484455634010113 --hi=67108864
  --stones=5 --legal=89 --row=3006 --cap=60000000` twice
  (independent A/B runs; determinism asserted by pair node-identity
  on fields 1-8,10-, wallS excluded).
- Driver script `scripts/third60m_r3006.sh` sha256
  `2a9424bb0f37f69f97252fc0347881a49330e1f72e728ac3a69a31fcf7e314a6`
  (bash -n OK; adapted from the published 224th-kit
  third60m_r1399.sh with r3006 facts; pinned in the staging log
  BEFORE launch).
- Row facts from the pinned probe worklist (sha
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`),
  verified at staging against the class-34197 lane's facts file and
  the lane log START line (15:25:21Z: key 1153484455634010113:67108864
  legal=89).
- Reference gate verdict (published lane record): r3006 result=1
  25,812,344 nodes @30M (4/4 node-exact; 15M 4/4 INDET -> 30M
  escalation); third @30M runlimit:cap 30,000,001 nodes (A-side; B
  skipped per lane protocol on deterministic runlimit).
- Resume-safe (per-side .out skipped when it already ends with a
  verdict line); reset-safe (outputs on the persistent knowledge
  mount; engine restored from the battery third/ copy).

## Verification

`scripts/verify-third60m-233rd.py` re-derives everything from this
kit's files alone (gates V1-V6, all PASS, deterministic): third
line well-formedness and facts agreement, A/B pair node-identity,
verdict/nodes/status, two-implementation agreement with the
published gate verdict, benign-stderr sidecars, and driver-log
consistency. Raw transcripts in `output/`; the driver log
(`output/third60m.log`) covers all three driver generations
including the two environment-reset kills.

## Incidents (honest record)

1. **Two execution-environment resets killed the first two driver
   generations** (launched 16:32:30Z and 16:35:54Z) before any side
   completed; the third generation (16:39:30Z) ran A (done 16:46:23Z)
   and B to completion. The resume guard never fired (no side had a
   verdict line before the resets; zero-byte partials restart from
   scratch by design); measurement loss zero. The same reset wave
   killed this session's 14165/14168/15453 lane drivers, which were
   relaunched resume-safe with zero completed-pass loss (see the
   16:25Z reclaim claim 1639766d and the session log).
2. **Concurrent sessions**: the class-34197 lane driver (r3006's
   home lane) is owned by the parallel 15:07Z session (claim
   21872379); this session owns the r3006 battery per the staging
   log ba361486, with no overlap in claimed work. The 232nd-kit
   duplicate-publication race (commit e588dcfa) prompted an extra
   pre-push re-check of latest main for any parallel r3006 battery
   kit; none was found at push time (see Ordinal record).
3. **34197 lane log EIO**: the lane's lane34197.log suffered a
   transient EIO (stat OK / read failure) during the preverify
   session; the lane is live elsewhere and was not touched; kit
   lane-lines are re-derived from raw transcripts (preverify kit
   disclosure). No effect on this battery.

## Ordinal record (honest)

At this kit's push, the highest published host ordinal is the 232nd
(r3005 indef-100M battery, published by this session at 16:20:49Z;
the parallel 75a72f6c RESULT kit shares the same battery and did not
consume an ordinal - see the race disclosure e588dcfa); 233rd is the
next free number. Host ordinals and any parallel r3006 kit were
re-checked against latest main immediately before the push.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (34197
included) remain UNKNOWN at every point. No verdict is consumed;
the row remains adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s figures are df-pn
bookkeeping, not win/loss distance. check.py/build.py not run (no
repo checkout on this host; standing disclosure).
