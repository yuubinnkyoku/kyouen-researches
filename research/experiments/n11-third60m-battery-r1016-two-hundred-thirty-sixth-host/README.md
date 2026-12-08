# n11 third-60M escalation battery: r1016 (236th host kit, 2026-12-08)

Closure of the gate-decisive + third-indef-at-30M row r1016 in the
class-25835 segment (156th lane): probe worklist row r1016 (class
25835, key 1152921504607928320:33556480, legal 96) resolved
decisively on the gate at the 30M cap (result=1, 25,074,499 nodes,
4/4 node-exact, r1016.done 17:15:21Z; 15M 4/4 INDET -> 30M
escalation) but the pinned third_impl.js exhausted its 30M cap
(runlimit:cap, 30,000,001 nodes, A-side 17:43:16Z; B skipped per lane
protocol on deterministic runlimit; the lane's r1016.third.done
records "0 30000001 30000000 indef") - third-side budget
insufficiency, not a verdict conflict (the r989/r1814/r2026
gate-decisive + third-indef-at-cap pattern, 221st host kit). This
battery re-runs the pinned third_impl.js pair (A/B independent
runs) at the 60M cap, following the 180th-host r724/r730,
221st-host r989/r1814/r2026, 224th-host r1399, 233rd-host r3006 and
234th-host r1564 precedents. Pre-registered BEFORE launch by the
owner session in
research/log/2026-12-08-n11-r1016-third60m-preregistration-1749z.md
(commit 6d339e9d, which also claims the 236th host-kit ordinal);
the owner session died ~17:55Z immediately after the A pass, and
the takeover was pre-registered BEFORE relaunch in
research/log/2026-12-08-n11-r1016-battery-takeover-1812z.md
(commit cac5ffe2).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (25835
included) are UNKNOWN at all times. No verdict is consumed by this
experiment; the row remains adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Results (independent re-parse from the raw transcripts, this kit)

| row | class | key | legal | third @60M (A==B) | gate @30M (reference) |
|-----|-------|-----|-------|-------------------|----------------------|
| r1016 | 25835 | 1152921504607928320:33556480 | 96 | result=1 @30,333,867, clean | result=1 @25,074,499 |

The A/B pair is node-identical on fields 1-8,10- (wallS excluded:
439.91 A / 199.73 B); the row resolves within the 60M budget (status
clean, 30,333,867 < 60,000,000 - just past the 30M cap that the
lane's third side had exhausted, consistent with the gate verdict).
With the published gate verdict, the row now carries complete
two-implementation agreement: the third implementation, given 2x
the lane's third-side budget, corroborates the gate WIN at
30,333,867 nodes.

## Protocol

- Pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet pin; `scripts/third_impl.js` byte-exact copy), run as
  `node third_impl.js --lo=1152921504607928320 --hi=33556480
  --stones=5 --legal=96 --row=1016 --cap=60000000` twice
  (independent A/B runs; determinism asserted by pair node-identity
  on fields 1-8,10-, wallS excluded).
- Driver script `scripts/third60m_r1016.sh` sha256
  `ad4efc10824d2c2191aa26bee8adc736965a82ff515509e347c7898b8ccd57cd`
  (bash; byte-exact copy of the battery's scripts/third60m.sh on
  the knowledge mount, filename adapted to the 234th-kit
  convention; resume-safe per-side SKIP guard: a side whose .out
  already ends with a verdict line is skipped, not re-run).
- Row facts from the pinned probe worklist (sha
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`),
  verified at pre-registration against the 156th class-25835 lane
  record (key 1152921504607928320:33556480 legal=96).
- Reference gate verdict (published lane record): r1016 result=1
  25,074,499 nodes @30M (4/4 node-exact; 15M 4/4 INDET -> 30M
  escalation); third @30M runlimit:cap 30,000,001 nodes (A-side; B
  skipped per lane protocol on deterministic runlimit).
- Resume-safe (per-side .out skipped when it already ends with a
  verdict line); reset-safe (outputs on the persistent knowledge
  mount; engine restored from the battery third/ copy).

## Verification

`scripts/verify-third60m-236th.py` re-derives everything from this
kit's files alone (gates V1-V6, all PASS, deterministic): third
line well-formedness and facts agreement, A/B pair node-identity,
verdict/nodes/status, two-implementation agreement with the
published gate verdict, benign-stderr sidecars, and driver-log
consistency with the documented two-generation history. Raw
transcripts in `output/`.

## Incidents (honest record)

1. **Owner death mid-battery + takeover**: the owner session
   (pre-registration 6d339e9d 17:47:18Z, launch 17:47:22Z pid 1372)
   completed the A pass at 17:54:46Z and died before starting B (no
   B file, no B log line; driver absent from /proc at 18:06:09Z and
   18:11:31Z; same failure class as the 17:18Z env-reset 71b9bc16
   and the 16:15Z host death fbb68ced). This session diagnosed the
   death read-only, pre-registered the takeover in cac5ffe2 BEFORE
   relaunch, and relaunched the resume-safe driver at 18:12:14Z
   (pid 366): A SKIPs, B runs. The log therefore carries exactly
   two THIRD60M_START lines (owner + takeover generations) and one
   "A SKIP (done)" line - the honest two-generation record, encoded
   as such in verify gate V6.
2. **Concurrent sessions**: this host also runs the class-14170 lane
   driver (owned by this session per claim 22706145; relaunched
   resume-safe at 18:09:45Z after this session's own ~18:08Z env
   reset - before the battery relaunch, so the battery's B pass ran
   in a single uninterrupted generation). No other session has
   published any r1016 escalation result or a competing r1016
   battery claim (main re-checked before the takeover push and
   again before this kit's push).
3. The A pass ran under high host load (wall 439.91s, owner
   generation); the B pass ran under lighter load (wall 199.73s).
   wallS is excluded from every identity gate; node counts are
   load-independent.

## Ordinal record (honest)

The 236th host-kit ordinal was claimed by the owner session's
pre-registration (6d339e9d, 17:49Z); this kit inherits that claim
per the takeover (cac5ffe2). At this kit's push, the highest
published host ordinal is the 235th (r985+r1009 indef-100M
batteries, 9a083773); host ordinals and any parallel r1016 kit were
re-checked against latest main immediately before the push.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (25835
included) remain UNKNOWN at every point. No verdict is consumed;
the row remains adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s figures are df-pn
bookkeeping, not win/loss distance. check.py/build.py not run (no
repo checkout on this host; standing disclosure).
