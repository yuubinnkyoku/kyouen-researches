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
