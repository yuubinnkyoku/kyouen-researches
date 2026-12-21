# pin-horizon forward side batch 34 claim (2345z session, 2026-12-16)

Claim-before-measure: this claim is published before PINHZ34_START.
Batch 34 of the 1530z pin-horizon forward-side series, next cheapest
after batch 33 (same 2345z session: claim 6ad0648721dac88ae779ae39baede501d8782668,
kit commits cec3b986 + 9ecffb82, session log c94a20af). Session
disclosure: same-session fourth continuation (batch 31 reclaim,
batch 32, batch 33 and batch 34 all in this 2345z run; disclosed in
the batch-33 session log).

## Selected rows (6 far unmeasured rows, 6 dup groups)

- r44301 == r1037  (key 1152921505143717888:1082368, legal 82, s5 752770)
- r15854 == r1011  (key 1152921504607928320:67584, legal 82, s5 810370)
- r48688 == r1600  (key 1155454779397243136:16777216, legal 88, s5 520555)
- r61005 == r742   (key 1152921509455462400:32768, legal 85, s5 922258)
- r9147  == r1568  (key 1153202979583557889:16777216, legal 88, s5 493942)
- r11142 == r1787  (key 1152921779484819456:4100, legal 90, s5 273740)

## Selection basis (disclosed)

The obligation set was re-derived this session from primary sources
(whole-mount marker walk after the batch-33 completion over all 295
_n11* dirs, bounded depth 4: 3,277 r<N>.done + 3,129 r<N>.third.done
+ 13 r<N>.esc.done marker files -- the batch-33 claim walk
(3,268/3,123/13 files) plus the 6 batch-33 completions in this
session's own batch-33 bank, plus 3 pre-existing r6687-variant
marker files (r6687.hostbin60m / r6687.60m, part of the 2026-12-12
gate60m/twoimpl60m directories, already present at the batch-33
walk as the r6687 row's markers; freshness holds: no other lane
added markers in this window), crossed against all duplicate-key
groups of the pinned probe worklist (sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
63,759 lines, exact string key comparison per the 1731z
awk-precision erratum 83cf1608): 3,597 dup groups (matching every
prior snapshot); strict same-cap partner criterion (a partner's
gate and third measured at the same cap, third not INDEF) -> 16
qualifying groups / 17 open far rows -- exactly the batch-33
session-log snapshot (16/17), now re-derived from primary sources
(this session's batch-33 derivation minus the six discharged rows,
re-verified row-by-row against the fresh marker walk: all six far
rows still have zero standard markers). The 10 exclusions are
unchanged (eight cross-cap 15M/30M groups, one gate-only group
r634, the r2026 INDEF-third group); seven further groups qualify
at partner cap 30M (8 far rows) and are all more expensive than
every 15M candidate. Cheapest six rows by partner gate node count:
11,138,285 / 11,337,927 / 11,526,355 / 11,566,423 / 11,579,026 /
11,598,999, continuing directly above batch 33's maximum
(10,890,331). These are the same six candidates projected in the
batch-33 session log, now confirmed from primary sources.

## Group disclosures (claim)

- All six groups are EXACTLY-2-MEMBER (partner + one far
  unmeasured member each; re-derived by exact string key match).
- Keys compared as strings only (1731z erratum 83cf1608).
- All six far row classes (23434, 26881, 15446, 31604, 34767,
  8861) are UNSTAGED: no mount directory of any kind exists for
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

- r1037 (160th-class30565 lane):
  gate "82,0,15000000,1,11138285" (4/4 node-exact @15M),
  third "5,82,82,1,12961987,7061828,1152921505143717888,1082368,clean,quads=95670,ttOverwrites=8767683,memoPower=22"
  (A/B pair-identical @15M) -- WIN-form expected for r44301
  (partner result=1).
- r1011 (156th-class25835 lane):
  gate "82,0,15000000,2,11337927",
  third "5,82,82,2,13377002,7346112,1152921504607928320,67584,clean,quads=95670,ttOverwrites=9182698,memoPower=22"
  -- LOSS-form expected for r15854.
- r1600 (170th-class15453 lane):
  gate "88,0,15000000,1,11526355",
  third "5,88,88,1,13552513,7182206,1155454779397243136,16777216,clean,quads=95670,ttOverwrites=9358209,memoPower=22"
  -- WIN-form expected for r48688.
- r742 (150th-class31600 lane):
  gate "85,0,15000000,1,11566423",
  third "5,85,85,1,13639124,7266481,1152921509455462400,32768,clean,quads=95670,ttOverwrites=9444820,memoPower=22"
  -- WIN-form expected for r61005.
- r1568 (170th-class15453 lane):
  gate "88,0,15000000,1,11579026",
  third "5,88,88,1,13702161,7560615,1153202979583557889,16777216,clean,quads=95670,ttOverwrites=9507857,memoPower=22"
  -- WIN-form expected for r9147.
- r1787 (174th-class11641 lane):
  gate "90,0,15000000,1,11598999",
  third "5,90,90,1,13796540,7124186,1152921779484819456,4100,clean,quads=95670,ttOverwrites=9602236,memoPower=22"
  -- WIN-form expected for r11142.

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
