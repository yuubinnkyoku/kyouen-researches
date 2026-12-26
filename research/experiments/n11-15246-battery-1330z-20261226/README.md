# n11-15246 battery (1330z) - 62-key STOP_AT_WIN battery

Class 15246 battery, 1330z long-term-lane session (kit lineage
14788 -> 14846 -> 14950 -> 15052 -> 15246, same host; 14950 and
15052 both closed this session via STOP_AT_WIN, closures
db555d6f and 8374b9d7).

## Status
- Rank 179 in the u62 band (per-class-summary-r6-u62.csv).
  62 unknown children, 0 winchild keys, 0 pre-measured
  (62 cold-starts).
- Keys: 62 (sha256
  c025dd7115883dfd5492473860767b06e2a7766c6d8523a36522c30886068d95),
  legal mean 104.629 (min 82 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {15246, 16982, 28003, 28750, 29046,
  29231}; 5 dual-service keys (514033/16982, 493784/28003,
  512719/28750, 513353/29046, 514031/29231).
- k18cal START PASS 14:22:04Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean).
- Runner: parallel_slice_15246.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys extraction,
  registry cross-check, kit lineage, k18cal START PASS).
- keys-15246.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 15052 -> 15246 from the
  published 15052 kit; inverse roundtrip 9/9 byte-exact;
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
  costchild-verdict-15246.csv + raws.

## Measurement policy
- 15246 measurement owned by this host (1330z lineage); a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement
  records; class-closure adjudication is the chain owner's
  exclusive right.

## Closure (1330z, STOP_AT_WIN terminal 3/62)

- Runner r1 14:25:55Z killed by the ~14:33Z env reset
  (in-flight 514033 + 493784, gate-only, 0 done markers,
  resume-safe); recovery re-bridge 16/16 blob-exact, k18cal
  START PASS 14:36:42Z, runner r2 14:36:45Z. r2's cold
  re-measurement reproduced r1's pre-reset gate values
  node-exact for both keys (reset-recovery consistency
  record).
- P15246_SLICE_END 14:47:49Z done=3/62 elapsed=664; runner r2
  (maxpar 2, budget 100000s) stopped at STOP_FIRST_WIN 514033
  14:44:40Z; 493784 already in flight ran to completion;
  512719 launched in the same second as the stop marker
  (launch-loop race, disclosed per the 14788 468023 precedent)
  and ran to completion; 59 keys unmeasured, moot per
  stop-first-win.
- Verdicts (adoption-pending scratch, NOT consumed): 2 LOSS(2)
  @15M standard clean (493784: gate 4/4 node-exact 6,345,108,
  third A/B pair-identical 7,414,232, legal 94=94; 512719:
  gate 4/4 node-exact 5,620,352, third A/B pair-identical
  6,542,843, legal 102=102) + 514033 WIN(1) @15M two-impl
  (gate 4/4 node-exact 6,620,495, third A/B pair-identical
  7,429,411, legal 90=90). 0 INDET rows.
- merge_raw: 12 gate rows / 6 third rows; build_verdict 3
  rows, 0 gate-vs-third mismatches, all third_pair identical.
- Fixed audit: 2 PASS + 1 known-limit FAIL (514033
  WIN-gate-row; WIN-third-row - the audit's by-design
  0-WIN-row invariant, 145020/14788 + 436506/12741 + 500383/
  14950 + 505766/15052 precedent; manually verified:
  node-exact 4/4, pair-identical, legal match).
- k18cal START 14:22:04Z + 14:23:18Z (pre/post-claim) and
  post-reset START 14:36:42Z + END 14:51:09Z all PASS (gate
  node-exact 2,794,769, third 3,206,199/1,825,665/ttOv
  66,792).
- Dual-service record: 514033 serves {15246, 16982}; the
  WIN(1) is recorded as raw fact, class-closure adjudication
  is the chain owner's alone. 11x11 empty board UNKNOWN.
