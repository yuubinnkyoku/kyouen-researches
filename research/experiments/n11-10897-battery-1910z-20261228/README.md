# n11-10897-battery (1910z) - 63-key STOP_AT_WIN battery

Class 10897 battery, 1905z long-term-lane sandbox session (1910z
stake). Fourth u63-band battery: viable_rank 216 = 10897@63
(groups_served 3), published by the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228); rank 215 =
9486 is citation-closable and not staked.

Kit lineage: sed 9399 -> 10897 from the published 9399 kit state
at main eeecb45a (lineage 26226 -> ... -> 34839 -> 6526 -> 8459
-> 9399 -> 10897; engine pins unchanged through the whole chain;
slice_end denominator stays 63; 6 class scripts
inverse-roundtrip-verified byte-exact against the published 9399
MANIFEST sha256 pins).

## Status
- Rank 216 in the u63 band (1450z band scan). Rank 212 = 6526
  (1526z lane, in flight, 13/63); rank 213 = 8459 CLOSED (1550z
  lane, STOP_AT_WIN terminal 4/63, WIN child 304116); rank 214 =
  9399 in flight (1807z lane, takeover2); the 7
  citation-closable new classes 9486/16211/16865/20114/23768/
  33006/33879 are NOT staked, left for chain-owner citation
  adjudication.
- Keys: 63 (sha256
  2d2e7c05acb358d5ad2d24a22d4f2a26d376dc41b6c3697dc1e7fea06017195c),
  extracted from the published u63 children CSV (git blob
  607a2b14), legal mean 109.381 (min 88 max 115), 0 dup s5_index,
  0 dup key, 0 winchild (133-key WIN universe cross-check: 0
  intersection).
- Serves closure {10897, 14425, 6126, 11868, 13547, 4933}. Dual
  keys 5 (the first five of the keyset): 383892 {10897, 14425}
  p35, 218846 {6126, 10897} p517, 383887 {10897, 11868} p518,
  348845 {10897, 13547} p519, 167164 {4933, 10897} p631. Prior
  measurements: 218846 LOSS(2) @15M (6126 kit, gate 8,478,769
  node-exact, third 10,184,475 pair-identical, done 21:12:51Z
  2026-12-23) - cross-kit reproduction record candidate; 4 dual
  keys cold; 58 single-service keys cold by construction.
- k18cal START PASS 19:08:21Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean).
- Runner: parallel_slice_10897.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-10897.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 9399 -> 10897 from the
  published 9399 kit; inverse roundtrip 6/6 byte-exact; 0
  natural 10897 tokens; engine pins unchanged: jsreplay sha256
  845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
