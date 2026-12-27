# n11-33779 battery (1245z) - 62-key STOP_AT_WIN battery

Class 33779 battery, 1245z long-term-lane sandbox session (kit
lineage 26226 -> 26781 -> 29951 -> 30316 -> 30541 -> 33779 via
sed from the published 30541 kit state at HEAD 4d8197fd; engine
pins unchanged through the whole chain).

## Status
- Rank 206 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202/203 skipped as citation-closable per the
  2045z kit's consume-the-registry recommendation). 62 unknown
  children, 0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  f094695dd4fd21e39f2b953ea683c6ffb8ea69cd0dcfa8d0278c9c4ba473
  d0f6, the 2045z prestage pin, verified on fetch), legal mean
  104.710 (min 86 max 113), 0 dup s5_index, 0 dup key,
  0 winchild.
- Serves-classes closure {15052 17103 29892 33301 33576
  33779}; dual_service_keys 5, dual_with_claimed 5 per the
  queue row. Dual key identities CONFIRMED at stake via
  children-u62.csv (git blob 102d34da): 947012 serves {33301,
  33779} (keyset priority 1), 951661 serves {33576, 33779}
  (priority 2), 891144 serves {29892, 33779} (priority 3),
  562655 serves {17103, 33779} (priority 4), 505222 serves
  {15052, 33779} (priority 5) - the first five keys of this
  keyset. Prior measurements disclosed in claim.md: 947012 /
  951661 / 891144 / 505222 already LOSS(2) in the partner kits
  (33301/33576/29892/15052); 562655 cold (absent from the
  17103 terminal verdict). All five re-measured cold here as
  same-engine cross-kit reproducibility records.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_33779.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service + prior-measurement
  disclosures, kit lineage, k18cal START PASS).
- input/keys-33779.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 30541 -> 33779 from the
  published 30541 kit; inverse roundtrip 6/6 byte-exact;
  0 natural 33779 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
