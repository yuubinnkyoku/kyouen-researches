# n11-14425-battery (0245z) - 63-key STOP_AT_WIN battery

Class 14425 battery, 0245z long-term-lane sandbox session. Next
unclaimed non-citation-closable u63-band class: viable_rank 223 =
14425@63 (groups_served 3), from the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228). Rank 222 = 14251 is
skipped as citation-closable via 304116 (8459 STOP_AT_WIN terminal
closure witness, dual-service {8459,14251}) per the co-published 0245z
citation re-xcheck (n11-u63-citation-rexcheck-0245z-20261230).

Kit lineage: sed 12243 -> 14425 from the published 12243 kit at main
(lineage 26226 -> ... -> 34848 -> 34839 -> 6526 -> 12166 -> 12243 ->
14425; engine pins unchanged through the whole chain; NO content change
beyond the class rename - slice_end denominator stays 63; 0 residual
12243 tokens after the rename).

## Status
- Rank 223 in the u63 band. 63 unknown children, 0 winchild keys,
  58 cold single-service keys + 5 dual keys (3 with published prior
  measurements: 185858 in the 4933 kit, 383892 in the 10897 kit,
  349606 in the 11868 kit - cross-kit reproduction record candidates;
  144609/466810 cold).
- Keys: 63 (sha256
  9c5495b2861416332803c0bfe60c2ab2692492ab733e63265491f024d580045a),
  extracted from the published u63 children CSV (git blob 607a2b14),
  legal mean 109.1746 (min 92 max 115), 0 dup s5_index, 0 dup key,
  0 winchild.
- Serves-classes dual keys 5: 185858 {4933, 14425} p30, 383892
  {10897, 14425} p35, 349606 {11868, 14425} p121, 144609 {6126,
  14425} p611, 466810 {13547, 14425} p808 - the first five keys of
  the keyset, so the runner's first waves measure all five duals.
- k18cal START PASS 02:51:44Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_14425.sh r1, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-14425.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 12243 -> 14425; jsreplay.js /
  third_impl.js engine pins unchanged).
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
