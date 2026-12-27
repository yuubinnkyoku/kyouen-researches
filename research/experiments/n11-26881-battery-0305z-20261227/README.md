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

## Closure (0305z session, 2026-12-27)

STOP_AT_WIN terminal 3/62 (P26881_SLICE_END 04:16:37Z, elapsed
682, runner r1 after the ~04:02Z env reset recovery):

- 556254 WIN(1) @15M two-impl (gate pp1-pp4 node-exact 3,696,197
  4/4 result=1, third A/B pair-identical 4,294,757 / ttHits
  2,321,156 / ttOv 445,263 clean, legal 88=88; dual-service
  {16957, 26881}) - the battery's first WIN child (first WIN
  witness for 26881, second for 16957 after 507434), measured
  cold on the 1st key, STOP_FIRST_WIN 04:09:05Z, NODE-EXACT cold
  reproduction of the r0 observation lost in the env reset
  (recovery evidence 6f1acd36).
- 820235 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  7,874,508 4/4 result=2, third A/B pair-identical 9,183,330 /
  ttHits 4,745,197 clean, legal 106=106; dual-service
  {26226, 26881}) - cross-kit node-exact reproduction of the
  26226 battery measurement (ck2 014644ba).
- 832203 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  10,022,516 4/4 result=2, third A/B pair-identical 11,917,041 /
  ttHits 6,021,007 clean, legal 108=108), launch-race window
  in-flight completion.
- merge_raw 12 gate / 6 third rows; build_verdict 3 rows 0
  mismatch (costchild-verdict-26881.csv CRLF, 339 bytes, md5
  4b12d538cbf417cbbe762e1e08fe3140); fixed audit 2 PASS + 1
  known-limit FAIL (556254 WIN rows, manually verified and
  disclosed per the 145020/436506/529355 precedent); k18cal END
  PASS 04:18:17Z (gate node-exact 2,794,769, third
  3,206,199/1,825,665/66,792 clean).
- 59 keys unmeasured (STOP_AT_WIN precedes them): the battery
  is terminal as a partial sweep, not a full-LOSS closure.
- 11x11 empty board UNKNOWN (unchanged); verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.
