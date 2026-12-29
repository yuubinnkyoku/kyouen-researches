# n11-12016-battery (0510z) - 63-key STOP_AT_WIN battery

Class 12016 battery, 0510z long-term-lane sandbox session (0510z
stake). Sixth u63-band battery: viable_rank 218 = 12016@63
(groups_served 3), published by the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228); rank 215 =
9486 is citation-closable and not staked; rank 216 = 10897 is in
flight by the 0158z lane; rank 217 = 11868 was staked by the
0500z lane at 05:04:19Z (e4176db6).

Kit lineage: sed 11868 -> 12016 from the published 11868 kit
state at main e4176db6 (lineage 26226 -> ... -> 34839 -> 6526 ->
8459 -> 9399 -> 10897 -> 11868 -> 12016; engine pins unchanged
through the whole chain; slice_end denominator stays 63; 6 class
scripts inverse-roundtrip-verified byte-exact against the
published 11868 MANIFEST sha256 pins).

## Status
- Rank 218 in the u63 band (1450z band scan). Fleet at stake:
  34848/34070 (0314z lane), 9399/6526 (0205z lane), 10897/34849
  (0158z lane), 11868 (0500z lane) all in flight within the
  120-min bar; closed: 26781, 29762, 33069, 32518, 33779, 8459,
  6126 and the earlier u56-u62 terminals. The 7
  citation-closable new classes
  9486/16211/16865/20114/23768/33006/33879 are NOT staked, left
  for chain-owner citation adjudication.
- Keys: 63 (sha256
  0417ff4f99f14f4a610259e0b522e6c0265404814b9b4533462a4a1f5a7d593e),
  extracted from the published u63 children CSV (git blob
  607a2b14), legal mean 107.222 (min 92 max 115), 0 dup s5_index,
  0 dup key, 0 winchild (133-key WIN universe cross-check: 0
  intersection).
- Serves closure {12016, 14568, 13811, 11172, 1924, 8316, 5231,
  6271, 9244}. Dual keys 8 (the first eight of the keyset):
  350158 {12016, 14568} p545, 412106 {12016, 13811} p822,
  392683 {11172, 12016} p840, 83446 {1924, 12016} p842,
  299522 {8316, 12016} p857, 195996 {5231, 12016} p873,
  168552 {6271, 12016} p891, 274304 {9244, 12016} p923. Prior
  measurements: none - all 8 dual keys cold per the 1650z
  dual-partner coverage sweep (7 partners pre-window without
  kits; 9244's kit n11-9244-battery-1219z-20261223 closed
  without measuring 274304); 55 single-service keys cold by
  construction.
- k18cal START PASS 05:09:42Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean).
- Runner: parallel_slice_12016.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-12016.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed "11868 -> 12016" from the
  11868 kit; engine scripts jsreplay.js / third_impl.js and
  input/k18.csv byte-exact pins, unchanged).
- output/raw/ - k18cal START raw pair, per-key raw files as the
  runner produces them, done markers, audit-stake log.
- log-2026-12-29-0510z-12016-battery.md - session log.

## Protocol
Per-key: legal probe (third cap=1), gate 4 fresh-cold passes
@15M node-exact, 4/4 INDET -> 30M battery (b1-b4), third A/B
pair at the resolving cap, third INDET at cap -> A30/B30 @30M
escalation, STOP_FIRST_WIN marker on the first WIN. Closure:
merge_raw -> build_verdict -> fixed audit -> k18cal END ->
costchild-verdict CSV publish. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.
