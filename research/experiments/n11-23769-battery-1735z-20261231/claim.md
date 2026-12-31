# n11-23769 battery stake claim (1735z, 1700z long-term lane)

Claim-first ownership publish for the n11-23769 battery by the
1700z long-term lane (second battery of this session, after the
20116 battery held at 3/63 STOP_AT_WIN with WIN candidates
556613 + 634916, ck1 76abee56 / ck2 ec9b3298). Queue position:
u63-band viable_rank 236 = 23769@63 (1450z band scan; 1717z
queue prep 236-240 note 3ebb2134 keys staged with sha256
pinned). Ranks 212-235 resolved at stake time: 6526 (212), 9399
(214), 14672 (225), 9486 (215) closed/citation routes, 12166
(220) + 12243 (221) in flight (1555z lane TAKEOVER7, runners
lost to the ~16:50Z env reset, raws safe, recovery disclosed
bac01dda), 14593 (224) staked by the 1619z lane, 14711 (226) in
flight (1350z lane, 16/63, WIN candidate 144692 xchecked 09a0d2a8
- adjudication pending), 14783 (227) in flight (1455z lane
9/63), 15540 (228) held STOP_AT_WIN (WIN candidate 524576,
xcheck a368d716), 16081 (229) held STOP_AT_WIN (WIN candidate
542699, xcheck 6e537b88), 16211 (230) / 16865 (231) /
17121 (233) / 20114 (235) citation-closable, 17118 (232) in
flight (1610z lane r2 after env-death recovery 0b39cdd8), 20116
(234) held by this lane 3/63 STOP_AT_WIN (WIN candidates
556613 + 634916, adjudication pending). 23769 is the lowest-rank
unclaimed u63-band battery class. Queue below: 23768 (237)
citation-closable (witness 753379), 28405 (238), 29226 (239),
29198 (240) prepped (3ebb2134).

Not-citation-closable verification (1717z prep note 3ebb2134 +
this session's independent re-verification, scripts/prep_23769.py,
working-copy identity by reproducing keys-14593.txt sha256
9808b511 byte-exact from the frozen u63 children CSV): exactly
63 serving rows, 0 dup s5_index, 0 dup key, 0 winchild, 0
overlap with the 1515z 132-key WIN sweep, 0 overlap with the
post-1515z WIN keys 304116/496101/383911/885619/562666/292020.
Citation-closable CSV cross-check (mandatory since 3ebb2134):
23769 not listed (expect False), 0 witness-id overlap. Keys file
sha256 5edd95f41df2adbb2b0a9bbfbbd82f450a7e83e15518f499955bc7689cf3569d
byte-exact vs the 1717z staging (keys-23769-prep.txt); legal
84..115 mean 106.285714, published priority range 149..14702. A
battery is the correct route.

In-flight overlap (this session, kid-level against the published
keys files of each in-flight battery): 0 overlap with the 12016,
14711, 12243, 12166, 14783, 15540, 16081, 17118 and 20116
keysets. No in-flight battery shares any key with 23769.

Serves-classes dual keys 9 (disclosure; machine-checked this
session by repo-wide code search of the partner kits, the
mandatory direct-verdict-CSV check per the 17025 precedent):

Fresh-cold (no prior measurement anywhere on main, 5):
- 549337 {16310, 23769} p149 legal 98 - 16310 kit
  (n11-16310-battery-1300z-20261219) holds the kid input-only;
  no done/gate/third raws.
- 753381 {23426, 23769} p150 legal 84 - 23426 kit
  (n11-23426-battery-0115z-20261219) holds the kid input-only;
  terminal 2/56, no raws for this kid.
- 760134 {23768, 23769} p164 legal 108 - 23768 is
  citation-closable (witness 753379), no battery kit on main.
- 528776 {17025, 23769} p675 legal 106 - 17025 kit
  (n11-17025-battery-1330z-20261226) holds the kid input-only;
  no raws for this kid.
- 684022 {21286, 23769} p726 legal 98 - 21286 kit
  (n11-21286-battery-0815z-20261221) holds the kid input-only;
  STOP_AT_WIN 6/59, no raws for this kid.

Same-engine prior measurements (4, all LOSS(2) @15M in
completed partner kits with identical engine pins - jsreplay
845856175d / third_impl 08ea958ff5, MANIFEST-verified; handled
per the 17025/1330z precedent as cold re-measurement +
cross-kit reproducibility check):
- 739694 {22886, 23769} p151 legal 96 - 22886 kit COMPLETE
  57/57: LOSS(2) @15M, gate node-exact 6,353,064, third A/B
  7,390,131/4,052,957 clean ttOv 3,196,633 (done 03:21:54Z
  2026-12-20).
- 716695 {22150, 23769} p731 legal 96 - 22150 kit COMPLETE
  58/58: LOSS(2) @15M, gate node-exact 4,955,490, third A/B
  5,805,524/3,115,498 clean ttOv 1,640,756 (done 20:41:04Z
  2026-12-20).
- 760113 {23763, 23769} p429 legal 104 - 23763 kit: LOSS(2)
  @15M, gate node-exact 6,169,658, third A/B 7,229,148/3,846,040
  clean ttOv 3,036,185 (done 18:24:35Z 2026-12-22).
- 760130 {23766, 23769} p256 legal 106 - 23766 kit: LOSS(2)
  @15M, gate node-exact 8,025,578, third A/B
  9,462,376/4,976,851 clean ttOv 5,268,074 (done 21:02:52Z
  2026-12-26).

Kit lineage: sed 20116 -> 23769 from this lane's published 20116
kit state on main (engine pins unchanged: jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f; slice denominator
stays 63; the 6 class scripts are inverse-roundtrip-verified
byte-exact; same lineage as 20116 d5f97cd0 and 17118 5faa9d94).

k18cal START PASS 17:20:51Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 15/14s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean - all lane pins matched).

Runner: parallel_slice_23769.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
~17:20:54Z with first wave 549337 + 753381 cold).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
