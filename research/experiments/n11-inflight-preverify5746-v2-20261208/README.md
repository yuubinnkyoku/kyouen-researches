# n11 inflight preverify v2: class-5746 lane post-reclaim snapshot

Read-only independent verification of the 216th class-5746 lane's
completed rows at 2026-12-08 ~22:05Z, immediately after the 5746
reclaim (claim 0088d719, relaunch 21:53Z and again at 21:56Z
after an env reset). This extends the 17:21Z inflight preverify
(1e745dba, 16 rows) to the full pre-reclaim state: 20 gate-done
rows (r5390..r5409) plus the r5410 mid-30M-escalation partial.

Purpose: the reclaim changed the driver generation. This snapshot
independently re-derives every verdict the dead generation
(died ~18:01Z with its hosting env) produced, so the relaunch is
documented to inherit a sound state, and any later corruption of
these raws is detectable against this publication.

## Method

`preverify_5746_v2.py` (published alongside, py_compile clean,
exit 0) is a from-scratch parser. It does NOT reuse lane-script
logic. Gates P0-P9:

- P0 pins: lane bin/third/worklist sha256 == fleet pins
  (36542394eb3f7ab0..., 08ea958ff59c3234...,
  202992f5434aeeaa...) 3/3
- P1 per-row gate 4/4 node-exact at the resolving cap, vs .done
- P2 escalation legitimacy: every 30M-resolved row shows 15M 4/4
  INDET first
- P3 third A/B node-identical (wall excluded) vs .third.done,
  reason=clean
- P4 two-impl agreement: gate result == third result, all rows
- P5 key/legal: facts == worklist == input csv == pp key fields
  == third lo/hi fields
- P6 dupkey anchors: r5390=r140 LOSS and r5391=r178 WIN,
  node-exact vs the 17:21Z published values
- P7 post-snapshot stability: rows 5390..5404 byte-value
  identical to the 1e745dba report (raws unchanged by the death)
- P8 r5410 pre-reclaim partial: 15M 4/4 INDET node-exact
  @15,000,000; 30M pp1-2 (dead generation, 18:03/18:04Z) 
  node-identical result=2 @16,297,088. pp3/pp4 are new-generation
  outputs (21:56Z relaunch) outside this snapshot: disclosed, not
  asserted; when a new-gen pass completes with replay_done it is
  cross-checked against the dead-gen pair as a bonus
  determinism check (P8b, none complete at snapshot time)
- P9 k18cal chain: gate 2x result=2 @2,794,769, third result=2
  @3,206,199 (fleet known answers)

## Result: TOTAL BAD rows = 0, all gates PASS

20 done rows: **3 WIN [5391, 5402, 5405] / 17 LOSS / 0 INDEF**.
New since the 17:21Z snapshot: r5405 resolved WIN@30M (gate
@15,607,905, third @18,638,653), r5406/r5407/r5408/r5409 all
LOSS@15M. All 15 previously-published rows re-derived identical
(P7). Full per-row values in output/report-5746-v2.txt.

r5410 is heading to LOSS@30M per the dead-gen pp1-2 pair
(result=2 @16,297,088); the relaunched driver is completing
pp3-4 and the third pair now. No verdict is asserted here for
r5410.

## Disclosures

1. The lane driver is LIVE while this preverify runs; pp3/pp4 of
   r5410 were being written concurrently (new generation). Only
   pre-reclaim files are asserted; the race is disclosed in P8.
2. Scheduled long-term-lane run WITHOUT desktop-app access: the
   user's computer was unreachable all session. Evidence is the
   persistent knowledge mount + latest main.
3. check.py / build.py not run (no repo checkout; standing
   disclosure).
4. Verdicts are NOT consumed; every row stays adoption-pending
   scratch. WIN/LOSS adjudication belongs to the chain owner.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, S2, and every closure class (5746
included) remain UNKNOWN at every point. nodes/wall_s are df-pn
bookkeeping, not win/loss distance.
