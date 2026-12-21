# n11 class-14168 segment 5854-5911 closed: 58 rows two-impl complete (6 WIN, 52 LOSS, 0 unresolved)

Experiment window: 2026-12-08 12:05Z - 2026-12-09 06:12:44Z
(LANE14168_DONE). Kit assembled, verified and published by the
2026-12-09 ~05:38Z long-term-lane session, which reclaimed the dead
lane (claim 9e986ac0, 05:35Z, BEFORE relaunch; owner env-death in the
~03:36-03:53Z teardown wave) and relaunched it 05:35:27Z (deadline
1796805660, nice 19, DEADLINE_STOP resume-safe). Kit ordinal is
deliberately NOT assigned: the 249th ordinal collision (erratum E1,
dcd8a30f) is pending chain-owner arbitration; this kit is named by
content and the census/chain owner assigns the effective ordinal.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (incl.
14168) are UNKNOWN at all times. No verdict is consumed by this
experiment; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Segment and result

- Probe worklist rows 5854..5911, 58 rows, all serving_class 14168
  (pinned worklist copy sha256 202992f5434aeeaa..., byte-identical to
  all prior lanes' copies; boundary rows 5853=11598 / 5912=14165).
  Legal range 82..110. Keys: 58 distinct / 58 rows (intra-segment
  duplicate keys: 0).
- Protocol: gate 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields 4-8, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M gate battery. Third: pinned
  third_impl.js A/B pair at the resolving cap, node-identical
  (fields 1-8,10-, wall_s excluded).
- **58/58 rows measured, 0 unresolved: 6 WIN, 52 LOSS.**
  Two-impl agreement 58/58. WIN rows: 5856, 5858, 5861, 5871, 5874,
  5882. k18 calibration: gate 2 passes 88,0,15000000,2,2794769
  node-exact; third prefix third,k18cal,5,88,88,2,3206199,1825665.
- Gate 30M escalations (6): r5856, r5861, r5870, r5874, r5887, r5903
  (all 30M 4/4 node-exact). Third at 30M (8): the six above plus
  r5865 and r5910 (third-only escalation; gate decisive @15M).
- Lane generations: 17 START lines 2026-12-08 12:05:11Z ->
  2026-12-09 05:35:27Z (this session's relaunch), all with the same
  bin/third pins (see C11); per-pass replay_done SKIP guards and
  .done row skips made every generation resume-safe (371 SKIP lines
  in the log). Final generation closed r5897..r5911 (15 rows,
  05:35:36-06:12:44).

## Cross-segment duplicate keys: 4 discharged, 3 open obligations

Backward (vs rows 1..5853), from the staging README:
- **r5871 = r1275** (class 12857, 193rd kit): WIN pin DISCHARGED -
  fresh gate WIN(1) @7,055,066 + third WIN(1) @8,238,527 @15M
  node-exact against the published pin (C8a).
- **r5889 = r593** (class 13758, 143rd gate lane): gate pin
  DISCHARGED - fresh gate LOSS(2) @2,504,702 == anchor (C8b); the
  lane's third pair LOSS(2) @2,847,137 is a NEW two-impl measurement.
- **r5896 = r646** (class 14103, 143rd gate lane): gate pin
  DISCHARGED - fresh gate LOSS(2) @3,168,656 == anchor (C8c); third
  LOSS(2) @3,627,942 NEW.
- **r5902 = r5786** (class 14161, 220th lane): both sides measured
  fresh two-impl (14161 closed r5786 02:59:15Z, this lane closed
  r5902 05:43:33Z); machine-verified node-exact across lanes (C9):
  gate 4/4 replay lines equal (wall_s excluded) + third A
  node-identical (row id, wall excluded), LOSS(2) @8,010,719 /
  @9,523,143. Closed dup group candidate for the next census.
- r5906 = r5850 (class 14165, staged-unstarted): no obligation.
- **r5911 = r2777** (class 14171, lane in progress): 14168 measured
  first (LOSS(2) gate @10,287,374 + third @12,166,790 @15M) ->
  node-exact reproduction obligation for 14171's r2777 when it
  arrives (r1717 mechanism).
- Forward: **r5910 = r5967** (class 14170, unmeasured): obligation
  for the 14170 lane when it arrives.

## Verification (from-scratch, 14/14 PASS, 2-run byte-identical)

scripts/verify_14168_closed.py reads only primary on-disk raws (lane
output, pinned inputs, and the local mounts of the 143rd gate lane
and the 14161 lane for the dup anchors). Checks: C1/C2 k18cal gate
2-pass node-exact pinned values + third pinned prefix; C3 58/58 rows
closed; C4 per-row two-impl verdict agreement + pair-identical
marker; C5 gate 4/4 node-exact at the resolving cap vs the .done
marker; C5b gate key/legal vs the facts file; C6 third A/B
node-identical (wall excluded) + values vs third.done + clean; C7
tally; C8a/b/c dup pins vs published anchors; C9 cross-lane
r5902==r5786; C10 serving_class uniform; C11 pins (host_bin
36542394eb3f7ab0, third_impl 08ea958ff59c3234, worklist
202992f5434aeeaa, k18 40a6aa78aa4eb769). Executed this session with
a working bash (the ~05:03Z platform failure had recovered); two
runs byte-identical (output/verify-output{,-run2}.txt).

## Kit contents

- input/: k18.input.csv, r5854..r5911.input.csv (58 row inputs),
  rows5854-5911-facts.txt (row,key,legal)
- output/: raw-gate-passes.txt (1024 lines, all passes incl. INDET
  escalations, tagged row,cap,pp), raw-third.txt (124 lines),
  raw-k18cal.txt, results-gate-14168.csv (per-row two-impl summary),
  verify-report-14168.txt, verify-output{,-run2}.txt, lane14168.log
  (full 17-generation driver log)
- scripts/: lane14168.sh (driver), assemble/consolidate/gen_manifest
  (staging originals), verify_14168_closed.py (closure verifier),
  gen_results_14168.py (results CSV generator)
- queue.txt (58 rows), MANIFEST-sha256

## Epistemic status

All numbers above are finite df-pn computations on probe rows:
adoption-pending scratch, verdicts NOT consumed. Standard 11x11
empty board remains UNKNOWN. This segment closure makes class 14168
a closeout candidate for the next coverage census (together with
the 14161 segment, LANE14161_DONE 05:58:04Z the same morning).

(check.py/build.py not run; no repo checkout; computer unreachable.)
