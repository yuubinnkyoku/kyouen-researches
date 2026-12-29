# n11-12243-battery (1913z) - 63-key STOP_AT_WIN battery

Class 12243 battery, 1913z long-term-lane sandbox session. Next
unclaimed u63-band class after the staked rank 220 (12166, 1552z
lane): viable_rank 221 = 12243@63 (groups_served 3), from the 1450z
band scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228).

Kit lineage: sed 12166 -> 12243 from the published 12166 kit at HEAD
(lineage 26226 -> ... -> 34848 -> 34839 -> 6526 -> 12166 -> 12243;
engine pins unchanged through the whole chain; NO content change
beyond the class rename - slice_end denominator stays 63; inverse
roundtrip 6/6 byte-exact).

## Status
- Rank 221 in the u63 band. 63 unknown children, 0 winchild keys,
  56 cold single-service keys + 7 dual keys (3 with published prior
  measurements: 329680 in the 9609 kit, 230064 in the 6653 kit,
  168321 in the 6526 kit - cross-kit reproduction record candidates).
- Keys: 63 (sha256
  3b76cba1937fd20f003ce98a80ab3d1b29e5f780f93887f753c84f1a8488de73),
  extracted from the published u63 children CSV (git blob
  607a2b14, 906,468 bytes CRLF, fetched byte-exact), legal mean
  110.206 (min 96 max 115), 0 dup s5_index, 0 dup key, 0 winchild.
- Serves-classes dual keys 7: 349939 {12243, 14783} p91,
  414394 {12243, 12359} p809, 329680 {9609, 12243} p824, 230064
  {6653, 12243} p844, 121686 {3502, 12243} p860, 168321 {6526,
  12243} p875, 274085 {9486, 12243} p907 - the first seven keys of
  the keyset, so the runner's first waves measure all seven duals.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_12243.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-12243.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 12166 -> 12243; jsreplay.js /
  third_impl.js engine pins unchanged).
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
