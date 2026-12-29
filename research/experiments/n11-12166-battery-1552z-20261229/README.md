# n11-12166-battery (1552z) - 63-key STOP_AT_WIN battery

Class 12166 battery, 1552z long-term-lane sandbox session. Next
unclaimed u63-band class after the resolved ranks 212-219:
viable_rank 220 = 12166@63 (groups_served 3), from the 1450z band
scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228).

Kit lineage: sed 6526 -> 12166 from the 1552z-lane bridged 6526 kit
(lineage 26226 -> ... -> 34848 -> 34839 -> 6526 -> 12166; engine
pins unchanged through the whole chain; NO content change beyond
the class rename - slice_end denominator stays 63; inverse
roundtrip 8/8 byte-exact).

## Status
- Rank 220 in the u63 band. 63 unknown children, 0 winchild keys,
  56 cold single-service keys + 7 dual keys (2 with published
  prior measurements: 273873 in the 9399 kit, 413907 in the 12741
  kit - cross-kit reproduction record candidates).
- Keys: 63 (sha256
  b10d177c1d2d5b32501ad9dc7cb09358589282614fc997a83664d8fc843eb9ba),
  extracted from the published u63 children CSV (git blob
  607a2b14, 906,468 bytes CRLF, fetched byte-exact with
  LF->CRLF restoration re-verified), legal mean 110.397 (min 96
  max 115), 0 dup s5_index, 0 dup key, 0 winchild.
- Serves-classes dual keys 7: 349728 {12166, 14711} p122, 168121
  {6439, 12166} p185, 273873 {9399, 12166} p186, 413907 {12166,
  12741} p189, 350838 {10056, 12166} p192, 252869 {7118, 12166}
  p392, 145950 {3984, 12166} p632 - the first seven keys of the
  keyset.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_12166.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-12166.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 6526 -> 12166; jsreplay.js /
  third_impl.js engine pins unchanged).
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
