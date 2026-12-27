# n11-30541 battery (0600z) - 62-key STOP_AT_WIN battery

Class 30541 battery, 0600z long-term-lane sandbox session (kit
lineage 26781 -> 29951 -> 30316 -> 30541 via sed from the
published 30316 kit state at closure b25f841f; engine pins
unchanged through the whole chain).

## Status
- Rank 201 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202/203 skipped as citation-closable per the 2045z
  kit's consume-the-registry recommendation). 62 unknown children,
  0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  83e1b2aa5734d41d021f128618c390f6198b79d6d59bedb06b2e4e50d72ad0c5,
  the 2045z prestage pin, verified on fetch; git blob
  f1160b3ae2bb04da3790e37cb8660d36e0f24a49), legal mean 107.419
  (min 92 max 115), 0 dup s5_index, 0 dup key, 0 winchild.
- Serves-classes closure {30541 34138 34812 34848 34849};
  dual_service_keys 4, dual_with_claimed 1 per the queue row.
  Dual key identities CONFIRMED at stake via children-u62.csv
  (the 0900z measure-order-validation kit input, git blob
  102d34da47e23eb3fdfb9a5799f7139e14914aef): 896978 serves
  {30541, 34848} (keyset priority 1), 887174 serves
  {30541, 34849} (priority 2), 902977 serves {30541, 34812}
  (priority 3), 902997 serves {30541, 34138} (priority 4) - the
  first four keys of this keyset. 34138 has a published battery
  kit (1915z, 2026-12-22); 34812/34848/34849 are unclaimed
  remaining-queue classes (ranks 208/209/211); a WIN on any dual
  key would be a fresh WIN witness for the partner class.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_30541.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service disclosures, kit lineage,
  k18cal START PASS).
- input/keys-30541.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 30316 -> 30541 from the
  published 30316 kit; inverse roundtrip 6/6 byte-exact;
  0 natural 30541 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
