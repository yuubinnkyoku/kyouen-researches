# n11-16562 battery (1445z) - 62-key STOP_AT_WIN battery

Class 16562 battery, 1445z long-term-lane session (second
battery of the session; kit lineage 15246 -> 15750 -> 16562
via sed; the 15750 battery was CLOSED by this session
immediately before, STOP_AT_WIN terminal 6/62, closure
15265f02).

## Status
- Rank 182 in the u62 band (per-class-summary-r6-u62.csv).
  62 unknown children, 0 winchild keys, 0 pre-measured
  (62 cold-starts).
- Keys: 62 (sha256
  063d312d80b416d14ece35a36483ddc87e29a222a981cfed0e3f8b9d6629374a),
  legal mean 105.323 (min 90 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {16562, 34297, 34545, 30316}; 3
  dual-service keys (546740/34297, 554782/34545, 554893/30316).
- k18cal START PASS 15:16:57Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean).
- Runner: parallel_slice_16562.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys extraction,
  registry cross-check, kit lineage, k18cal START PASS).
- keys-16562.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 15750 -> 16562 from the
  published 15750 kit; inverse roundtrip 9/9 byte-exact;
  engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.

## Chain of custody
- stake: claim.md (this commit).
- evidence: kit + session log (next commit).
- ckN: per-key 5-file sets (gate-$kid.txt / third-$kid.txt /
  legal-$kid.txt / done-$kid.txt / slice-$kid.log) + runner log,
  published as each key completes.
- closure: merge_raw -> build_verdict -> fixed audit (WIN rows
  are known-limit FAIL, manually verified and disclosed per
  the 145020/436506 precedent) -> k18cal END PASS ->
  costchild-verdict-16562.csv + raws.

## Measurement policy
- 16562 measurement owned by this host (1445z lineage); a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement
  records; class-closure adjudication is the chain owner's
  exclusive right.

## Closure (1445z, STOP_AT_WIN terminal 3/62)

- Runner r1 15:18:55Z (maxpar 2, budget 100000s, setsid
  detached), no env reset this session.
  P16562_SLICE_END 15:36:09Z done=3/62 elapsed=1034; runner
  stopped at STOP_FIRST_WIN 546740 15:21:53Z; 554782 already
  in flight ran to completion (also WIN(1)); 554893 launched
  in the same second as the stop marker (launch-loop race,
  disclosed per the 14788 468023 / 15246 512719 / 15750
  532516 precedents) and ran to completion; 59 keys
  unmeasured, moot per stop-first-win.
- Verdicts (adoption-pending scratch, NOT consumed): 2 WIN(1)
  @15M two-impl (546740: gate 4/4 node-exact 2,928,773, third
  A/B pair-identical 3,404,468, legal 94=94; 554782:
  3,459,090 / 4,038,385, legal 90=90) + 1 LOSS(2) @30M battery
  clean (554893: gate pp1-pp4 @15M INDET budget-exact, b1-b4
  @30M node-exact 16,175,003, third A/B @30M pair-identical
  18,970,155, legal 104=104). 0 INDET rows.
- merge_raw: 16 gate rows / 6 third rows; build_verdict 3
  rows, 0 gate-vs-third mismatches, all third_pair identical.
- Fixed audit: 1 PASS + 2 known-limit FAIL (546740 + 554782
  WIN-gate-row; WIN-third-row - the audit's by-design
  0-WIN-row invariant, 145020/14788 + 436506/12741 + 500383/
  14950 + 505766/15052 + 514033/15246 + 532041+532507/15750
  precedent; manually verified: node-exact 4/4,
  pair-identical, legal match).
- k18cal START 15:16:57Z + 15:18:15Z (pre/post-claim) and
  END 15:38:19Z all PASS (gate node-exact 2,794,769, third
  3,206,199/1,825,665/ttOv 66,792).
- Dual-service records: 546740 serves {16562, 34297} and
  554782 serves {16562, 34545}; the WIN(1)s are recorded as
  raw facts, class-closure adjudication is the chain owner's
  alone. 11x11 empty board UNKNOWN.
