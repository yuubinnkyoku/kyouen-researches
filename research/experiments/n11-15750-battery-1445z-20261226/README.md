# n11-15750 battery (1445z) - 62-key STOP_AT_WIN battery

Class 15750 battery, 1445z long-term-lane session (kit lineage
15246 -> 15750 via sed; the 1330z session owns the 15246
closure and has declared 15666 as its own next candidate).

## Status
- Rank 181 in the u62 band (per-class-summary-r6-u62.csv).
  62 unknown children, 0 winchild keys, 0 pre-measured
  (62 cold-starts).
- Keys: 62 (sha256
  4b68677c6530981e9b5941195d776de604ced05c6756d44d750a6dee85348401),
  legal mean 102.774 (min 86 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {15750, 32198, 32595, 32858, 30208,
  17093}; 5 dual-service keys (494223/32198, 527715/32595,
  532041/32858, 532525/30208, 532507/17093).
- k18cal START PASS 14:51:13Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean).
- Runner: parallel_slice_15750.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys extraction,
  registry cross-check, kit lineage, k18cal START PASS).
- keys-15750.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 15246 -> 15750 from the
  published 15246 kit; inverse roundtrip 9/9 byte-exact;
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
  costchild-verdict-15750.csv + raws.

## Measurement policy
- 15750 measurement owned by this host (1445z lineage); a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement
  records; class-closure adjudication is the chain owner's
  exclusive right.

## Closure (1445z, STOP_AT_WIN terminal 6/62)

- Runner r1 14:54:22Z (maxpar 2, budget 100000s, setsid
  detached), no env reset this session.
  P15750_SLICE_END 15:10:27Z done=6/62 elapsed=965; runner
  stopped at STOP_FIRST_WIN 532041 15:05:42Z; 532507 already
  in flight ran to completion (also WIN(1)); 532516 launched
  in the same second as the stop marker (launch-loop race,
  disclosed per the 14788 468023 / 15246 512719 precedents)
  and ran to completion; 56 keys unmeasured, moot per
  stop-first-win.
- Verdicts (adoption-pending scratch, NOT consumed): 4 LOSS(2)
  @15M standard clean (494223: gate 4/4 node-exact 3,512,716,
  third A/B pair-identical 4,044,454, legal 88=88; 527715:
  4,475,660 / 5,207,410, legal 92=92; 532525: 3,305,761 /
  3,766,957, legal 90=90; 532516: 5,991,700 / 7,035,332,
  legal 102=102) + 2 WIN(1) @15M two-impl (532041: gate 4/4
  node-exact 6,561,837, third A/B pair-identical 7,547,997,
  legal 86=86; 532507: 5,402,761 / 6,291,573, legal 98=98).
  0 INDET rows.
- merge_raw: 24 gate rows / 12 third rows; build_verdict 6
  rows, 0 gate-vs-third mismatches, all third_pair identical.
- Fixed audit: 4 PASS + 2 known-limit FAIL (532041 + 532507
  WIN-gate-row; WIN-third-row - the audit's by-design
  0-WIN-row invariant, 145020/14788 + 436506/12741 + 500383/
  14950 + 505766/15052 + 514033/15246 precedent; manually
  verified: node-exact 4/4, pair-identical, legal match).
- k18cal START 14:51:13Z + 14:53:33Z (pre/post-claim) and
  END 15:14:29Z all PASS (gate node-exact 2,794,769, third
  3,206,199/1,825,665/ttOv 66,792).
- Dual-service records: 532041 serves {15750, 32858} and
  532507 serves {15750, 17093}; the WIN(1)s are recorded as
  raw facts, class-closure adjudication is the chain owner's
  alone. 11x11 empty board UNKNOWN.
