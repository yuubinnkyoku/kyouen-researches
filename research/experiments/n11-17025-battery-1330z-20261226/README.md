# n11-17025 battery (1330z) - 62-key STOP_AT_WIN battery

Class 17025 battery, 1330z long-term-lane session (kit lineage
14788 -> 14846 -> 14950 -> 15052 -> 15246 -> 15666 -> 17025,
same host; 14950, 15052, 15246 and 15666 all closed this
session via STOP_AT_WIN, closures db555d6f, 8374b9d7, 5a7550ff
and 6acdf638).

## Status
- Rank 183 in the u62 band (per-class-summary-r6-u62.csv).
  62 unknown children, 0 winchild keys, 0 pre-measured under
  this battery (62 fresh-cold starts; 2 keys have same-engine
  prior measurements in other kits, see below).
- Keys: 62 (sha256
  fa4efe08421e0335ea222ef16904a22116bb2b8b58a09774c316cb6648872e4d),
  legal mean 102.242 (min 84 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {17025, 16310, 21286, 22150, 22886,
  23426, 23763, 23766}; 7 dual-service keys (556365/23763,
  547177/23766, 562071/21286, 562112/22150, 562139/22886,
  562158/23426, 549332/16310).
- Same-engine prior measurements: the 22150 kit (1310z-
  20261220, COMPLETE 58/58 all LOSS(2)) measured 562112
  LOSS(2) @15M two-impl (gate 3,314,816 / third 3,790,509,
  legal 90, identical) and the 22886 kit (0300z-20261220,
  COMPLETE 57/57 all LOSS(2)) measured 562139 LOSS(2) @15M
  two-impl (gate 4,046,405 / third 4,613,379, legal 88,
  identical); both kits pin the same engine builds as this
  kit (MANIFEST-verified). This battery cold re-measures
  them fresh-cold; node-exact reproduction expected
  (15666/529352 precedent).
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_17025.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys extraction,
  registry cross-check, dual-class kit sweep, kit lineage,
  k18cal START PASS).
- keys-17025.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 15666 -> 17025 from the
  published 15666 kit; inverse roundtrip 6/6 byte-exact;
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
  the 145020/436506/500383/505766/514033/529373/529355
  precedent) -> k18cal END PASS -> costchild-verdict-17025.csv
  + raws.

## Measurement policy
- 17025 measurement owned by this host (1330z lineage); a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement
  records; class-closure adjudication is the chain owner's
  exclusive right.
