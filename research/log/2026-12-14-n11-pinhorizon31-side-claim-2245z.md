# pin-horizon forward side batch 31 claim (2245z session, 2026-12-14)

Claim-before-measure: this claim is published before PINHZ31_START.
Batch 31 of the 1530z pin-horizon series, next cheapest after
batch 30 (2245z, claim f55c1b72, kit b9590326 + 16b446e9).

## Selected rows (6 far unmeasured rows, 5 dup groups)

- r39372 == r1735  (key 1153484454560276480:544, legal 83, s5 157682)
- r47880 == r1519  (key 1152921508910202880:33554434, legal 87, s5 427031)
- r28963 == r2244  (key 1152923737989840896:131200, legal 83, s5 197383)
- r39868 == r2244  (key 1152923737989840896:131200, legal 83, s5 197383)
- r23550 == r1452  (key 3531103582835245056:0, legal 81, s5 210875)
- r7249  == r1347  (key 1152921504607899648:68719476737, legal 96, s5 414090)

## Selection basis (disclosed)

Same-session continuation of the 22:44-22:50Z whole-mount
re-derivation (batch-29 claim 593d2bd6 documents the walk: 3,244
r<N>.done + 3,099 r<N>.third.done + 13 r<N>.esc.done, 3,156 distinct
rows, 3,048 both markers; 3,597 dup groups of the pinned probe
worklist sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
exact string key comparison per the 1731z erratum 83cf1608; 43
qualifying groups / 47 open far rows under the strict same-cap
partner criterion at crossing time), minus the batch-29 six
(r37537, r49758, r46165, r46243, r20928, r3508) and the batch-30
six (r20802, r22801, r35229, r9445, r40592, r48460), both measured
and published this session. These six rows are the next cheapest
by partner gate node count: partner gate nodes 8,206,532 /
8,305,922 / 8,386,423 (x2) / 8,522,015 / 8,879,574, continuing
directly above batch 30's maximum (8,172,594).

FRESHNESS (disclosed, machine-checked 23:42Z before this claim):
no new done/third/esc marker has appeared under any _n11* lane
directory since the 22:50Z walk (the only new _n11* entries are
this session's own batch-29/30 measurement banks); all six
candidate rows verified UNSTAGED (no r<N>.done, r<N>.third.done or
r<N>.esc.done anywhere under _n11*, bounded depth 4) and no mount
directory exists for any of their classes (4227/12545/5291/5258/
6062/12184), so these rows are genuine far-future lane
obligations. Host-era rows (<= 544) excluded per the 1515z map
convention (r7249 = 7249 > 544 is far).

GROUP STRUCTURE (disclosed): the r2244 group is EXACTLY-3-MEMBER
(partner + two far unmeasured members r28963 and r39868); both
far members are discharged in this one batch, closing the group
completely (b15 r718 / b19 r2260 / b29 r2224+r739 precedent:
members of the same dup group share the same expected ledger, so
closing a group now is strictly cheaper than leaving a residual
obligation). The r1735, r1519, r1452 and r1347 groups are
exactly-2-member. All groups re-derived by exact string key match
on the pinned worklist.

## Expected partner ledgers (pinned verbatim, re-read this session)

Partners re-read from the lane outputs on the knowledge mount this
session; 4-pass gate agreement and third A/B pair identity
re-verified per partner from the raw files (fields 4-8 gate,
fields 3-8,10- third, wallS excluded):

- r1735 (173rd-class6040 lane):
  gate "83,0,15000000,1,8206532" (4/4 node-exact @15M),
  third "5,83,83,1,9609723,5301433,1153484454560276480,544,clean,quads=95670,ttOverwrites=5415421,memoPower=22"
  (A/B pair-identical @15M) -- WIN-form expected for r39372.
- r1519 (169th-class14743 lane):
  gate "87,0,15000000,2,8305922",
  third "5,87,87,2,9733406,5194318,1152921508910202880,33554434,clean,quads=95670,ttOverwrites=5539102,memoPower=22"
  -- LOSS-form expected for r47880.
- r2244 (173rd-class6203 lane):
  gate "83,0,15000000,2,8386423",
  third "5,83,83,2,9664757,5484973,1152923737989840896,131200,clean,quads=95670,ttOverwrites=5470453,memoPower=22"
  -- LOSS-form expected for r28963 and r39868.
- r1452 (168th-class11490 lane):
  gate "81,0,15000000,1,8522015",
  third "5,81,81,1,9934975,5651004,3531103582835245056,0,clean,quads=95670,ttOverwrites=5740673,memoPower=22"
  -- WIN-form expected for r23550.
- r1347 (166th-class34912 lane):
  gate "96,0,15000000,1,8879574",
  third "5,96,96,1,10491093,5457258,1152921504607899648,68719476737,clean,quads=95670,ttOverwrites=6296789,memoPower=22"
  -- WIN-form expected for r7249.

## Protocol

Gate: 4 independent fresh-cold host_bin passes @15M node-exact on
replay fields 4-8. Third: pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps (15M/15M). Empty/short/corrupt output is a HARD
ERROR (1215z lesson). Resume-safe; the measurement is driven by
sequential foreground invocations (the sandbox kills background
jobs, batch-30 execution-shape disclosure). Verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. Standard 11x11 empty board
remains UNKNOWN.
