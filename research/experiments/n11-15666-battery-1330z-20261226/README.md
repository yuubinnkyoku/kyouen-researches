# n11-15666 battery (1330z) - 62-key STOP_AT_WIN battery

Class 15666 battery, 1330z long-term-lane session (kit lineage
14788 -> 14846 -> 14950 -> 15052 -> 15246 -> 15666, same host;
14950, 15052 and 15246 all closed this session via STOP_AT_WIN,
closures db555d6f, 8374b9d7 and 5a7550ff).

## Status
- Rank 180 in the u62 band (per-class-summary-r6-u62.csv).
  62 unknown children, 0 winchild keys, 0 pre-measured under
  the current engines (62 cold-starts).
- Keys: 62 (sha256
  61880e4adae49356b468a39f7bfc80faedbc1ac45166214b0f08439d4d1d450e),
  legal mean 104.274 (min 90 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {15666, 17113, 30158, 34217, 34337,
  34513}; 5 dual-service keys (529355/17113, 529373/30158,
  529352/34217, 494148/34337, 527680/34513).
- 529352 cross-version note: the 34217 kit (0040z-20261220,
  older engine build) measured it LOSS(2) @15M (gate
  4,148,149 / third 4,805,306); this battery cold re-measures
  it under the current engines as a cross-version
  reproducibility check.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_15666.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys extraction,
  registry cross-check, dual-class kit sweep, kit lineage,
  k18cal START PASS).
- keys-15666.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 15246 -> 15666 from the
  published 15246 kit; inverse roundtrip 6/6 byte-exact;
  engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.

## Chain of custody
- stake: claim.md.
- evidence: kit + session log (next commit).
- ckN: per-key 5-file sets (gate-$kid.txt / third-$kid.txt /
  legal-$kid.txt / done-$kid.txt / slice-$kid.log) + runner log,
  published as each key completes.
- closure: merge_raw -> build_verdict -> fixed audit (WIN rows
  are known-limit FAIL, manually verified and disclosed per
  the 145020/436506/500383/505766/514033 precedent) ->
  k18cal END PASS -> costchild-verdict-15666.csv + raws.

## Measurement policy
- 15666 measurement owned by this host (1330z lineage); a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement
  records; class-closure adjudication is the chain owner's
  exclusive right.
