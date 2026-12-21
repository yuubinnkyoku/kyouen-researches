# 2026-12-09 n11 r2746 third-60M battery kit session log

Session: 2026-12-09 ~07:42-08:3xZ long-term-lane session (the session
that reclaimed the 14171/15601/5160 lanes per claim 109e3e17,
completed the 14171 lane, closed r2774 by its own third-60M battery
kit 51fd8f71, and published the 0800Z coverage census e3b973f5).

## Why this kit exists

While running the 14171 closeout preverify (adapted from
preverify_14161.py; PREVERIFY_OK=171 PREVERIFY_BAD=0, 56/56 gate rows
re-derived, 52/52 resolved-third rows two-impl), the preverify
honestly flagged 4 third-INDET rows: r2746, r2770, r2773, r2774.
Three had published external closures (r2770 indef-100M battery
302e4d70, r2773 250th kit, r2774 battery kit 51fd8f71 published
earlier this session). r2746 had NONE: its third-60M battery had run
to completion 2026-12-08 22:40:50-22:44:04Z under the prereg 49ce0d8a
(pushed 22:40:38Z, BEFORE launch), but the post-run kit was never
published - the closure evidence existed only on the knowledge mount
(the standing "no important evidence in non-reproducible local state
only" concern). This kit publishes it.

## What was done

1. Located the battery dir _r2746-third60m-battery on the knowledge
   mount; confirmed the run log (single generation, A done 22:42:27,
   B done 22:44:03, pair node-identical, DONE 22:44:04).
2. Confirmed the prereg on main: commit
   49ce0d8ac2ca90ae057dfdcbe435dd2ec54373ce (2026-12-08T22:40:38Z,
   research/log/2026-12-08-n11-r2746-third60m-prereg-2255z.md) - 12
   seconds BEFORE the battery start; the prereg message pins the
   gate facts, the no-dupkey-partner status, the engine sha and the
   output dir, all matching the battery as run.
3. Staged the kit (output raws + errs + battery.log, scripts, input
   csv) and wrote verify-third60m-r2746.py (V1-V7, adapted from the
   r2774 kit's verifier; V6 checks the prereg-before-launch ordering
   against the pinned prereg timestamp).
4. Two verify runs, byte-identical; MANIFEST pins every kit file.

## Result

r2746 two-impl CLOSED: gate LOSS(2) @28,655,829 @30M (4/4 pp
node-exact, lane mount) + third A/B node-identical LOSS(2)
@33,906,560 @60M clean (walls 96.92/95.85). With this kit, all 56
rows of the 14171 lane have two-impl closure evidence: 52 in-lane
resolved thirds + 4 external battery closures (r2746 this kit,
r2770 302e4d70, r2773 250th kit, r2774 51fd8f71).

## Incidents (disclosed)

- An env reset at ~08:30Z (caused by this session's own violation of
  the standing no-broad-recursive-ops-over-the-knowledge-mount lesson
  during an r2746 provenance search) killed this session's 15601 and
  5160 drivers mid-row (r2831 gate, r1440 30M escalation); both were
  relaunched immediately (08:31:08Z generation, setsid, resume-safe
  guards, no data loss) and are running under the same claim
  109e3e17 deadline 10:41Z.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable
(scheduled task run).
