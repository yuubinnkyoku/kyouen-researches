# n11-9399-battery (1620z) - 63-key STOP_AT_WIN battery

Class 9399 battery, 1550z long-term-lane sandbox session (1620z
stake). Third u63-band battery: viable_rank 214 = 9399@63
(groups_served 3), published by the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228).

Kit lineage: sed 8459 -> 9399 from the published 8459 kit state
at main d39df082 (lineage 26226 -> ... -> 34839 -> 6526 -> 8459
-> 9399; engine pins unchanged through the whole chain;
slice_end denominator stays 63; inverse roundtrip 6/6
byte-exact).

## Status
- Rank 214 in the u63 band (1450z band scan). Rank 212 = 6526
  (1526z lane, in flight); rank 213 = 8459 CLOSED (1550z lane,
  STOP_AT_WIN terminal 4/63, WIN child 304116); the 7
  citation-closable new classes 9486/16211/16865/20114/23768/
  33006/33879 are NOT staked, left for chain-owner citation
  adjudication.
- Keys: 63 (sha256
  5800cd5616e1d1cb0d82f36007542d445312f2b7037f0f929b59b7eba4da3dd1),
  extracted from the published u63 children CSV (git blob
  607a2b14), legal mean 110.175 (min 96 max 115), 0 dup s5_index,
  0 dup key, 0 winchild (133-key WIN universe cross-check: 0
  intersection).
- Serves closure {3984, 6439, 7118, 9399, 10056, 12166, 12741,
  14711}. Dual keys 7 (first seven of the keyset): 198821
  {6439, 9399} p184, 273873 {9399, 12166} p186, 323428 {9399,
  12741} p188, 323437 {9399, 10056} p191, 251624 {9399, 14711}
  p374, 252905 {7118, 9399} p391, 145990 {3984, 9399} p631.
  Prior measurements: 252905 LOSS(2) @15M (7118 kit, gate
  6,144,769) and 323428 INDET(0) @30M battery-exhausted (12741
  kit + 60M supp) - cross-kit reproduction record candidates;
  5 dual keys cold.
- k18cal START PASS 16:21:05Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean).
- Runner: parallel_slice_9399.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-9399.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 8459 -> 9399 from the
  published 8459 kit; inverse roundtrip 6/6 byte-exact; 0
  natural 9399 tokens; engine pins unchanged: jsreplay sha256
  845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
