# n11-20116 battery stake claim (1700z, 1700z long-term lane)

Claim-first ownership publish for the n11-20116 battery by the 1700z
long-term lane (first battery of this session; the lane's 16081
WIN-candidate third-party xcheck published earlier this session,
6e537b88). Queue position: u63-band viable_rank 234 = 20116@63
(1450z band scan; 1717z queue prep 231-235 note d4e1b542 keys staged
with sha256 pinned). Ranks 212-233 resolved at stake time (closed,
citation-closable/adjudication route, or owned in flight): 6526
(212) closed, 9399 (214) closed 63/63, 9486 (215)
citation-closable, 12166 (220) in flight (1555z lane TAKEOVER7
fd78e9aa, 38/63 at ck28 75d5bfcc), 12243 (221) in flight (1555z
lane TAKEOVER7 49107ab9), 14593 (224) staked by the 1619z lane,
14672 (225) closed 63/63 with third-party xcheck, 14711 (226) in
flight (1350z lane, r9, 16/63 at ck12 419408be; WIN-candidate
144692 supp60 pattern complete, third-party xcheck ALL PASS 130/0
by the 1555z lane 09a0d2a8 - adjudication pending, not touched by
this lane), 14783 (227) in flight (1455z lane, r6, 9/63 at ck5
44e47be7), 15540 (228) held 3/63 STOP_AT_WIN (WIN-candidate 524576
adjudication pending; 1455z third-party xcheck ALL PASS a368d716),
16081 (229) held 3/63 STOP_AT_WIN (WIN-candidate 542699 adjudication
pending; 1700z third-party xcheck ALL PASS 204/0 6e537b88), 16211
(230) citation-closable (adjudication route), 16865 (231)
citation-closable (adjudication route), 17118 (232) in flight (1610z
lane, r1, staked 5faa9d94), 17121 (233) citation-closable via
562666 (post-1515z WIN key). 20116 is the lowest-rank unclaimed
u63-band battery class. Queue below: 23769 (236), 28405 (238),
29226 (239), 29198 (240) all prepped (3ebb2134).

Not-citation-closable verification (1717z prep note d4e1b542 +
this session's independent re-verification, scripts/prep_20116.py,
working-copy identity by reproducing keys-14593.txt sha256
9808b511 byte-exact from the frozen u63 children CSV, 1619z
xcheck lineage): exactly 63 serving rows, 0 dup s5_index, 0 dup
key, 0 winchild, 0 overlap with the 1515z 132-key WIN sweep, 0
overlap with the post-1515z WIN keys
304116/496101/383911/885619/562666/292020. Keys file sha256
9dcaf5b1fa61ea800b0fdd1d4b8c5e1b95cb3a2c1b68101900c52b5bf82b855c
(2,196 bytes), accepted byte-exact from the 1717z staging; legal
95..115 mean 106.523810, published priority range 143..14702. A
battery is the correct route.

In-flight overlap (this session, updated to the current fleet;
kid-level against the published keys files of each in-flight
battery): 0 overlap with the 12016, 14711, 12243, 12166, 14783,
15540, 16081 and 17118 keysets. No in-flight battery shares any
key with 20116; no in-flight battery can produce a WIN key serving
20116 and vice versa.

Serves-classes dual keys 9 (disclosure; all 63 keys measured
fresh-cold here - no prior measurement for any of the 9 kids
anywhere on main, machine-checked: the 4 partner classes without a
battery kit (16635, 19659, 18958, 20114) have no measurement
whatsoever; the 5 partner kits on main (20117, 20111, 17004,
17180, 18134) hold the kids absent from their per-key raws and
verdict CSVs, kid-hit counts 0 in all 5):

- 556613 {16635, 20116} p143 legal 96 - no battery kit for 16635
  on main, no prior measurement.
- 655221 {19659, 20116} p144 legal 96 - no battery kit for 19659
  on main, no prior measurement.
- 634916 {18958, 20116} p145 legal 96 - no battery kit for 18958
  on main, no prior measurement.
- 665386 {20114, 20116} p162 legal 108 - no battery kit for 20114
  on main (rank 235, citation-closable), no prior measurement.
- 665390 {20116, 20117} p254 legal 106 - 20117 battery (1900z
  2026-12-26) input-only member (verdict CSV 4 rows, 0 kid hits) -
  unmeasured there.
- 665371 {20111, 20116} p427 legal 106 - 20111 battery (1845z
  2026-12-26) input-only member (verdict CSV 4 rows, 0 kid hits) -
  unmeasured there.
- 528786 {17004, 20116} p673 legal 104 - 17004 battery (1650z
  2026-12-22, closure ck2) input-only member (verdict CSV 3 rows,
  0 kid hits) - unmeasured there.
- 566243 {17180, 20116} p707 legal 102 - 17180 battery (1650z
  2026-12-22, closure xcheck) input-only member (verdict CSV 6
  rows, 0 kid hits) - unmeasured there.
- 605911 {18134, 20116} p712 legal 100 - 18134 battery (0650z
  2026-12-22) input-only member (verdict CSV 3 rows, 0 kid hits) -
  unmeasured there.

Kit lineage: sed 17118 -> 20116 from the published 17118 kit
state at main (engine pins unchanged: jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f; slice denominator
stays 63; the 6 class scripts are inverse-roundtrip-verified
byte-exact; same lineage as the 17118 kit staked by the 1610z
lane, 5faa9d94).

k18cal START PASS 16:58:16Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 14/14s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean - all lane pins matched).

Runner: parallel_slice_20116.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
16:58:19Z with first wave 556613 + 655221 cold).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
