# n11 third-60M escalation battery: r5931 (239th host kit, 2026-12-08)

Closure of the gate-decisive + third-indef-at-30M row r5931 in the
class-14170 segment (178th lane): probe worklist row r5931 (class
14170, key 1152921504606851104:68719476738, legal 104) resolved
decisively on the gate at the 30M cap (result=1, 26,656,768 nodes,
4/4 node-exact, r5931.done; 15M 4/4 INDET -> 30M escalation) but the
pinned third_impl.js exhausted its 30M cap (runlimit:cap,
30,000,001 nodes, A-side 194.78s; B skipped per lane protocol on
deterministic runlimit; the lane's r5931.third.done records
"0 30000001 30000000 indef") - third-side budget insufficiency, not
a verdict conflict. This is the 14170 lane's second
gate-decisive-WIN / third-indef row (after r5919), with the
identical 30M signature as r1016 (class 25835) and r5919 before
their batteries (runlimit:cap, field8 ~15.07M, ttOverwrites ~25.8M).
This battery re-runs the pinned third_impl.js pair (A/B independent
runs) at the 60M cap, following the 180th-host r724/r730, 221st-host
r989/r1814/r2026, 224th-host r1399, 233rd-host r3006, 234th-host
r1564, 236th-host r1016 and 237th-host r5919 precedents.
Pre-registered BEFORE launch in
research/log/2026-12-08-n11-r5931-third60m-battery-prereg-1942z.md
(commit a8f1fc83 19:41:17Z). PUBLISHER DISCLOSURE: this kit is
published by a THIRD-PARTY session that owns neither live lane
(14170 owner claim 22706145, 14168 reclaimer 5ed64288), the same
session that published the 19:40Z cross-lane preverify (aecbdcfd,
parser 3966b8d1, PREVERIFY_BAD=0 both, which included r5931's gate
and third raw lines among the re-derived battery-needed rows) and
the 236th-kit second-host re-parse (f0008a6d/6c7fa1c8). The lane's
r5931 gate verdict was therefore already independently re-derived at
raw level by this session before the battery. Single uninterrupted
generation: prereg 19:41:17Z, launch 19:41:20Z (pid 1493), A done
19:42:54Z, B done 19:44:23Z, THIRD60M_END 19:44:23Z.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (14170
included) are UNKNOWN at all times. No verdict is consumed by this
experiment; the row remains adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Results (independent re-parse from the raw transcripts, this kit)

| row | class | key | legal | third @60M (A==B) | gate @30M (reference) |
|-----|-------|-----|-------|-------------------|----------------------|
| r5931 | 14170 | 1152921504606851104:68719476738 | 104 | result=1 @31,921,560, clean | result=1 @26,656,768 |

The A/B pair is node-identical on fields 1-8,10- (wallS excluded:
90.22 A / 88.36 B); the row resolves within the 60M budget (status
clean, 31,921,560 < 60,000,000 - just past the 30M cap that the
lane's third side had exhausted, consistent with the gate verdict).
With the published gate verdict, the row now carries complete
two-implementation agreement: the third implementation, given 2x
the lane's third-side budget, corroborates the gate WIN at
31,921,560 nodes (the r1016/r5919 pattern: r1016 gate @25,074,499
-> third @30,333,867; r5919 gate @24,981,947 -> third @30,483,305;
r5931 gate @26,656,768 -> third @31,921,560). The WIN-keyed
consistency obligation (r5954-style, disclosed in the prereg) is
satisfied: no LOSS-side result, no pair disagreement. With r5919
(237th kit 59b7128c) and r5931 (this kit), both battery-needed rows
of the 14170 lane's first 22 complete rows (19:40Z preverify
snapshot aecbdcfd) are now closed externally with WIN(1)
two-impl agreement.

## Protocol

- Pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet pin; `scripts/third_impl.js` byte-exact copy), run as
  `node third_impl.js --lo=1152921504606851104 --hi=68719476738
  --stones=5 --legal=104 --row=5931 --cap=60000000` twice
  (independent A/B runs; determinism asserted by pair node-identity
  on fields 1-8,10-, wallS excluded).
- Driver script `scripts/third60m_r5931.sh` sha256
  `de7682534fd39b94c91b5113a73e57a4ebf4a006c623e766048fbfe4756682b0`
  (bash; byte-exact copy of the battery's scripts/third60m_r5931.sh
  on the knowledge mount, already published with the prereg in
  a8f1fc83; resume-safe per-side SKIP guard).
- Row facts from the pinned probe worklist (sha
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`),
  verified at pre-registration against the 178th class-14170 lane
  record (key 1152921504606851104:68719476738 legal=104) and
  re-derived raw-level in the 19:40Z preverify (aecbdcfd).
- Reference gate verdict (published lane record): r5931 result=1
  26,656,768 nodes @30M (4/4 node-exact; 15M 4/4 INDET -> 30M
  escalation); third @30M runlimit:cap 30,000,001 nodes (A-side; B
  skipped per lane protocol on deterministic runlimit).
- Resume-safe (per-side .out skipped when it already ends with a
  verdict line); reset-safe (outputs on the persistent knowledge
  mount; engine restored from the battery third/ copy).

## Verification

`scripts/verify-third60m-239th.py` re-derives everything from this
kit's files alone (gates V1-V6, all PASS, deterministic): third
line well-formedness and facts agreement, A/B pair node-identity,
verdict/nodes/status, two-implementation agreement with the
published gate verdict, benign-stderr sidecars, and driver-log
consistency with the documented single-generation history. Raw
transcripts in `output/`.

## Incidents (honest record)

1. **None on this battery.** Single generation: prereg a8f1fc83
   19:41:17Z (BEFORE launch), START 19:41:20Z pid 1493, A done
   19:42:54Z (90.22s), B done 19:44:23Z (88.36s), THIRD60M_END
   19:44:23Z. No SKIP lines, no takeover, no owner death.
2. **Concurrent sessions**: the 14170 and 14168 lane drivers
   belong to other sessions and were alive throughout; this
   battery ran as a single nice-19 node process on this session's
   host (fleet CPU modesty respected). No other session has
   published any r5931 escalation result or a competing r5931
   battery claim (main re-checked before the prereg push and again
   before this kit's push).
3. Both passes ran under comparable host load (wall 90.22s A /
   88.36s B); wallS is excluded from every identity gate; node
   counts are load-independent.

## Ordinal record (honest)

The 239th host-kit ordinal is claimed by this kit's push. At this
kit's push, the highest published host ordinals are the 236th
(r1016 third-60M battery, fa8e3e81), the 237th (r5919 third-60M
battery, 59b7128c) and the 238th (class-16008 closeout, 38808395);
host ordinals and any parallel r5931 kit were re-checked against
latest main immediately before the push.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (14170
included) remain UNKNOWN at every point. No verdict is consumed;
the row remains adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s figures are df-pn
bookkeeping, not win/loss distance. check.py/build.py not run (no
repo checkout on this host; standing disclosure).
