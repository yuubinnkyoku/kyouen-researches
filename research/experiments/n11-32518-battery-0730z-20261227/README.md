# n11-32518 battery (0730z) - 62-key STOP_AT_WIN battery

Class 32518 battery, 0730z long-term-lane sandbox session (kit
lineage 26781 -> 29951 -> 30316 -> 32518 via sed from the
published 30316 kit state at closure b25f841f; the 30316 kit is
a sed descendant of the 29951 kit at stake c9c3dcd9, itself a
sed descendant of the 26781 kit at HEAD 9b58d095; engine pins
unchanged through the whole chain).

## Status
- Rank 204 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202/203 skipped as citation-closable per the 2045z
  kit's consume-the-registry recommendation; rank 201 = 30541
  staked by the parallel 0600z lane at d03d3056 - this lane
  yielded after a pre-stake re-check race, first-claim
  precedent). 62 unknown children, 0 winchild keys, 62
  cold-starts.
- Keys: 62 (sha256
  2b4f7df3a4bc4d9e2974868c3cb6efc08a5bbd835df90a45957f91e05501eb8f,
  git blob 5087dec5fa2e0f36e46bfc7d20c5255dd7b1d3e8, verified
  byte-exact on fetch - the committed prestage file is the LF
  form and the pin matches it directly, no erratum), legal mean
  107.355 (min 92 max 115), 0 dup s5_index, 0 dup key, 0
  winchild (cross-check vs the post-addendum-8 closure WIN kids
  incl. 892850/900125/896783: 0 hits).
- Serves-classes closure {16831 32518 32892 33069 33072};
  dual_service_keys 4, dual_with_claimed 3 per the queue row.
  Partner statuses: 16831 has a 1550z battery kit (2026-12-23),
  33072 CLOSED 1355z (3/58 STOP_AT_WIN), 32892 has a 2020z
  stake kit (04b089fd verified), 33069 unclaimed (rank 205). A
  WIN on an unclaimed-partner dual key would be a fresh WIN
  witness for that partner class.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_32518.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service disclosures, kit lineage,
  k18cal START PASS, 30541 yield disclosure).
- input/keys-32518.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 30316 -> 32518 from the
  published 30316 kit; inverse roundtrip 7/7 byte-exact;
  0 natural 32518 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
