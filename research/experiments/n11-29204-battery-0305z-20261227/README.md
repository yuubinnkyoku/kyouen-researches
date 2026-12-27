# n11-29204 battery (0305z) - 62-key STOP_AT_WIN battery

Class 29204 battery, 0305z long-term-lane sandbox session (kit
lineage 17093 -> 17113 -> 20117 -> 26881 -> 29204 via sed from
the CLOSED 26881 kit; the 26881 battery was closed by the same
session, STOP_AT_WIN terminal 3/62, closure 2e456c48, after the
~04:02Z env reset recovery).

## Status
- Rank 196 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195 skipped as citation-closable per the 2045z kit's
  consume-the-registry recommendation: 26779 via 816226, 29201
  via 547154 - left for chain-owner citation adjudication).
  62 unknown children, 0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  cac2664d85b893f65a2d4f76346267f66bf59fa321e759d90a5e675b51366ba6),
  legal mean 105.468 (min 88 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {15151 17061 27514 28120 28604 29004
  29201 29204}; 7 dual-service keys (495269/17061, 881502/29201,
  840513/27514, 858816/28120, 870744/28604, 878542/29004,
  510082/15151, identities confirmed against children-u62.csv).
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_29204.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service disclosures, kit lineage,
  k18cal START PASS).
- keys-29204.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 26881 -> 29204 from the
  published CLOSED 26881 kit; inverse roundtrip 8/8 byte-exact;
  0 natural 29204 tokens; engine pins unchanged: jsreplay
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
  costchild-verdict-29204.csv + raws.

## Measurement policy
- 29204 measurement owned by this sandbox lane (0305z lineage);
  a foreign publish on this kit triggers yield per the
  first-claim precedent. STOP_AT_WIN applies from key 1.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement records;
  class-closure adjudication is the chain owner's exclusive
  right.
