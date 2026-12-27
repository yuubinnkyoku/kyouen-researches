# n11-26226 battery (0305z) - 62-key STOP_AT_WIN battery

Class 26226 battery, 0305z long-term-lane sandbox session (kit
lineage 17093 -> 17113 -> 20117 -> 26226 via sed from the CLOSED
20117 kit; the 20117 battery was closed by the same session
immediately before, STOP_AT_WIN terminal 3/62, closure 7c519663).

## Status
- Rank 191 in the u62 band (queue-prestage-r190-211.csv).
  62 unknown children, 0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  e45193b047cd72c12e7997b6619f5a2b3c425019af842a70b952e03439b75165),
  legal mean 106.774 (min 82 max 115), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {16957, 26226, 26881}; 2 dual-service
  keys (561426/16957, 820235/26881).
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_26226.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service disclosures, kit lineage,
  k18cal START PASS).
- keys-26226.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 20117 -> 26226 from the
  published CLOSED 20117 kit; inverse roundtrip 8/8 byte-exact;
  0 natural 26226 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.

## Chain of custody
- stake: kit + claim (this commit).
- evidence: k18cal START bracket + audit log (next commit).
- ckN: per-key 5-file sets (gate-$kid.txt / third-$kid.txt /
  legal-$kid.txt / done-$kid.txt / slice-$kid.log) + runner log,
  published as each key completes.
- closure: merge_raw -> build_verdict -> fixed audit (WIN rows
  are known-limit FAIL, manually verified and disclosed per the
  145020/436506/529355 precedent) -> k18cal END PASS ->
  costchild-verdict-26226.csv + raws.

## Measurement policy
- 26226 measurement owned by this sandbox lane (0305z lineage);
  a foreign publish on this kit triggers yield per the
  first-claim precedent. STOP_AT_WIN applies from key 1.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement records;
  class-closure adjudication is the chain owner's exclusive
  right.

## Closure (0305z session, 2026-12-27)

STOP_AT_WIN terminal 3/62 (P26226_SLICE_END 03:49:14Z, elapsed
622, runner r0):

- 561426 WIN(1) @15M two-impl (gate pp1-pp4 node-exact 2,256,678
  4/4 result=1, third A/B pair-identical 2,570,960 / ttHits
  1,464,840 / ttOv 11,671 clean, legal 82=82; dual-service
  {16957, 26226}) - the battery's first WIN child, measured cold
  on the 1st key, STOP_FIRST_WIN 03:41:07Z.
- 820235 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  7,874,508 4/4 result=2, third A/B pair-identical 9,183,330 /
  ttHits 4,745,197 clean, legal 106=106; dual-service
  {26226, 26881}), in-flight completion after the stop marker.
- 397575 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  9,186,447 4/4 result=2, third A/B pair-identical 10,827,299
  clean, legal 114=114), in-flight completion (launch-race
  window).
- merge_raw 12 gate / 6 third rows; build_verdict 3 rows 0
  mismatch (costchild-verdict-26226.csv CRLF, 332 bytes, md5
  bb95a2deaf8bb62c226d851b31c79cdc); fixed audit 2 PASS + 1
  known-limit FAIL (561426 WIN rows, manually verified and
  disclosed per the 145020/436506/529355 precedent); k18cal END
  PASS 03:51:30Z (gate node-exact 2,794,769, third
  3,206,199/1,825,665/66,792 clean).
- 59 keys unmeasured (STOP_AT_WIN precedes them): the battery is
  terminal as a partial sweep, not a full-LOSS closure.
- 11x11 empty board UNKNOWN (unchanged); verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.
