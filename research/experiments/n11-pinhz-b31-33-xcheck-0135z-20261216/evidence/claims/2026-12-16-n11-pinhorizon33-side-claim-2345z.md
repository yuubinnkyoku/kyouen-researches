# pin-horizon forward side batch 33 claim (2345z session, 2026-12-16)

Claim-before-measure: this claim is published before PINHZ33_START.
Batch 33 of the 1530z pin-horizon forward-side series, next cheapest
after batch 32 (same 2345z session: claim 93663278, kit commits
0cadc8cc + 7f9370b9, session log 9ebce8ad). Session disclosure:
same-session second continuation (batch 31 reclaim, batch 32, and
batch 33 all in this 2345z run; disclosed in the batch-32 session
log).

## Selected rows (6 far unmeasured rows, 6 dup groups)

- r15727 == r991   (key 1152921504606982145:8, legal 88, s5 795081)
- r22737 == r1611  (key 1154047404513689604:85899345920, legal 86, s5 521085)
- r40233 == r2020  (key 1152921504875286532:16, legal 96, s5 704585)
- r20217 == r1614  (key 1153202979583557888:17825792, legal 78, s5 521270)
- r60914 == r1066  (key 1152921505143980032:1081344, legal 85, s5 903065)
- r20697 == r734   (key 1152921505160495105:32768, legal 88, s5 914090)

## Selection basis (disclosed)

The obligation set was re-derived this session from primary sources
(whole-mount marker walk 00:50-01:00Z 2026-12-16 over all 293 _n11*
dirs: 3,268 r<N>.done + 3,123 r<N>.third.done + 13 r<N>.esc.done
marker files, 3,180 distinct rows with a standard marker -- exactly
the batch-32 claim walk (3,262/3,117/13 files) plus the 6 batch-32
completions, so no new markers exist beyond this session's own
batch-32 bank: freshness), crossed against all duplicate-key groups
of the pinned probe worklist (sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
63,759 lines, exact string key comparison per the 1731z
awk-precision erratum 83cf1608): 3,597 dup groups (matching every
prior snapshot); strict same-cap partner criterion (a partner's
gate and third measured at the same cap, third not INDEF) -> 22
qualifying groups / 23 open far rows -- exactly the batch-32
session-log snapshot (22/23), now re-derived from primary sources.
The 10 exclusions are unchanged (eight cross-cap 15M/30M groups,
one gate-only group r634, the r2026 INDEF-third group); seven
further groups qualify at partner cap 30M (8 far rows) and are all
more expensive than every 15M candidate. Cheapest six rows by
partner gate node count: 10,493,380 / 10,603,748 / 10,645,635 /
10,679,198 / 10,738,527 / 10,890,331, continuing directly above
batch 32's maximum (10,439,018). These are the same six candidates
projected in the batch-32 session log, now confirmed from primary
sources.

## Group disclosures (claim)

- All six groups are EXACTLY-2-MEMBER (partner + one far
  unmeasured member each; re-derived by exact string key match).
- Keys compared as strings only (1731z erratum 83cf1608).
- All six far row classes (25359, 34848, 21857, 30541, 30564,
  31065) are UNSTAGED: no mount directory of any kind exists for
  any of them (machine-checked this session). Host-era rows
  (<= 544) excluded per the 1515z map convention (all six far rows
  are > 544).
- Far definition: a row is far unmeasured iff it has zero standard
  markers (no r<N>.done, r<N>.third.done or r<N>.esc.done anywhere
  under _n11*) and probe_order > 544.

## Expected partner ledgers (pinned verbatim, re-read this session)

Partners re-read from the lane outputs on the knowledge mount this
session; 4-pass gate agreement and third A/B pair identity
re-verified per partner from the raw files (fields 4-8 gate,
fields 3-8,10- third, wallS excluded):

- r991 (156th-class25835 lane):
  gate "88,0,15000000,1,10493380" (4/4 node-exact @15M),
  third "5,88,88,1,12677765,6461258,1152921504606982145,8,clean,quads=95670,ttOverwrites=8483461,memoPower=22"
  (A/B pair-identical @15M) -- WIN-form expected for r15727
  (partner result=1).
- r1611 (170th-class15453 lane):
  gate "86,0,15000000,2,10603748",
  third "5,86,86,2,12458404,6766758,1154047404513689604,85899345920,clean,quads=95670,ttOverwrites=8264100,memoPower=22"
  -- LOSS-form expected for r22737.
- r2020 (210th-class22637 lane):
  gate "96,0,15000000,2,10645635",
  third "5,96,96,2,12634108,6678877,1152921504875286532,16,clean,quads=95670,ttOverwrites=8439804,memoPower=22"
  -- LOSS-form expected for r40233.
- r1614 (170th-class15453 lane):
  gate "78,0,15000000,2,10679198",
  third "5,78,78,2,12636200,7209186,1153202979583557888,17825792,clean,quads=95670,ttOverwrites=8441896,memoPower=22"
  -- LOSS-form expected for r20217.
- r1066 (160th-class30565 lane):
  gate "85,0,15000000,1,10738527",
  third "5,85,85,1,12628072,6909762,1152921505143980032,1081344,clean,quads=95670,ttOverwrites=8433768,memoPower=22"
  -- WIN-form expected for r60914.
- r734 (150th-class31600 lane):
  gate "88,0,15000000,2,10890331",
  third "5,88,88,2,12230220,6508297,1152921505160495105,32768,clean,quads=95670,ttOverwrites=8035916,memoPower=22"
  -- LOSS-form expected for r20697.

Fleet pins re-verified this session against the 230th lane copies:
host_bin sha256
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
third_impl.js sha256
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

## Protocol

Gate: 4 independent fresh-cold host_bin passes @15M node-exact on
replay fields 4-8. Third: pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps (15M/15M). Empty/short/corrupt output is a HARD
ERROR (1215z lesson). Resume-safe. Verdicts are NOT consumed; all
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only. Standard 11x11 empty board remains UNKNOWN.
