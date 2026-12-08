# n11 third-60M escalation battery: r1564 (234th host kit, 2026-12-08)

Closure of the gate-only WIN corroboration gap r1564 in the
class-15453 segment, flagged as a closeout obligation by the
16:12Z orphan-lane preverify (kit 4fd02116) and named in the
15601+34197 preverify kit (32d87ccf) alongside r3006: probe
worklist row r1564 (class 15453, key 5764888998010945792:16777216,
legal 93) resolved decisively on the gate at the 30M cap
(result=1, 26,023,001 nodes, 4/4 node-exact, class-15453 lane log
2026-12-08 08:03:50Z; 15M 4/4 INDET -> 30M escalation) but the
pinned third_impl.js exhausted its 30M cap (runlimit:cap,
30,000,001 nodes, A-side; B skipped per lane protocol on
deterministic runlimit; the lane's r1564.third.done records
"0 30000001 30000000 indef") - third-side budget insufficiency,
not a verdict conflict. This battery re-runs the pinned
third_impl.js pair (A/B independent runs) at the 60M cap,
following the 180th-host r724/r730, 221st-host r989/r1814/r2026,
224th-host r1399 and 233rd-host r3006 precedents. Pre-registered
BEFORE launch in
research/log/2026-12-08-n11-r1564-r1572-battery-staging-takeover-1705z.md
(commit afeaceab), which also discloses the takeover of the silent
10:35Z staging.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (15453
included) are UNKNOWN at all times. No verdict is consumed by this
experiment; the row remains adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Results (independent re-parse from the raw transcripts, this kit)

| row | class | key | legal | third @60M (A==B) | gate @30M (reference) |
|-----|-------|-----|-------|-------------------|----------------------|
| r1564 | 15453 | 5764888998010945792:16777216 | 93 | result=1 @31,268,647, clean | result=1 @26,023,001 |

The A/B pair is node-identical on fields 1-8,10- (wallS excluded:
454.62 A / 468.59 B); the row resolves within the 60M budget (status
clean). With the published gate verdict, the row now carries
complete two-implementation agreement - the 15453 segment's one
gate-only WIN corroboration gap is closed. The segment's other
closeout obligation, r1572 (gate-indef-30m), is pre-registered for
an indef-100M battery in the same staging log.

## Protocol

- Pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet pin; `scripts/third_impl.js` byte-exact copy), run as
  `node third_impl.js --lo=5764888998010945792 --hi=16777216
  --stones=5 --legal=93 --row=1564 --cap=60000000` twice
  (independent A/B runs; determinism asserted by pair node-identity
  on fields 1-8,10-, wallS excluded).
- Driver script `scripts/third60m_r1564.sh` sha256
  `1676a5c4d4d8eb5465498fcd80a7b7843f44c1cf66494675ccd73deb87927625`
  (bash -n OK; staged silently at 10:35Z by a dead session, taken
  over and re-verified by this session; r3006-pattern resume-safe
  script with r1564 facts; pinned in the takeover staging log
  BEFORE launch).
- Row facts from the pinned probe worklist (sha
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`),
  verified at staging against the class-15453 lane's facts file and
  the lane log START line (07:51:35Z: key 5764888998010945792:16777216
  legal=93).
- Reference gate verdict (published lane record): r1564 result=1
  26,023,001 nodes @30M (4/4 node-exact; 15M 4/4 INDET -> 30M
  escalation); third @30M runlimit:cap 30,000,001 nodes (A-side; B
  skipped per lane protocol on deterministic runlimit).
- Resume-safe (per-side .out skipped when it already ends with a
  verdict line); reset-safe (outputs on the persistent knowledge
  mount; engine restored from the battery third/ copy).

## Verification

`scripts/verify-third60m-234th.py` re-derives everything from this
kit's files alone (gates V1-V6, all PASS, deterministic): third
line well-formedness and facts agreement, A/B pair node-identity,
verdict/nodes/status, two-implementation agreement with the
published gate verdict, benign-stderr sidecars, and driver-log
consistency. Raw transcripts in `output/`.

## Incidents (honest record)

1. **Silent 10:35Z staging takeover**: the battery dir (script +
   engine copy, zero outputs) was found staged at 10:35Z by an
   earlier session with no repo pre-registration and no output
   writes for ~6.5h; that session is dead (the 13:3x-14:2xZ death
   wave). This session (the current 15453 lane owner per claim
   1639766d) took the battery over, re-verified every pin, and
   pre-registered the takeover in afeaceab BEFORE launch. The
   staged script is byte-identical to what this session would have
   written (same facts, same resume-safe pattern).
2. **Concurrent sessions**: the class-15453 lane driver (r1564's
   home lane) is owned by this session (claim 1639766d, relaunched
   16:39Z, currently past r1601). No other session has published
   any r1564 escalation claim (main re-checked before the staging
   push and again before this kit's push).
3. No environment resets occurred during the battery run (single
   driver generation, 16:57:44Z START).

## Ordinal record (honest)

At this kit's push, the highest published host ordinal is the 233rd
(r3006 third-60M battery, published by this session at 16:54:30Z,
commit ae72149e); 234th is the next free number. Host ordinals and
any parallel r1564 kit were re-checked against latest main
immediately before the push.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (15453
included) remain UNKNOWN at every point. No verdict is consumed;
the row remains adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s figures are df-pn
bookkeeping, not win/loss distance. check.py/build.py not run (no
repo checkout on this host; standing disclosure).
