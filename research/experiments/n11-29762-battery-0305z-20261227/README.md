# n11-29762 battery (0305z) - 62-key STOP_AT_WIN battery

Class 29762 battery, 0305z long-term-lane sandbox session (kit
lineage 17093 -> 17113 -> 20117 -> 26881 -> 29204 -> 29762 via
sed from the CLOSED 29204 kit; the 29204 battery was closed by
the same session immediately before, STOP_AT_WIN terminal 3/62,
closure 971f4b93).

## Status
- Rank 197 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202 skipped as citation-closable per the 2045z
  kit's consume-the-registry recommendation).
  62 unknown children, 0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  beede47c1127137631b88ab8a092df8f88aedff3e4cb4f6c8816a6aa9b545540),
  legal mean 106.032 (min 94 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {14846 29762 34070 34885 34922};
  dual_service_keys 4 per the queue (887633/34070 identified by
  prestage key-set intersection; the 14846/34885/34922 duals
  per the queue row - 14846 has prior battery history, s01
  lane).
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_29762.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service disclosures, kit lineage,
  k18cal START PASS).
- keys-29762.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 29204 -> 29762 from the
  published CLOSED 29204 kit; inverse roundtrip 8/8 byte-exact;
  0 natural 29762 tokens; engine pins unchanged: jsreplay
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
  costchild-verdict-29762.csv + raws.

## Measurement policy
- 29762 measurement owned by this sandbox lane (0305z lineage);
  a foreign publish on this kit triggers yield per the
  first-claim precedent. STOP_AT_WIN applies from key 1.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement records;
  class-closure adjudication is the chain owner's exclusive
  right.
