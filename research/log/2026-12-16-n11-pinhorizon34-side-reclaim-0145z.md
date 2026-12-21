# pin-horizon forward side batch 34 orphan reclaim claim (0145z session continuation, 2026-12-16)

Claim-before-measure (reclaim): this claim is published before the PINHZ34
resume START. Reclaim of the orphaned batch-34 claim
d9f110eab6a50b79eaca0e4bb8bc615b065c97db (2345z continuation session,
2026-12-16T01:25:06Z), per the batch-31 orphan-reclaim precedent
(reclaim claim 9885d92b).

## Orphan evidence (machine-verified this session)

- Original claim d9f110ea published 01:25:06Z; bank activity ceased at
  01:34-01:35Z: r61005 pp2 truncated at 181 bytes without
  "# replay_done"; no pp3; the measure log ends at
  "01:34:36 START r61005"; no commits on main from that session after
  the claim; 35+ minutes of silence at reclaim time (02:11Z). Same
  container-mortality pattern as the batch-31 orphan.
- Bank state at reclaim (_n11-pinhorizon34-side-2345z-20261216-bank,
  re-verified from the raw files this session):
  - r44301, r15854, r48688: fully done (gate 4/4 node-exact, third
    A/B pair-identical; gate fields 4-8 and third fields 3-8,10-
    re-verified against the partner ledgers below -- all match).
  - r61005: pp1 complete ("# replay_done", fields 4-8 =
    85,0,15000000,1,11566423 == partner r742), pp2 truncated
    (will be re-run by the resume-safe driver), pp3/pp4 absent,
    third absent.
  - r9147, r11142: untouched (no files in the bank).

## Reclaim plan

Resume-safe driver re-run (adapted from the published batch-33/35
driver lineage): fully-done rows SKIP; r61005 resumes at pp2; r9147
and r11142 measured fresh. Protocol unchanged from the 1530z series:
gate 4 independent fresh-cold host_bin passes @15M node-exact on
replay fields 4-8; third pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps (15M/15M). Empty/short/corrupt output is a HARD ERROR
(1215z lesson). Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
Standard 11x11 empty board remains UNKNOWN.

## Selected rows (unchanged from the original claim, 6 far rows / 6 dup groups)

- r44301 == r1037  (key 1152921505143717888:1082368, legal 82, s5 752770) [done in bank]
- r15854 == r1011  (key 1152921504607928320:67584, legal 82, s5 810370) [done in bank]
- r48688 == r1600  (key 1155454779397243136:16777216, legal 88, s5 520555) [done in bank]
- r61005 == r742   (key 1152921509455462400:32768, legal 85, s5 922258) [pp1 done, resume at pp2]
- r9147  == r1568  (key 1153202979583557889:16777216, legal 88, s5 493942) [fresh]
- r11142 == r1787  (key 1152921779484819456:4100, legal 90, s5 273740) [fresh]

## Expected partner ledgers (pinned verbatim from the original claim; independently re-read this session from the lane raws on the knowledge mount)

Partners re-read from the lane outputs this session; 4-pass gate
agreement and third A/B pair identity re-verified per partner from
the raw files (fields 4-8 gate, fields 3-8,10- third, wallS
excluded). All six ledgers match the original claim verbatim:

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

## Group disclosures (unchanged from the original claim)

- All six groups are EXACTLY-2-MEMBER (partner + one far unmeasured
  member each; exact string key match, 1731z erratum 83cf1608).
- All six far row classes (23434, 26881, 15446, 31604, 34767, 8861)
  are UNSTAGED; host-era rows (<= 544) excluded per the 1515z map
  convention (all six far rows are > 544).
- Far definition: zero standard markers (no r<N>.done,
  r<N>.third.done or r<N>.esc.done anywhere under _n11*) and
  probe_order > 544.

## Session disclosure

This is the 0145z continuation session (batch 35 complete and
published: claim 8294b3a2, kit f75a6d4e + eff30afd, session log
2a761fc4). The 30M-side batch (0132z session, claim 696fdf1d) is
running concurrently and is NOT touched by this reclaim (different
rows, different bank; its bank shows live activity through 02:07Z).
