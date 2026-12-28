# n11-8459-battery (1550z) - 63-key STOP_AT_WIN battery [CLOSED: terminal 4/63, WIN child 304116]

Class 8459 battery, 1550z long-term-lane sandbox session. Second
u63-band battery: viable_rank 213 = 8459@63 (groups_served 3),
published by the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228).

Kit lineage: sed 6526 -> 8459 from the published 6526 kit state at
main b660f382 (lineage 26226 -> ... -> 34839 -> 6526 -> 8459;
engine pins unchanged through the whole chain; slice_end
denominator stays 63; inverse roundtrip 6/6 byte-exact).

## Status
- Rank 213 in the u63 band (1450z band scan). Rank 212 = 6526 is
  owned by the 1526z lane; the 7 citation-closable new classes
  9486/16211/16865/20114/23768/33006/33879 per the 1515z
  citation-xcheck (1530z third-party confirmation) are NOT staked,
  left for chain-owner citation adjudication.
- Keys: 63 (sha256
  bf17dec9c8348c35fb3b7cd0fc8d9e9928aa36b66757890b1a0f19dfd60bbdac),
  extracted from the published u63 children CSV (git blob
  607a2b14), legal mean 107.492 (min 90 max 115), 0 dup s5_index,
  0 dup key, 0 winchild (133-key WIN universe cross-check: 0
  intersection).
- Serves closure {5947, 8459, 8910, 11309, 11689, 14251}.
  Dual keys 5: 304116 {8459, 14251} p28, 304117 {8459, 11689} p114,
  215148 {5947, 8459} p765, 304115 {8459, 8910} p766, 273354
  {8459, 11309} p767 - the first five keys of the keyset. 0
  published prior measurements (code-search disclosure in
  claim.md); all 63 keys cold starts.
- k18cal START PASS 15:54:00Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_8459.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-8459.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 6526 -> 8459 from the published
  6526 kit; inverse roundtrip 6/6 byte-exact; 0 natural 8459
  tokens; engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.

## Closure (16:17:35Z)

STOP_AT_WIN terminal 4/63: 3 LOSS(2) (304117/215148/304115) +
304116 WIN(1) @15M two-impl (dual-service {8459, 14251}, first
WIN witness for both classes). 59 keys unmeasured (moot).
costchild-verdict-8459.csv 4 rows 0 mismatches; fixed audit
3 PASS + WIN-flags only; k18cal END PASS. Adoption-pending
scratch; 11x11 UNKNOWN; verdicts NOT consumed.
