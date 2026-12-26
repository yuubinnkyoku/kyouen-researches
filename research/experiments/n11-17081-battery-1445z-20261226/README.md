# n11-17081 battery (1445z) - 62-key STOP_AT_WIN battery

Class 17081 battery, 1445z long-term-lane session (third
battery of the session; kit lineage 15246 -> 15750 -> 16562 ->
17081 via sed; the 15750 and 16562 batteries were CLOSED by
this session immediately before, STOP_AT_WIN terminal 6/62
and 3/62, closures 15265f02 and 3d218b2a; rank 183 = 17025
yielded to the 1330z session per the first-claim precedent).

## Status
- Rank 184 in the u62 band (per-class-summary-r6-u62.csv).
  62 unknown children, 0 winchild keys, 0 pre-measured
  (62 cold-starts).
- Keys: 62 (sha256
  b2136dc4739b4573c29a548efc0a2e9e53b93a2706ebcfa33bae6cb818fe8d1f),
  legal mean 103.452 (min 82 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {17081, 16246, 30409, 30613, 31157,
  31542, 31765}; 6 dual-service keys (556418/30613, 562542/
  31157, 562551/31542, 562478/30409, 528830/31765, 547553/
  16246).
- k18cal START PASS 15:42:12Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean).
- Runner: parallel_slice_17081.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys extraction,
  registry cross-check, kit lineage, k18cal START PASS).
- keys-17081.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 16562 -> 17081 from the
  published 16562 kit; inverse roundtrip 9/9 byte-exact;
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
  costchild-verdict-17081.csv + raws.

## Measurement policy
- 17081 measurement owned by this host (1445z lineage); a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement
  records; class-closure adjudication is the chain owner's
  exclusive right.
