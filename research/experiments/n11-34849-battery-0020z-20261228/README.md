# n11-34849 battery (0020z) - 62-key STOP_AT_WIN battery

Class 34849 battery, 0020z long-term-lane sandbox session (kit
lineage 26226 -> 26781 -> 29951 -> 30316 -> 30541 -> 33779 ->
34070 -> 34812 -> 34848 -> 34839 -> 34849 via sed from the
published 34839 kit state at main 98b887a2; engine pins
unchanged through the whole chain).

## Status
- Rank 211 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202/203 skipped as citation-closable per the
  2045z kit's consume-the-registry recommendation) - the last
  unclaimed rank of the u62 band. 62 unknown children,
  0 winchild keys.
- Keys: 62 (sha256
  a19fa05005f8d6500d1cb8662cf9581de9e0aececdac5b4266670ebece0
  9c3da, the 2045z prestage pin, verified on fetch), legal mean
  108.048 (min 92 max 115), 0 dup s5_index, 0 dup key,
  0 winchild.
- Serves-classes closure {30541 34138 34812 34848 34849};
  dual_service_keys 4, dual_with_claimed 1 per the queue row.
  Dual key identities CONFIRMED at stake via children-u62.csv
  (git blob 102d34da): 887174 serves {30541, 34849} (keyset
  priority 2), 962312 serves {34848, 34849} (priority 3),
  962222 serves {34812, 34849} (priority 45), 957066 serves
  {34138, 34849} (priority 70) - the first four keys of this
  keyset. Prior measurements disclosed in claim.md: 887174
  LOSS(2) in the 30541 kit raws (gate 8,764,747 / third
  10,478,769, legal 108); 962312 LOSS(2) in the 34848 kit raws
  (gate 7,247,656 / third 4,473,107, legal 108); 962222 LOSS(2)
  in the 34812 kit raws (gate 5,728,110 / third 6,764,373,
  legal 108); 957066 cold (34138 kit, absent from its 10
  published done keys). All three re-measured cold here as
  same-engine cross-kit reproducibility records.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_34849.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service + prior-measurement
  disclosures, kit lineage, k18cal START PASS).
- input/keys-34849.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 34839 -> 34849 from the
  published 34839 kit; inverse roundtrip 6/6 byte-exact;
  0 natural 34849 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
