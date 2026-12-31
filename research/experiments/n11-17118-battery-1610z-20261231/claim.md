# n11-17118 battery stake claim (1655z, 1610z long-term lane)

Claim-first ownership publish for the n11-17118 battery by the 1610z
long-term lane (second battery of this session; the lane's 16081
battery is stopped at 3/63 per STOP_AT_WIN - WIN-candidate 542699
under chain-owner adjudication, ck1 f33d4b1b / ck2 aac4524f).
Queue position: u63-band viable_rank 232 = 17118@63 (1450z band
scan; 1717z queue prep d4e1b542 keys staged with sha256 pinned).
Ranks 212-231 resolved at stake time (closed, citation-closable/
adjudication route, or owned in flight): 6526 (212) closed, 9399
(214) closed 63/63, 9486 (215) citation-closable, 12166 (220) in
flight (1555z lane TAKEOVER7 fd78e9aa), 12243 (221) in flight
(0915z lane), 14593 (224) staked by the 1619z lane, 14672 (225)
closed 63/63 with third-party xcheck, 14711 (226) in flight
(1350z lane, r9, WIN-candidate 144692 adjudication pending), 14783
(227) in flight (1455z lane, r6), 15540 (228) held 3/63
STOP_AT_WIN (WIN-candidate 524576 adjudication pending; 1455z
third-party xcheck ALL PASS a368d716), 16081 (229) held 3/63
STOP_AT_WIN by this lane (WIN-candidate 542699 adjudication
pending), 16211 (230) citation-closable (adjudication route),
16865 (231) citation-closable (adjudication route), 17121 (233)
citation-closable via 562666 (post-1515z WIN key). 17118 is the
lowest-rank unclaimed u63-band battery class. Queue below: 20116
(234), 23769 (236), 28405 (238), 29226 (239), 29198 (240) all
prepped.

Not-citation-closable verification (1717z prep note d4e1b542 +
this session's independent re-verification, scripts/prep_17118.py,
working-copy identity by reproducing keys-14593.txt sha256
9808b511 byte-exact from the frozen u63 children CSV, 1619z
xcheck lineage): exactly 63 serving rows, 0 dup s5_index, 0 dup
key, 0 winchild, 0 overlap with the 1515z 132-key WIN sweep, 0
overlap with the post-1515z WIN keys
304116/496101/383911/885619/562666/292020. Keys file sha256
d4461b2c76ff3af15017a5c4761506e55459db90a544daa91adf80a64e62e118
(2,196 bytes), accepted byte-exact from the 1717z staging; legal
88..115 mean 107.460317, published priority range 292..14744. A
battery is the correct route.

In-flight overlap (this session, updated to the current fleet;
kid-level against the published keys files of each in-flight
battery): 0 overlap with the 12016, 14711, 12243, 12166, 14783,
15540 and 16081 keysets. No in-flight battery shares any key with
17118; no in-flight battery can produce a WIN key serving 17118
and vice versa.

Serves-classes dual keys 9 (disclosure; all 63 keys measured
fresh-cold here - no prior measurement for any of the 9 kids
anywhere on main, machine-checked: repo code search shows the 6
completed partner batteries (30650-era kits n/a; 34839, 14950,
29828, 34106, 34700, 34796) hold the kids as input-only members,
absent from their done markers / verdict CSVs / raws):

- 556429 {17118, 30650} p292 legal 108 - no battery kit for
  30650 on main, no prior measurement.
- 547235 {17118, 34318} p293 legal 108 - no battery kit for
  34318 on main, no prior measurement.
- 528847 {17118, 34839} p295 legal 106 - 34839 battery (0020z
  2026-12-28) input-only member (verdict CSV 3 rows, closure
  audit) - unmeasured there.
- 495353 {17118, 34840} p298 legal 108 - no battery kit for
  34840 on main, no prior measurement.
- 562690 {17118, 34700} p302 legal 96 - 34700 battery (1905z
  2026-12-21) input-only member (5 done markers, none 562690) -
  unmeasured there.
- 562693 {17118, 34796} p307 legal 88 - 34796 battery (0600z
  2026-12-20) input-only member (6 done markers, none 562693) -
  unmeasured there.
- 562663 {17118, 34106} p315 legal 100 - 34106 battery (1725z
  2026-12-21) input-only member (17 done markers, none 562663) -
  unmeasured there.
- 562462 {17118, 29828} p440 legal 102 - 29828 battery (1830z
  2026-12-22) input-only member (verdict CSV 3 rows) -
  unmeasured there.
- 501059 {14950, 17118} p686 legal 104 - 14950 battery (1330z
  2026-12-26) input-only member (verdict CSV 4 rows) -
  unmeasured there.

Kit lineage: sed 14783 -> 17118 from the published 14783 kit
state at main (engine pins unchanged: jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f; slice denominator
stays 63; the 6 class scripts are inverse-roundtrip-verified
byte-exact; same lineage as the 16081 kit staked this session,
bea4a6f5).

k18cal START PASS 16:45:54Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 16/17s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean - all lane pins matched).

Runner: parallel_slice_17118.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached (r1 launched with
first wave 556429 + 547235 cold).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
