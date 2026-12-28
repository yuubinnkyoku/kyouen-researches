# n11-6526-battery (1526z) - 63-key STOP_AT_WIN battery

Class 6526 battery, 1526z long-term-lane sandbox session. First u63-band
battery: viable_rank 212 = 6526@63 (groups_served 3), the head of the
70 new u63-band classes published by the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228).

Kit lineage: sed 34839 -> 6526 from the published 34839 kit state at
main 257acfa0 (lineage 26226 -> ... -> 34848 -> 34839 -> 6526; engine
pins unchanged through the whole chain; slice_end denominator 62 -> 63
disclosed, inverse roundtrip 6/6 byte-exact).

## Status
- Rank 212 in the u63 band (1450z band scan; the 7 citation-closable
  new classes 9486/16211/16865/20114/23768/33006/33879 per the 1515z
  citation-xcheck are NOT staked, left for chain-owner citation
  adjudication). 63 unknown children, 0 winchild keys, 59 cold-starts
  + 4 dual keys with published prior measurements (cross-kit
  reproduction record candidates).
- Keys: 63 (sha256
  a3d8445fae107ceb6bf71ad35bf5a16e045e51edd373088dace17d8e10fd6aa2),
  extracted from the published u63 children CSV (git blob 607a2b14,
  906,468 bytes CRLF, fetched byte-exact), legal mean 108.111
  (min 88 max 114), 0 dup s5_index, 0 dup key, 0 winchild.
- Serves-classes dual keys 7: 199027 {6526, 9486} p53, 223938
  {6526, 12359} p54, 223864 {6526, 9609} p127, 221495 {6526, 6653}
  p377, 121672 {3502, 6526} p618, 168321 {6526, 12243} p875,
  144904 {6526, 14783} p876 - the first seven keys of the keyset.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_6526.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-6526.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 34839 -> 6526 from the published
  34839 kit; inverse roundtrip 6/6 byte-exact; 0 natural 6526 tokens;
  engine pins unchanged: jsreplay sha256 845856175d... / third_impl
  08ea958ff59c... / k18.csv ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
