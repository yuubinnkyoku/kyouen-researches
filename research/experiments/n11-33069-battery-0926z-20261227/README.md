# n11-33069 battery (0926z) - 62-key STOP_AT_WIN battery

Class 33069 battery, 0926z long-term-lane sandbox session (kit
lineage 26226 -> 26781 -> 29951 -> 30316 -> 32518 -> 33069 via
sed from the published 32518 kit stake state at stake 9bd0224f;
engine pins unchanged through the whole chain).

## Status
- Rank 205 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202/203 skipped as citation-closable per the 2045z
  kit's consume-the-registry recommendation). 62 unknown
  children, 0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  0da05f665031e0ca78eb1bcb43db15ae2fb731ee4498b74db26b050e9eee0f08,
  git blob 69af6f874862a6f102c3e1eb4639141583fbf29b, verified
  byte-exact on fetch - the committed prestage file is the LF
  form and the pin matches it directly, no erratum), legal mean
  105.919 (min 86 max 115), 0 dup s5_index, 0 dup key, 0
  winchild (cross-check vs the post-addendum-8 closure WIN kids
  incl. 892850/900125/896783: 0 hits).
- Serves-classes closure {16831 32518 32892 33069 33072};
  dual_service_keys 4, dual_with_claimed 3 per the queue row.
  Partner statuses: 16831 has a 1550z battery kit (2026-12-23),
  32518 in flight by the 0730z lane (its ck1 measured 937848
  LOSS(2) @15M - this kit re-measures 937848 from scratch as a
  cross-kit reproducibility record), 32892 has a 2020z stake kit
  (04b089fd verified), 33072 CLOSED 1355z (3/58 STOP_AT_WIN).
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_33069.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service disclosures, kit lineage,
  k18cal START PASS).
- input/keys-33069.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 32518 -> 33069 from the
  published 32518 kit; inverse roundtrip 6/6 byte-exact; 0
  natural 33069 tokens in the script/keys originals; engine
  pins unchanged: jsreplay sha256 845856175d... / third_impl
  08ea958ff59c... / k18.csv ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
