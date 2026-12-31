# n11-16081 battery stake claim (1615z, 1610z long-term lane)

Claim-first ownership publish for the n11-16081 battery by the 1610z
long-term lane. Queue position: u63-band viable_rank 229 = 16081@63
(1450z band scan n11-next-bracket-r6-u63-bandscan-1450z-20261228;
1717z queue prep 21c19752 keys staged with sha256 pinned; 1758z
cumulative queue note 3ebb2134). Ranks 212-228 resolved at stake
time (closed, citation-closable/adjudication route, or owned in
flight): 6526 (212) closed 63/63 with third-party xcheck, 9399
(214) closed 63/63 = 63 LOSS(2) (0839z lane closure 2a1f1adb),
9486 (215) citation-closable (adjudication route), 12166 (220) in
flight (0907z lane), 12243 (221) in flight (0915z lane), 14593
(224) staked by the 1619z lane, 14672 (225) closed 63/63 with
third-party xcheck (e71278cd), 14711 (226) in flight (1350z lane,
r9, 16/63 at ck12 419408be, WIN-candidate 144692 supp60 pattern
complete - chain-owner adjudication pending, not touched by this
lane), 14783 (227) in flight (1455z lane, r6, 9/63 at ck5
44e47be7), 15540 (228) staked by the 1010z lane, 3/63 held
(STOP_AT_WIN: WIN-candidate 524576 under chain-owner adjudication;
third-party xcheck ALL PASS 105/0 by the 1455z lane a368d716).
16081 is the lowest-rank unclaimed u63-band class. The battery
queue below 16081 (prep published by the 1717z/1758z sessions):
16211 (230) leaves the battery queue (citation-closable,
adjudication route); further prepped: 17118, 20116, 23769, 28405,
29226, 29198.

Not-citation-closable verification (1717z prep note 21c19752 +
this session's independent re-verification, scripts/prep_16081.py,
working-copy identity by reproducing keys-14593.txt sha256 9808b511
byte-exact from the frozen u63 children CSV, 1619z xcheck
lineage): exactly 63 serving rows (matching unknown_r6 63), 0 dup
s5_index, 0 dup key, 0 winchild, 0 overlap with the 1515z 132-key
WIN sweep, 0 overlap with the post-1515z WIN keys
304116/496101/383911/885619/562666/292020. The 1515z
citation-closable witnesses 528015/546106 (16211), 560171 (16865),
655216 (20114), 753379 (23768) are NOT in the 16081 keyset (0
matches, machine-checked). Keys file (s5_index key legal, priority
order) sha256
81e3cc40cf192515cf37c3d98a63915a264e91b10086f48eb2ccd5266ebcec7b
(2,532 bytes), accepted byte-exact from the 1717z staging; legal
86..115 mean 105.841270, published priority range 262..15981. A
battery is the correct route.

In-flight overlap (this session, updated to the current fleet;
kid-level against the published keys files of each in-flight
battery): 0 overlap with the 12016 (0510z kit keys-12016.txt),
14711 (aaf73ca0), 12243 (3b76cba1), 12166 (b10d177c), 14783
(be215c32) and 15540 (311dea26) keysets. No in-flight battery
shares any key with 16081; no in-flight battery can produce a WIN
key serving 16081 and vice versa.

Serves-classes dual keys 9 (disclosure; all 63 keys measured
fresh-cold here - no gate/third/done raws for any of the 9 kids
exist anywhere on main, machine-checked via repo code search
(filename search gate-KID.txt / done-KID.txt 0 hits each, and the
completed partner batteries' raw-gate-passes.txt contain only
their own witness keys)):

- 542409 {16081, 34636} p262 legal 108 - partner in-band
  unclaimed (rank 275), no battery, no prior measurement.
- 542699 {16081, 16562} p563 legal 104 - partner 16562 (rank
  182) completed pre-u63; kid present in the 16562 battery input
  keys (1445z 2026-12-26) but NOT in its verdict CSV (3 rows) or
  raws - unmeasured there, no witness obligation.
- 542602 {16081, 30518} p564 legal 106 - partner in-band
  unclaimed (rank 246), no battery, no prior measurement.
- 542861 {16081, 34297} p565 legal 86 - partner 34297 battery
  (1445z 2026-12-19) input-only member (verdict CSV 1 row, its
  own witness key) - unmeasured there, no witness obligation.
- 494446 {16081, 34472} p566 legal 108 - partner in-band
  unclaimed (rank 272), no battery, no prior measurement.
- 527954 {16081, 34545} p567 legal 90 - partner 34545 battery
  (0900z 2026-12-19) input-only member (verdict CSV 1 row) -
  unmeasured there, no witness obligation.
- 540989 {16081, 34240} p575 legal 108 - partner in-band
  unclaimed (rank 267), no battery, no prior measurement.
- 541492 {16081, 30316} p591 legal 106 - partner 30316 battery
  (0600z 2026-12-27) input-only member (verdict CSV 3 rows) -
  unmeasured there, no witness obligation.
- 542498 {16081, 34635} p672 legal 108 - partner in-band
  unclaimed (rank 273), no battery, no prior measurement.

Kit lineage: sed 14783 -> 16081 from the published 14783 kit
state at main (engine pins unchanged: jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f; slice denominator
stays 63; the 6 class scripts are inverse-roundtrip-verified
byte-exact against the fetched 14783 kit files, and the sed
14783 -> 15540 roundtrip reproduces the published 15540 kit
scripts sha256-for-sha256, confirming single-lineage descent from
the 1520z takeover pattern).

k18cal START PASS 16:11:11Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 18/18s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean - all lane pins matched).

Runner: parallel_slice_16081.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
16:11:18Z, first wave 542409 + 542699 cold, both legal probes
derived==expected).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
