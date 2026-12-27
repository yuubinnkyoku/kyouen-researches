# n11-26881 battery (0305z) - 62-key STOP_AT_WIN battery

Class 26881 battery, 0305z long-term-lane sandbox session (kit
lineage 17093 -> 17113 -> 20117 -> 26881 via sed from the CLOSED
20117 kit; the 20117 battery was closed by the same session
earlier, STOP_AT_WIN terminal 3/62, closure 7c519663, and the
26226 battery immediately after, STOP_AT_WIN terminal 3/62,
closure 8f4b65a3).

## Status
- Rank 192 in the u62 band (queue-prestage-r190-211.csv).
  62 unknown children, 0 winchild keys, 61 cold-starts + 1
  already-measured dual-service key (820235, LOSS(2) @15M in the
  26226 battery ck2 014644ba; re-measured here as a cross-kit
  node-exact reproduction).
- Keys: 62 (sha256
  14520eb0473dd5f6a35c4a738cd4325795ef0ee115dc7e8d5a6f0e8a695d2ba9),
  legal mean 107.645 (min 88 max 115), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {16957, 26226, 26881}; 2 dual-service
  keys (556254/16957, 820235/26226).
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_26881.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service disclosures, kit lineage,
  k18cal START PASS).
- keys-26881.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 20117 -> 26881 from the
  published CLOSED 20117 kit; inverse roundtrip 8/8 byte-exact;
  0 natural 26881 tokens; engine pins unchanged: jsreplay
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
  costchild-verdict-26881.csv + raws.

## Measurement policy
- 26881 measurement owned by this sandbox lane (0305z lineage);
  a foreign publish on this kit triggers yield per the
  first-claim precedent. STOP_AT_WIN applies from key 1.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement records;
  class-closure adjudication is the chain owner's exclusive
  right.
