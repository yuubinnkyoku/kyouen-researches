# pin-horizon forward side batch 29 claim (2245z session, 2026-12-14)

Claim-before-measure: this claim is published before PINHZ29_START.
Batch 29 of the 1530z pin-horizon series, next cheapest after batch
28 (2139z, claim 57bca96a, kit c5473f34 + a7c7103b).

## Selected rows (6 far unmeasured rows, 4 dup groups)

- r37537 == r2224  (key 1153484454560268290:2129920, legal 84, s5 125701)
- r49758 == r2224  (same key, same group)
- r46165 == r739   (key 1152921505160511488:32768, legal 82, s5 919203)
- r46243 == r739   (same key, same group)
- r20928 == r1052  (key 1152923772349583360:134217728, legal 88, s5 897016)
- r3508  == r1183  (key 1153484454560269313:70368744177664, legal 92, s5 116049)

## Selection basis (disclosed)

The obligation set was re-derived this session from primary sources
(whole-mount done-marker walk 22:44-22:50Z, bounded depth 4 over all
290 _n11* dirs, parallel-4: 3,244 r<N>.done + 3,099 r<N>.third.done +
13 r<N>.esc.done marker files, 3,156 distinct rows with a standard
marker, 3,048 rows with both done+third -- exactly the batch-28
README snapshot 3,232/3,087/3,144/3,036 plus the 12 batch-27/28
completions), crossed against all duplicate-key groups of the pinned
probe worklist (sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
63,759 lines, exact string key comparison per the 1731z
awk-precision erratum 83cf1608): 3,597 dup groups (matching every
prior snapshot), 53 groups with a measured member and far unmeasured
members / 60 open far rows, of which 43 qualifying groups / 47 open
far rows under the strict same-cap partner criterion (the 10
exclusions are the batch-28 README's nine cross-cap/gate-only groups
plus the r2026 INDEF-third group, re-counted this session and
unchanged). Cheapest six rows by partner gate node count: partner
gate nodes 7,119,610 / 7,279,786 / 7,302,418 / 7,480,822, continuing
directly above batch 28's maximum (7,087,749).

## Group disclosures (claim)

- r2224 group is EXACTLY-3-MEMBER (r2224 + r37537 + r49758); both far
  members are claimed and measured in this one batch, closing the
  group completely (b15 r718 / b19 r2260 precedent: members of the
  same dup group share the same expected ledger, so closing the group
  now is strictly cheaper than leaving a residual obligation).
- r739 group is EXACTLY-3-MEMBER (r739 + r46165 + r46243); same
  one-batch closure.
- r1052 group is exactly-2-member (r1052 + r20928).
- r1183 group is exactly-2-member (r1183 + r3508).
- All keys compared as strings only (1731z erratum 83cf1608).
- All six far row classes (3593, 3560, 31284, 31587, 31896, 3392)
  are UNSTAGED: no mount directory of any kind exists for any of them
  (machine-checked this session). Host-era rows (<= 544) excluded per
  the 1515z map convention (r3508 = 3508 > 544 is far).

## Expected partner ledgers (pinned verbatim, re-read this session)

Partners re-read from the lane outputs on the knowledge mount this
session; 4-pass gate agreement and third A/B pair identity
re-verified per partner from the raw files (fields 4-8 gate,
fields 3-8,10- third, wallS excluded):

- r2224 (173rd-class6203 lane):
  gate "84,0,15000000,2,7119610" (4/4 node-exact @15M),
  third "5,84,84,2,8174485,4561138,1153484454560268290,2129920,clean,quads=95670,ttOverwrites=3980271,memoPower=22"
  (A/B pair-identical @15M) -- LOSS-form expected for r37537, r49758.
- r739 (150th-class31600 lane):
  gate "82,0,15000000,2,7279786",
  third "5,82,82,2,8404629,4645910,1152921505160511488,32768,clean,quads=95670,ttOverwrites=4210379,memoPower=22"
  -- LOSS-form expected for r46165, r46243.
- r1052 (160th-class30565 lane):
  gate "88,0,15000000,1,7302418",
  third "5,88,88,1,8481084,4617725,1152923772349583360,134217728,clean,quads=95670,ttOverwrites=4286830,memoPower=22"
  -- WIN-form expected for r20928 (partner result=1).
- r1183 (163rd-class34948 lane):
  gate "92,0,15000000,2,7480822",
  third "5,92,92,2,8781343,4720804,1153484454560269313,70368744177664,clean,quads=95670,ttOverwrites=4587054,memoPower=22"
  -- LOSS-form expected for r3508.

## Protocol

Gate: 4 independent fresh-cold host_bin passes @15M node-exact on
replay fields 4-8. Third: pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps (15M/15M). Empty/short/corrupt output is a HARD
ERROR (1215z lesson). Resume-safe. Verdicts are NOT consumed; all
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only. Standard 11x11 empty board remains UNKNOWN.
