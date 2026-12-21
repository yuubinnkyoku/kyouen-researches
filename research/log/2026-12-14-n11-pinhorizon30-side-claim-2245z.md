# pin-horizon forward side batch 30 claim (2245z session, 2026-12-14)

Claim-before-measure: this claim is published before PINHZ30_START.
Batch 30 of the 1530z pin-horizon series, next cheapest after batch
29 (2245z, claim 593d2bd6, kit 1cf0565d + faea89a6).

## Selected rows (6 far unmeasured rows, 6 dup groups, all exactly-2-member)

- r20802 == r1059  (key 1152921504640401408:69271552, legal 88, s5 901442)
- r22801 == r1608  (key 1154047404513689604:70385924046848, legal 86, s5 520970)
- r35229 == r1592  (key 1153203117022511360:16777216, legal 88, s5 519951)
- r9445  == r1188  (key 1152921504606848001:70368744177665, legal 94, s5 327926)
- r40592 == r2163  (key 1157425104234229760:268435456, legal 99, s5 763386)
- r48460 == r2121  (key 1157425653990035456:268435456, legal 102, s5 625104)

## Selection basis (disclosed)

Same-session continuation of the 22:44-22:50Z whole-mount
re-derivation (batch-29 claim 593d2bd6 documents the walk: 3,244
r<N>.done + 3,099 r<N>.third.done + 13 r<N>.esc.done, 3,156 distinct
rows, 3,48 both markers; 3,597 dup groups of the pinned probe
worklist sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
exact string key comparison per the 1731z erratum 83cf1608; 43
qualifying groups / 47 open far rows under the strict same-cap
partner criterion at crossing time). These six rows are the next
cheapest after the batch-29 six by partner gate node count: partner
gate nodes 7,576,410 / 7,617,785 / 7,835,644 / 8,013,411 / 8,043,259
/ 8,172,594, continuing directly above batch 29's maximum (7,480,822).
All six groups are exactly-2-member (re-derived by exact string key
match). All six far row classes (31893, 34849, 15402, 12235, 23962,
20080) are UNSTAGED: no mount directory of any kind exists for any
of them (machine-checked this session). Host-era rows (<= 544)
excluded per the 1515z map convention (r9445 = 9445 > 544 is far).
The batch-29 rows (r37537, r49758, r46165, r46243, r20928, r3508)
are excluded as measured (their done markers are on the mount).

## Expected partner ledgers (pinned verbatim, re-read this session)

Partners re-read from the lane outputs on the knowledge mount this
session; 4-pass gate agreement and third A/B pair identity
re-verified per partner from the raw files (fields 4-8 gate,
fields 3-8,10- third, wallS excluded):

- r1059 (160th-class30565 lane):
  gate "88,0,15000000,1,7576410" (4/4 node-exact @15M),
  third "5,88,88,1,9041574,4961582,1152921504640401408,69271552,clean,quads=95670,ttOverwrites=4847281,memoPower=22"
  (A/B pair-identical @15M) -- WIN-form expected for r20802.
- r1608 (170th-class15453 lane):
  gate "86,0,15000000,2,7617785",
  third "5,86,86,2,8803337,4763882,1154047404513689604,70385924046848,clean,quads=95670,ttOverwrites=4609080,memoPower=22"
  -- LOSS-form expected for r22801.
- r1592 (170th-class15453 lane):
  gate "88,0,15000000,2,7835644",
  third "5,88,88,2,9201207,4982642,1153203117022511360,16777216,clean,quads=95670,ttOverwrites=5006911,memoPower=22"
  -- LOSS-form expected for r35229.
- r1188 (163rd-class34948 lane):
  gate "94,0,15000000,2,8013411",
  third "5,94,94,2,9395182,5017895,1152921504606848001,70368744177665,clean,quads=95670,ttOverwrites=5200879,memoPower=22"
  -- LOSS-form expected for r9445.
- r2163 (215th-class23966 lane):
  gate "99,0,15000000,2,8043259",
  third "5,99,99,2,9332212,5058106,1157425104234229760,268435456,clean,quads=95670,ttOverwrites=5137911,memoPower=22"
  -- LOSS-form expected for r40592.
- r2121 (215th-class23966 lane):
  gate "102,0,15000000,2,8172594",
  third "5,102,102,2,9540465,5152597,1157425653990035456,268435456,clean,quads=95670,ttOverwrites=5346162,memoPower=22"
  -- LOSS-form expected for r48460.

## Protocol

Gate: 4 independent fresh-cold host_bin passes @15M node-exact on
replay fields 4-8. Third: pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps (15M/15M). Empty/short/corrupt output is a HARD
ERROR (1215z lesson). Resume-safe. Verdicts are NOT consumed; all
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only. Standard 11x11 empty board remains UNKNOWN.
