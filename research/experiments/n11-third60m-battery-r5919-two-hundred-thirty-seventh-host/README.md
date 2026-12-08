# n11 third-60M escalation battery: r5919 (237th host kit, 2026-12-08)

Closure of the gate-decisive + third-indef-at-30M row r5919 in the
class-14170 segment (178th lane): probe worklist row r5919 (class
14170, key 1152921504606847009:68719476738, legal 97) resolved
decisively on the gate at the 30M cap (result=1, 24,981,947 nodes,
4/4 node-exact, r5919.done 18:30:17Z; 15M 4/4 INDET -> 30M
escalation) but the pinned third_impl.js exhausted its 30M cap
(runlimit:cap, 30,000,001 nodes, A-side 18:32:25Z, 84.47s; B skipped
per lane protocol on deterministic runlimit; the lane's
r5919.third.done records "0 30000001 30000000 indef") - third-side
budget insufficiency, not a verdict conflict. This is the 14170
lane's first gate-decisive-WIN / third-indef row, with the identical
30M signature as r1016 (class 25835) before its battery (runlimit:cap,
field8 ~15.2M, ttOverwrites ~25.8M). This battery re-runs the pinned
third_impl.js pair (A/B independent runs) at the 60M cap, following
the 180th-host r724/r730, 221st-host r989/r1814/r2026, 224th-host
r1399, 233rd-host r3006, 234th-host r1564 and 236th-host r1016
precedents. Pre-registered BEFORE launch by the owner session in
research/log/2026-12-08-n11-r5919-third60m-battery-prereg-1845z.md
(commit fecaff9e; the owner session owns the 14170 lane per claim
22706145, gen-4 relaunch record b63f9856). Unlike the 236th kit,
this battery ran in a single uninterrupted generation (no owner
death, no takeover): prereg 18:41:08Z, launch 18:41:41Z (pid 1049),
A done 18:45:07Z, B done 18:48:26Z, THIRD60M_END 18:48:30Z.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (14170
included) are UNKNOWN at all times. No verdict is consumed by this
experiment; the row remains adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Results (independent re-parse from the raw transcripts, this kit)

| row | class | key | legal | third @60M (A==B) | gate @30M (reference) |
|-----|-------|-----|-------|-------------------|----------------------|
| r5919 | 14170 | 1152921504606847009:68719476738 | 97 | result=1 @30,483,305, clean | result=1 @24,981,947 |

The A/B pair is node-identical on fields 1-8,10- (wallS excluded:
202.10 A / 194.72 B); the row resolves within the 60M budget (status
clean, 30,483,305 < 60,000,000 - just past the 30M cap that the
lane's third side had exhausted, consistent with the gate verdict).
With the published gate verdict, the row now carries complete
two-implementation agreement: the third implementation, given 2x
the lane's third-side budget, corroborates the gate WIN at
30,483,305 nodes (the r1016 / 236th-kit pattern: r1016 gate
@25,074,499 -> third @30,333,867; r5919 gate @24,981,947 -> third
@30,483,305). The WIN-keyed consistency obligation
(r5954-style, disclosed in the prereg) is satisfied: no LOSS-side
result, no pair disagreement.

## Protocol

- Pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet pin; `scripts/third_impl.js` byte-exact copy), run as
  `node third_impl.js --lo=1152921504606847009 --hi=68719476738
  --stones=5 --legal=97 --row=5919 --cap=60000000` twice
  (independent A/B runs; determinism asserted by pair node-identity
  on fields 1-8,10-, wallS excluded).
- Driver script `scripts/third60m_r5919.sh` sha256
  `dadac6f4024721bc6f331dfb16b2b75cb40b7ee1d641ea45e405050a9dd38d64`
  (bash; byte-exact copy of the battery's scripts/third60m_r5919.sh
  on the knowledge mount, already published with the prereg in
  fecaff9e; resume-safe per-side SKIP guard: a side whose .out
  already ends with a verdict line is skipped, not re-run).
- Row facts from the pinned probe worklist (sha
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`),
  verified at pre-registration against the 178th class-14170 lane
  record (key 1152921504606847009:68719476738 legal=97).
- Reference gate verdict (published lane record): r5919 result=1
  24,981,947 nodes @30M (4/4 node-exact; 15M 4/4 INDET -> 30M
  escalation); third @30M runlimit:cap 30,000,001 nodes (A-side; B
  skipped per lane protocol on deterministic runlimit).
- Resume-safe (per-side .out skipped when it already ends with a
  verdict line); reset-safe (outputs on the persistent knowledge
  mount; engine restored from the battery third/ copy).

## Verification

`scripts/verify-third60m-237th.py` re-derives everything from this
kit's files alone (gates V1-V6, all PASS, deterministic): third
line well-formedness and facts agreement, A/B pair node-identity,
verdict/nodes/status, two-implementation agreement with the
published gate verdict, benign-stderr sidecars, and driver-log
consistency with the documented single-generation history. Raw
transcripts in `output/`.

## Incidents (honest record)

1. **None on this battery.** Single generation: prereg fecaff9e
   18:41:08Z (BEFORE launch), START 18:41:41Z pid 1049, A done
   18:45:07Z, B done 18:48:26Z, THIRD60M_END 18:48:30Z. No SKIP
   lines, no takeover, no owner death (unlike the 236th kit's
   two-generation history).
2. **Concurrent sessions**: this host also runs the class-14170
   lane driver (owned by this session per claim 22706145; gen-4
   relaunched 18:37:03Z, b63f9856) and, from 18:49:50Z, the
   reclaimed class-14168 lane driver (claim 5ed64288). A
   banner-less second driver stream ("P") was observed writing to
   the 14170 lane log from 18:39:18Z; its r5920/r5921/r5922 work
   was independently verified as legitimate (node-exact agreement
   with this session's gen-4 stream) and is reported separately;
   it does not touch this battery (r5919 was complete before P's
   first observed line, and the battery's outputs are
   single-written, mtimes 18:45/18:48, one START/one END). No
   other session has published any r5919 escalation result or a
   competing r5919 battery claim (main re-checked before the
   prereg push and again before this kit's push).
3. Both passes ran under comparable host load (wall 202.10s A /
   194.72s B); wallS is excluded from every identity gate; node
   counts are load-independent.

## Ordinal record (honest)

The 237th host-kit ordinal is claimed by this kit's push. At this
kit's push, the highest published host ordinal is the 236th (r1016
third-60M battery, fa8e3e81); host ordinals and any parallel r5919
kit were re-checked against latest main immediately before the
push.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (14170
included) remain UNKNOWN at every point. No verdict is consumed;
the row remains adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s figures are df-pn
bookkeeping, not win/loss distance. check.py/build.py not run (no
repo checkout on this host; standing disclosure).
