# n11-30316 battery (0600z) - 62-key STOP_AT_WIN battery

Class 30316 battery, 0600z long-term-lane sandbox session (kit
lineage 26781 -> 29951 -> 30316 via sed from the published 29951
kit state at stake c9c3dcd9; the 29951 kit is a sed descendant of
the 26781 kit at HEAD 9b58d095, itself a sed descendant of the
CLOSED 26226 kit closure 8f4b65a3; engine pins unchanged
through the whole chain).

## Status
- Rank 200 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202/203 skipped as citation-closable per the 2045z
  kit's consume-the-registry recommendation). 62 unknown children,
  0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  3449008e6e7add1a49d37d5d8e88319b8122f3cf39bcd7ca5899b9b6e88593fd,
  git blob 67c977a07db8397c683c0d4cae89245a93c25773), legal mean
  105.371 (min 86 max 113), 0 dup s5_index, 0 dup key, 0 winchild.
  PIN ERRATUM: this sha256 does NOT match the 2045z prestage pin
  05d7b9513bf9c798d2b97c5dbb9ab515cda38ad06be88859993c5a47bb090391
  carried in both MANIFEST-sha256 and the queue CSV sha256_keys
  column. Full 22-file prestage pin audit on this fetch: 21/22
  byte-exact (git blob SHA-1 verified per file), keys-30316.txt the
  sole mismatch; content matches the queue row's certified stats
  (62 keys, legal mean 105.371, min 86, max 113) so the committed
  file is the certified keyset and the pin is a stale
  pre-publication snapshot (CRLF variant checked, no match).
- Serves-classes closure {16562 30316 34297 34545};
  dual_service_keys 3, dual_with_claimed 3 per the queue row.
  16562 is CLOSED (1445z, WIN children 546740/554782); 34297 and
  34545 are the dual partners of 16562's WIN children. No
  partner-class battery kits exist for 34297/34545 (commit search
  0 hits at the pre-stake re-check); a WIN on any of the 3 dual
  keys would be a fresh WIN witness for the partner class.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_30316.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance and pin
  erratum, registry cross-check, dual-service disclosures, kit
  lineage, k18cal START PASS).
- input/keys-30316.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 29951 -> 30316 from the
  published 29951 kit; inverse roundtrip 6/6 byte-exact;
  0 natural 30316 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
