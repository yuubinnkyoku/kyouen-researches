# n11 third-60M escalation battery: r1399 (224th host kit, 2026-12-08)

Closure of the one NEW open third-cap corroboration gap found by the
2026-12-08 ~04:20Z session's raw-level scan of the active lanes:
probe-worklist row r1399 (class 5160, key
1153485622791372804:0, legal 94) resolved decisively on the gate at
the 30M cap (result=2, 25,884,778 nodes, 4/4 node-exact, class-5160
lane log 2026-12-07 22:14:30Z) but the pinned third_impl.js
exhausted its 30M cap (runlimit:cap, 30,000,001 nodes, A-side; B
skipped per lane protocol on deterministic runlimit) - third-side
budget insufficiency, not a verdict conflict. This battery re-runs
the pinned third_impl.js pair (A/B independent runs) at the 60M
cap, following the 180th-host r724/r730 and 221st-host
r989/r1814/r2026 precedents.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (5160
included) are UNKNOWN at all times. No verdict is consumed by this
experiment; the row remains adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Results (independent re-parse from the raw transcripts, this kit)

| row | class | key | legal | third @60M (A==B) | gate @30M (reference) |
|-----|-------|-----|-------|-------------------|----------------------|
| r1399 | 5160 | 1153485622791372804:0 | 94 | result=2 @31,336,736, clean | result=2 @25,884,778 |

The A/B pair is node-identical on fields 1-8,10- (wallS excluded:
383.49 A / 330.89 B); the row resolves within the 60M budget (status
clean). With the published gate verdict, the row now carries
complete two-implementation agreement - the raw-level
corroboration-gap scan's OPEN set (which this session's scan found
to contain exactly r1399 among the active lanes' new rows; r989/
r1814/r2026 were closed by the 221st battery, r1816/r2023 by the
100M batteries, r985/r1764 are gate-indef rows, not gaps) is empty
again for the lanes measured so far.

## Protocol

- Pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (k07 kit pin; `scripts/third_impl.js` byte-exact copy), run as
  `node third_impl.js --lo=1153485622791372804 --hi=0 --stones=5
  --legal=94 --row=1399 --cap=60000000` twice (independent A/B runs;
  determinism asserted by pair node-identity on fields 1-8,10-,
  wallS excluded).
- Row facts from the pinned probe worklist (sha
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`),
  verified at staging against the class-5160 lane's
  rows1396-1450-facts.txt (line 1399: key 1153485622791372804:0,
  legal 94) and the lane log START line (04:22:38Z Dec 7 era: key
  1153485622791372804:0 legal=94).
- Reference gate verdict (published lane record): r1399 result=2
  25,884,778 nodes @30M (4/4 node-exact; 15M 4/4 INDET -> 30M
  escalation); third @30M runlimit:cap 30,000,001 nodes (A-side; B
  skipped per lane protocol on deterministic runlimit; the lane's
  r1399.third.done records "0 30000001 30000000 indef").
- Resume-safe (per-side .out skipped when it already ends with a
  verdict line); reset-safe (outputs on the persistent knowledge
  mount; engine restored from the battery third/ copy).

## Verification

`scripts/verify-third60m-224th.py` re-derives everything from this
kit's files alone (gates V1-V6, all PASS, deterministic): third
line well-formedness and facts agreement, A/B pair node-identity,
verdict/nodes/status, two-implementation agreement with the
published gate verdict, benign-stderr sidecars, and driver-log
consistency. Raw transcripts in `output/`; the driver log
(`output/third60m.log`) covers both driver generations including
the resume-safe relaunch.

## Incidents (honest record)

1. **~04:38Z environment reset killed the first driver generation**
   (launched 04:25:33Z) mid r1399 B (A had completed 04:31:59Z with
   a verdict line and persisted). The reset also rolled the
   knowledge-mount view back such that the B-side partial files
   (created 04:32Z, zero bytes) disappeared. The 04:41:14Z relaunch
   confirmed the resume guard (`r1399 A SKIP (done)`) and re-ran B
   from scratch (04:46:45Z done). Measurement loss zero (a partial
   pass without a verdict line restarts from scratch by design).
2. **Concurrent sessions**: the parallel long-term-lane session
   owned and closed out the class-6040 lane (LANE6040_DONE 04:37:58Z,
   223rd kit 688b60a1/c59a091c/8af87a6e) and claimed the r1764
   100M battery (fcef6d43); no overlap with this battery's row.
   This session owns the class-5160 lane (r1399's home lane) per
   the claim log 7d50a2d4.

## Ordinal record (honest)

At this kit's push, the highest published host ordinal is the 223rd
(class-6040 closeout, published by the parallel session 04:41Z);
224th is the next free number. Host ordinals re-checked against
latest main immediately before the push.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (5160
included) remain UNKNOWN at every point. No verdict is consumed;
the row remains adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s figures are df-pn
bookkeeping, not win/loss distance. check.py/build.py not run (no
repo checkout on this host; standing disclosure).
