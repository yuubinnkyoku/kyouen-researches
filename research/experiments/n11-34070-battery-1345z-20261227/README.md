# n11-34070 battery (1345z) - 62-key STOP_AT_WIN battery

Class 34070 battery, 1345z long-term-lane sandbox session (kit
lineage 26226 -> 26781 -> 29951 -> 30316 -> 30541 -> 33779 ->
34070 via sed from the published 33779 kit state at HEAD
54ddd9d6; engine pins unchanged through the whole chain).

## Status
- Rank 207 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202/203 skipped as citation-closable per the
  2045z kit's consume-the-registry recommendation). 62 unknown
  children, 0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  aec2d42413090f6adb51525b7d79428f8cb891ad51c0bfcc771135c98ba
  ead23, the 2045z prestage pin, verified on fetch), legal mean
  105.484 (min 94 max 113), 0 dup s5_index, 0 dup key,
  0 winchild.
- Serves-classes closure {14846 29762 34070 34885 34922};
  dual_service_keys 4, dual_with_claimed 3 per the queue row.
  Dual key identities CONFIRMED at stake via children-u62.csv
  (git blob 102d34da): 955799 serves {34070, 34922} (keyset
  priority 1), 956119 serves {34070, 34885} (priority 2),
  887633 serves {29762, 34070} (priority 3), 496085 serves
  {14846, 34070} (priority 4) - the first four keys of this
  keyset. Prior measurements disclosed in claim.md: 955799 /
  887633 / 496085 already LOSS(2) in the partner kits
  (34922 verdict CSV / 29762 raws / 14846 raws); 956119 cold
  (in the 34885 keyset but absent from its stalled raws).
  All four re-measured cold here as same-engine cross-kit
  reproducibility records.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_34070.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service + prior-measurement
  disclosures, kit lineage, k18cal START PASS).
- input/keys-34070.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 33779 -> 34070 from the
  published 33779 kit; inverse roundtrip 9/9 byte-exact;
  0 natural 34070 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
