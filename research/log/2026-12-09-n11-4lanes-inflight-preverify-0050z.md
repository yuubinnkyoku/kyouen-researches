# 2026-12-09 ~00:45Z 4-lane inflight preverify session log

Session: the ~00:06Z long-term-lane session (4-lane reclaim claim
`04f5c9e1` 00:09:29Z; 246th kit publisher `a38ba62e`+`04da0c6f`+
`cd901882`; r5778 battery prereg `e34920cf` 00:30:23Z).

## What was done

1. Fetched the published 23:16Z 14168 preverify script from main and
   re-ran it verbatim (byte-identical, blob 99de29d1) against the live
   14168 lane: 30 rows re-derived (was 25 at 23:16Z; +r5879, r5880,
   r5881, r5882, r5883), 6W/24L, 0 INDET, PREVERIFY_BAD=0.
2. Derived the 14170 parser mechanically (parameters verbatim from
   the published 8da547d8 kit): 26 rows re-derived (was 24; +r5935,
   r5936, r5937-gate), 7W/19L, third-INDET r5919/r5931 (published 60M
   battery resolutions on record), r5937 third-pair disclosed
   in-flight, PREVERIFY_BAD=0.
3. Derived the 14161 parser (parameters from the published 22:18Z
   kit): 42 rows re-derived, 8W/34L, third-INDET r5778 (60M battery
   in flight under prereg e34920cf), PREVERIFY_BAD=0. New closure:
   dup group [5779, r636] CLOSED node-exact - the lane measured
   r5779 gate WIN(1) @7,307,912 @15M exactly as the published
   obligation pinned, plus the key's first third WIN(1) @8,543,646
   A/B pair-identical. Obligation check upgraded to a full anchor
   check and passes.
4. Derived the 14171 parser (parameters from the published 22:18Z
   kit): 44 rows re-derived, 10W/34L, third-INDET r2746 (published
   battery resolution on record), r2768 in-flight at 30M escalation,
   PREVERIFY_BAD=0. Dup group [2766, r638] CLOSED re-derived (gate
   WIN(1) @7,653,487 node-exact + first third WIN(1) @8,858,144
   pair-identical); obligation upgraded to anchor check.

Concurrent third-party snapshots of 14161 (3abfc488) and 14168
(c146fa4d) published mid-preparation both report zero failures;
cross-cited in the kit README as independent cross-validation.

## Incident: hosting-env reset ~00:41Z

A bash call overran the 120s default timeout and the hosting env was
reset and abandoned, killing all four lane drivers and the in-flight
r5778 battery (launched 00:31:14Z; A-side 0-byte output lost).
Relaunched everything 00:41:49-54Z (drivers resume-safe; battery A
restarted from scratch, deadline 01:16:47Z). Lesson re-confirmed:
never let a bash call (including preverify runs) exceed its
timeout; run one preverify per call with timeout_seconds=300.

## Epistemic state

11x11 empty board UNKNOWN; all closure classes UNKNOWN; verdicts NOT
consumed; rows adoption-pending scratch; WIN/LOSS adjudication
chain-owner only. check.py/build.py not run (no repo checkout).
