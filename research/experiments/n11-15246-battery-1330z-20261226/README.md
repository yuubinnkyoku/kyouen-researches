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
