# n11-11868-battery (0502z) - 63-key STOP_AT_WIN battery

Class 11868 battery, 0500z long-term-lane sandbox session (0502z
stake). Fifth u63-band battery: viable_rank 217 = 11868@63
(groups_served 3), published by the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228); rank 215 =
9486 is citation-closable and not staked; rank 216 = 10897 is in
flight by the 0158z lane.

Kit lineage: sed 10897 -> 11868 from the published 10897 kit
state at main d250b586 (lineage 26226 -> ... -> 34839 -> 6526 ->
8459 -> 9399 -> 10897 -> 11868; engine pins unchanged through
the whole chain; slice_end denominator stays 63; 6 class scripts
inverse-roundtrip-verified byte-exact against the published
10897 MANIFEST sha256 pins).

## Status
- Rank 217 in the u63 band (1450z band scan). Fleet at stake:
  34848/34070 (0314z lane), 9399/6526 (0205z lane), 10897/34849
  (0158z lane) all in flight within the 120-min bar; closed:
  26781, 29762, 33069, 32518, 33779, 8459, 6126 and the earlier
  u56-u62 terminals. The 7 citation-closable new classes
  9486/16211/16865/20114/23768/33006/33879 are NOT staked, left
  for chain-owner citation adjudication.
- Keys: 63 (sha256
  37b97ab188640d44b371e85cab99299dbc338d18d61c7ea5dfb61cecd380ddb3),
  extracted from the published u63 children CSV (git blob
  607a2b14), legal mean 109.921 (min 96 max 115), 0 dup s5_index,
  0 dup key, 0 winchild (133-key WIN universe cross-check: 0
  intersection).
- Serves closure {11868, 4933, 14425, 13547, 10897, 6126}. Dual
  keys 5 (the first five of the keyset): 185851 {4933, 11868}
  p116, 349606 {11868, 14425} p121, 409792 {11868, 13547} p516,
  383887 {10897, 11868} p518, 168046 {6126, 11868} p624. Prior
  measurements: 185851 LOSS(2) @15M (4933 kit, gate 8,981,706
  node-exact, third 10,685,562 pair-identical, done 07:18:10Z
  2026-12-23) and 383887 LOSS(2) @15M (10897 kit, gate 9,223,315
  node-exact, third 10,981,986 pair-identical, done 19:34:36Z
  2026-12-28) - both cross-kit reproduction record candidates; 3
  dual keys cold; 58 single-service keys cold by construction.
- k18cal START PASS 05:02:47Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean).
- Runner: parallel_slice_11868.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-11868.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 10897 -> 11868 from the
  published 10897 kit; inverse roundtrip 6/6 byte-exact; 0
  natural 11868 tokens; engine pins unchanged: jsreplay sha256
  845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
