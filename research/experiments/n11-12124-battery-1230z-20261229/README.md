# n11-12124-battery (1230z) - 63-key STOP_AT_WIN battery

Class 12124 battery, 1230z long-term-lane sandbox session (1230z
stake). Seventh u63-band battery: viable_rank 219 = 12124@63
(groups_served 3), published by the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228); rank 215 = 9486
and the other 6 citation-closable new classes are not staked; ranks
216-218 (10897/11868/12016) are owned by the 1050z/1110z/1113z
lanes; 12124 is the lowest-rank unclaimed u63-band class.

Kit lineage: sed 12016 -> 12124 from the published 12016 kit state
at main 20b23867 (lineage 26226 -> ... -> 6526 -> 8459 -> 9399 ->
10897 -> 11868 -> 12016 -> 12124; engine pins unchanged through
the whole chain; slice_end denominator stays 63; 6 class scripts
inverse-roundtrip-verified byte-exact against the fetched 12016
kit files; the audit ROOT fix of 427c0279 is inherited).

## Status
- Rank 219 in the u63 band (1450z band scan), per-class summary row
  "219,12124,63,63,unknown,unknown,0,3".
- Keys: 63 (sha256
  7507048536c275c64874a85f4b86d6ee3a19d833988afda2a8f8649a1aa200d6),
  extracted from the published u63 children CSV (git blob
  607a2b14, 906,468 bytes CRLF, fetched via the contents API with
  the notice line stripped; 16,029 data rows, exactly 63 rows
  serve 12124, matching unknown_r6 63), legal mean 108.413
  (min 92 max 115), 0 dup s5_index, 0 dup key, 0 winchild
  (is_1500z_winchild_key=0 on all 63 rows), published priority
  order 328..15965.
- Serves-classes dual keys 7 (the first seven of the keyset, so
  the runner's first waves measure all seven): 350105
  {12124, 14672} p328, 413496 {12124, 13397} p816, 378058
  {10738, 12124} p835, 284152 {7869, 12124} p850, 179274
  {4763, 12124} p868, 168503 {6397, 12124} p884, 274255
  {9355, 12124} p916.
- Prior-measurement disclosure (code-search cross-reference of
  all 7 dual kids against published battery raws): 5 of 7 dual
  keys are WARM with published LOSS(2) verdicts - 168503 (6397
  kit, gate nodes 5,567,465), 274255 (9355 kit, 6,737,739),
  284152 (7869 kit, 2,978,541), 378058 (10738 kit, 5,670,738,
  third 6,600,338), 413496 (13397 kit, 7,828,547, third
  9,079,120). 2 are cold: 350105 (partner 14672 has no battery
  kit) and 179274 (in the 4763 kit keys file, never measured).
  All 63 keys are measured fresh-cold here; the 5 warm keys
  double as cross-kit determinism witnesses (deterministic
  engine, different lineages/hosts, 12-20..12-23 kits vs this
  one) - node counts must reproduce byte-exact.
- k18cal START PASS 12:26:12Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean).
- Runner: parallel_slice_12124.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-12124.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed "12016 -> 12124" from the
  12016 kit; engine scripts jsreplay.js / third_impl.js and
  input/k18.csv byte-exact pins, unchanged).
- output/raw/ - k18cal START raw pair, per-key raw files as the
  runner produces them, done markers, audit-stake log.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
