# n11-34812 battery (1455z) - 62-key STOP_AT_WIN battery

Class 34812 battery, 1455z long-term-lane sandbox session (kit
lineage 26226 -> 26781 -> 29951 -> 30316 -> 30541 -> 33779 ->
34070 -> 34812 via sed from the published 34070 kit state at
main fbb535e8; engine pins unchanged through the whole chain).

## Status
- Rank 208 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202/203 skipped as citation-closable per the
  2045z kit's consume-the-registry recommendation). 62 unknown
  children, 0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  ab5e7c19d00d21687542f0ac4e6ea0eee765189be903f52de225e86c05b
  42e1d, the 2045z prestage pin, verified on fetch), legal mean
  107.387 (min 86 max 115), 0 dup s5_index, 0 dup key,
  0 winchild.
- Serves-classes closure {30541 34138 34812 34848 34849};
  dual_service_keys 4, dual_with_claimed 1 per the queue row.
  Dual key identities CONFIRMED at stake via children-u62.csv
  (git blob 102d34da): 902977 serves {30541, 34812} (keyset
  priority 1), 962220 serves {34812, 34848} (priority 2),
  962222 serves {34812, 34849} (priority 3), 956917 serves
  {34138, 34812} (priority 4) - the first four keys of this
  keyset. Prior measurements disclosed in claim.md: 902977
  already LOSS(2) in the 30541 kit raws (gate 5,815,924 /
  third 6,907,270, legal 108); 962220 / 962222 / 956917 cold
  (partners unclaimed or absent from published raws). All four
  re-measured cold here as same-engine cross-kit
  reproducibility records.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_34812.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service + prior-measurement
  disclosures, kit lineage, k18cal START PASS).
- input/keys-34812.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 34070 -> 34812 from the
  published 34070 kit; inverse roundtrip 6/6 byte-exact;
  0 natural 34812 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
